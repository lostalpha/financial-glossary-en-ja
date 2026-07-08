"""Collect bilingual source documents into the local corpus.

Sources are declared in ``data/sources.yaml``. Each source names a bilingual
publisher (BOJ, GPIF, FSA, an asset manager, a news outlet) and either explicit
document pairs or a **mirror rule** that derives the counterpart-language URL
from one side.

The mirror rule captures a common pattern: many sites (e.g. PIMCO) serve the
same article under a locale-segmented path, so swapping the locale in the URL
yields the other language:

    https://www.pimco.com/jp/ja/insights/<slug>   (Japanese)
    https://www.pimco.com/us/en/insights/<slug>   (English)

So a source can list only the Japanese article URLs (or a sitemap to discover
them) plus ``mirror: {from: "/jp/ja/", to: "/us/en/"}`` and the English URL is
generated automatically.

Fetched raw text is NOT redistributed (see .gitignore); only the derived,
aligned corpus and the curated glossary are versioned. Network access goes
through the environment's HTTPS proxy automatically. Fetching is best-effort:
a failed source/document is logged and skipped, never fatal.
"""

from __future__ import annotations

import html
import json
import re
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from . import align
from .registry import REPO_ROOT

SOURCES_FILE = REPO_ROOT / "data" / "sources.yaml"
RAW_DIR = REPO_ROOT / "data" / "raw"
CORPUS_DIR = REPO_ROOT / "data" / "corpus"

_USER_AGENT = "financial-glossary-en-ja/1.0 (+https://github.com/lostalpha/financial-glossary-en-ja)"


# --- URL mirroring -----------------------------------------------------------

def mirror_url(url: str, frm: str, to: str) -> str:
    """Derive the counterpart-language URL by swapping the locale segment.

    >>> mirror_url("https://www.pimco.com/jp/ja/insights/x", "/jp/ja/", "/us/en/")
    'https://www.pimco.com/us/en/insights/x'
    """
    return url.replace(frm, to, 1) if frm in url else url


def slug_from_url(url: str) -> str:
    """A filesystem-safe id derived from the last meaningful path segment."""
    path = re.sub(r"[#?].*$", "", url).rstrip("/")
    seg = path.rsplit("/", 1)[-1] or "index"
    return re.sub(r"[^A-Za-z0-9_-]", "-", seg)[:80]


# --- Source model ------------------------------------------------------------

@dataclass
class DocPair:
    doc_id: str
    en_url: str
    ja_url: str


@dataclass
class Mirror:
    frm: str
    to: str


@dataclass
class Source:
    id: str
    name: str
    source_type: str
    docs: list[DocPair] = field(default_factory=list)
    mirror: Mirror | None = None
    sitemap: str = ""
    include: str = ""       # only sitemap URLs containing this substring
    max_docs: int = 25      # cap discovery so a run stays bounded
    primary_lang: str = "ja"  # which side the listed/discovered URLs are in
    render: bool = False    # use a headless browser (JS-rendered SPA sites)


def _make_pair(source: Source, url: str, doc_id: str | None = None) -> DocPair | None:
    """Build a DocPair from one URL using the source's mirror rule."""
    if not source.mirror:
        return None
    other = mirror_url(url, source.mirror.frm, source.mirror.to)
    if other == url:
        return None  # mirror did not apply -> cannot pair
    did = doc_id or slug_from_url(url)
    if source.primary_lang == "ja":
        return DocPair(doc_id=did, ja_url=url, en_url=other)
    return DocPair(doc_id=did, en_url=url, ja_url=other)


def load_sources(path: Path = SOURCES_FILE) -> list[Source]:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    sources: list[Source] = []
    for raw in data.get("sources", []):
        mirror = None
        if raw.get("mirror"):
            mirror = Mirror(frm=raw["mirror"]["from"], to=raw["mirror"]["to"])
        src = Source(
            id=raw["id"],
            name=raw.get("name", raw["id"]),
            source_type=raw.get("source_type", "manual"),
            mirror=mirror,
            sitemap=raw.get("sitemap", ""),
            include=raw.get("include", ""),
            max_docs=raw.get("max_docs", 25),
            primary_lang=raw.get("primary_lang", "ja"),
            render=raw.get("render", False),
        )
        docs: list[DocPair] = []
        for d in raw.get("docs", []) or []:
            if d.get("en") and d.get("ja"):
                docs.append(DocPair(doc_id=d["id"], en_url=d["en"], ja_url=d["ja"]))
            elif d.get("url") and mirror:
                pair = _make_pair(src, d["url"], d.get("id"))
                if pair:
                    docs.append(pair)
        src.docs = docs
        sources.append(src)
    return sources


