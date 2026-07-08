"""Tests for the glossary toolkit: schema, registry, prompt, build."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest  # noqa: E402

from src.build import build_all  # noqa: E402
from src.prompt import build_system_prompt  # noqa: E402
from src.registry import Registry  # noqa: E402
from src.schema import SOURCE_TYPES, TermEntry, ValidationError  # noqa: E402


@pytest.fixture(scope="module")
def registry() -> Registry:
    return Registry.load(strict=True)


def test_all_terms_valid(registry):
    # strict load raises on any error; reaching here means every entry is valid.
    assert len(registry) > 0
    assert not getattr(registry, "load_errors", [])


def test_ids_and_english_unique(registry):
    ids = [e.id for e in registry]
    ens = [e.en.lower() for e in registry]
    assert len(ids) == len(set(ids)), "duplicate term ids"
    assert len(ens) == len(set(ens)), "duplicate English terms"


def test_every_example_has_attributed_rendering(registry):
    for e in registry:
        for ex in e.usage_examples:
            assert ex.ja, f"{e.id}: example without a Japanese rendering"
            for r in ex.ja:
                assert r.text.strip()
                assert r.source in SOURCE_TYPES


def test_nav_terms_are_not_conflated(registry):
    by_id = {e.id: e for e in registry}
    assert by_id["net_asset_value_per_unit"].ja == "基準価額"
    assert by_id["total_net_assets"].ja == "純資産総額"
    # the per-unit term must warn against the total-NAV mistranslation
    assert "純資産総額" in by_id["net_asset_value_per_unit"].do_not_translate_as


def test_schema_rejects_unknown_field():
    with pytest.raises(ValidationError):
        TermEntry.from_dict({"id": "x", "en": "X", "ja": "エックス",
                             "category": "equity", "bogus": 1}).validate()


def test_schema_rejects_bad_id():
    with pytest.raises(ValidationError):
        TermEntry.from_dict(
            {"id": "Bad Id", "en": "X", "ja": "エックス", "category": "equity"}
        ).validate()


def test_prompt_includes_terms_and_pitfalls(registry):
    prompt = build_system_prompt(registry)
    assert "Approved terminology" in prompt
    assert "基準価額" in prompt
    assert "NOT" in prompt  # do_not_translate_as rendered


def test_style_prompt_biases_examples(registry):
    gpif = build_system_prompt(registry, style="gpif")
    assert "GPIF" in gpif or "業務概況書" in gpif
    # a style unknown to the schema should raise
    with pytest.raises(ValueError):
        build_system_prompt(registry, style="nonexistent")


def test_mirror_url_swaps_locale():
    from src.collect import mirror_url, slug_from_url

    ja = "https://www.pimco.com/jp/ja/insights/economic/some-outlook"
    en = mirror_url(ja, "/jp/ja/", "/us/en/")
    assert en == "https://www.pimco.com/us/en/insights/economic/some-outlook"
    # no-op when the pattern is absent
    assert mirror_url("https://x.com/foo", "/jp/ja/", "/us/en/") == "https://x.com/foo"
    assert slug_from_url(ja) == "some-outlook"


def test_pimco_source_derives_english_from_japanese():
    from src.collect import load_sources, _make_pair

    srcs = {s.id: s for s in load_sources()}
    assert "pimco" in srcs
    pimco = srcs["pimco"]
    assert pimco.mirror is not None
    pair = _make_pair(pimco, "https://www.pimco.com/jp/ja/insights/x")
    assert pair.ja_url.endswith("/jp/ja/insights/x")
    assert pair.en_url.endswith("/us/en/insights/x")


def test_sentence_filters_drop_boilerplate():
    from src.collect import is_sentence_en, is_sentence_ja

    nav = "Skip to main content 日本語 English Home About the Bank History Archives"
    good = "Japan's economic growth rate is likely to rise as overseas economies recover."
    assert not is_sentence_en(nav)      # no terminal punctuation -> dropped
    assert is_sentence_en(good)
    assert is_sentence_ja("その後については、成長率を高めていくと見込まれる。")
    assert not is_sentence_ja("日本語 English ホーム")


def test_build_all_writes_artifacts(registry, tmp_path):
    written = build_all(registry, out_dir=tmp_path)
    assert (tmp_path / "glossary.json").exists()
    assert (tmp_path / "prompts" / "translate_system_gpif.md").exists()
    assert (tmp_path / "termbank.jsonl").exists()
    # min.json round-trips as JSON
    import json
    data = json.loads((tmp_path / "glossary.min.json").read_text(encoding="utf-8"))
    assert any(row["ja"] == "基準価額" for row in data)
