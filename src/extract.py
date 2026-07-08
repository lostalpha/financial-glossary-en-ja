"""Propose new term candidates from the aligned bilingual corpus.

This closes the update loop: after ``collect`` builds aligned sentence pairs,
``extract`` scans them for salient English terms that are NOT yet in the
glossary and emits them, with the Japanese sentence they co-occur with, as
review candidates in ``build/candidates.yaml``. A human (or an LLM review pass)
promotes good candidates into ``glossary/terms/*.yaml``.

Extraction is deliberately high-recall / low-precision: it surfaces things to
look at, it does not decide what is correct.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .registry import REPO_ROOT, Registry

CORPUS_DIR = REPO_ROOT / "data" / "corpus"
CANDIDATES_FILE = REPO_ROOT / "build" / "candidates.yaml"

# Candidate shapes (high recall, low precision — these get reviewed):
#   1. Capitalised multi-word phrases  (e.g. "Corporate Governance Code")
#   2. ALL-CAPS acronyms 2-6 letters   (e.g. "TCFD", "CDS")
#   3. finance noun phrases ending in a "signal" head noun, lowercase allowed
#      (e.g. "high yield bonds", "mortgage-backed securities", "policy rate")
_CAP_PHRASE = re.compile(r"\b([A-Z][a-z]+(?:[ -][A-Za-z][a-z]+){0,4})\b")
_ACRONYM = re.compile(r"\b([A-Z]{2,6})\b")

# Head nouns that reliably mark a finance term of art. A 1-3 word window ending
# in one of these is surfaced as a candidate phrase.
_SIGNAL = (
    "bond|bonds|yield|yields|rate|rates|spread|spreads|credit|equity|equities|"
    "duration|swap|swaps|option|options|fund|funds|debt|loan|loans|premium|"
    "curve|inflation|liquidity|leverage|volatility|collateral|coupon|maturity|"
    "return|returns|allocation|exposure|hedge|securities|assets|derivatives|"
    "landing|easing|tightening|default|benchmark|mandate|governance|stewardship"
)
_NP = re.compile(
    r"\b((?:[A-Za-z][A-Za-z-]+\s+){0,2}(?:" + _SIGNAL + r"))\b"
)

# Very frequent words that a Capitalised match at sentence start would wrongly
# surface, and low-signal leading words to trim from noun phrases.
_STOP = {
    "The", "This", "That", "These", "Those", "There", "When", "While", "With",
    "From", "Under", "Over", "Their", "Our", "Its", "As", "At", "In", "On",
    "For", "And", "But", "However", "Investors", "Markets", "Some", "Many",
    "We", "It", "A", "An", "Of", "To",
}


# Function words; a term-of-art candidate should not span one of these, and a
# phrase should not begin or end with one.
_FUNCTION = {
    "a", "an", "the", "of", "to", "in", "on", "at", "for", "and", "or", "but",
    "amid", "with", "from", "into", "over", "under", "as", "by", "our", "its",
    "their", "we", "see", "value", "remain", "offers", "given", "this", "that",
}


def _clean_phrase(phrase: str) -> str | None:
    toks = phrase.strip().split()
    while toks and toks[0].lower() in _FUNCTION:
        toks = toks[1:]
    while toks and toks[-1].lower() in _FUNCTION:
        toks = toks[:-1]
    if not toks or any(t.lower() in _FUNCTION for t in toks):
        return None  # a function word in the middle means it's a sentence fragment
    return " ".join(toks)


def _surface_forms(en: str) -> set[str]:
    forms: set[str] = set()
    for m in _CAP_PHRASE.findall(en):
        cleaned = _clean_phrase(m)
        if cleaned and len(cleaned.split()) >= 2:  # multi-word proper phrases
            forms.add(cleaned)
    forms |= {m.strip() for m in _ACRONYM.findall(en)}
    for m in _NP.findall(en):
        cleaned = _clean_phrase(m.lower())
        if cleaned and len(cleaned.split()) >= 2:  # single head nouns too generic
            forms.add(cleaned)
    return {f for f in forms if f}


@dataclass
class Candidate:
    en: str
    count: int = 0
    examples: list[dict] = field(default_factory=list)


def _iter_corpus(corpus_dir: Path):
    for path in sorted(Path(corpus_dir).glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                yield json.loads(line)


def extract_candidates(
    registry: Registry,
    *,
    corpus_dir: Path = CORPUS_DIR,
    min_count: int = 2,
    max_candidates: int = 200,
) -> list[Candidate]:
    known = set(registry.english_surface_forms())
    cands: dict[str, Candidate] = defaultdict(lambda: Candidate(en=""))

    for row in _iter_corpus(corpus_dir):
        en, ja = row.get("en", ""), row.get("ja", "")
        for s in _surface_forms(en):
            key = s.lower()
            if not s or s in _STOP or key in known or len(key) < 2:
                continue
            c = cands[key]
            c.en = s
            c.count += 1
            if len(c.examples) < 3:
                c.examples.append(
                    {
                        "en": en,
                        "ja": ja,
                        "source": row.get("source", "manual"),
                        "attribution": row.get("attribution", ""),
                    }
                )

    result = [c for c in cands.values() if c.count >= min_count]
    result.sort(key=lambda c: -c.count)
    return result[:max_candidates]


def write_candidates(cands: list[Candidate], path: Path = CANDIDATES_FILE) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = [
        {
            "en": c.en,
            "count": c.count,
            "status": "candidate",
            "usage_examples": [
                {"en": e["en"], "ja": [{"text": e["ja"], "attribution": e["attribution"], "source": e["source"]}]}
                for e in c.examples
            ],
        }
        for c in cands
    ]
    path.write_text(
        "# Auto-generated term candidates for human/LLM review.\n"
        "# Promote good ones into glossary/terms/*.yaml with a full schema entry.\n"
        + yaml.safe_dump(payload, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    return path
