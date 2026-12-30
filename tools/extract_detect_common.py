"""P2 refactor: extract the 9 byte-identical helpers shared by every
``brands/*/*_detect.py`` into ``antivancedcore/detect_common.py``.

For each engine:
1. Replace the local definitions of
   ``_reg_enum_values, _reg_enum_subkey_names, _reg_get_string,
   _reg_enum_value_names, _ps_run, _decode_schtasks,
   _lz4_block_decompress, _reg_delete_tree`` and the ``_HIVES`` constant
   with re-exports from ``detect_common`` — so every existing call site
   keeps working unchanged.
2. Nothing else in the file is touched.

Idempotent: re-running on an already-migrated file is a no-op.

Run once: python tools/extract_detect_common.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (local name, detect_common name). detect_common uses un-prefixed public names;
# the engine keeps its private alias for the ~200 existing call sites.
REPLACEMENTS: list[tuple[str, str]] = [
    ("_reg_enum_values", "reg_enum_values"),
    ("_reg_enum_subkey_names", "reg_enum_subkey_names"),
    ("_reg_get_string", "reg_get_string"),
    ("_reg_enum_value_names", "reg_enum_value_names"),
    ("_ps_run", "ps_run"),
    ("_decode_schtasks", "decode_schtasks"),
    ("_lz4_block_decompress", "lz4_block_decompress"),
    ("_reg_delete_tree", "reg_delete_tree"),
]
HIVES_REPLACEMENT = ("_HIVES", "HIVES")


def _drop_local_def(src: str, local_name: str) -> str:
    """Delete the local `def <local_name>(...)` block (up to the next top-level def)."""
    pattern = re.compile(
        rf"^[ \t]*def {local_name}\(.*?(?=^[ \t]*def |\Z)",
        re.M | re.S,
    )
    new_src, n = pattern.subn("", src, count=1)
    assert n == 1, f"{local_name}: not found or not unique"
    return new_src


def _drop_hives_const(src: str) -> str:
    pattern = re.compile(r"^[ \t]*_HIVES = .*\n", re.M)
    new_src, n = pattern.subn("", src, count=1)
    assert n == 1, "_HIVES constant not found"
    return new_src


def _alias_import_block() -> str:
    entries = [f"{local} = common.{shared}" for local, shared in REPLACEMENTS + [HIVES_REPLACEMENT]]
    return "from antivancedcore import detect_common as common\n" + "\n".join(entries) + "\n"


def migrate(path: Path) -> None:
    src = path.read_text(encoding="utf-8")

    if "from antivancedcore import detect_common" in src:
        print(f"{path.name}: already migrated, skipped")
        return

    for local, _shared in REPLACEMENTS:
        src = _drop_local_def(src, local)
    src = _drop_hives_const(src)

    # Insert the alias block after the existing `from antivancedcore.brand import
    # BrandConfig` line when present, else after the last top-level import.
    anchor = "from antivancedcore.brand import BrandConfig\n"
    alias = _alias_import_block()
    if anchor in src:
        src = src.replace(anchor, anchor + alias, 1)
    else:
        lines = src.splitlines(keepends=True)
        idx = 0
        for i, line in enumerate(lines):
            if line.startswith("import ") or line.startswith("from "):
                idx = i
        lines.insert(idx + 1, "\n" + alias)
        src = "".join(lines)

    path.write_text(src, encoding="utf-8")
    print(f"{path.name}: migrated")


def main() -> None:
    for f in sorted(ROOT.glob("brands/*/*_detect.py")):
        migrate(f)
    print("done")


if __name__ == "__main__":
    main()
