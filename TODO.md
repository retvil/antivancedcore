# AntiVancedCore — docs i18n (model: retvil/find-github-oss)

Architecture: canonical English README.md + CHANGELOG.md at root; 11 local copies under docs/ (ru, uk, kk, de, fr, es, pl, tr, zh, ja, zh-TW). Parity enforced by tests.

- [x] 1. CHANGELOG.md (EN): Keep a Changelog format, emoji headers, 1.4.0 (current) down to 0.1.0 (initial, 2025) reconstructed from git log + pyproject version
- [x] 2. README.md rewrite: badges (release/license/CI/python/windows), language switcher (12 langs), What it does / How to use / Brands / Safety model / Support / Changelog sections
- [x] 3. docs/ABOUT.md (EN): what AntiVancedCore is, why 10 brands in one repo, 10-forks->monorepo history, safety philosophy (local-only, no telemetry, admin rights only for policies, backup before delete)
- [x] 4. docs/SUPPORT.md (EN): support channels, bug-report template (GUI report + log), "did I break my system?" (restore backup), FAQ
- [ ] 5. Localized README copies: docs/README.ru|uk|kk|de|fr|es|pl|tr|zh|ja|zh-TW.md (11 files)
- [ ] 6. Localized CHANGELOG copies: docs/CHANGELOG.ru|uk|kk|de|fr|es|pl|tr|zh|ja|zh-TW.md (11 files)
- [ ] 7. Localized ABOUT + SUPPORT copies: docs/ABOUT.<lang>.md, docs/SUPPORT.<lang>.md (22 files)
- [ ] 8. Test docs_i18n parity: every doc file has matching language set + section anchors; add to tests/ (extend test_i18n.py or new test_docs_i18n.py)
- [ ] 9. CI step: doc link-check + parity test on push/PR (.github/workflows/ci.yml)
- [ ] 10. Update .gitignore if needed; commit docs work
