# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Єдине джерело правди для сім'ї Anti\<Brand\>Vanced** — одне спільне ядро (`antivancedcore/`) плюс тонка обгортка для кожного бренду в `brands/`. Видаляє вектори захоплення браузера та пошуку від постачальника та жорстко фіксує пошуковий застосунок за замовчуванням через корпоративні політики Windows.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | **[🇺🇦 Українська](README.uk.md)** | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Що робить

- 🧪 **Виявляє вектори захоплення** — встановлені постачальником значення за замовчуванням для браузерів, реєстрові ключі переспрямування пошуку, задачі автозапуску, служби та маркери «згоди» пошукових систем для 10 постачальників азіатських ринків (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Видаляє їх із резервним копіюванням** — кожна сесія видалення спочатку робить повне резервне копіювання (реєстрові ключі, задачі, файли); одним клацанням усе відновлюється.
- 🔒 **Жорстко фіксує пошуковий застосунок за замовчуванням** — застосовує корпоративну політику Windows (`HKLM` SearchFilter), щоб оновлювач постачальника не міг тихо повернути собі пошукове поле.
- 👁️ **Довільний watchdog** — щоденна планове завдання повторно застосовує політику; нічне оновлення постачальника не перемагає у перегоні озброєнь.
- 📄 **Звіти та виключення** — експорт повного звіту аудиту; усе, що ви не позначили, стає постійним виключенням і автоматично знімається в майбутніх скануваннях.

## 🚀 Як користуватися

Готові бінарники: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (один бренд або кілька)

```
antivancedcore.exe                     # єдиний EXE: на вибір будь-який із 10 брендів за запуска
antivancedcore.exe --list-engines      # список вбудованих брендових рушіїв
```

Окремі EXE на бренд (`baidu-vanced.exe`, …) також існують — див. [таблицю брендів](#-бренди) нижче.

### CLI (неінтерактивно, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Видання

Один код, дві точки входу на бренд:

- **VANCED** (`main.py`) — вектори захоплення браузера та пошуку конкретного бренду.
- **EXTENDED** (`main_extended.py`) — усе те саме, що VANCED, плюс вбудовані продукти бренду (поштові клієнти, хмарні диски, магазини, локальні каталоги даних).

## 🧩 Бренди

| dir | модуль виявлення | Архівований форк |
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

Кожна директорія бренду містить свій рушій `<brand>_detect.py`, `BrandConfig` із усіма константами бренду та точки входу `main.py` / `main_extended.py`. Ядро читає **тільки** з `BrandConfig` — рушій виявлення є єдиним брендовим специфічним кодом за межами неї.

## 🛡️ Модель безпеки

- 💾 **Резервове копіювання перед видаленням** — реєстр, планові завдання та файли знімаються у папку резервних копій; **відновлення** реімпортусе усе.
- 🚫 **Без телеметрії** — застосунок ніколи не дзвонить додому; єдиний мережевий виклик — необов'язкова перевірка релізів GitHub.
- 🔐 **Права адміністратора лише для політик** — сканування працює без адміністратора; реєстрові/політичні дії потребують адміністратора.
- 🏠 **Лише локально** — уесь стан зберігається у `%APPDATA%\AntiVancedCore\` (резервні копії, виключення, звіти).

Повна філософія: [About](ABOUT.md) · Допомога та баг-звіти: [Support](SUPPORT.md)

## ❓ FAQ

**П: Чи потрібні права адміністратора для запуску?**
В: Ні. Сканування та експорт звітів працюють звичайним користувачем. Лише запис корпоративної політики та очищення реєстру потребують адміністратора. Запускайте EXE від адміністратора для повного функціоналу.

**П: Чи повернеться захоплення при наступному оновленні постачальника?**
В: Без watchdog — так, оновлення постачальника може заново зареєструвати свої вектори. Увімкніть **Watchdog** (розділ Maintenance), щоб політика пошуку повторно застосовувалась щодня; для цього він і потрібен.

**П: Чи захищена система, якщо щось піде не так?**
В: Так — кожна сесія видалення спочатку робить резервне копіювання. **Restore backup** реімпортусе реєстрові ключі, планові завдання та файли останньої сесії. Див. [Support](SUPPORT.md) для ручного відновлення.

**П: Застосунок дзвонить додому?**
В: Ні. Телеметрії та автооновлень немає. Єдиний мережевий запит — необов'язкова перевірка «є нова версія», яку можна ігнорувати або вимкнути.

**П: Чи можна додати 11-й бренд?**
В: Так. Створіть `brands/<name>/` з `BrandConfig` та рушієм `<name>_detect.py`, зареєструйте його в `load_all_brands()`, `pyproject.toml` і сборочних скриптах — ядро не змінюється.

## 📥 Встановлення

**Готовий EXE (рекомендується):** завантажте з [releases](https://github.com/retvil/antivancedcore/releases) — `antivancedcore.exe` (усі 10 брендів) або `baidu-vanced.exe` для конкретного бренду тощо.

**З початкового коду (розробники / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Збірка з початкового коду

```bash
python build_all.py --clean         # усі 10 брендів -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # лише вибрані бренди
python build_all.py --extended      # точки входу видання EXTENDED
python build_all.py --multi         # єдиний EXE для кількох брендів
python verify_build.py --skip-gui   # смоук-тест кожного EXE у dist/
python -m pytest tests/ -q          # 22 тести: паритет i18n + брендова об'єднання
```

## 🤝 Внесок

- Баги та запити функцій — через [GitHub Issues](https://github.com/retvil/antivancedcore/issues)
- Переклади — в `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` та `antivancedcore/translations.py`
- Нові бренди (`BrandConfig` + рушій виявлення) або нові вектори сканування — теж вітаються

## 👤 Автор та підтримка

**Алекс "Nod33Eset" Мясоедов** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Підтримка та баг-звіти:** [гайд з підтримки](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Журнал змін

[Changelog](../CHANGELOG.md) — кожен реліз, усі 12 мов.

## 📄 Ліцензія

MIT — див. [LICENSE](LICENSE).
