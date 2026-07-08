"""Load, validate and merge the term YAML files into a single registry."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Iterator

import yaml

from .schema import TermEntry, ValidationError

REPO_ROOT = Path(__file__).resolve().parent.parent
TERMS_DIR = REPO_ROOT / "glossary" / "terms"


class Registry:
    """An in-memory collection of validated, de-duplicated term entries."""

    def __init__(self, entries: list[TermEntry]):
        self.entries = entries

    # -- loading --------------------------------------------------------------
    @classmethod
    def load(cls, terms_dir: Path | str = TERMS_DIR, *, strict: bool = True) -> "Registry":
        terms_dir = Path(terms_dir)
        raw_entries: list[tuple[str, dict]] = []
        for path in sorted(terms_dir.glob("*.yaml")):
            docs = yaml.safe_load(path.read_text(encoding="utf-8")) or []
            if not isinstance(docs, list):
                raise ValidationError(f"{path.name}: top level must be a YAML list")
            for raw in docs:
                raw_entries.append((path.name, raw))

        entries: list[TermEntry] = []
        seen_ids: dict[str, str] = {}
        seen_en: dict[str, str] = {}
        errors: list[str] = []
        for fname, raw in raw_entries:
            try:
                entry = TermEntry.from_dict(raw)
                entry.validate()
            except (ValidationError, TypeError) as exc:
                errors.append(f"[{fname}] {exc}")
                continue
            if entry.id in seen_ids:
                errors.append(
                    f"[{fname}] duplicate id '{entry.id}' "
                    f"(first seen in {seen_ids[entry.id]})"
                )
                continue
            en_key = entry.en.strip().lower()
            if en_key in seen_en:
                errors.append(
                    f"[{fname}] duplicate English term '{entry.en}' "
                    f"(also id '{seen_en[en_key]}')"
                )
            seen_ids[entry.id] = fname
            seen_en[en_key] = entry.id
            entries.append(entry)

        if errors and strict:
            raise ValidationError(
                f"{len(errors)} validation error(s):\n  " + "\n  ".join(errors)
            )
        reg = cls(sorted(entries, key=lambda e: (e.category, e.id)))
        reg.load_errors = errors  # type: ignore[attr-defined]
        return reg

    # -- access ---------------------------------------------------------------
    def __len__(self) -> int:
        return len(self.entries)

    def __iter__(self) -> Iterator[TermEntry]:
        return iter(self.entries)

    def ids(self) -> set[str]:
        return {e.id for e in self.entries}

    def by_category(self) -> dict[str, list[TermEntry]]:
        out: dict[str, list[TermEntry]] = {}
        for e in self.entries:
            out.setdefault(e.category, []).append(e)
        return out

    def english_surface_forms(self) -> dict[str, TermEntry]:
        """Map every English surface form (term + abbreviations) to its entry."""
        forms: dict[str, TermEntry] = {}
        for e in self.entries:
            for form in [e.en, *e.en_abbr]:
                forms[form.strip().lower()] = e
        return forms

    def stats(self) -> dict[str, int]:
        cats = self.by_category()
        return {
            "terms": len(self.entries),
            "categories": len(cats),
            "usage_examples": sum(len(e.usage_examples) for e in self.entries),
            "verified": sum(1 for e in self.entries if e.status == "verified"),
            "candidates": sum(1 for e in self.entries if e.status == "candidate"),
        }


def merge_new_entries(
    registry: Registry, candidates: Iterable[TermEntry]
) -> list[TermEntry]:
    """Return candidates whose id and English term are not already known.

    Used by the extraction pipeline to avoid re-proposing existing terms.
    """
    known_ids = registry.ids()
    known_en = {e.en.strip().lower() for e in registry}
    fresh: list[TermEntry] = []
    for c in candidates:
        if c.id in known_ids or c.en.strip().lower() in known_en:
            continue
        fresh.append(c)
        known_ids.add(c.id)
        known_en.add(c.en.strip().lower())
    return fresh
