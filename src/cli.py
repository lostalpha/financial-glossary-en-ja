"""Command-line entry point for the glossary toolkit.

Usage:
    python -m src.cli validate            # validate all term YAML
    python -m src.cli build               # regenerate build/ artifacts
    python -m src.cli stats               # print coverage stats
    python -m src.cli prompt [--style S]  # print a translation system prompt
    python -m src.cli collect             # fetch bilingual sources -> corpus
    python -m src.cli extract             # propose new term candidates
"""

from __future__ import annotations

import argparse
import sys

from .registry import Registry
from .schema import SOURCE_TYPES


def _load(strict: bool = True) -> Registry:
    return Registry.load(strict=strict)


def cmd_validate(args) -> int:
    reg = Registry.load(strict=False)
    errors = getattr(reg, "load_errors", [])
    print(f"Loaded {len(reg)} terms.")
    if errors:
        print(f"\n{len(errors)} validation error(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("All term entries are valid. ✓")
    return 0


def cmd_build(args) -> int:
    from .build import build_all

    reg = _load()
    written = build_all(reg)
    print(f"Built {len(written)} artifact(s) from {len(reg)} terms:")
    for name, path in written.items():
        print(f"  - {name}")
    return 0


def cmd_stats(args) -> int:
    reg = _load()
    for k, v in reg.stats().items():
        print(f"{k:16} {v}")
    return 0


def cmd_prompt(args) -> int:
    from .prompt import build_system_prompt

    reg = _load()
    print(build_system_prompt(reg, style=args.style, direction=args.direction))
    return 0


def cmd_collect(args) -> int:
    from .collect import collect

    stats = collect()
    print(f"collect: {stats}")
    return 0


def cmd_extract(args) -> int:
    from .extract import extract_candidates, write_candidates

    reg = _load()
    cands = extract_candidates(reg)
    path = write_candidates(cands)
    print(f"Wrote {len(cands)} candidate term(s) to {path}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="glossary", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("validate", help="validate all term YAML").set_defaults(func=cmd_validate)
    sub.add_parser("build", help="regenerate build artifacts").set_defaults(func=cmd_build)
    sub.add_parser("stats", help="print coverage stats").set_defaults(func=cmd_stats)

    pr = sub.add_parser("prompt", help="print a translation system prompt")
    pr.add_argument("--style", choices=sorted(SOURCE_TYPES), default=None,
                    help="bias examples toward a house style (e.g. gpif)")
    pr.add_argument("--direction", choices=["en2ja", "ja2en"], default="en2ja")
    pr.set_defaults(func=cmd_prompt)

    sub.add_parser("collect", help="fetch bilingual sources").set_defaults(func=cmd_collect)
    sub.add_parser("extract", help="propose new term candidates").set_defaults(func=cmd_extract)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
