# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Единственный источник истины для семейства Anti\<Brand\>Vanced** — один общий ядро (`antivancedcore/`) плюс один тонкий обёрточный модуль на каждый бренд в `brands/`. Удаляет векторы захвата браузера и поиска от поставщика и жёстко фиксирует поисковую систему по умолчанию через корпоративные политики Windows.

[🇬🇧 English](README.md) | **[🇷🇺 Русский](README.ru.md)** | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇯🇵 日本語](README.ja.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Что делает

- 🧪 **Обнаруживает векторы захвата** — установленные поставщиком значения по умолчанию браузера, ключи реестра перенаправления поиска, задачи автозагрузки, службы и маркеры «согласия» поисковых систем — у 10 поставщиков азиатских рынков (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Удаляет их с резервным копированием** — каждая сессия удаления сначала создаёт полное резервное копирование (ключи реестра, задачи, файлы); одним кликом всё восстанавливается.
- 🔒 **Жёстко фиксирует поисковую систему по умолчанию** — применяет корпоративную политику Windows (`HKLM` SearchFilter), чтобы обновлятор поставщика не мог незаметно вернуть поисковую строку.
- 👁️ **Опциональный watchdog** — ежедневная плановая задача повторно применяет политику; ночное обновление поставщика не выигрывает гонку вооружений.
- 📄 **Отчёты и исключения** — полный отчёт по аудиту экспортируется; всё, что вы не отметили, становится постоянным исключением и автоматически снимается при будущих сканирований.

## 📖 Как пользоваться

Готовые бинарники: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (один бренд или несколько)

```
antivancedcore.exe                     # единый EXE: на выбор один из 10 брендов при запуске
antivancedcore.exe --list-engines      # список встроенных брендовых движков
```

Отдельные EXE на бренд (`baidu-vanced.exe`, …) также ��уществуют — см. [таблицу брендов](#-бренды) ниже.

### CLI (неинтерактивно, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Издания

Один код, две точки входа на бренд:

- **VANCED** (`main.py`) — векторы захвата браузера и поиска данного бренда.
- **EXTENDED** (`main_extended.py`) — всё то же, что VANCED, плюс встроенные продукты бренда (почтовые клиенты, облачные диски, магазины, локальные каталоги данных).

## 🧩 Бренды

| dir | модуль обнаружения | Архивный форк |
|---|---|---|
| baidu | `baidu_detect` | retvil/AntiBaiduVanced |
| sogou | `sogou_detect` | retvil/AntiSogouVanced |
| ant2345 | `ant2345_detect` | retvil/Anti2345Vanced |
| ucweb | `ucweb_detect` | retvil/AntiUCWebVanced |
| naver | `naver_detect` | retvil/AntiNaverVanced |
| kakao | `kakao_detect` | retvil/AntiKakaoVanced |
| qq | `qq_detect` | retvil/AntiQQVanced |
| wechat | `wechat_detect` | retvil/AntiWeChatVanced |
| tencent | `tencent_detect` | retvil/AntiTencentVideoVanced |
| mailru | `mailru_detect` | retvil/AntiVKGroupVanced |

Каждая директория бренда содержит свой движок `<brand>_detect.py`, `BrandConfig` со всеми константами бренда и точки входа `main.py` / `main_extended.py`. Ядро читает **только** из `BrandConfig` — движок обнаружения является единственным брендо-специфичным кодом за её пределами.

## 🛡️ Модель безопасности

- 💾 **Резервная копия перед удалением** — реестр, плановые задачи и файлы снимаются в папку резервных копий; **восстановление** реимпортирует всё.
- 🚫 **Без телеметрии** — приложение никогда не звонит домой; единственный сетевой вызов — необязательная проверка релизов GitHub.
- 🔐 **Права администратора только для политик** — сканирование работает без админки; операции с реестром/политиками требуют администратора.
- 🏠 **Только локально** — всё состояние хранится в `%APPDATA%\AntiVancedCore\` (резервные копии, исключения, отчёты).

Полная философия: [About](docs/ABOUT.md) · Помощь и баг-репорты: [Support](docs/SUPPORT.md)

## 💻 Сборка из исходников

```bash
pip install -e ".[dev]"
python build_all.py --clean         # все 10 брендов -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # только выбранные бренды
python build_all.py --extended       # точки входа издания EXTENDED
python build_all.py --multi         # единый EXE для нескольких брендов
python verify_build.py --skip-gui   # смоук-тест каждого EXE в dist/
python -m pytest tests/ -q          # 16 тестов: паритет i18n + брендовая обвязка
```

## 📊 Changelog · 🤝 Support

- [Changelog](CHANGELOG.md) — каждый релиз, все 12 языков.
- [Support](docs/SUPPORT.md) — шаблон баг-репорта, гайд «я не сломал систему?».
- [About](docs/ABOUT.md) — что это, и почему 10 форков стали одним репозиторием.

## 📝 Лицензия

MIT — см. [LICENSE](LICENSE).