# --- Fetching & extraction ---------------------------------------------------

def fetch(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (declared sources)
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="replace")


def fetch_rendered(url: str, timeout: int = 45) -> str:
    """Fetch a JS-rendered page via headless Chromium (Playwright).

    Used for SPA sites (e.g. PIMCO) where the article body is populated by
    JavaScript and a plain HTTP GET returns an empty shell. Falls back to a
    plain ``fetch`` when Playwright is not installed, so the pipeline still runs
    everywhere — it just captures less on JS-heavy pages.
    """
    try:
        from playwright.sync_api import sync_playwright
    except Exception:  # noqa: BLE001 - Playwright optional
        return fetch(url, timeout=timeout)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_context(user_agent=_USER_AGENT).new_page()
            page.goto(url, wait_until="networkidle", timeout=timeout * 1000)
            return page.content()
        finally:
            browser.close()


_SITEMAP_LOC = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>", re.I)


def _sitemap_locs(url: str, log=print) -> list[str]:
    """Fetch one sitemap and return the <loc> URLs it contains."""
    try:
        xml = fetch(url)
    except Exception as exc:  # noqa: BLE001
        log(f"[collect] sitemap fetch failed: {url}: {exc}")
        return []
    return _SITEMAP_LOC.findall(xml)


_ROBOTS_SITEMAP = re.compile(r"(?im)^\s*sitemap:\s*(\S+)\s*$")


def _robots_sitemaps(sitemap_url: str, log=print) -> list[str]:
    """Find real sitemap URLs from the site's robots.txt.

    Many sites serve /sitemap.xml as HTML (or 404) but declare the true sitemap
    location(s) in robots.txt via `Sitemap:` lines. Derive the robots.txt URL
    from the configured sitemap's scheme+host.
    """
    m = re.match(r"(https?://[^/]+)", sitemap_url)
    if not m:
        return []
    try:
        robots = fetch(m.group(1) + "/robots.txt")
    except Exception as exc:  # noqa: BLE001
        log(f"[collect] robots.txt fetch failed: {exc}")
        return []
    found = _ROBOTS_SITEMAP.findall(robots)
    if found:
        log(f"[collect] robots.txt lists {len(found)} sitemap(s)")
    return found


def discover_urls(source: Source, log=print, *, max_children: int = 40) -> list[str]:
    """Return candidate primary-language URLs from a sitemap, filtered.

    Handles a **sitemap index**: if the top-level sitemap lists child sitemaps
    (``*.xml`` <loc>s) rather than page URLs, each child is fetched and its page
    URLs are collected. Child sitemaps are prioritised by whether their own URL
    hints at the wanted section (``include``) so we don't fetch the whole site.
    If the configured sitemap yields nothing, robots.txt is consulted for the
    real sitemap location(s).
    """
    if not source.sitemap:
        return []
    locs = _sitemap_locs(source.sitemap, log=log)
    if not locs:
        # /sitemap.xml was empty/HTML — ask robots.txt where the real one is.
        for real in _robots_sitemaps(source.sitemap, log=log):
            locs.extend(_sitemap_locs(real, log=log))
    page_urls: list[str] = []
    child_sitemaps = [u for u in locs if u.lower().endswith(".xml")]

    if child_sitemaps:
        # Prefer children whose URL hints at the target section, then the rest.
        hint = source.include.strip("/").split("/")[0] if source.include else ""
        child_sitemaps.sort(key=lambda u: (hint not in u, u))
        fetched = 0
        for child in child_sitemaps:
            if fetched >= max_children:
                break
            fetched += 1
            page_urls.extend(_sitemap_locs(child, log=log))
            # Stop early once we have enough matches.
            if source.include and sum(source.include in u for u in page_urls) >= source.max_docs:
                break
    else:
        page_urls = locs

    if source.include:
        page_urls = [u for u in page_urls if source.include in u]

    # de-dup, keep order, cap
    seen, out = set(), []
    for u in page_urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
        if len(out) >= source.max_docs:
            break
    if not out:
        log(f"[collect] {source.id}: sitemap discovery found 0 URLs matching "
            f"'{source.include}' (checked {len(child_sitemaps)} child sitemaps)")
    return out


