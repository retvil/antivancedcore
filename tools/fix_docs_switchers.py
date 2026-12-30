"""One-shot repair of the docs language-switcher rows.

Fixes:
1. The English flag is emitted as the letter-region "GL" pair (U+1F1E7 U+1F1EC)
   instead of the real GB flag (U+1F1E6 U+1F1F7) -- rewrite it to the canonical
   flag sequence used in the EN source files.
2. Rows missing the tr link (the ja batch dropped it) get the full canonical
   12-link row rebuilt from the doc's own language code.
3. Exactly one bolded link per row: the file's own language.

Run once: python tools/fix_docs_switchers.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"

# canonical flag pairs (regional-indicator letters), in LANG_DISPLAY_NAMES order
# A=1F1E6 B=1F1E7 E=1F1EA F=1F1EB G=1F1EC R=1F1F7 T=1F1F9 U=1F1FA W=1F1FC
ORDER = ["en", "ru", "uk", "kk", "de", "fr", "es", "ja", "pl", "tr", "zh", "zh-TW"]
FLAGS = {
    "en": "\U0001F1EC\U0001F1E7",   # GB
    "ru": "\U0001F1F7\U0001F1FA",   # RU
    "uk": "\U0001F1FA\U0001F1E6",   # UA
    "kk": "\U0001F1F0\U0001F1FF",   # KZ
    "de": "\U0001F1E9\U0001F1EA",   # DE
    "fr": "\U0001F1EB\U0001F1F7",   # FR
    "es": "\U0001F1EA\U0001F1F8",   # ES
    "pl": "\U0001F1F5\U0001F1F1",   # PL
    "tr": "\U0001F1F9\U0001F1F7",   # TR
    "zh": "\U0001F1E8\U0001F1F3",   # CN
    "ja": "\U0001F1EF\U0001F1F5",   # JP
    "zh-TW": "\U0001F1F9\U0001F1FC",  # TW
}
NAMES = {
    "en": "English", "ru": "Русский", "uk": "Українська", "kk": "Қазақша",
    "de": "Deutsch", "fr": "Français", "es": "Español", "pl": "Polski",
    "tr": "Türkçe", "zh": "中文", "ja": "日本語", "zh-TW": "繁體中文",
}

# doc type -> link target per language code
TARGETS = {
    "README": {"en": "README.md"},
    "CHANGELOG": {"en": "CHANGELOG.md"},
    "ABOUT": {"en": "ABOUT.md"},
    "SUPPORT": {"en": "SUPPORT.md"},
}
for _doc in TARGETS:
    for _code in ORDER[1:]:  # non-en codes
        prefix = f"{_doc}.{_code}.md"
        # localised copies live in docs/; EN source for README/CHANGELOG is at root
        TARGETS[_doc][_code] = prefix


def build_row(doc_type: str, active: str) -> str:
    parts = []
    for code in ORDER:
        target = TARGETS[doc_type][code]
        # localised file sits in docs/ and links to EN sources there
        if code == "en" and doc_type in ("ABOUT", "SUPPORT"):
            target = "docs/" + target
        link = f"[{FLAGS[code]} {NAMES[code]}]({target})"
        if code == active:
            link = f"**{link}**"
        parts.append(link)
    return " | ".join(parts)


def find_row(text: str) -> str | None:
    for line in text.splitlines():
        if " | " in line and ("**" in line or "🇬" in line or "English" in line):
            return line
    return None


def main() -> None:
    fixed = 0
    for path in sorted(DOCS_DIR.glob("*.md")):
        parts = path.name.split(".")
        doc_type, lang = parts[0], parts[1] if len(parts) == 3 else None
        if lang is None or lang not in FLAGS:
            continue  # EN source files keep their own row
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines(keepends=True)
        for i, line in enumerate(lines):
            if find_row(line) is not None:
                lines[i] = build_row(doc_type, lang) + "\n"
                fixed += 1
                break
        path.write_text("".join(lines), encoding="utf-8")
    print(f"rebuilt switcher rows in {fixed} files")


if __name__ == "__main__":
    main()
