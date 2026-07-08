# Architecture

## Goal

A continuously-updated **English→Japanese glossary and usage corpus** for the
investment / asset-management domain, structured so it can be injected into an
LLM at translation time to raise translation quality and consistency.

The distinguishing design choice: every usage example carries **one or more
attributed Japanese renderings**. Japanese financial writing phrases the same
English idea differently depending on the author (GPIF, the BOJ/FSA, an
asset-manager report, the financial press). We keep those variants side by side
and label who uses each, so a caller can ask the AI to translate "in GPIF's
style" and be fed exactly the matching examples.

## Data flow

```
                data/sources.yaml
                      │
              (1) collect  ── fetch EN+JA doc pairs ─┐
                      │                              │
                      ▼                              ▼
             data/raw/*.txt                 (2) align  (EN↔JA sentences)
                                                     │
                                                     ▼
                                          data/corpus/*.jsonl
                                                     │
                                            (3) extract
                                                     │
                                                     ▼
                                         build/candidates.yaml
                                          (human / LLM review)
                                                     │
                                                     ▼
                    ┌──────────────  glossary/terms/*.yaml  ◀── source of truth
                    │                        │
              (4) validate            (5) build
                    │                        │
                    ▼                        ▼
              schema check          build/glossary.json
                                    build/glossary.min.json
                                    build/termbank.jsonl
                                    build/prompts/translate_system*.md
                                    build/STATS.md
```

## Components (`src/`)

| Module | Responsibility |
| --- | --- |
| `schema.py` | `TermEntry`, `UsageExample`, `Rendering` dataclasses + validation. Controlled vocabularies for categories, source/style slugs, registers. |
| `registry.py` | Load, validate, de-duplicate all `glossary/terms/*.yaml` into one registry. |
| `collect.py` | Fetch bilingual document pairs declared in `data/sources.yaml`, strip HTML, align, write corpus. Std-lib only; best-effort. |
| `align.py` | Dependency-free EN↔JA sentence aligner (length-ratio + shared-anchor DP). |
| `extract.py` | Scan the corpus for salient English terms not yet in the glossary; emit review candidates. |
| `prompt.py` | Render an LLM translation system prompt from the registry, optionally biased to a house style. |
| `build.py` | Emit all distributable artifacts to `build/`. |
| `cli.py` | `validate / build / stats / prompt / collect / extract`. |

## The term schema

```yaml
- id: net_asset_value_per_unit      # snake_case, unique
  en: "Net asset value per unit"    # canonical English
  ja: "基準価額"                     # canonical Japanese
  en_abbr: ["NAV per unit"]         # English abbreviations / synonyms
  ja_variants: ["1万口当たり基準価額"] # alternative JA renderings used in practice
  category: fund_operations         # see schema.CATEGORIES
  definition_en: "..."
  definition_ja: "..."
  translation_notes: "EN->JA guidance for the AI translator."
  do_not_translate_as: ["純資産総額"] # known mistranslations to avoid
  register: formal                  # formal | technical | neutral | informal
  status: verified                  # verified | candidate | deprecated
  usage_examples:
    - en: "The fund's net asset value per unit was 12,345 yen ..."
      ja:                           # one OR MORE attributed renderings
        - text: "当ファンドの基準価額は ..."
          attribution: "投資信託 月次レポート（運用会社）"  # who uses it
          source: asset_manager     # style slug (see schema.SOURCE_TYPES)
        - text: "基準価額（1万口当たり）は ..."
          attribution: "交付目論見書（運用会社）"
          source: asset_manager
  updated_at: "2026-07-08"
```

### Style slugs (`source`)

`central_bank`, `regulator`, `gpif`, `asset_manager`, `news`, `manual`.
These double as the **style selector** for prompt generation
(`prompt --style gpif`).

## Update loop

`.github/workflows/update-glossary.yml`:

- **On every push / PR** touching `glossary/` or `src/`: validate + test.
- **Weekly (cron) / manual**: `collect → extract → build`, then open a PR with
  refreshed artifacts and new candidate terms for review.

Human review is intentionally in the loop for anything entering the glossary —
extraction proposes, people (or an LLM review pass) approve.
