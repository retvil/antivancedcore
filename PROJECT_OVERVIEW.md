# PROJECT_OVERVIEW — AntiVancedCore (2026-12-30)

## 1. Цель, пользователи, сценарии, входы/выходы, ограничения

**Цель продукта.** Удалить с Windows-машины векторы захвата браузерного поиска/обзора 10 брендов (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK) и «запереть» поисковую машину через enterprise-политику (HKLM SearchFilter + Firefox policies.json), чтобы апдейт вендора не вернул захват обратно.

**Пользователи.**
- Розничный пользователь (GUI, 12 языков, без админа — scan; с админом — удаление + политика).
- Корпоративный / Intune (CLI `--scan-only`, `--apply --yes`, `--report`, `--install-watchdog`).
- Разработчик продукта (добавление 11+ бренда через `BrandConfig` + detect-движок).

**Сценарии (основные).**
1. GUI: выбрать бренд → «Поиск» → диалог отбора находок → «Удалить выбранные» → (опц.) «Применить политику» → (опц.) «Экспорт отчёта».
2. CLI: `--scan-only` (read-only, exit code 2 при находках) / `--apply --yes` (удаление + политика) / `--restore` / `--install-watchdog <engine>`.
3. Multi-brand EXE: `antivancedcore.exe --brand mailru --profile extended`.

**Входы.** CLI-флаги, GUI-клик, `--brand`, `--profile`. Внешние данные в систему не попадают (local-only; единственная сетевая точка — `updater.py`, GitHub API, 6 s timeout).
**Выходы.** Консоль (CLI), GUI-статус + `messagebox` (GUI), `%APPDATA%\<Brand>\backup\<stamp>\*` (бэкапы: `.reg`, `task_*.xml`, `files/`, `manifest.json`), `%APPDATA%\<Brand>\anti<name>.log`, отчёт JSON/HTML (по `--report`/`--html-report`), `%APPDATA%\<Brand>\exclusions.json`, `watchdog.json`.
**Ограничения.** Windows 10/11 только; `winreg`/`schtasks`/`reg`/`powershell` в PATH; удаление HKLM-ключей и политики требует админа; `psutil` и `ttkbootstrap` — единственные runtime-зависимости.

## 2. Реализовано / Требования / Предположения

