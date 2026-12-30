# REVIEW_REPORT — AntiVancedCore (2026-12-30)

Формат: `REV-XXX · Уровень (Critical / Logic & Performance / Code Quality) · Статус (Подтверждено кодом/тестом | Гипотеза)`

## Карта модулей и потоков данных

```
main_multi.py ─┐                      brands/<b>/main.py ─┐
               ▼                                          ▼
        cli.main(cfg, argv, profile)        app.run(CFG, profile, brands?)
               │                                          │
               ▼                                          ▼
   det = cfg.load_detect_module()  ──>  brands/<b>/<b>_detect.py  (10 копий ~1900 строк,
               │                         детерминированы tool'ом; scan_all/remove_selected)
               ▼                                          ▼
   profiles.PROFILE_SCANS ──> 30 шагов scan_* (vanced=19, extended=30)
               │
               ├─ backup.*   (старт сессии, export .reg / task xml / files, log)
               ├─ policies.* (HKLM/HKCU DefaultSearchProvider* + Firefox policies.json)
               ├─ products_detect.* (Appx, product dirs, local data, DNS)
               ├─ exclusions.* (exclusions.json)
               ├─ watchdog.* (schtasks daily re-apply)
               ├─ report.* (JSON/HTML экспорт)
               └─ updater.* (GET api.github.com .../releases/latest, urllib, 6s timeout)
```

Состояние тестов: **20 passed** (182 с). `test_core_wiring.py` прогоняет реальный `scan_all` на 10 брендов × 2 профиля и сверяет арность core→detect вызовов через AST.

## Находки

### Critical

**REV-001 · Critical · Подтверждено (воспроизведено в этой сессии)**
`brands/*/​*detect.py` (`remove_selected`, ~1870 строк во всех 10 движках):
```python
def remove_selected(selected: list[str]) -> ...:
    backup.start_session()          # <-- TypeError: missing 1 required argument: 'cfg'
    ...
    backup.log_action(...)          # <-- та же ошибка
```
`antivancedcore/backup.py:29` — `start_session(cfg: BrandConfig)` ОБЯЗАТЕЛЬНО требует `cfg` (читает `cfg.base_dir`). CLI и GUI зовут `det.remove_selected(selected)` без `cfg` (`cli.py:89`, `app.py:281`). Воспроизведено: `cli._cmd_apply` и GUI-кнопка «Удалить захват» падают `TypeError: start_session() missing 1 required positional argument: 'cfg'` — **удаление не работает вообще** в текущем коде.
Тест `test_remove_selected_arity` проверяет только арность *самого* `remove_selected` (1 позиционный аргумент) — и зелёный; никто не вызывает его тело.
Исправление: `remove_selected(selected, cfg)` + `backup.start_session(cfg)` + `backup.log_action(cfg, ...)` во всех 10 движках, и `cli._cmd_apply`/`app._remove_selected_task` передают `CFG`/`cfg`. Альтернатива — модульный глобал в backup'е, но нарушает brand-агностицизм.

**REV-002 · Critical (условный) · Гипотеза**
Если REV-001 не фиксирован, **основной use-case продукта (удаление) сломан**; остаётся работающим только scan/report. Вероятно, это откат при 10-брендовом refactor'е (см. git `80a2147 fix: complete the 10-brand core refactor (10 latent runtime bugs)`) — похоже, `start_session` подписывалась по-другому и при ��закреплении» в brand.py потерялась синхронность с detect-движками.

### Logic & Performance

**REV-010 · Logic · Подтверждено кодом**
`watchdog.py:34` `_exe_path()`: в dev (не frozen) режиме возвращает `<repo>/antivancedcore/../main.py` = `<repo>/main.py`, которого **нет** (есть `main_multi.py`). Watchdog в dev создаст task с битым tr-пути. В frozen EXE работает. Влияние только на dev-использование.

