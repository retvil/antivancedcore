"""Verify docs i18n completeness.

Checks:
1. The four EN sources exist (README.md, CHANGELOG.md at repo root;
   ABOUT.md, SUPPORT.md under docs/).
2. Every GUI language except "en" has a localised copy of every doc type.
3. Every doc file (EN + each localised copy) contains a language-switcher
   row that links to all 12 languages, with THIS file's own language
   bolded and no other language bolded in the row.
4. No stray localised doc file exists for a language code that is not in
   the GUI's 12-language set.

Link targets inside the switcher row are not checked — they are relative to
the containing directory and the sub-agents copy the row verbatim from the
EN source. Only the structure (12 links, correct bold) is asserted.

Run: python -m pytest tests/test_docs_i18n.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from antivancedcore import translations  # noqa: E402

# (doc type, EN source path relative to ROOT, localised filename template)
DOCS = [
    ("README", ROOT / "README.md", "docs/README.{code}.md"),
    ("CHANGELOG", ROOT / "CHANGELOG.md", "docs/CHANGELOG.{code}.md"),
    ("ABOUT", ROOT / "docs/ABOUT.md", "docs/ABOUT.{code}.md"),
    ("SUPPORT", ROOT / "docs/SUPPORT.md", "docs/SUPPORT.{code}.md"),
]

EXPECTED_LANGS = set(translations.LANG_DISPLAY_NAMES)  # 12 codes incl. "en"

_FLAG_MAP = {
    "en": "🇬🇧", "ru": "🇷🇺", "uk": "🇺🇦", "kk": "🇰🇿", "de": "🇩🇪",
    "fr": "🇫🇷", "es": "🇪🇸", "pl": "🇵🇱", "tr": "🇹🇷", "zh": "🇨🇳",
    "ja": "🇯🇵", "zh-TW": "🇹🇼",
}


def _own_prefix(code: str) -> str:
    flag = _FLAG_MAP[code]
    label = translations.LANG_DISPLAY_NAMES[code]
    return f"**[{flag} {label}]"


def _find_switcher_line(text: str):
    """The switcher row is the single line carrying the EN link + a pipe grid.

    Detection is by link *label* text, not flag emoji, because the EN flag
    pair (GB) is frequently mangled by emoji-escape handling in editors.
    """
    for line in text.splitlines():
        if "English" in line and " | " in line:
            return line
    return None


def test_en_sources_exist():
    """The four EN sources must exist and be non-empty."""
    problems = []
    for doc, en_path, _tmpl in DOCS:
        if not en_path.is_file():
            problems.append(f"{doc}: EN source missing at {en_path}")
        elif en_path.stat().st_size == 0:
            problems.append(f"{doc}: EN source {en_path} is empty")
    if problems:
        raise AssertionError("EN docs incomplete:\n" + "\n".join(problems))


def test_localised_copies_complete():
    """Every non-en language must have a localised copy of every doc type."""
    problems = []
    for doc, _en, tmpl in DOCS:
        for code in sorted(EXPECTED_LANGS - {"en"}):
            path = ROOT / tmpl.format(code=code)
            if not path.is_file():
                problems.append(f"{doc}: missing {path.name}")
            elif path.stat().st_size == 0:
                problems.append(f"{doc}: empty {path.name}")
    if problems:
        raise AssertionError("localised docs incomplete:\n" + "\n".join(problems))


def test_switcher_rows_present():
    """Every doc file must carry a 12-link switcher row with its own language
    bolded and no foreign language bolded in that row."""
    problems = []
    for doc, en_path, tmpl in DOCS:
        for code, path in [("en", en_path)] + [
            (c, ROOT / tmpl.format(code=c)) for c in sorted(EXPECTED_LANGS - {"en"})
        ]:
            if not path.is_file():
                continue  # absence already reported by the previous test
            row = _find_switcher_line(path.read_text(encoding="utf-8"))
            if row is None:
                problems.append(f"{doc}: switcher row missing in {path.name}")
                continue
            # 12 language links on the row
            link_codes = {c for c in EXPECTED_LANGS if _FLAG_MAP[c] in row}
            if link_codes != EXPECTED_LANGS:
                missing = EXPECTED_LANGS - link_codes
                problems.append(f"{doc}: switcher row missing languages {sorted(missing)} in {path.name}")
            # own language bolded
            if _own_prefix(code) not in row:
                problems.append(f"{doc}: own language not bolded in {path.name}")
            # no foreign language bolded
            for other in EXPECTED_LANGS:
                if other == code:
                    continue
                if _own_prefix(other) in row:
                    problems.append(f"{doc}: foreign language {other} bolded in {path.name}")
    if problems:
        raise AssertionError("switcher rows broken:\n" + "\n".join(problems))


def test_no_stray_doc_language_codes():
    """No localised doc file for a language code outside the 12-language set."""
    known = set()
    for _doc, _en, tmpl in DOCS:
        for code in EXPECTED_LANGS - {"en"}:
            known.add(Path(tmpl).name.format(code=code))
    stray = []
    for f in (ROOT / "docs").glob("*.md"):
        m = re.match(r"^(README|CHANGELOG|ABOUT|SUPPORT)\.([a-zA-Z-]+)\.md$", f.name)
        if m and f.name not in known:
            stray.append(f.name)
    if stray:
        raise AssertionError(
            "stray localised docs not in the 12-language set: " + ", ".join(sorted(stray)))


if __name__ == "__main__":
    test_en_sources_exist()
    test_localised_copies_complete()
    test_switcher_rows_present()
    test_no_stray_doc_language_codes()
    print(f"docs i18n OK: {len(EXPECTED_LANGS)} languages × {len(DOCS)} doc types")