| Статус | Пункт |
|---|---|
| **Реализовано** | Monorepo-ядро `antivancedcore/` (16 модулей); 10 brand-обёрток с detect-движком (~1900 строк каждый, детерминированы tool'ом); GUI (ttkbootstrap, carded layout, 2×2 quick-actions, live findings count); CLI; VANCED + EXTENDED профили (30 scan-шагов); backup/restore (reg + task + files + manifest); exclusions (JSON, persist); watchdog (schtasks daily); report (JSON/HTML); updater (GitHub latest); 12-языковая i18n в GUI + docs; CI (Windows, pytest) + Release (PyInstaller × 10 × 2 editions + multi EXE); `test_docs_i18n` паритет |
| **Требования (из AGENTS/README)** | «Удаление работает» (GUI + CLI), «бэкап обратим», «админ только для политики», «локальность / без телеметрии», «консент на пользовательские данные» |
| **Предположения** | Движки детерминированы tool'ом (реальные изменения только через tool); `scan_all` всегда проходит без `cfg` (VANCED) или с (EXTENDED); `remove_selected` открывается с бэкап-сессией (сегодня — см. REVIEW REV-001, сломано); `--apply-policy` — единственный сетевой путь через `updater` |

**Критическое отклонение от требований:** основной сценарий (удаление) в текущем коде не работает — `remove_selected(selected)` падает `TypeError` из-за `backup.start_session(cfg)` без `cfg` (подтверждено `REVIEW_REPORT.md` REV-001). До P0-фикса продукт функционально **не завершён** как «удаление».

## 3. OSS-аналоги (методика `find-github-oss/SKILL.md`)

| Кандидат | Лицензия | Стек | Активность | Сигналы | Вердикт |
|---|---|---|---|---|---|
| **AntiVancedCore (текущее)** | MIT | Python 3.10+, tkinter/ttkbootstrap, psutil | 2026-12-30 (активно) | Local-only, backup-restore, 10 брендов, 12 языков, CI+Release | **MVP pick** — остаётся как есть, P0-фикс REV-001 обязателен |
| **IntelliLang/registry-cleanup-utilities** (родственные каталоги: `awesome-windows-tools`, `build-your-own-x > registry`) | — | — | — | — | **Defer** — ни одна готовая библиотека не покрывает «brand-specific hijack vectors + consent + policy lock»; кастомный код здесь — суть продукта |
| **Group Policy / Firefox policies.json** (нативные механизмы Windows/Mozilla) | N/A (OS) | C++/Rust | N/A | `policies.py` уже пишет в нативные форматы (DefaultSearchProvider*, `distribution/policies.json`) | **Оставить нативные** — не встраивать чужие GUI, не писать свой policy-формат |
| **PyInstaller** (build) | MIT | Python | Активно | Используется в `build_all.py` + `release.yml` | **Оставить текущее** |
| **Pytest** (test) | MIT | Python | Активно | Используется в `tests/` (20 тестов) | **Оставить текущее** |

**Вывод по аналогам:** внешних библиотек для «удаления hijack-векторов + policy lock + consent» не существует — это и есть сам продукт. Ближайшие OSS-каталоги дают только *методологию* (build-your-own-x: registry, schtasks, PowerShell) и *нативные форматы* (Group Policy, Firefox policies.json), которые продукт уже использует. Замена/добавление сторонних библиотек **не обосновано** — все потребности закрыты текущим стеком (см. Фазу 4).

## 4. Модули: оставить / доработать / заменить / отложить

| Модуль | Статус | Обоснование |
|---|---|---|
| `antivancedcore/brand.py` (BrandConfig + load_all_brands) | **Оставить** | Единая точка brand-specific данных; 10 брендов работают от него |
| `antivancedcore/app.py` (GUI) | **Доработать** | REV-013: глобальные `CFG/PROFILE/language` + threads; при multi-brand — риск гонки. Минимально: закрыть `findings_label` через `globals()` guard'ом, явно передавать `CFG` в closure'ы |
| `antivancedcore/backup.py` | **Доработать (P0)** | REV-001/015: `start_session(cfg)` несовместим с вызовом из detect-движков без `cfg`; дублирование сессий (CLI opens + detect opens). Решение: `remove_selected(selected, cfg)` + idempotent `start_session` |
| `antivancedcore/cli.py` | **Доработать (P0)** | Передавать `cfg` в `remove_selected`; убрать двойную `start_session` (движок открывает сам, если `remove_selected` принимает `cfg`) |
| `antivancedcore/policies.py` | **Оставить** | Нативные форматы (HKLM DefaultSearchProvider*, Firefox policies.json) — ровно то, что нужно |
| `antivancedcore/products_detect.py` | **Доработать (P2)** | REV-011: `appx_match_pattern` из `BrandConfig` вставляется в PowerShell f-string без валидации. В `BrandConfig.__post_init__` компилировать regex (`re.compile`), а в `_store_apps_ps` — экранировать |
| `antivancedcore/watchdog.py` | **Доработать (P1)** | REV-010: в dev-режиме `_exe_path()` = `<repo>/main.py` (нет). Вернуть `main_multi.py` или явную ошибку |
| `antivancedcore/translations.py` | **Оставить** | 12 языков + `LANG_DISPLAY_NAMES` + `detect_system_language` (LANGID 10404 → zh-TW) — всё работает, `test_i18n` зелёный |
| `antivancedcore/engines.py` | **Оставить** | 10 движков с `search_url`/`suggest_url` — достаточно, новый двигатель = 1 строка в tuple |
| `antivancedcore/updater.py` | **Оставить** | `urllib`, 6 s timeout, `OSError` → None — корректно; ложный позитив на pre-release (REV-014) — низкий риск |
| `antivancedcore/exclusions.py` | **Оставить** | JSON, best-effort, `is_excluded` без side effects — хорошо |
| `antivancedcore/restore.py` | **Оставить** | `.reg` → `reg import`, `task_*.xml` → `schtasks /create`, `files/` → `manifest.json` — полная обратимость |
| `brands/<b>/*_detect.py` (10 × ~1900 строк) | **Доработать (P0/P2)** | REV-001 (P0): сигнатура `remove_selected`. REV-012 (P2): общий код (`_reg_enum_values`, schtasks-decoder, `scan_*`-шаги) извлечь в `antivancedcore/detect_common.py`, brand-константы остаются в detect. Сократит стоимость будущих фиксов ×10 |
| `brands/<b>/main.py` / `main_extended.py` | **Оставить** | 22 строки, детерминированы tool'ом; добавить `tools/gen_brand_entries.py` + CI-check (REV-023) |
| `build_all.py` | **Оставить** | 3 режима (vanced/extended/multi) — ровно то, что нужно `release.yml` |
| `verify_build.py` | **Оставить** | smoke-test EXE-файлов в `dist/` |
| `.github/workflows/ci.yml` | **Оставить** | Windows runner, Python 3.12, `pip install -e .[dev]`, `pytest` — минимально и правильно |
| `.github/workflows/release.yml` | **Оставить** | `build_all.py` × 3 + `action-gh-release` — корректно |
| `tools/check_*.py` (consistency) | **Оставить** | 3 чекера (core↔detect, detect constants, finding coverage) — уже запущены в CI |
| `.spec` файлы (20 шт в корне) | **Отложить / удалить** | REV-021: не используются (`release.yml` вызывает `build_all.py`). Убрать или генерировать на лету |
| `docs/ui_*.png` (3 шт) | **Отложить** | REV-024: не привязаны ни к одному README. Использовать в README или удалить |

## 5. Стек и границы MVP

**Стек (оставить как есть):** Python 3.10+, `psutil>=5.9`, `ttkbootstrap>=1.10`, `pyinstaller` (build), `pytest` (test). **Не добавлять** ни одной новой runtime-зависимости — все потребности закрыты.

**Границы MVP (P0).**
1. `remove_selected(selected, cfg)` во всех 10 detect-движках + `cli._cmd_apply`/`app._remove_selected_task` передают `cfg` → **удаление работает** (GUI + CLI).
2. Новый тест `tests/test_remove_selected_executes.py`: реально вызвать `det.remove_selected(['Registry: HKCU\\nonexistent'], cfg)` и assert'ить отсутствие `TypeError` (проверяет P0, не только арность).
3. `watchdog._exe_path()` в dev → `main_multi.py` (P1, 5 минут).
4. Убрать 20 `.spec` из корня (P3, 5 минут).

**Критерии готовности MVP:**
- `python -m pytest tests/ -q` → все зелёные (включая новый `test_remove_selected_executes`).
- `python brands/baidu/main.py --apply --yes` на чистой машине без находок → exit 0, `failed=0`.
- GUI: «Удалить выбранные» на реальной системе → бэкап-сессия создана в `%APPDATA%\AntiBaiduVanced\backup\<stamp>\`, `restore` обратим.
- `python build_all.py --multi` → `dist/antivancedcore.exe`, `verify_build.py --skip-gui` → OK.

**Этапы:**
| Этап | Содержание | Критерий готовности | Риск |
|---|---|---|---|
| E1 (P0) | `remove_selected(selected, cfg)` × 10 + CLI/GUI-передача + тест | Тест зелёный; GUI/CLI-удаление работает | Высокий (10 файлов) — но механический фикс |
| E2 (P1) | `watchdog` dev-path; idempotent `start_session` (убрать дубль сессий, REV-015) | Watchdog в dev не бит; 1 сессия на run | Низкий |
| E3 (P2) | Извлечь `detect_common.py` (shared `_reg_enum_values`, schtasks-decoder, `scan_*`-шаги); `BrandConfig.__post_init__` валидирует `appx_match_pattern` (re.compile) | Движки тоньше; regex-валидация; 10 файлов не расходятся | Средний (refactor 10 файлов) |
| E4 (P3) | Убрать 20 `.spec`; doc-картинки; `tools/gen_brand_entries.py`; raw-строк в `test_core_wiring.py` | Чистый корень; CI без `DeprecationWarning` | Низкий |

## 6. Слоты «требуется подбор интеграции» (для Фазы 4)

| # | Потребность | Кому нужна (приложение / агент / оба) | Текущее решение | Слот |
|---|---|---|---|---|
| S1 | Удаление hijack-векторов (registry, tasks, files, services, Appx, DNS, firewall, hosts, URI protocols, browser extensions, cookies) | **Приложение** | Свой `brands/*_detect.py` (10 × 1900 строк) | **Не требуется внешний интегратор** — кастомный код суть продукта; см. §3 (OSS-аналогов нет) |
| S2 | Enterprise-политика поиска (HKLM DefaultSearchProvider*, Firefox policies.json) | **Приложение** | Нативные форматы (`policies.py`) | **Не требуется** — нативные форматы, не MCP/библиотека |
| S3 | Watchdog (дневная пере-применение политики) | **Приложение** | `schtasks` (`watchdog.py`) | **Не требуется** — нативный schtasks |
| S4 | Бэкап/обратимость (.reg + task XML + files + manifest) | **Приложение** | Свой `backup.py`/`restore.py` | **Не требуется** |
| S5 | GUI (12 языков, carded layout, 2×2 quick-actions, live findings) | **Приложение** | `ttkbootstrap` | **Не требуется** — уже выбран |
| S6 | CLI / Intune (non-interactive, exit codes) | **Приложение** | `argparse` (`cli.py`) | **Не требуется** |
| S7 | EXE-сборка (10 брендов × 2 editions + multi) | **Приложение** (CI) | `pyinstaller` + `build_all.py` + `release.yml` | **Не требуется** |
| S8 | Update-check (GitHub latest) | **Приложение** | `urllib` (`updater.py`) | **Не требуется** — единственный сетевой путь, намеренно |
| S9 | Код-интеллигенция для агента (codegraph, ai-memory, context7, mempalace, caveman, superpdf) | **Агент** (MiMo / OpenCode Desktop) | Уже подключены MCP | **Не требуется новый** — см. SKILLS_REPORT (Phase 1: ничего не устанавливать) |
| S10 | Поиск OSS-аналогов / скиллов (find-github-oss, find-skills, reverse-engineer-anything) | **Агент** | Уже установлены скиллы | **Не требуется** |

**Итог по слотам:** всех 10 потребностей **не требует внешнего интегратора**. Приложение полностью автономно (local-only, нативные Windows-механизмы, 2 runtime-зависимости). Агент имеет полный набор MCP/скиллов. Фаза 4, по существу, **пропущена** — см. ниже.
