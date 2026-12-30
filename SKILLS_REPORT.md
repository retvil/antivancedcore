# SKILLS_REPORT — AntiVancedCore (2026-12-30)

## Стек и задача
- **Продукт:** Windows desktop-приложение (Python 3.10+, tkinter/ttkbootstrap GUI + CLI) для удаления «захватчиков» браузерного поиска/обзоров 10 брендов (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK) через единое ядро `antivancedcore/` + тонкие per-brand обёртки `brands/<name>/`.
- **Окружение агента:** OpenCode Desktop (MiMo / Claude Code-совместимые клиенты). Уже подключены MCP: ai-memory, codegraph, superpdf, playwright, agent-browser, caveman, sequential-thinking, mempalace, hypertool, opencode.
- **Доступные скиллы:** `find-github-oss`, `reverse-engineer-anything`, `find-skills`, `caveman*`, `anti-vanced-suite`, `developing-with-streamlit`, и др. (см. `available_skills`).

## Поиск (npx skills find) — 2 неинтерактивных запроса

| Запрос | Результат | Пригодность |
|---|---|---|
| `windows registry removal tool` | `mukul975/...analyzing-windows-registry-for-artifacts` (266), `snailsploit/claude-red@offensive-anti-forensics` (341) | **Не подходит.** Это скиллы *анализа* реестра / анти-форензики для ИИ-агентов, а не библиотека для продукта. Устанавливать не нужно — продукт сам пишет в реестр через `winreg`. |
| `i18n translation testing` | `mickeyyaya/refactoring-skills@i18n-l10n-patterns` (17), `vivekkothari/...@i18n` (1) | **Маргинально.** Проект уже имеет собственный паритет-тест `tests/test_i18n.py` + `tests/test_docs_i18n.py` (4 теста, зелёные). Внешний скилл не даст ценности выше собственного кода. |

## Вывод по Фазе 1
**Готового скилла, который можно было бы установить и сразу улучшить продукт, НЕ найдено.** Задача узкодоменная (Windows enterprise-policy removal, brand-конфиги), и вся «магия» уже инкапсулирована в `BrandConfig` + 10 detect-движков. Установка любого из найденных скиллов была бы шумом.

### Рекомендации (только предложение, НЕ установка)
1. **Оставить как есть** — текущий набор MCP + скиллов (`find-github-oss`, `reverse-engineer-anything`, `anti-vanced-suite`) уже покрывает анализ, исследование и поддержку. Рекомендуемый вариант.
2. **Не устанавливать** `analyzing-windows-registry-for-artifacts` / `offensive-anti-forensics` — дублируют встроенные `baidu_detect.py` и др., плюс это offensive-орудие, не имеющее отношения к «чистке» продукта.
3. **Свой локальный скилл (опционально):** если планируется регулярно добавлять 11-й, 12-й бренды — можно создать `npx skills add anthropics/skills --skill skill-creator` (локально, без `-g`) и задокументировать чек-лист «добавить бренд»: `brand_config.py` + `<brand>_detect.py` (обязательные константы: `*_MARKERS`, `*_PATHS`, `CHROMIUM_BROWSERS`, `CONSENT_PREFIXES`, `scan_all`, `remove_selected`, `_remove_one`) + запись в `load_all_brands()` + `pyproject` packages + `.spec` + тест в `test_brand.py`. Но это улучшение документации, а не обязательство.

## Ограничения
- Поиск выполнен по 2 запросам (в пределах лимита 1–2). Каталог `awesome-claude-plugins` не потребовался — npx-каталог уже ответил.
- Ничего не устанавливалось (согласно правилам суперскилла до явного «ДА»).
