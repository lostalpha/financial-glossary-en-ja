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
GLOSSARY_MD = REPO_ROOT / "GLOSSARY.md"
PROMPT_STYLES = ["gpif", "central_bank", "regulator", "asset_manager", "news"]

_SOURCE_JA = {
    "central_bank": "中央銀行",
    "regulator": "当局",
    "gpif": "GPIF",
    "asset_manager": "運用会社",
    "news": "報道",
    "manual": "手動",
}


def build_markdown(registry: Registry) -> str:
    """Render the whole glossary as a single readable Markdown document.

    This is the primary human-facing deliverable: one file that packs every
    term, its translation notes, mistranslations to avoid, and the attributed
    parallel usage examples that let an AI translator match a house style.
    """
    from .schema import CATEGORIES

    s = registry.stats()
    out: list[str] = [
        "# 金融 英日用語・用例集 / Financial Glossary (EN–JA)",
        "",
        "投資・アセットマネジメント分野の英日対訳用語集。AI翻訳への読み込みを前提に、"
        "用語対訳に加え、翻訳メモ・避けるべき誤訳・**機関別（誰の言い回しか）の対訳用例**を収録。",
        "",
        f"**{s['terms']} 語 / {s['categories']} カテゴリ / 用例 {s['usage_examples']} 件**"
        "　（自動生成: `glossary/terms/*.yaml` が正。編集はそちらで行い `make glossary` で再生成）",
        "",
        "## 目次",
        "",
    ]
    by_cat = registry.by_category()
    ordered = [c for c in CATEGORIES if c in by_cat]
    for cat in ordered:
        label = CATEGORIES.get(cat, cat)
        anchor = label.lower().replace(" ", "-").replace("&", "").replace("--", "-")
        out.append(f"- [{label}](#{anchor}) （{len(by_cat[cat])}）")
    out.append("")

    for cat in ordered:
        label = CATEGORIES.get(cat, cat)
        out.append(f"## {label}")
        out.append("")
        for e in sorted(by_cat[cat], key=lambda x: x.en.lower()):
            head = f"### {e.en} — {e.ja}"
            out.append(head)
            meta = []
            if e.en_abbr:
                meta.append(f"略: {', '.join(e.en_abbr)}")
            if e.ja_variants:
                meta.append(f"別訳: {', '.join(e.ja_variants)}")
            meta.append(f"レジスター: {e.register}")
            out.append(f"*{ ' ｜ '.join(meta) }*")
            out.append("")
            if e.definition_ja:
                out.append(f"- **定義**: {e.definition_ja}")
            if e.translation_notes:
                out.append(f"- **翻訳メモ**: {e.translation_notes}")
            if e.do_not_translate_as:
                out.append(f"- **避ける訳**: {', '.join(e.do_not_translate_as)}")
            if e.usage_examples:
                out.append("- **用例**:")
                for ex in e.usage_examples:
                    out.append(f"  - EN: {ex.en}")
                    for r in ex.ja:
                        who = f" 〔{r.attribution}〕" if r.attribution else ""
                        tag = _SOURCE_JA.get(r.source, r.source)
                        out.append(f"    - JA（{tag}）: {r.text}{who}")
            out.append("")
    return "\n".join(out).rstrip() + "\n"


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

    # 6. The headline deliverable: a single packed Markdown glossary -----------
    GLOSSARY_MD.write_text(build_markdown(registry), encoding="utf-8")
    written["GLOSSARY.md"] = str(GLOSSARY_MD)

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
