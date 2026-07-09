# financial-glossary-en-ja

投資・アセットマネジメント分野に特化した、**英日（EN→JA）用語・用例集**と、その
**継続的な収集・分析・更新の仕組み**。AI翻訳（LLM）に用語集を読み込ませて、翻訳の
一貫性と品質を高めることを目的に設計しています。

English–Japanese financial glossary and usage corpus for AI translation,
terminology control, and asset-management content localization.

---

## 特長 / What makes it different

- **成果物は1枚のMarkdown** — [`GLOSSARY.md`](GLOSSARY.md) に全用語を詰めて出力。
  ローカルで生成し、そのままGitHubで読める（`make glossary` で再生成）。
- **AI翻訳に最適化されたスキーマ** — 単なる対訳ではなく、AI翻訳者が正しい訳を選ぶための
  文脈（レジスター・共起表現・誤訳回避リスト `do_not_translate_as`・定義）を各語に付与。
- **用例は「機関別の言い回し」を複数併記** — 1つの英文に対し、GPIF・日銀/金融庁・運用会社
  レポート・報道など、**誰が使った表現か（attribution）を明示**した日本語訳を複数収録。
  → AIに「**GPIFの言い回しで訳して**」といったスタイル指定ができます。
- **正規データはYAML、成果物は自動生成** — `glossary/terms/*.yaml` を唯一の真実とし、
  JSON・軽量ルックアップ・翻訳システムプロンプトを `build/` に生成。
- **継続更新の仕組み** — 日英対訳ソース（日銀・金融庁・GPIF・IMF・ニュース）を収集 →
  文アライメント → 新語候補抽出 → レビュー → 用語集更新、を GitHub Actions で定期実行。

現在 **153語 / 20カテゴリ / 用例183件**（最新値は `build/STATS.md`）。

> 運用は**ローカル生成が基本**です。`make glossary` で `GLOSSARY.md` を再生成してコミットするだけ。
> Web収集（GitHub Actions）は任意の補助機能で、必須ではありません。

## クイックスタート

```bash
make install          # 依存関係（PyYAML, pytest）
make validate         # 全用語YAMLをスキーマ検証
make build            # build/ に成果物を生成
make stats            # カバレッジ表示
make test             # テスト

# 翻訳用システムプロンプトを出力（機関スタイル指定可）
python -m src.cli prompt                        # 中立
python -m src.cli prompt --style gpif           # GPIFの言い回し
python -m src.cli prompt --style central_bank   # 日銀・中央銀行の言い回し
```

## AI翻訳での使い方

`build/prompts/` に生成される Markdown を、LLM の **system プロンプト**として渡します。

- `translate_system.md` … 中立（house-neutral）
- `translate_system_gpif.md` … GPIF スタイル
- `translate_system_central_bank.md` … 日銀・中央銀行スタイル
- `translate_system_regulator.md` … 金融庁・当局スタイル
- `translate_system_asset_manager.md` … 運用会社レポートスタイル
- `translate_system_news.md` … 報道スタイル

各プロンプトには「承認用語（EN = JA）」「重大な誤訳の注意」「機関別の参照対訳」が含まれ、
これを与えたうえで原文を渡すと、用語・スタイルを揃えた訳が得られます。プログラムから使う
場合は `build/glossary.min.json`（軽量な en/ja/略語/誤訳マップ）や `build/termbank.jsonl`
を参照してください。

## リポジトリ構成

```
glossary/terms/*.yaml   ← 用語・用例の正規データ（ここを編集）
data/sources.yaml       ← 日英対訳ソースの登録簿
src/                    ← パイプライン（schema/registry/collect/align/extract/prompt/build/cli）
build/                  ← 生成物（JSON・プロンプト・統計）※自動生成
tests/                  ← テスト
docs/ARCHITECTURE.md    ← 設計とデータフロー
.github/workflows/      ← 定期収集・検証・更新PRの自動化
```

## 用語の追加・編集

`glossary/terms/*.yaml` に、`docs/ARCHITECTURE.md` のスキーマに沿って追記し、
`make validate && make build` を実行するだけです。用例の `ja` は**複数の属性付き訳**を
リストで持てます（`text` / `attribution`（誰の言い回しか）/ `source`（スタイルslug））。

```yaml
- id: your_term
  en: "Your term"
  ja: "日本語訳"
  category: performance
  translation_notes: "AI翻訳者向けの具体的な指示"
  do_not_translate_as: ["避けるべき誤訳"]
  usage_examples:
    - en: "English sentence."
      ja:
        - text: "GPIF流の訳。"
          attribution: "GPIF 業務概況書"
          source: gpif
        - text: "運用会社レポート流の訳。"
          attribution: "運用会社 マーケットコメント"
          source: asset_manager
  status: verified
  updated_at: "2026-07-08"
```

## データソースと権利について

`data/sources.yaml` に日英対訳の公開元（日銀・金融庁・財務省・GPIF・IMF・報道各社）を登録
しています。中央銀行・当局・GPIF は日英を同一構成で公開しており、対訳品質が高く再利用に適し
ます。ニュースは著作権・利用規約の制約があるため、**本文の再配布は行わず**、用語抽出の用途に
限定してください（取得した生テキストは `.gitignore` によりリポジトリに含めません）。
