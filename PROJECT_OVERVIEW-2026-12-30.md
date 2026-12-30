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
| **Реализовано + закрыто блокером** | Полный путь удаления теперь **работает** (P0 `73e290e`): GUI «Удалить выбранные» и CLI `--apply` идут через `remove_selected(selected, cfg)`; 22 теста зелёные, 0 warning |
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
| `backup.py` | **Оставить** | idempotent `start_session` (P1) |
| `watchdog.py` | **Оставить** | dev-path → `main_multi.py` (P1) |
| `app.py` (948 строк) | **Доработать (P1)** | REV-102: multi-brand гонки через глобалы; `test_ui_globals.py` закрывает только NameError, не гонки |
| `products_detect.py` | **Оставить** | `appx_match_pattern` теперь валидируется (P2) |
| `updater.py` | **Доработать (P2, мелочь)** | REV-103: pre-release → ложный «update» |
| `brands/*/*_detect.py` (10 × ~1767 строк) | **Доработать (P2-2)** | REV-101/105: brand-логика scan/remove всё ещё ×10; P2 вынес только утилитары. Следующий шаг — генератор brand-шаблона (по образцу `gen_brand_entries.py`) |
| `tests/` (22 теста) | **Оставить + доп. тест** | новый тест multi-brand-переключения (закрыть REV-102) |
| `tools/` (5 скриптов) | **Оставить** | `fix_docs_switchers`, `add_i18n_changelog_bullets`, `fix_remove_selected_cfg`, `extract_detect_common`, `rawify_detect_strings`, `gen_brand_entries` — все идиотентные |
| `.spec` / `ui_*.png` | **Удалено (P3)** | — |
| `docs/` (44 i18n + EN) | **Оставить** | 11-секционная структура, крипто-блок, паритет |

## 5. Стек и границы MVP / этапы
**Стек:** не менять (psutil + ttkbootstrap + pyinstaller + pytest). Единственный новый кандидат — `pywinauto` (только `[dev]`, для GUI-тестов; требует «ДА»).

**Gраницы MVP уже достигнуты** (P0 закрыт). Оставшиеся этапы — улучшающие:
| Этап | Содержание | Критерий | Риск |
|---|---|---|---|
| **P2-2** (след. основной) | Генератор brand-шаблона scan/remove (константы из `brand_config.py`, тела из одного шаблона) — как `gen_brand_entries.py` для entry-points; `tools/check_*` как CI-check | 10 движков тонкие; новый вектор = правка ×1, не ×10 | Высокий (10 файлов) |
| **P1** | Тест multi-brand-переключения + изоляция глобал `app.py`; updater pre-release guard | Гонки не воспроизводятся | Средний |
| **F4-опция** | Headless GUI-тест через `pywinauto` в CI (Windows runner) | GUI smoke в CI | Требует новую dev-зависимость |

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
