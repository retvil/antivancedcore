"""P2-2: single-source generator for the 9 uniform brand detect engines.

The 9 brands baidu, sogou, ant2345, ucweb, naver, kakao, qq, wechat, tencent
carry ~byte-identical detect engines that differ only in brand-specific
constants (markers, paths, browser/policy/consent names, per-brand function
names). Today those are 9 hand-synced copies of ~1767 lines; this module makes
one canonical template + a per-brand substitution table the source of truth.

Design (byte-identity first):
  * TEMPLATE = the baidu engine with its brand-specific literals lifted into
    ``{{token}}`` slots (baidu is the reference shape).
  * DATA     = per-brand token values (tools/detect_engine_data.py).
  * render(brand) replaces each ``<baidu_line>`` slot with the brand's line.
  * ``--check`` asserts render(brand) == the committed brand file for all 9.
    A single wrong/missing slot fails the check, so the refactor is provably
    behavior-neutral before it is trusted.

mailru is intentionally NOT templated: its step set differs (no
scan_keyboard_layouts, adds scan_mailto_hijack) so it is hand-maintained.

Edit once, regenerate: add a new brand by extending DATA; add a new scan vector
by editing TEMPLATE and, if it is brand-specific, its DATA row.

Usage:
    python tools/gen_detect_engines.py            # write the 9 engines
    python tools/gen_detect_engines.py --check    # CI: exit 1 on any drift
"""
from __future__ import annotations

import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]

# The 9 brands whose detect engine is byte-uniform (differ only in constants).
UNIFORM_BRANDS = [
    "baidu", "sogou", "ant2345", "ucweb", "naver",
    "kakao", "qq", "wechat", "tencent",
]

REF = "baidu"  # reference shape; its file is the template source


def _detect_path(brand: str) -> pathlib.Path:
    return ROOT / "brands" / brand / f"{brand}_detect.py"


def _template() -> str:
    """The reference (baidu) engine, byte-for-byte.

    The 'template' is literally the baidu file; the per-brand substitution
    table maps each baidu line to the same line for every other uniform brand.
    baidu renders as the identity (no substitutions), so it is byte-identical
    to itself by construction.
    """
    return _detect_path(REF).read_text(encoding="utf-8")


def _substitution_table() -> dict[str, dict[str, str]]:
    """brand -> {baidu_line_index: replacement_line}.

    Auto-derived on first generation from the committed files; once written to
    ``detect_engine_data.py`` it is the single editable source. This function
    returns the table loaded from the data module.
    """
    import importlib.util
    data_path = ROOT / "tools" / "detect_engine_data.py"
    spec = importlib.util.spec_from_file_location("detect_engine_data", data_path)
    data = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(data)
    return data.SUBSTITUTIONS


def render(brand: str) -> str:
    """Render the detect engine for ``brand`` from the template + table."""
    table = _substitution_table()
    subs = table.get(brand, {})
    lines = _template().splitlines()
    return "\n".join(subs.get(str(i), line) for i, line in enumerate(lines, 1)) + "\n"


def check() -> int:
    table = _substitution_table()
    problems = []
    for brand in UNIFORM_BRANDS:
        rendered = render(brand)
        current = _detect_path(brand).read_text(encoding="utf-8")
        if rendered != current:
            problems.append(brand)
            # show first divergence
            for i, (r, c) in enumerate(
                zip(rendered.splitlines(), current.splitlines()), start=1
            ):
                if r != c:
                    problems.append(f"  {brand} line {i}:\n    rendered: {r!r}\n    current : {c!r}")
                    break
    if problems:
        print("DRIFT (run `python tools/gen_detect_engines.py` to fix):\n"
              + "\n".join(problems))
        return 1
    print(f"detect engines in sync ({len(UNIFORM_BRANDS)} brands)")
    return 0


def generate() -> int:
    table = _substitution_table()
    for brand in UNIFORM_BRANDS:
        path = _detect_path(brand)
        path.write_text(render(brand), encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


def _apply_subs(ref_lines: list[str], subs: dict[str, str]) -> list[str]:
    return [subs.get(str(i), line) for i, line in enumerate(ref_lines, start=1)]


def rebuild_data() -> int:
    """Re-derive tools/detect_engine_data.py from the committed files.

    Byte-identity is guaranteed: each brand's table is exactly its divergence
    from the baidu reference, so the rebuilt data module renders every brand
    file back to itself. Verified before returning.
    """
    ref_lines = _detect_path(REF).read_text(encoding="utf-8").splitlines()
    table: dict[str, dict[str, str]] = {}
    for brand in UNIFORM_BRANDS:
        lines = _detect_path(brand).read_text(encoding="utf-8").splitlines()
        if len(lines) != len(ref_lines):
            print(f"SKIP {brand}: length {len(lines)} != ref {len(ref_lines)} "
                  f"(hand-maintained)")
            continue
        subs = {
            str(i): o for i, (r, o) in enumerate(zip(ref_lines, lines), 1) if r != o
        }
        table[brand] = subs
        print(f"{brand}: {len(subs)} substituted line(s)")

    # Serialize the whole mapping with repr() so Python itself escapes every
    # value safely (raw strings, triple-quotes, CJK, backslashes).
    ordered_table = {
        brand: {k: table[brand][k] for k in sorted(table.get(brand, {}), key=int)}
        for brand in UNIFORM_BRANDS
    }
    data_path = ROOT / "tools" / "detect_engine_data.py"
    header = (
        '"""Per-brand detect-engine substitution table (P2-2).\n'
        "\n"
        "Auto-derived: for each uniform brand, {baidu_line_index: replacing_line}\n"
        "that turns the baidu template into that brand's engine. baidu is the\n"
        "reference (identity, empty table). Regenerate with:\n"
        "\n"
        "    python tools/gen_detect_engines.py --rebuild-data\n"
        '"""\n'
        "\n"
        "from __future__ import annotations\n"
        "\n"
    )
    data_path.write_text(header + "SUBSTITUTIONS: dict[str, dict[str, str]] = " + repr(ordered_table) + "\n", encoding="utf-8")
    print(f"rewrote {data_path.relative_to(ROOT)}")

    # Verify the rebuilt module reproduces every file byte-for-byte.
    import importlib.util

    spec = importlib.util.spec_from_file_location("detect_engine_data", data_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fresh = mod.SUBSTITUTIONS
    ok = True
    for brand in UNIFORM_BRANDS:
        rendered = "\n".join(_apply_subs(ref_lines, fresh.get(brand, {})))
        current = _detect_path(brand).read_text(encoding="utf-8")
        # Files end with a single trailing newline; normalize both sides.
        if rendered + "\n" != current:
            print(f"  !! {brand}: rebuilt data does NOT reproduce current file")
            ok = False
    print("data verified byte-identical" if ok else "rebuild FAILED to verify")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="verify no drift; exit 1 if a file differs from its render")
    parser.add_argument("--rebuild-data", action="store_true",
                        help="re-derive tools/detect_engine_data.py from committed files")
    args = parser.parse_args(argv)
    if args.check:
        return check()
    if args.rebuild_data:
        return rebuild_data()
    return generate()


if __name__ == "__main__":
    sys.exit(main())
