# AntiVancedCore — Docs i18n
# Model: retvil/find-github-oss
# 2026-12-30

## Architecture

- Canonical EN docs at repo root: `README.md`, `CHANGELOG.md`.
- Localized copies in `docs/`: `README.<lang>.md`, `CHANGELOG.<lang>.md`, `ABOUT.<lang>.md`, `SUPPORT.<lang>.md` for 11 languages (ru, uk, kk, de, fr, es, pl, tr, zh, ja, zh-TW).
- Language set = GUI i18n set (12 total incl. EN) — parity enforced by `tests/test_docs_i18n.py`.
- `docs/ABOUT.md` + `docs/SUPPORT.md` (EN) sit in docs/ like the localized copies (they have no root-level counterpart).
- All doc files share a language-switcher link row; active language is bold.
- CHANGELOG format: Keep a Changelog + emoji section headers (## 🚀 [X.Y.Z] - YYYY-MM-DD → ### ✨ Added / ### 🔧 Fixed / ### 📌 Changed).
- README sections: badges, switcher, ✨ What it does, 📖 How to use (GUI + CLI), 🧩 Brands table, 🛡️ Safety model, 📊 Changelog link, 🤝 Support link, 💻 Build from source.

## Progress log

- 2026-12-30: TODO.md + PROGRESS.md created. 10 doc i18n tasks defined from find-github-oss model. GUI i18n already at 12 langs (commit a645e0f).
## 2026-12-30: items 1-4 done - CHANGELOG.md, README.md, docs/ABOUT.md, docs/SUPPORT.md (EN) committed: fce400b, 7d98e69
