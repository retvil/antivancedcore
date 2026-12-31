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
Состояние: **55 passed, 0 warnings** (прогнано в этой сессии; 22 → 55 за цикл P2-2/P1/P1-3/S10/P2-2b + REV-102c/104/105/106/107/108).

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

**REV-104 · ~~Code Quality~~ (опровергнуто, затем перезанят для per-brand backup sessions)** — изначальная находка про `test_brand.py` арность опровергнута (см. ниже). Номер REV-104 в этом цикле заново использован для **бага перекрёстных backup-сессий в multi-brand**: `backup.start_session` был глобально идемпотентным, и второй бренд молча использовал каталог первого (фикс `67f0234`, тесты `test_backup_sessions.py`).

**REV-105 (перезанят; products_detect docstring) · ИСПРАВЛЕНО `e643c7e`** — модульный docstring `products_detect.py` перечислял несуществующее поле `cfg.product_dirs_roots`; корни Program Files выводятся из `cfg.name` внутри `_product_roots()`, а не из конфига. Устаревшая строка удалена.

**REV-105 (первозначение) · Performance · остаточно**
`_remove_one` (baidu) — ~360-строчный giant-диспетчер по prefix'ам. `tools/check_finding_coverage.py` парсит и ловит пропущенные ветки (теперь в CI `53a67b6`). Читаемость — остаточная, не блокер.

**REV-102c · Safety · ИСПРАВЛЕНО `08819f0`**
Последствие P1-2 tagging: в multi-режиме selection-диалог проверял consent и
персистил exclusion'ы по *тегированной* строке `"[Baidu] DNS: …"` — которая
никогда не со��падает с `startswith(CFG.consent_prefixes)` и ни с каким
хранящимся untagged-нахождением. Итог: user-data векторы (DNS, Cookies,
Local data, Disk, Extension, Defender, Roaming) удалялись в multi-режиме
**без** явного consent-подтверждения (обратная модель безопасности продукта),
а "исключённые" находки появлялись снова при следующем multi-скане.
Исправлено: `remove_plan.resolve_findings` маппит каждый тегированный/нетег
string на (свой BrandConfig, untagged finding); диалог работает через него.

**REV-106 · Reversibility · ИСПРАВЛЕНО `7bdc9cb`**
Аудит всех разрушающих операций эталонного движка (winreg Delete*,
schtasks, rmtree/unlink) показал: каждая парится с предшествующим
`backup.*` **кроме одной** — ветка `"Install path: "` в `_remove_one` делала
`shutil.rmtree` без бэкапа. Это самая тяжёлая по разрушению операция
(каталог установки браузера) и единственная без реверса. Исправлено:
`backup.export_dir(target)` перед rmtree во всех 9 uniform-брендах
(line-parity сохранена), таблица `detect_engine_data.py` пересобрана через
`gen_detect_engines.py --rebuild-data` (byte-verified).

**REV-107 · Reversibility · ИСПРАВЛЕНО `a4c3bb6`**
Аудит pairing «backup ↔ restore» показал критический разрыв:
`backup.copy_file`/`export_dir` копировали файлы в каталог сессии `files/`,
но **никогда не писали** `files/manifest.json`, а `restore.py` именно по
нему восстанавливает файлы. Итог: ключи реестра и scheduled tasks
восстанавливались, а **все файловые бэкапы** (профили браузеров, hosts,
Firefox prefs, Cookies, Extensions, install-каталоги) при restore
**тихо пропускались**. Исправлено: `backup._record_file` пишет манифест
(relpath → исходный путь); `copy_file` + `export_dir` его вызывают.
Снят и дублирующий `export_dir` (без `_record_file`), тенью легший
сверху. Парой закрыт и `policies.remove_brand_search_policies` (reg
delete без `export_key`).

**REV-108 · Reversibility · ИСПРАВЛЕНО `f020b5a`**
Закрыта write/overwrite сторона (REV-107 закрыл delete сторону):
`apply_firefox` делал `open(policies.json, "w")` — **обнулял** существующий
файл (enterprise- или прошлой сессии) без бэкапа; `apply_chromium`
перезаписывал HKLM `DefaultSearchProvider*` без снапшота. Исправлено:
`apply_chromium` → `backup.export_key(HKLM, policy_path)` перед записью;
`apply_firefox` → `backup.copy_file(policies_file)` если файл существует.
Все 4 session-функции `backup.py` теперь **no-op-safe при отсутствии
сессии** (ранее — `RuntimeError`), принцип «best-effort, никогда не
блокирует» теперь держится и в no-session case. GUI `apply_search_policy`
и CLI apply-путь вызывают `backup.start_session(cfg)` перед apply, чтобы
бэкап падал в per-brand каталог (в связке с REV-104).

## Приоритетный план (если получать разрешение)
| # | Действие | Риск | Усилие |
|---|---|---|---|
| P2-2 (**ЗАКРЫТО `7baf44d`**) | Генератор 9 uniform-движков (baidu-шаблон + auto-derived `detect_engine_data.py`), `--check` в CI, byte-identity gate. mailru — outlier (P2-2b `c110b51`) | — | — |
| P1 (**ЗАКРЫТО `f79c2bc` + `e83bdb9`**) | multi-brand removal routing (`remove_plan.plan_removal`) + updater pre-release guard + GUI-гонки (`busy` флаг, P1-3). Multi-mode consent/exclusion — отдельный REV-102c `08819f0` | — | — |
| ~~P1~~ REV-104 (первозначение, опровергнуто) | — | — | — |
| P2 (**ЗАКРЫТО `f79c2bc`**) | `updater.fetch_latest_version` обходит `/releases`, пропуская `prerelease`/`draft`, fallback на `/releases/latest` | — | — |

## Вывод
Критический блокер (REV-001) закрыт; suite **55/0-warning**. Продукт функционально завершён, и **качество/поддерживаемость** в основном закрыто: дублирование ×10 brand-логики — P2-2 `7baf44d`; multi-brand гонки — P1-3 `e83bdb9` (+ REV-102c consent/exclusion `08819f0`); updater pre-release — P1 `f79c2bc`; reversibility-разрывы (per-brand сессии, install-path бэкап, file-манифест, policy clobber) — REV-104/106/107/108. Остаток — **только читаемость**: giant-диспетчер `_remove_one` (360 строк, ловится `check_finding_coverage.py` в CI) и mailru как structural outlier (задокументирован, не баг). Никаких новых Critical.
