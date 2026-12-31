# PROJECT_OVERVIEW — AntiVancedCore (2026-12-30, 2nd pass)

> Prior: `PROJECT_OVERVIEW.md` (1st pass). This re-run reflects the state after
> P0/P2/P3/E5 + README/i18n/crypto cleanup. Goal/user/IO are unchanged; module
> verdicts and MVP plan updated.

## 1. Цель, пользователи, сценарии, входы/выходы, ограничения
(без изменений с 1st pass — продукт стабилен)
- **Цель:** удалить hijack-векторы 10 брендов + запереть поисковую машину через enterprise-политику.
- **Пользователи:** розница (GUI, 12 языков), корпоратив/Intune (CLI), разработчик (добавление 11+ бренда).
- **Входы:** CLI-флаги, GUI-клик, `--brand`, `--profile`; локальный only.
- **Выходы:** `%APPDATA%\<Brand>\` (backup/log/exclusions/watchdog.json), отчёты JSON/HTML, console.
- **Ограничения:** Windows 10/11, `winreg`/`schtasks`/`reg`/`powershell` в PATH, админ только для HKLM/политики.

## 2. Реализовано / Требования / Предположения (свежее)
| Статус | Пункт |
|---|---|
| **Реализовано + закрыто блокером** | Полный путь удаления **работает** (P0 `73e290e`): GUI «Удалить выбранные» и CLI `--apply` идут через `remove_selected(selected, cfg)`; **55 тестов зелёные, 0 warning**. За P0: P2-2 (генератор 9 uniform-движков `7baf44d`), P1 (updater pre-release guard + multi-brand removal routing `f79c2bc`), P1-3 (GUI-гонки `busy` `e83bdb9`), S10 (`pywinauto` GUI smoke `31c0dae`), P2-2b (mailru outlier pinned `c110b51`), REV-102c (multi-mode consent/exclusion `08819f0`), REV-104 (per-brand backup sessions `67f0234`), REV-105 (products_detect doc `e643c7e`), REV-106 (install-path backup `7bdc9cb`), REV-107 (file-backup manifest `a4c3bb6`), REV-108 (policy-apply clobber backup `f020b5a`) |
| **Реализовано** | Monorepo-ядро + 10 брендов, detect_common (P2), idempotent start_session, watchdog dev-path, генератор entry-points (E5), 12-lang docs+GUI, 11-секционный README + крипто-блок, 0- `.spec`/0-orphans |
| **Требования** | «Удаление работает и обратимо», «админ только для политики», «локальность/без телеметрии», «консент на user-данные» |
| **Предположения** | Движки детерминированы tool'ом; multi-brand GUI переиспользует одно окно через глобалы `app.py` (REV-102); updater — единственный сетевой путь |

**Ключевое изменение vs 1st pass:** продукт **не «функционально незавершён»** (как было при REV-001), а функционально завершён; остаток — поддерживаемость.

## 3. OSS-аналоги (повторная проверка, методика find-github-oss)
| Кандидат | Лицензия | Стек | Вердикт |
|---|---|---|---|
| **AntiVancedCore (текущее)** | MIT | Python3.10+ / tkinter / psutil | **MVP pick** — остаётся, все P-фиксы применены |
| Готовые «hijack-cleanup + policy lock» библиотеки | — | — | **Отсутствуют** (проверено в 2 пролётах SKILLS) — кастомный код суть продукта |
| **pywinauto** (новый слот, не устанавливается) | Apache-2.0 | Python | **Резерв для F4** — единственный путь headless-тестировать tkinter GUI в Windows CI; новая dev-зависимость → требует «ДА» |
| Group Policy / Firefox policies.json (нативные) | OS | C++/Rust | **Оставить нативные** — продукт уже пишет в эти форматы |

## 4. Модули: оставить / доработать / заменить / отложить (обновлено)
| Модуль | Статус (2nd pass) | Обоснование |
|---|---|---|
| `brand.py` | **Оставить** | + `__post_init__` валидирует `appx_match_pattern` (P2) |
| `detect_common.py` | **Оставить** | 9 shared хелперов, вынесен P2 |
| `backup.py` | **Оставить + усилено (REV-104/107/108)** | `start_session` per-brand key (REV-104 `67f0234`); `copy_file`/`export_dir` пишут `files/manifest.json`, без которого restore не работал (REV-107 `a4c3bb6`); все 4 session-функции no-op-safe без сессии (REV-108 `f020b5a`) |
| `watchdog.py` | **Оставить** | dev-path → `main_multi.py` (P1) |
| `app.py` (≈1000 строк) | **Доработано (P1-3 + REV-102c)** | REV-102 GUI-гонки закрыты флагом `busy`; multi-mode consent/exclusion работают per-brand через `remove_plan.resolve_findings` (REV-102c `08819f0`); GUI smoke-тест через `pywinauto` (S10 `31c0dae`) |
| `products_detect.py` | **Оставить + docfix (REV-105)** | `appx_match_pattern` валидируется в `BrandConfig.__post_init__`; устаревший docstring `cfg.product_dirs_roots` (призрачное поле) удалён (`e643c7e`) |
| `updater.py` | **Доработано (P1)** | REV-103: pre-release/draft обходятся через `/releases` с fallback на `/releases/latest` (`f79c2bc`) |
| `brands/*/*_detect.py` (10 × ~1768 строк) | **Доработано (P2-2 + P2-2b)** | REV-101/105 закрыт: `tools/gen_detect_engines.py` + `detect_engine_data.py` (9 uniform-движков от baidu-шаблона, byte-identity gate в CI `7baf44d`); mailru — задокументированный структурный outlier (P2-2b `c110b51`) |
| `tests/` (55 тестов) | **Оставить + расширено** | +`test_busy_guard`, `test_remove_plan`, `test_updater_prerelease`, `test_gui_smoke`, `test_engine_shape`, `test_backup_sessions`, `test_backup_manifest`, `test_policies_backup` — покрывают P2-2/P1/P1-3/S10/P2-2b + REV-102c/104/105/106/107/108 |
| `tools/` (9 скриптов) | **Оставить + расширено** | `fix_docs_switchers`, `add_i18n_changelog_bullets`, `fix_remove_selected_cfg`, `extract_detect_common`, `rawify_detect_strings`, `gen_brand_entries`, `gen_detect_engines` (+`detect_engine_data`), `check_finding_coverage` (теперь в CI `53a67b6`) — все идемпотентные |
| `.spec` / `ui_*.png` | **Удалено (P3)** | — |
| `docs/` (44 i18n + EN) | **Оставить** | 11-секционная структура, крипто-блок, паритет |

## 5. Стек и границы MVP / этапы
**Стек:** не менять (psutil + ttkbootstrap + pyinstaller + pytest). Новый — `pywinauto>=0.6.9` (только `[dev]`, для GUI-тестов; утверждено «ДА», S10 `31c0dae`).

**Gраницы MVP уже достигнуты** (P0 закрыт). Оставшиеся этапы — улучшающие:
| Этап | Содержание | Критерий | Риск |
|---|---|---|---|
| **P2-2** (ЗАКРЫТО `7baf44d`) | Генератор brand-шаблона scan/remove (9 uniform-движков от baidu-шаблона + auto-derived `detect_engine_data.py`; `--check` в CI, byte-identity gate). mailru — структурный outlier, зафиксирован в `test_engine_shape.py` (P2-2b `c110b51`) | 9 движков регенерируются из 1 шаблона; новый вектор = правка ×1 | — |
| **P1** (ЗАКРЫТО `f79c2bc` + `e83bdb9`) | multi-brand removal routing через `remove_plan.plan_removal` (баг: `[Brand]`-теги не совпадали в dispatch → молча не удалялось); updater pre-release guard; GUI-гонки — модульный флаг `busy` (P1-3) + AST-тесты | Гонки закрыты; multi-mode удаление работает per-brand | — |
| **F4** (ЗАКРЫТО S10 `31c0dae`) | Headless GUI-тест через `pywinauto` в CI: `pywinauto>=0.6.9` в `[dev]` (test-only), `tests/test_gui_smoke.py` поднимает `app.run()` в фоне, подключается к tkinter-окну через UIA Desktop, проверяет responsiveness, освобождает mainloop | GUI smoke в CI (Windows — pass, headless Linux — skip) | — |

## 6. Слоты «требуется подбор интеграции» (для Фазы 4)
| # | Потребность | Кому (приложение/агент/оба) | Текущее решение | Слот |
|---|---|---|---|---|
| S1 | Удаление hijack-векторов | Приложение | Свой `brands/*_detect.py` | Внешний интегратор **не нужен** (OSS-аналогов нет, §3) |
| S2 | Enterprise-политика (HKLM + Firefox policies.json) | Приложение | Нативные форматы | **Не нужен** |
| S3 | Watchdog | Приложение | `schtasks` | **Не нужен** |
| S4 | Бэкап/обратимость | Приложение | Свой `backup.py`/`restore.py` | **Не нужен** |
| S5 | GUI (12 языков, carded) | Приложение | `ttkbootstrap` | **Не нужен** |
| S6 | CLI/Intune | Приложение | `argparse` | **Не нужен** |
| S7 | EXE-сборка ×10×2 + multi | Приложение (CI) | `pyinstaller`+`build_all.py` | **Не нужен** |
| S8 | Update-check | Приложение | `urllib` (единственный сетевой путь) | **Не нужен** |
| S9 | Код-интеллигенция агента (codegraph/ai-memory/context7/mempalace/caveman/superpdf) | Агент | Уже подключены MCP | **Не нужен новый** (SKILLS: ничего не устанавливать) |
| S10 | **Headless GUI-тесты в CI** *(от REV-102)* | Приложение (CI) | **РЕШЕНО (2026-12-30, «Да»):** `pywinauto>=0.6.9` в `[dev]` (test-only, не входит в runtime); `tests/test_gui_smoke.py` поднимает `app.run()` в фоне, подключается к tkinter-окну через UIA Desktop, проверяет responsiveness и освобождает mainloop. Headless Linux — skip; Windows — pass. Коммит 31c0dae | — |
| S11 | **Генератор brand-шаблона scan/remove** *(от REV-101)* | Приложение (tooling) | Частично: `gen_brand_entries.py` (только entry-points) | **Своя реализация (P2-2), внешний интегратор не нужен** |

**Итог по слотам:** 9 из 11 **не требуют внешнего интегратора** (local-only + нативные Windows-механизмы + существующие MCP). Оба новых слота решены:
- **S10** → **выбран pywinauto** (утверждено «Да»): dev-only зависимость + GUI smoke-тест, коммит 31c0dae.
- **S11** → **закрыт P2-2** (коммит 7baf44d): генератор 9 uniform-движков + `--check` в CI; mailru задокументирован как структурный outlier (P2-2b, коммит c110b51).
