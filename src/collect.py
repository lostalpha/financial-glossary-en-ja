"""Collect bilingual source documents into the local corpus.

Sources are declared in ``data/sources.yaml``. Each source names a bilingual
publisher (BOJ, GPIF, FSA, an asset manager, a news outlet) and one or more
document pairs (an English URL and its Japanese counterpart). This module
fetches them, strips HTML to plain text, and writes:

  data/raw/<source_id>/<doc_id>.<lang>.txt   -- raw extracted text
  data/corpus/<source_id>__<doc_id>.jsonl    -- aligned sentence pairs

Network access goes through the environment's HTTPS proxy automatically
(urllib honours HTTPS_PROXY). Fetching is best-effort: a failed source is
logged and skipped, never fatal, so the scheduled job still makes progress.
"""

from __future__ import annotations

import html
import json
import re
import urllib.request
from dataclasses import dataclass
from pathlib import Path

import yaml

from . import align
from .registry import REPO_ROOT

SOURCES_FILE = REPO_ROOT / "data" / "sources.yaml"
RAW_DIR = REPO_ROOT / "data" / "raw"
CORPUS_DIR = REPO_ROOT / "data" / "corpus"

_USER_AGENT = "financial-glossary-en-ja/1.0 (+https://github.com/lostalpha/financial-glossary-en-ja)"


@dataclass
class DocPair:
    doc_id: str
    en_url: str
    ja_url: str


@dataclass
class Source:
    id: str
    name: str
    source_type: str
    docs: list[DocPair]


def load_sources(path: Path = SOURCES_FILE) -> list[Source]:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    sources: list[Source] = []
    for raw in data.get("sources", []):
        docs = [
            DocPair(doc_id=d["id"], en_url=d.get("en", ""), ja_url=d.get("ja", ""))
            for d in raw.get("docs", [])
        ]
        sources.append(
            Source(
                id=raw["id"],
                name=raw.get("name", raw["id"]),
                source_type=raw.get("source_type", "manual"),
                docs=docs,
            )
        )
    return sources


def fetch(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (trusted, declared sources)
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="replace")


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
        for doc in src.docs:
            if not (doc.en_url and doc.ja_url):
                continue
            try:
                en_text = html_to_text(fetch(doc.en_url))
                ja_text = html_to_text(fetch(doc.ja_url))
            except Exception as exc:  # noqa: BLE001 - best effort by design
                stats["failed"] += 1
                log(f"[collect] FAILED {src.id}/{doc.doc_id}: {exc}")
                continue

            sd = raw_dir / src.id
            sd.mkdir(parents=True, exist_ok=True)
            (sd / f"{doc.doc_id}.en.txt").write_text(en_text, encoding="utf-8")
            (sd / f"{doc.doc_id}.ja.txt").write_text(ja_text, encoding="utf-8")

            pairs = align.align(align.split_en(en_text), align.split_ja(ja_text))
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
