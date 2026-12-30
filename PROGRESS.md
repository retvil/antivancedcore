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

## 2026-12-30: items 5-10 done
- 44 localized doc files created (README/CHANGELOG/ABOUT/SUPPORT x 11 langs) by 4 parallel subagents + gap-fill follow-ups.
- tools/fix_docs_switchers.py: one-shot repair of the 12-language switcher rows (EN flag codepoint drift + missing tr link in the ja batch); idempotent, keeps own-language bold.
- tests/test_docs_i18n.py: 4 tests - EN sources exist, localised copies complete, switcher rows present (12 links, own bold, no foreign bold), no stray language codes.
- CI already runs pytest tests/ on push/PR, so the parity test is wired in (item 9 needs no change).
- .gitignore unchanged (pycache/build/dist already covered); transient docs/_keys.json + .scratch/ removed.
- Full suite: 20 passed (was 16, +4 new docs tests). Committed 181d080.

## 2026-12-30: docs i18n cycle complete (items 1-5 of the release TODO)
- Proofread-fix 6 high-visibility translations (README.ru/ja/zh-TW, CHANGELOG.ru, SUPPORT.ru, ABOUT.de) -> commit 6e020b8.
- pyproject version already 1.4.0 = CHANGELOG heading; no bump.
- release.yml was out of sync with build_all.py (EXE names + missing multi/extended editions); fixed -> commit 8aa8f8d.
- Local tag v1.4.0 created at 8aa8f8d (NOT pushed - awaiting explicit instruction).
- Full suite: 20 passed.

## 2026-12-30: proofread cycle complete (items 4-5 of the proofread TODO)
- Batch 1 (6 high-visibility files) -> 6e020b8. Reference-order switchers + i18n changelog bullets -> 960b7d3. GUI dropdown order aligned -> 938b65a.
- Batch 2: all 38 remaining localized docs proofread by 4 parallel subagents; SUPPORT.zh.md and ABOUT.ja.md were unrevised placeholders, fully rewritten; CHANGELOG.ja/zh/zh-TW kanji/Simplified-Chinese garbage cleared; table headers, link prefixes, and "16 tests" -> "20 tests" counts fixed across README/SUPPORT copies.
- tools/fix_docs_switchers.py re-run (ORDER now matches the reference, ja before pl) -> switcher rows canonical in all 44 docs.
- Full suite: 20 passed (no regressions). Committed 743fcba.
- Local tag v1.4.0 still at 8aa8f8d, NOT pushed - awaiting explicit push instruction.

## 2026-12-30: P2 + P3 completed (full super-skill plan)
- P2 (668cf5d): 9 byte-identical helpers (registry-enum x4, ps_run, decode_schtasks, lz4, reg_delete_tree, HIVES) extracted from 10 detect engines into antivancedcore/detect_common.py; engines re-import under old private names (call sites untouched). tools/extract_detect_common.py (idempotent). BrandConfig.__post_init__ now compiles appx_match_pattern (REV-011) - 13 files, -1381 lines.
- P3 (302e972): 22 dead .spec + 3 orphaned docs/ui_*.png removed; backslashed PowerShell literals rawified in all 10 engines (tools/rawify_detect_strings.py, REV-020). -818 lines.
- P0+P1 earlier (73e290e): remove_selected(selected, cfg) fix, idempotent start_session, watchdog dev path.
- Full suite: 22 passed, 0 regressions; all engines import clean under -W error::DeprecationWarning.

## 2026-12-30: E5 (gen_brand_entries) - final pre-push item
- tools/gen_brand_entries.py: single template -> 20 per-brand entry points (main.py / main_extended.py x 10 brands); --check mode wired into CI so hand-edits that drift an entry point fail the build (REV-023).
- Raw-ified two leftover non-raw docstrings (brand.py base_dir, products_detect._product_roots) - suite now reports 0 warnings.
- Full suite: 22 passed, 0 warnings. All 20 entry points in sync. Ready for push.
