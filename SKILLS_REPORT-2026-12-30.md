# SKILLS_REPORT — AntiVancedCore (2026-12-30, 2nd pass)

> Prior report: `SKILLS_REPORT.md` (2026-12-30). This is a re-run after P0/P2/P3/E5
> were implemented and the README/i18n cleanup landed. Only the delta is re-evaluated.

## Стек и задача (свежее)
- **Продукт:** Windows desktop (Python 3.10+, tkinter/ttkbootstrap GUI + argparse CLI), удаление hijack-векторов 10 брендов через `BrandConfig` + 10 тонких detect-движков + единое ядро `antivancedcore/` (16 модулей, `detect_common.py` вынесен в P2).
- **Текущее состояние:** **55 тестов зелёные, 0 warning** (было 22 на момент 2nd-pass; прирост от P2-2/P1/P1-3/S10/P2-2b + REV-102c/104/105/106/107/108). Критический P0-баг (REV-001, `remove_selected` без `cfg`) **исчёлпан** (коммит `73e290e`). P2/P3/E5 + весь цикл P2-2/P1/P1-3/S10/P2-2b применены.
- **Окружение агента:** OpenCode Desktop; MCP: ai-memory, codegraph, superpdf, playwright, agent-browser, caveman, sequential-thinking, mempalace, hypertool, opencode. Доступные скиллы: `find-github-oss`, `find-skills`, `reverse-engineer-anything`, `caveman*`, `anti-vanced-suite`, `developing-with-streamlit`, `fastapi-patterns`, и др.

## Поиск (npx skills find) — 2 неинтерактивных запроса (новый пролёт)

| Запрос | Результат | Пригодность для ЭТОГО продукта |
|---|---|---|
| `windows scheduled task schtasks` | `mukul975/...hunting-for-suspicious-scheduled-tasks` (69), `...detecting-malicious-scheduled-tasks-with-sysmon` (65), `offensive-persistence` (1+1) | **Не подходит.** Это offensive / DFIR-скиллы (поиск *чужих* persistence), а не инструмент для *удаления своих* задач. Продукт уже вызывает `schtasks` напрямую в `watchdog.py`/`backup.py`/`restore.py`. Установка добавила бы только поверхностный «skill», а не функциональность. |
| `tkinter desktop gui testing` | `software-testing-router` (4), `background-gui-automation` (3), `computer-use` (3) | **Маргинально.** Все — скиллы-агенты (оркестрация тестов / управление компьютером), а не headless-раннер tkinter. Закрыть GUI-тесты в CI они не позволяют без установки тяжёлых хелперов. См. §Вывод. |

## Вывод по Фазе 1 (свесь)
**Готового скилла, который можно было бы установить и сразу улучшить продукт, по-прежнему НЕ найдено** (оба запроса вернули offensive/agent-скиллы, не релевантные product-level потребностям). Текущий набор MCP + скиллов достаточен.

### Новые (vs прошлый отчёт) возможности
1. **`playwright` уже в MCP** — но для **tkinter/ttkbootstrap** он не работает (Playwright = web/CDP). Для GUI-тестов Windows-приложений нужен `pywinauto`, либо `xdotool`-аналог для Windows. Ни один из найденных скиллов это не даёт. **Разрешение получено:** `pywinauto>=0.6.9` добавлено в `[dev]` (test-only), GUI smoke-тест `tests/test_gui_smoke.py` поднимает настоящий `app.run()` в фоне и подключается к tkinter-окну через UIA Desktop (коммит `31c0dae`).
2. **Реальный gap в тестировании** (см. REVIEW_REPORT-2026-12-30): в CI нет GUI-тестов — `test_ui_globals.py` проверяет только наличие глобальных переменных `app.py`, не запуская `run()` (нет display). Это не закрывается готовым скиллом; закрывается либо `pywinauto` (новая зависимость — вне прав суперскилла без «ДА»), либо headless-режимом tkinter (`virtual_display` на Linux ��� неприменимо, т.к. продукт Windows-only).

### Рекомендации (только предложение, НЕ установка)
1. **Оставить текущий набор** (основной вариант) — MCP-серверы + `find-github-oss`/`reverse-engineer-anything` покрывают анализ, исследование, RE.
2. **Не устанавливать** ни один из найденных в этом пролёте (offensive/agent-скиллы дублируют встроенные модули и не дают product-level ценности).
3. **GUI-тесты в CI — сделано** (утверждено «ДА»): `pywinauto>=0.6.9` в `[dev]` + `tests/test_gui_smoke.py` (коммит `31c0dae`). Слот S10 в `PROJECT_OVERVIEW` помечен решённым.

## Ограничения
- 2 запроса (лимит соблюдён). Каталог `awesome-claude-plugins` не нужен — npx-каталог ответил.
- Ничего не устанавливалось (по правилам суперскилла до явного «ДА»).
