# AntiVancedCore — proofread cycle (full 44 docs)

Весь цикл docs i18n закрыт (10/10). Этот цикл — финальный proofread по всем 44 локализованным файлам + выравнивание оформления по эталону find-github-oss.

- [x] 1. Batch 1 (6 files: README.ru/ja/zh-TW, CHANGELOG.ru, SUPPORT.ru, ABOUT.de) — done, commit 6e020b8
- [x] 2. Оформление по эталону: канонический порядок языков в переключателях всех 48 файлов (en,ru,uk,kk,de,fr,es,ja,pl,tr,zh,zh-TW) + i18n changelog bullets — done, commit 960b7d3
- [x] 3. GUI-дропдаун языка приведён к тому же порядку — done, commit 938b65a
- [x] 4. Batch 2 (38 files: 4 параллельных субагента + gap-fill) — правки в docs/ (SUPPORT.zh.md переписан, ABOUT.ja.md переписан, CHANGELOG.ja/zh/zh-TW очищены от канджи-мусора, README.pl/tr/zh/fr/es/uk/kk/de, SUPPORT.de/kk/tr/uk) — проверить тестами + закоммитить
- [x] 5. FULL suite green + commit proofread batch 2 + PROGRESS entry
- [ ] 6. Push main + tag v1.4.0 — ТОЛЬКО по явной инструкции пользователя (AGENTS.md)
