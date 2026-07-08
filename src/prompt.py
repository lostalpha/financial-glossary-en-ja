"""Generate an LLM system prompt from the glossary.

The point of this project is to feed an AI translator authoritative terminology
*at inference time* to raise EN->JA quality. This module turns the registry
into a prompt-ready terminology block plus translator instructions, and it can
be biased toward a **house style** (e.g. GPIF, BOJ, an asset-manager report):
pass ``style="gpif"`` and the reference examples are filtered to renderings
attributed to that kind of source, and the instructions tell the model to match
that voice.
"""

from __future__ import annotations

from .registry import Registry
from .schema import CATEGORIES, SOURCE_TYPES, TermEntry


def _term_line(e: TermEntry) -> str:
    parts = [f"{e.en} = {e.ja}"]
    if e.en_abbr:
        parts.append(f"(abbr: {', '.join(e.en_abbr)})")
    if e.ja_variants:
        parts.append(f"[also: {', '.join(e.ja_variants)}]")
    if e.do_not_translate_as:
        parts.append(f"NOT {', '.join(e.do_not_translate_as)}")
    return " ".join(parts)


def build_termbank_lines(registry: Registry) -> list[str]:
    """A category-grouped term bank suitable for inlining in a prompt."""
    lines: list[str] = []
    for cat, entries in registry.by_category().items():
        lines.append(f"## {CATEGORIES.get(cat, cat)}")
        for e in sorted(entries, key=lambda x: x.en.lower()):
            lines.append(f"- {_term_line(e)}")
        lines.append("")
    return lines


def _pick_rendering(entry: TermEntry, style: str | None):
    """Return (en, rendering) for the example best matching ``style``.

    With a style set we only return a genuinely attributed rendering for that
    style (no cross-style fallback), so a "GPIF style" prompt never mislabels an
    asset-manager sentence as GPIF's. Without a style we take the first example.
    """
    if style:
        for ex in entry.usage_examples:
            for r in ex.ja:
                if r.source == style:
                    return ex.en, r
        return None
    for ex in entry.usage_examples:
        if ex.ja:
            return ex.en, ex.ja[0]
    return None


def build_system_prompt(
    registry: Registry,
    *,
    direction: str = "en2ja",
    style: str | None = None,
    include_examples: bool = True,
    max_examples: int = 20,
) -> str:
    """Render a full translation system prompt.

    ``style`` is one of the SOURCE_TYPES slugs (gpif, central_bank, regulator,
    asset_manager, news) or ``None`` for a house-neutral prompt.
    """
    if style and style not in SOURCE_TYPES:
        raise ValueError(f"unknown style '{style}' (allowed: {sorted(SOURCE_TYPES)})")

    src, tgt = ("English", "Japanese") if direction == "en2ja" else ("Japanese", "English")
    style_label = SOURCE_TYPES.get(style, "") if style else ""

    header = [
        f"You are a professional financial translator localising {src} "
        f"investment and asset-management content into {tgt}.",
    ]
    if style:
        header.append(
            f"Match the house style of: {style_label}. When several Japanese "
            f"renderings are possible, choose the one this kind of institution "
            f"would use."
        )
    header += [
        "",
        "Rules:",
        "1. Use the approved terminology below. When a source term appears, "
        "render it with its approved Japanese counterpart exactly.",
        "2. Never use any rendering listed after `NOT` — these are known "
        "mistranslations.",
        "3. Preserve the document's register (formal report prose; keep "
        "honorific/です・ます or である consistent with the source).",
        "4. Keep katakana loanwords where that is the established convention "
        "(the term bank shows the accepted form); do not force a native calque.",
        "5. Keep numbers, units and currency idiomatic to Japanese "
        "(e.g. 1兆2,000億円; basis points -> ベーシスポイント/bp).",
        "6. If a term is missing from the bank, translate faithfully and flag "
        "it with 〔要確認〕 so a reviewer can add it to the glossary.",
        "",
        "# Approved terminology (EN = JA)",
        "",
    ]
    body = build_termbank_lines(registry)

    tail: list[str] = []
    pitfalls = [
        f"- {e.en} -> {e.ja}: {e.translation_notes}"
        for e in registry
        if e.do_not_translate_as and e.translation_notes
    ][:20]
    if pitfalls:
        tail += ["# Critical pitfalls", "", *pitfalls, ""]

    if include_examples:
        heading = (
            f"# Reference translations — {style_label} style"
            if style
            else "# Reference translations (parallel examples)"
        )
        rows: list[str] = []
        for e in registry:
            picked = _pick_rendering(e, style)
            if not picked:
                continue
            en, r = picked
            rows.append(f"- EN: {en}")
            who = f"  〔{r.attribution}〕" if r.attribution else ""
            rows.append(f"  JA: {r.text}{who}")
            if len(rows) >= max_examples * 2:
                break
        if rows:
            tail += [heading, "", *rows, ""]

    return "\n".join(header + body + tail).strip() + "\n"
