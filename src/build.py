"""Build distributable artifacts from the validated registry.

Outputs (written to ``build/``):
  * glossary.json         -- full structured glossary (all fields, all examples)
  * glossary.min.json     -- compact en/ja/abbr map for lightweight lookups
  * termbank.jsonl        -- one JSON object per term (streaming/embedding use)
  * prompts/translate_system_*.md -- ready-to-use LLM system prompts, one per
                             house style plus a neutral default
  * STATS.md              -- coverage summary
"""

from __future__ import annotations

import json
from pathlib import Path

from .prompt import build_system_prompt
from .registry import REPO_ROOT, Registry
from .schema import CATEGORIES, SOURCE_TYPES

BUILD_DIR = REPO_ROOT / "build"
PROMPT_STYLES = ["gpif", "central_bank", "regulator", "asset_manager", "news"]


def build_all(registry: Registry, out_dir: Path = BUILD_DIR) -> dict[str, str]:
    out_dir = Path(out_dir)
    (out_dir / "prompts").mkdir(parents=True, exist_ok=True)
    written: dict[str, str] = {}

    # 1. Full structured glossary --------------------------------------------
    full = {
        "schema_version": 1,
        "generated_from": "glossary/terms/*.yaml",
        "categories": CATEGORIES,
        "source_types": SOURCE_TYPES,
        "stats": registry.stats(),
        "terms": [e.to_dict() for e in registry],
    }
    p = out_dir / "glossary.json"
    p.write_text(json.dumps(full, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    written["glossary.json"] = str(p)

    # 2. Compact lookup map ---------------------------------------------------
    compact = [
        {
            "en": e.en,
            "ja": e.ja,
            "abbr": e.en_abbr,
            "variants": e.ja_variants,
            "avoid": e.do_not_translate_as,
        }
        for e in registry
    ]
    p = out_dir / "glossary.min.json"
    p.write_text(json.dumps(compact, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    written["glossary.min.json"] = str(p)

    # 3. JSONL term bank ------------------------------------------------------
    p = out_dir / "termbank.jsonl"
    with p.open("w", encoding="utf-8") as fh:
        for e in registry:
            fh.write(json.dumps(e.to_dict(), ensure_ascii=False) + "\n")
    written["termbank.jsonl"] = str(p)

    # 4. Prompts (neutral + one per house style) ------------------------------
    neutral = out_dir / "prompts" / "translate_system.md"
    neutral.write_text(build_system_prompt(registry), encoding="utf-8")
    written["prompts/translate_system.md"] = str(neutral)
    for style in PROMPT_STYLES:
        pp = out_dir / "prompts" / f"translate_system_{style}.md"
        pp.write_text(build_system_prompt(registry, style=style), encoding="utf-8")
        written[f"prompts/translate_system_{style}.md"] = str(pp)

    # 5. Stats ----------------------------------------------------------------
    p = out_dir / "STATS.md"
    p.write_text(_stats_md(registry), encoding="utf-8")
    written["STATS.md"] = str(p)

    return written


def _stats_md(registry: Registry) -> str:
    s = registry.stats()
    lines = [
        "# Glossary coverage",
        "",
        f"- Terms: **{s['terms']}**",
        f"- Categories: {s['categories']}",
        f"- Usage examples: {s['usage_examples']}",
        f"- Verified: {s['verified']} / Candidates: {s['candidates']}",
        "",
        "## Terms by category",
        "",
        "| Category | Terms |",
        "| --- | ---: |",
    ]
    for cat, entries in sorted(registry.by_category().items()):
        lines.append(f"| {CATEGORIES.get(cat, cat)} | {len(entries)} |")

    # Attributions actually present, so users know which styles are usable.
    attribs: dict[str, int] = {}
    for e in registry:
        for ex in e.usage_examples:
            for r in ex.ja:
                attribs[r.source] = attribs.get(r.source, 0) + 1
    lines += ["", "## Renderings by source style", "", "| Style | Renderings |", "| --- | ---: |"]
    for src, n in sorted(attribs.items(), key=lambda kv: -kv[1]):
        lines.append(f"| {src} ({SOURCE_TYPES.get(src, '')}) | {n} |")
    lines.append("")
    return "\n".join(lines)
