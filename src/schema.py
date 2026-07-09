"""Data model and validation for the EN-JA financial glossary.

The YAML term files under ``glossary/terms/`` are the single source of truth.
Every downstream artifact (JSON, the LLM translation prompt, review reports)
is generated from these validated ``TermEntry`` objects.

The schema is optimised for *English -> Japanese machine translation with an
LLM*. The key design choice is in ``UsageExample``: a single English sentence
carries **one or more attributed Japanese renderings**. Japanese financial
writing phrases the same idea differently depending on who is writing (GPIF,
the BOJ/FSA, an asset-manager report, the financial press), so we keep those
variants side by side and label each with *who* uses it. That lets a caller
ask an AI translator to "render this in GPIF's style" and feed it exactly the
matching examples.
"""

from __future__ import annotations

import dataclasses
import datetime as _dt
import re
from dataclasses import dataclass, field
from typing import Any

# --- Controlled vocabularies -------------------------------------------------

# Category -> the cluster/file it conventionally lives in. Categories are kept
# open (new ones only need to be added here) so the taxonomy can grow.
CATEGORIES: dict[str, str] = {
    # fixed income / rates / macro / central banking
    "fixed_income": "Fixed income",
    "rates": "Interest rates",
    "macro": "Macroeconomics",
    "central_bank": "Central banking & monetary policy",
    # equity / fund operations / metrics
    "equity": "Equity investing",
    "fund_operations": "Fund operations",
    "performance": "Performance measurement",
    "risk": "Risk management",
    # asset management business / ESG / regulation
    "asset_management": "Asset management business",
    "esg": "ESG & sustainable investing",
    "stewardship": "Stewardship & engagement",
    "regulation": "Regulation & governance",
    # alternatives / derivatives / market structure
    "alternatives": "Alternative investments",
    "derivatives": "Derivatives",
    "market_structure": "Market structure & trading",
    # FX / portfolio / corporate finance / banking / retail & pensions
    "fx": "Foreign exchange",
    "portfolio": "Asset allocation & portfolio construction",
    "corporate_finance": "Corporate finance & valuation",
    "banking": "Banking, credit & ratings",
    "retail": "Retail investing & pensions",
}

# "source" doubles as the *style selector*: callers ask for a style by this
# slug (e.g. style="gpif"), and the human-readable "attribution" says exactly
# who used the phrasing.
SOURCE_TYPES: dict[str, str] = {
    "central_bank": "Central bank (BOJ, Fed, ECB, IMF, OECD)",
    "regulator": "Financial regulator (FSA, MOF)",
    "gpif": "GPIF / public pension fund",
    "asset_manager": "Asset-manager report / fact sheet",
    "news": "Financial news (Reuters, Bloomberg, Nikkei)",
    "manual": "Hand-curated",
}

REGISTERS: set[str] = {"formal", "technical", "neutral", "informal"}
STATUSES: set[str] = {"verified", "candidate", "deprecated"}

_ID_RE = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*$")


class ValidationError(ValueError):
    """Raised when a term entry violates the schema."""


@dataclass
class Rendering:
    """One attributed Japanese rendering of an English sentence."""

    text: str
    attribution: str = ""   # who uses this phrasing, e.g. "GPIF スチュワードシップ活動報告"
    source: str = "manual"  # style selector; must be a SOURCE_TYPES key
    note: str = ""          # optional nuance ("more formal", "retail-facing", ...)

    def validate(self, ctx: str) -> None:
        if not self.text.strip():
            raise ValidationError(f"{ctx}: a Japanese rendering has empty text")
        if self.source not in SOURCE_TYPES:
            raise ValidationError(
                f"{ctx}: unknown rendering source '{self.source}' "
                f"(allowed: {sorted(SOURCE_TYPES)})"
            )


@dataclass
class UsageExample:
    """An English sentence plus its attributed Japanese renderings."""

    en: str
    ja: list[Rendering] = field(default_factory=list)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "UsageExample":
        raw = dict(raw)
        ja = raw.get("ja", [])
        # Accept a bare string or a single dict for convenience; normalise to a
        # list of Rendering objects.
        if isinstance(ja, str):
            renderings = [Rendering(text=ja, source=raw.get("source", "manual"))]
        elif isinstance(ja, dict):
            renderings = [Rendering(**_only(ja, _RENDERING_FIELDS))]
        else:
            renderings = [Rendering(**_only(r, _RENDERING_FIELDS)) for r in ja]
        return cls(en=raw.get("en", ""), ja=renderings)

    def validate(self, ctx: str) -> None:
        if not self.en.strip():
            raise ValidationError(f"{ctx}: usage example missing English text")
        if not self.ja:
            raise ValidationError(f"{ctx}: usage example '{self.en[:30]}...' has no Japanese rendering")
        for r in self.ja:
            r.validate(ctx)

    def styles(self) -> set[str]:
        return {r.source for r in self.ja}


@dataclass
class TermEntry:
    id: str
    en: str
    ja: str
    category: str
    definition_en: str = ""
    definition_ja: str = ""
    translation_notes: str = ""
    en_abbr: list[str] = field(default_factory=list)
    ja_variants: list[str] = field(default_factory=list)
    do_not_translate_as: list[str] = field(default_factory=list)
    register: str = "formal"
    status: str = "verified"
    usage_examples: list[UsageExample] = field(default_factory=list)
    updated_at: str = ""

    # -- construction ---------------------------------------------------------
    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "TermEntry":
        raw = dict(raw)
        examples = [
            UsageExample.from_dict(ex) for ex in raw.pop("usage_examples", []) or []
        ]
        known = {f.name for f in dataclasses.fields(cls)} - {"usage_examples"}
        unknown = set(raw) - known
        if unknown:
            raise ValidationError(
                f"entry '{raw.get('id', '?')}' has unknown field(s): {sorted(unknown)}"
            )
        return cls(usage_examples=examples, **raw)

    def to_dict(self) -> dict[str, Any]:
        d = dataclasses.asdict(self)
        for k in list(d):
            if d[k] in ("", [], None):
                del d[k]
        return d

    # -- validation -----------------------------------------------------------
    def validate(self) -> None:
        if not _ID_RE.match(self.id):
            raise ValidationError(
                f"invalid id '{self.id}' (use snake_case: lowercase, digits, underscores)"
            )
        if not self.en.strip():
            raise ValidationError(f"'{self.id}': missing English term")
        if not self.ja.strip():
            raise ValidationError(f"'{self.id}': missing Japanese term")
        if self.category not in CATEGORIES:
            raise ValidationError(
                f"'{self.id}': unknown category '{self.category}' "
                f"(allowed: {sorted(CATEGORIES)})"
            )
        if self.register not in REGISTERS:
            raise ValidationError(f"'{self.id}': invalid register '{self.register}'")
        if self.status not in STATUSES:
            raise ValidationError(f"'{self.id}': invalid status '{self.status}'")
        if self.updated_at:
            try:
                _dt.date.fromisoformat(self.updated_at)
            except ValueError as exc:
                raise ValidationError(
                    f"'{self.id}': updated_at '{self.updated_at}' is not ISO YYYY-MM-DD"
                ) from exc
        for ex in self.usage_examples:
            ex.validate(self.id)

    def styles(self) -> set[str]:
        out: set[str] = set()
        for ex in self.usage_examples:
            out |= ex.styles()
        return out


def _only(d: dict[str, Any], allowed: set[str]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if k in allowed}


_RENDERING_FIELDS = {f.name for f in dataclasses.fields(Rendering)}
