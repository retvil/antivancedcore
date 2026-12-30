# AntiVancedCore — релиз 1.4.0 + качество переводов

Предыдущий цикл (docs i18n) завершён: 44 локализованных доков, test_docs_i18n (20 тестов всего), паритет 12 языков.

- [x] 1. Proofread-pass качества переводов: spot-check 6 высоких-видимости файлов (README.ru, README.ja, README.zh-TW, CHANGELOG.ru, SUPPORT.ru, ABOUT.de) — выловить машинный мусор/пропущенные термины; поправленные файлы — закоммитить
- [x] 2. Поднять версию pyproject.toml 1.4.0 -> 1.4.0: уже 1.4.0; proofread не менял версию — бамп не нужен
- [x] 3. release.yml check: таймстемп/тег/asset-имена соответствуют CHANGELOG 1.4.0 — найден рассинхрон (имена EXE `*vanced` vs `*-vanced`, отсутствовали multi/extended); исправлено через build_all.py, коммит 8aa8f8d
- [x] 4. git tag v1.4.0 (лёгкий) на HEAD — только локально, push НЕ выполнять (нужна явная инструкция)
- [x] 5. PROGRESS.md: итоговая запись; git commit пометок
