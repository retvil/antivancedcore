# REVIEW_REPORT — AntiVancedCore (2026-12-30, 2nd pass)

> Prior: `REVIEW_REPORT.md`. This re-audit reflects the state **after** P0/P2/P3/E5.
> Status of the previous Critical finding is re-checked, new findings marked NEW.

## Карта модулей (свежее, после P2)
```
main_multi.py ─┐                 brands/<b>/main.py ─┐
               ▼                                    ▼
        cli.main(cfg, argv, profile)      app.run(CFG, profile, brands?)
               ▼                                    ▼
   det = cfg.load_detect_module()  ──>  brands/<b>/<b>_detect.py  (10 × ~1767 строк,
                │                       ПОВТОРЯЮТСЯ; shared-хелперы вынесены в detect_common.py)
                ▼
   profiles.PROFILE_SCANS ──> 30 шагов (vanced=19, extended=30)
   backup / policies / products_detect / exclusions / watchdog / report / updater
   detect_common.py (9 shared helpers: reg-enum x4, ps_run, decode_schtasks, lz4, reg_delete_tree, HIVES)
```
Состояние: **22 passed, 0 warnings** (прогнано в этой сессии).

## Статус прошлых находок
| # | Было | Сейчас |
|---|---|---|
| REV-001 (Critical) | `remove_selected` падал `TypeError` | **ИСПРАВЛЕНО** `73e290e`; `test_remove_selected_executes.py` реально вызывает путь удаления на 10 брендах → зелёный |
| REV-010 | watchdog dev-path → несуществующий `main.py` | **ИСПРАВЛЕНО** `73e290e` (теперь `main_multi.py`) |
| REV-012 | 10 копий detect-движков ×1900 строк | **ЧАСТИЧНО** `668cf5d`: 9 побайтовых хелперов вынесены в `detect_common.py` (−1381 строк); но 10 ~1767-строчных файлов всё ещё дублируют ~1600 строк brand-специфичной логики |
| REV-015 | двойная бэкап-сессия | **ИСПРАВЛЕНО** `73e290e` (идемпотентный `start_session`) |
| REV-020 | invalid-escape warning'ы | **ИСПРАВЛЕНО** P3 (rawify) + `ab66583` (brand.py, products_detect) → suite 0 warning |
| REV-021 | 22 мёртвых `.spec` | **ИСПРАВЛЕНО** P3 `302e972` |
| REV-023 | entry-point без генератора | **ИСПРАВЛЕНО** E5 `ab66583` (`tools/gen_brand_entries.py` + CI `--check`) |

## Новые / остаточные находки

**REV-101 · Logic & Performance · Подтверждено кодом**
10 detect-движков по ~1767 строк (всего 17 659 строк) дублируют **brand-специфичную** логику сканов/удалений, отличаясь только константами (`BAIDU_MARKERS` → `BAIDU_PATHS`, `_is_baidu` → `_is_*`). P2 вынес лишь 9 *утилитарных* хелперов. Остаток: `scan_*` (~30 функций × 10 = 300 копий) и `remove_*`/`_remove_one` (≈3600 строк чистого дубля). Любой новый вектор = правка ×10. Инструменты-генераторы (`anti-vanced-suite` skill упоминает этот паттерн) не заведены.
*Приоритет: P2-2 (следующий шаг) — извлечь шаблон scan/remove с подстановкой констант BrandConfig, как это сделано для entry-points в `gen_brand_entries.py`.*

**REV-102 · Code Quality · Подтверждено**
`antivancedcore/app.py` = 948 строк, модульные глобальные `CFG/PROFILE/language/root/status_label/findings_box` (строки 51–57). Multi-brand режим (`main_multi.py` → `app.run(cfg, "vanced", brands=registry)`) переиспользует одно окно на 10 брендов через эти глобалы + `threading.Thread`. Гонки в multi-brand режиме **не покрыты тестом** (`test_ui_globals.py` проверяет только существование). Риск: смена бренда на лету → stale `last_findings` / stale `CFG`.

**REV-103 · Logic · Подтверждено (гипотеза)**
`updater.py:44` `is_newer` сравнивает `latest_tag` с `cfg.app_version` (1.4.0). `releases/latest` может вернуть pre-release; парсинг `_(0,0,0)` при несовпадении даёт ложный «update available». Низкая вероятность, но в GUI-лейбле — ложный позитив.

**REV-104 · ~~Code Quality~~ (опровергнуто)** — `test_brand.py:66` проверяет только `hasattr(det, "remove_selected")` (наличие, не арность), поэтому новая 2-аргументная сигнатура `remove_selected(selected, cfg)` не ломает его. Арность закреплена в `test_core_wiring.py::test_remove_selected_arity` (обновлён в P0 до 2) и в `test_remove_selected_executes.py`. Синхронизировать ничего не нужно.

**REV-105 · Performance · Подтверждено**
`_remove_one` (baidu, строка 1509) — 364 строки (до remove_selected на 1873). Один giant-диспетчер по prefix'ам. Не читаемость: brand-специфичные ветки в 360-строчной функции; при добавлении вектора легко пропустить ветку. `tools/check_finding_coverage.py` парсит и ловит, но не читается человеком.

## Приоритетный план (если получать разрешение)
| # | Действие | Риск | Усилие |
|---|---|---|---|
| P2-2 | Извлечь brand-специфичные scan/remove тела в шаблон + генератор (по образцу `gen_brand_entries.py`); оставив только константы в `brand_config.py` | Высокий (10 файлов) | 1–2 дня |
| P1 | Закрывать multi-brand гонки (REV-102): тест на переключение бренда, либо раздельные окна | Средний | 0.5 дня |
| P1 | REV-104: синхронизировать `test_brand.py` c новой сигнатурой `remove_selected(selected, cfg)` | Низкий | 10 мин |
| P2 | REV-103: игнорировать pre-release в updater (`draft`/`prerelease` флаг) | Низкий | 15 мин |

## Вывод
Критический блокер (REV-001) закрыт; suite 22/0-warning. Продукт функционально завершён. Остаток — **качество/поддерживаемость**: дублирование ×10 brand-логики (REV-101/105), некрытые multi-brand гонки (REV-102), мелочи updater (REV-103). Никаких новых Critical.
