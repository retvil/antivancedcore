"""P3 cleanup: mark PowerShell script-string literals in detect engines as raw.

The engines build PowerShell one-liners as concatenated string literals; some
contain sequences like ``\\.com`` which trigger ``DeprecationWarning: invalid
escape sequence`` at compile time. Prefixing the offending literals with ``r``
is semantics-preserving (no ``\\`` escapes are used inside them).

Idempotent: already-raw literals are skipped.

Run once: python tools/rawify_detect_strings.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# A double-quoted line whose body contains a backslash NOT followed by a valid
# Python escape character -> that literal needs an r prefix.
_LITERAL = re.compile(r'^(\s*)"(?P<body>[^"]*)"', re.M)
_BAD_ESCAPE = re.compile(r"\\(?!['\"\\abfnrtvxuN])")


def _rawify_once(src: str) -> tuple[str, int]:
    """One pass: prefix the first offending literal found. Returns (new_src, n)."""
    m = _LITERAL.search(src)
    while m:
        body = m.group("body")
        if _BAD_ESCAPE.search(body):
            start = m.start(1)
            # insert r right before the opening quote
            qpos = src.index('"', m.start(1))
            new_src = src[:qpos] + "r" + src[qpos:]
            return new_src, 1
        m = _LITERAL.search(src, m.end())
    return src, 0


def fix(path: Path) -> int:
    src = path.read_text(encoding="utf-8")
    total = 0
    while True:
        new_src, n = _rawify_once(src)
        if n == 0:
            break
        src = new_src
        total += 1
    if total:
        path.write_text(src, encoding="utf-8")
    return total


def main() -> None:
    for f in sorted(ROOT.glob("brands/*/*_detect.py")):
        n = fix(f)
        print(f"{f.name}: {n} literal(s) rawified")


if __name__ == "__main__":
    main()