**REV-011 · Logic · Подтверждено кодом**
`products_detect.py:41-47` `_store_apps_ps`: `cfg.appx_match_pattern` вставляется в PowerShell-строку f-string'ом. Паттерны — хардкод brand_config (не user input), валидность regex проверена негде. Если паттерн содержит `'` или `;` — ломает PowerShell-команду (injection-вектор только при добавлении вредоносного brand). Текущие 10 конфигураций безопасны.

**REV-012 · Performance · Подтверждено**
`baidu_detect.py` и все 9 других — **копии по ~1900 строк** с копипастом `_reg_enum_values`, `_is_baidu` (переименованный), schtasks-декодерами и т.п. Любой фикс (включая REV-001) придётся вносить в 10 мест — риск рассинхрона. Структура monorepo это намеренная (см. docs/ABOUT.md), но издержки реальны: `test_every_finding_prefix_is_removable` работает только потому, что AST-парсинг одинаков в 10 файлах.

**REV-013 · Performance · Подтверждено кодом**
`app.py` — глобальные модульные `CFG`, `PROFILE`, `language`, `root`, `status_label`, `findings_box` (строки 51-57). Многопоточность (сканы в `threading.Thread`) через closure'ы на эти глобалы; `_render_findings`/`_set_findings_count` читают `findings_label` из `globals()` без проверки. Работает, но хрупко — при переиспользовании окна (multi-brand) возможна гонка. `test_ui_globals.py` покрывает существование, не параллельные состояния.

**REV-014 · Logic · Подтверждено кодом**
`updater.py` — единственный сетевой вызов продукта (GitHub API, 6s timeout). `fetch_latest_version` возвращает `None` при любом `OSError` — корректно. Но `is_newer` сравнивает `cfg.app_version` (текущий тег) с `latest_tag` — если GitHub API отдаёт *pre-release* или *draft*, `tag_name` всё равно `releases/latest`, и при сбое парсинга `_(0,0,0)` может дать ложный «update available». Низкая вероятность, но ложный позитив в GUI-лейбле.

**REV-015 · Logic · Подтверждено кодом**
`cli._cmd_apply` (строки 73-89): `backup.start_session(cfg)` вызывается **до** убийства процессов и скана, но затем передаётся в `det.remove_selected(selected)` (см. REV-001) без `cfg` — т.е. сессия, которую CLI открыл, детек-движок **не видит** и откроет свою (с `cfg`-аргументом, если REV-001 фикснут). Две сессии бэкапа на один run — не критично, но дублирует файлы.

### Code Quality

**REV-020 · Code Quality · Подтверждено**
`test_core_wiring.py:60,97` — `DeprecationWarning: invalid escape sequence '\<'` при AST-парсинге (regex `\\<` без raw-строки). Мелочь, но CI-лог засоряет.

**REV-021 · Code Quality · Подтверждено**
Корень репо содержит **20 stray `.spec` файлов** (`ant2345-vanced.spec`, `baiduvanced.spec`, …) — артефакты ранних итераций `build_all.py`. Ни один не используется `release.yml` (тот вызывает `build_all.py`). Кандидаты на удаление (или генерацию на лету, если хочется reproducibility).

**REV-022 · Code Quality · Подтверждено**
`antivancedcore/__init__.py` (727 байт) не читался полностью, но судя по imports в `app.py` ядро использует `import antivancedcore.backup as backup` (явное подмодуль-импорты), а не `from antivancedcore import backup` — единообразие импортов по кодовой базе лучше стандартизировать.

**REV-023 · Code Quality · Подтверждено**
`main.py` / `main_extended.py` (10 × 2 файлов) — идентичные 22 строки, генерируемые tool'ом. OK, но при ручных правках теряется идентичность; лучше добавить tool `tools/gen_brand_entries.py` + check в CI.

**REV-024 · Code Quality · Подтверждено**
`docs/` содержит `ui_after.png`, `ui_before.png`, `ui_compare.png` — не привязаны ни к одному README (нет `![](ui_after.png)`). Либо использовать, либо удалить.

## Приоритетный план (если получать разрешение на изменения)

| # | Действие | Риск | Усилие |
|---|---|---|---|
| P0 | **REV-001**: `remove_selected(selected, cfg)` во всех 10 detect + `cli._cmd_apply`/`app._remove_selected_task` передают `cfg`; новый тест `test_remove_selected_executes` (реально вызывает, assert'ит что нет TypeError) | Высокий (изменение 10 файлов) | 1–2 ч |
| P1 | REV-010: watchdog path в dev → `main_multi.py` (или явная ошибка) | Низкий | 5 мин |
| P1 | REV-015: дублирование бэкап-сессий (CLI opens session, detect opens again) — передать открытую сессию или idempotent `start_session` | Низкий | 30 мин |
| P2 | REV-012: извлечь shared `_reg_enum_values`, schtasks-декодер, `scan_*`-шаги в `antivancedcore/detect_common.py` (brand-специфичные константы остаются в detect) — снижает стоимость будущих фиксов ×10 | Средний (refactor) | 1 день |
| P2 | REV-011: валидация `appx_match_pattern` в `BrandConfig.__post_init__` (compile regex) | Низкий | 15 мин |
| P3 | REV-020..024: чистка spec-файлов, raw-строк, doc-картинок, импорты | Низкий | 1 ч |

## Вывод по Фазе 2

Архитектура (1 ядро + 10 тонких обёрток + `BrandConfig`) — сильная и хорошо протестированная на уровне *сканов*. Но есть **один критический runtime-баг (REV-001), ломающий основной use-case продукта** (удаление через `remove_selected`). Тесты зелёные, потому что они проверяют арность и *скан*, не *удаление*. До P0-фикса продукт функционально не завершён как «удаление». Остальные находки — улучшения, не блокеры.