_TAG = re.compile(r"<(script|style)[^>]*>.*?</\1>", re.S | re.I)
_ANYTAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"[ \t]+")


def html_to_text(doc: str) -> str:
    doc = _TAG.sub(" ", doc)
    doc = re.sub(r"<(br|/p|/div|/li|/h[1-6])\s*/?>", "\n", doc, flags=re.I)
    doc = _ANYTAG.sub(" ", doc)
    doc = html.unescape(doc)
    lines = [_WS.sub(" ", ln).strip() for ln in doc.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def is_sentence_en(s: str) -> bool:
    """Keep only real English sentences; drop nav/boilerplate blobs.

    Site chrome (menus, footers) has no sentence punctuation, so it collapses
    into one huge 'sentence' — bounding length and requiring terminal
    punctuation removes it and keeps the file small and on-topic.
    """
    s = s.strip()
    return 25 <= len(s) <= 320 and s.count(" ") >= 4 and s.endswith((".", "?", "!"))


def is_sentence_ja(s: str) -> bool:
    s = s.strip()
    return 8 <= len(s) <= 180 and s.endswith(("。", "！", "？"))


def collect(
    sources: list[Source] | None = None,
    *,
    raw_dir: Path = RAW_DIR,
    corpus_dir: Path = CORPUS_DIR,
    log=print,
) -> dict[str, int]:
    sources = sources if sources is not None else load_sources()
    raw_dir, corpus_dir = Path(raw_dir), Path(corpus_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    corpus_dir.mkdir(parents=True, exist_ok=True)

    stats = {"sources": 0, "docs": 0, "pairs": 0, "failed": 0}
    for src in sources:
        stats["sources"] += 1
        docs = list(src.docs)
        # Discover more documents from a sitemap when a mirror rule is present.
        if src.sitemap and src.mirror:
            for url in discover_urls(src, log=log):
                pair = _make_pair(src, url)
                if pair and pair.doc_id not in {d.doc_id for d in docs}:
                    docs.append(pair)

        for doc in docs:
            if not (doc.en_url and doc.ja_url):
                continue
            get = fetch_rendered if src.render else fetch
            try:
                en_text = html_to_text(get(doc.en_url))
                ja_text = html_to_text(get(doc.ja_url))
            except Exception as exc:  # noqa: BLE001 - best effort by design
                stats["failed"] += 1
                log(f"[collect] FAILED {src.id}/{doc.doc_id}: {exc}")
                continue

            sd = raw_dir / src.id
            sd.mkdir(parents=True, exist_ok=True)
            (sd / f"{doc.doc_id}.en.txt").write_text(en_text, encoding="utf-8")
            (sd / f"{doc.doc_id}.ja.txt").write_text(ja_text, encoding="utf-8")

            # Keep only sentence-like segments so page chrome (nav, footers,
            # cookie banners) never enters the corpus or the alignment.
            en_sents = [s for s in align.split_en(en_text) if is_sentence_en(s)]
            ja_sents = [s for s in align.split_ja(ja_text) if is_sentence_ja(s)]
            pairs = align.align(en_sents, ja_sents)
            good = [p for p in pairs if p.score >= 0.5]
            out = corpus_dir / f"{src.id}__{doc.doc_id}.jsonl"
            with out.open("w", encoding="utf-8") as fh:
                for p in good:
                    fh.write(
                        json.dumps(
                            {
                                "en": p.en,
                                "ja": p.ja,
                                "score": round(p.score, 3),
                                "source": src.source_type,
                                "attribution": src.name,
                            },
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
            stats["docs"] += 1
            stats["pairs"] += len(good)
            log(f"[collect] {src.id}/{doc.doc_id}: {len(good)} aligned pairs")
    return stats
