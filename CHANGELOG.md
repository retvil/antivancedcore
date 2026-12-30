# 📋 Changelog

**[🇬🇧 English](CHANGELOG.md)** | [🇷🇺 Русский](docs/CHANGELOG.ru.md) | [🇺🇦 Українська](docs/CHANGELOG.uk.md) | [🇰🇿 Қазақша](docs/CHANGELOG.kk.md) | [🇩🇪 Deutsch](docs/CHANGELOG.de.md) | [🇫🇷 Français](docs/CHANGELOG.fr.md) | [🇪🇸 Español](docs/CHANGELOG.es.md) | [🇯🇵 日本語](docs/CHANGELOG.ja.md) | [🇵🇱 Polski](docs/CHANGELOG.pl.md) | [🇹🇷 Türkçe](docs/CHANGELOG.tr.md) | [🇨🇳 中文](docs/CHANGELOG.zh.md) | [🇹🇼 繁體中文](docs/CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ Added & Improved

- 🌍 **12-language GUI** — Japanese (`日本語`) and Traditional Chinese (`繁體中文`) added to the language picker; auto-detection maps the zh-Hant-TW system locale (LANGID 10404) to the new `zh-TW` language instead of collapsing it into Simplified Chinese.
- 📋 **Localized documentation** — README, Changelog, About and Support are now available in all 12 languages; a parity test enforces that no language lags behind.

## 🚀 [1.3.0] - 2026-11-24

### ✨ Added & Improved

- 🧩 **Multi-brand selection** — pick several vendors at once and press **"Scan selected"**; one scan pass over every chosen brand.
- 🎨 **Carded layout refresh** — 2×2 quick-action grid, hero brand picker, live "found" counter; the whole GUI reads as cards instead of stacked forms.

## 🚀 [1.2.0] - 2026-11-23

### ✨ Added & Improved

- 📦 **Unified multi-brand EXE** — `antivancedcore.exe` bundles all 10 brands into a single binary with a runtime brand picker (`--list-engines` to inspect); no separate download per brand.
- 🏭 **Batch build** — `build_all.py` builds every brand (VANCED + EXTENDED) in one run, plus `verify_build.py` smoke-testing each EXE.

## 🚀 [1.1.0] - 2026-11-22

### 🔧 Fixed

- Completed the 10-brand core refactor: ten latent runtime bugs found and fixed across the brand wrappers and shared core.
- Consistency checkers (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) moved to a stable location and wired into CI.

## 🚀 [1.0.0] - 2026-11-20

### ✨ Added & Improved

- 🏗️ **Monorepo foundation** — one shared core (`antivancedcore/`) plus one thin per-brand wrapper under `brands/`; replaces the previous 10 separate GitHub forks as the single source of truth.
- 🏷️ **All 10 brands onboarded** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, each with a `BrandConfig`-driven engine.
- 🧪 **Brand wiring tests** — `test_brand.py` validates every brand's config and detect module; `test_core_wiring.py` runs the real scan for all 10 brands × 2 profiles.
- 💾 **Backup & restore** — every removal session takes a backup first; one-click restore re-imports registry keys, tasks and files.
- 🛡️ **Exclusions** — unchecked items join a persistent exclusion list, auto-deselected on future scans.
- 👁️ **Watchdog** — optional daily task that re-applies the search-engine policy so a vendor's updater can't win.
- 📄 **Report export** — full scan/removal report exported to a file for audit or support.
- 🌍 **i18n** — GUI localized into 12 languages with full-key parity enforced by tests.

## [0.9.0] - 2026-11-20

- 🔧 Frozen-EXE fixes: brand detect-module resolution and qualified core imports so each PyInstaller build works standalone.
- 📚 README expanded with full build & release instructions (`build_all.py`, `verify_build.py`, edition table).
- 🏭 Brand EXE builds: 10 per-brand logos + CI/release GitHub workflows.

## [0.1.0] - 2026-11-20

- 🎉 Initial release of the AntiVancedCore monorepo.
