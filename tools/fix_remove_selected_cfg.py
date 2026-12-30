"""One-shot P0 fix (REV-001): pass cfg to backup.start_session in every detect.

Changes per brands/*/*_detect.py:
1. `from __future__ import annotations` + `from antivancedcore.brand import BrandConfig`
   added after the first import block.
2. `def remove_selected(selected)` -> `def remove_selected(selected, cfg: BrandConfig)`
   with `backup.start_session(cfg)` inside.
3. The `backup.log_action(...)` at the end of remove_selected gets `cfg` as first arg.

Idempotent: re-running is a no-op on already-fixed files.

Run once: python tools/fix_remove_selected_cfg.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

OLD_SIG = (
    "def remove_selected(selected: list[str]) -> tuple[list[str], list[str]]:\n"
    "    \"\"\"Remove exactly the findings the user selected in the dialog.\n"
    "\n"
    "    A backup session is opened first; every key/file touched is exported\n"
    "    into it before deletion.\n"
    "\n"
    "    Returns:\n"
    "        (removed, failed) lists of human-readable descriptions.\n"
    "    \"\"\"\n"
    "    backup.start_session()\n"
)
NEW_SIG = (
    "def remove_selected(selected: list[str], cfg: BrandConfig) -> tuple[list[str], list[str]]:\n"
    "    \"\"\"Remove exactly the findings the user selected in the dialog.\n"
    "\n"
    "    A backup session is opened first; every key/file touched is exported\n"
    "    into it before deletion.\n"
    "\n"
    "    Args:\n"
    "        selected: Findings to remove.\n"
    "        cfg: Brand configuration (drives the backup session location).\n"
    "\n"
    "    Returns:\n"
    "        (removed, failed) lists of human-readable descriptions.\n"
    "    \"\"\"\n"
    "    backup.start_session(cfg)\n"
)
ANCHOR = "import antivancedcore.backup as backup"


def fix(path: Path) -> str:
    src = path.read_text(encoding="utf-8")
    if "from __future__ import annotations" not in src:
        lines = src.splitlines(keepends=True)
        idx = next(
            (i for i, l in enumerate(lines) if l.startswith("import ") or l.startswith("from ")),
            0,
        )
        lines.insert(idx, "from __future__ import annotations\n\n")
        src = "".join(lines)
    if "from antivancedcore.brand import BrandConfig" not in src:
        assert ANCHOR in src, f"{path.name}: backup import anchor missing"
        src = src.replace(ANCHOR, ANCHOR + "\nfrom antivancedcore.brand import BrandConfig", 1)
    if OLD_SIG not in src:
        if NEW_SIG in src:
            # still ensure the log_action cfg patch below
            pass
        else:
            raise SystemExit(f"{path.name}: remove_selected signature not matched, ABORT")
    else:
        src = src.replace(OLD_SIG, NEW_SIG, 1)
    # log_action: add cfg as first arg (only the one inside remove_selected)
    pattern = re.compile(r"(backup\.log_action\(\n)(\s+)(f\"remove_selected:)")
    if pattern.search(src):
        src = pattern.sub(lambda m: m.group(1) + m.group(2) + "cfg,\n" + m.group(2) + m.group(3), src, count=1)
    path.write_text(src, encoding="utf-8")
    return "fixed"


def main() -> None:
    for f in sorted(ROOT.glob("brands/*/*_detect.py")):
        print(f.name, "->", fix(f))


if __name__ == "__main__":
    main()
