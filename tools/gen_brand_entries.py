"""Generate the per-brand entry points main.py / main_extended.py.

Each of the 10 brands carries two near-identical 22-line entry files that only
differ in the brand directory, the import path, and the profile string. Hand
edits drift them apart, so they are generated from a single template here
instead.

    python tools/gen_brand_entries.py            # write all 20 files
    python tools/gen_brand_entries.py --check    # exit 1 if any file drifted

The CI check runs --check so the tree stays in sync; a developer regenerates
locally after touching the template. Idempotent: regenerating when nothing
changed is a no-op.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

BRANDS = [
    "baidu", "sogou", "ant2345", "ucweb", "naver",
    "kakao", "qq", "wechat", "tencent", "mailru",
]

_TEMPLATE = '''\
"""
Auto-generated Anti<Brand>Vanced entry point.
Brand-specific values come from brand_config.py; behaviour from antivancedcore.
"""

import sys
import os

# Ensure antivancedcore is importable when running from source (no install).
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

import antivancedcore.app as _app
from brands.{brand}.brand_config import CFG

if __name__ == "__main__" and len(sys.argv) > 1:
    import antivancedcore.cli as cli
    sys.exit(cli.main(CFG, sys.argv[1:], profile="{profile}"))

_app.run(CFG, "{profile}")
'''


def _render(brand: str, profile: str) -> str:
    return _TEMPLATE.format(brand=brand, profile=profile)


def _entry_path(brand: str, edition: str) -> Path:
    name = "main.py" if edition == "vanced" else "main_extended.py"
    return ROOT / "brands" / brand / name


def generate() -> None:
    for brand in BRANDS:
        for edition, profile in (("vanced", "vanced"), ("extended", "extended")):
            path = _entry_path(brand, edition)
            path.write_text(_render(brand, profile), encoding="utf-8")
    print(f"wrote {len(BRANDS) * 2} entry points")


def check() -> int:
    drifted = []
    for brand in BRANDS:
        for edition, profile in (("vanced", "vanced"), ("extended", "extended")):
            path = _entry_path(brand, edition)
            expected = _render(brand, profile)
            actual = path.read_text(encoding="utf-8") if path.is_file() else ""
            if actual != expected:
                drifted.append(path.relative_to(ROOT).as_posix())
    if drifted:
        for d in drifted:
            print(f"drift: {d}")
        print(f"{len(drifted)} entry point(s) out of date; run "
              f"`python tools/gen_brand_entries.py`")
        return 1
    print(f"entry points in sync ({len(BRANDS) * 2} files)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="verify the tree is in sync; exit 1 on drift")
    args = parser.parse_args(argv)
    if args.check:
        return check()
    generate()
    return 0


if __name__ == "__main__":
    sys.exit(main())
