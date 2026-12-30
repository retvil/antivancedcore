"""One-shot: add the 1.0.0 i18n bullet to the 11 localized CHANGELOG copies,
mirroring the EN source. Idempotent.

Run once: python tools/add_i18n_changelog_bullets.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

NEW_BULLETS = {
    "ru": "- 🌍 **i18n** — GUI локализовано на 12 языков, полнота ключей проверяется тестами.",
    "uk": "- 🌍 **i18n** — GUI локалізовано на 12 мов, повнота ключів перевіряється тестами.",
    "kk": "- 🌍 **i18n** — GUI 12 тілде локалданды, кілт толықтылығы тесттермен тексеріледі.",
    "de": "- 🌍 **i18n** — GUI in 12 Sprachen lokalisiert, Schlüsselvollständigkeit durch Tests gesichert.",
    "fr": "- 🌍 **i18n** — GUI localisé en 12 langues, parité des clés garantie par des tests.",
    "es": "- 🌍 **i18n** — GUI localizado en 12 idiomas, paridad de claves garantizada por pruebas.",
    "ja": "- 🌍 **i18n** — GUI は 12言語に対応、キーの完全性をテストで検証。",
    "pl": "- 🌍 **i18n** — GUI w 12 językach, pełność kluczy egzekwowana testami.",
    "tr": "- 🌍 **i18n** — GUI 12 dilde yerelleştirildi, anahtar bütünlüğü testlerle doğrulanır.",
    "zh": "- 🌍 **i18n** — GUI 已本地化为 12 种语言，键的完整性由测试保证。",
    "zh-TW": "- 🌍 **i18n** — GUI 已本地化為 12 種語言，金鑰完整性由測試保證。",
}


def main() -> None:
    for code, bullet in NEW_BULLETS.items():
        path = ROOT / "docs" / f"CHANGELOG.{code}.md"
        text = path.read_text(encoding="utf-8")
        if "i18n" in text:
            print(f"{code}: already present, skipped")
            continue
        lines = text.splitlines(keepends=True)
        out, inserted = [], False
        for line in lines:
            out.append(line)
            if not inserted and line.startswith("- 📄") and "Report export" in line:
                out.append(bullet + "\n")
                inserted = True
        if not inserted:
            # fallback: insert just before the "## [0.9.0]" heading
            out, inserted = [], False
            for line in lines:
                if not inserted and line.startswith("## [0.9.0]"):
                    out.append(bullet + "\n")
                    inserted = True
                out.append(line)
        if not inserted:
            raise AssertionError(f"{code}: could not find insertion point")
        path.write_text("".join(out), encoding="utf-8")
        print(f"{code}: i18n bullet added")


if __name__ == "__main__":
    main()
