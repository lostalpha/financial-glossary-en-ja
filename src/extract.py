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

# Multi-word Capitalised phrases, ALL-CAPS acronyms (2-6 letters), and common
# finance term shapes. These are candidates, not final terms.
_CAP_PHRASE = re.compile(r"\b([A-Z][a-z]+(?:[ -][A-Za-z][a-z]+){0,4})\b")
_ACRONYM = re.compile(r"\b([A-Z]{2,6})\b")

# Very frequent English words that a Capitalised match at sentence start would
# wrongly surface; skip them.
_STOP = {
    "The", "This", "That", "These", "Those", "There", "When", "While", "With",
    "From", "Under", "Over", "Their", "Our", "Its", "As", "At", "In", "On",
    "For", "And", "But", "However", "Investors", "Markets", "Some", "Many",
}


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
        surfaces = set(_CAP_PHRASE.findall(en)) | set(_ACRONYM.findall(en))
        for s in surfaces:
            s = s.strip()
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
