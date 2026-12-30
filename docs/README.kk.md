# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Anti\<Brand\>Vanced отбасы үшін жалғыз расмь дерек көзі** — бір ортақ ядро (`antivancedcore/`) және `brands/` ішінде әр бренд үшін жұқа бір қаптама. Саттың браузер мен іздеуді тартып алу векторларын жойып, Windows кәсіпорын саясаттары арқылы таңбалған іздеу жүйесін қатты бекітеді.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | **[🇰🇿 Қазақша](README.kk.md)** | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Не істейді

- 🧪 **Тартып алу векторларын анықтайды** — сатты орнатқан браузер таңбалары, іздеу қайтару тіркелгісі кілті, іске қосу тапсырмалары, қызметтер және іздеу жүйесінің «келісім» белгілері — 10 Азия нарығының саттысы арқылы (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Резервтік көшірмемен жояды** — әр жоя сессиясы алдымен толық резервтік көшірме жасайды (тіркелгі кілттері, тапсырмалар, файлдар); бір басу арқылы қалпына келтіруге болады.
- 🔒 **Таңбалы іздеу жүйесін қатты бекітеді** — Windows кәсіпорын саясатын (`HKLM` SearchFilter) қолданады, саттың жаңартушысы іздеу өрісін аяқсыз қайта ала алмасын.
- 👁️ **Таңдалмалы watchdog** — күнделікті жоспарланған тапсырма саясатты қайта қолданады; саттың түндегі жаңартуы қарулану жарысын жеңе алмайды.
- 📄 **Есептер және ерекшелендіру** — толық аудит есебін экспорттай аласыз; белгіленбеген нәрселер тұрақты ерекшелендірілуге айналады, болашақ скандаларда автоматты түрде алынады.

## 🚀 Қалай қолдану

Дайын бінарлар: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (бір бренд немесе бірнеше бренд)

```
antivancedcore.exe                     # жалпы EXE: 10 бренден кез келгенін іске қосқанда таңдаңыз
antivancedcore.exe --list-engines      # біріктірілген бренд қозғалтқыштарының тізімі
```

Брендтерге арналған бөлек EXE-лер (`baidu-vanced.exe`, …) де бар — төмендегі [Брендтер кестесі](#-brands) көріңіз.

### CLI (интерактивті емес, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Нұсқалар

Бір код базасы, брендтер үшін енгізу екі нүктесі:

- **VANCED** (`main.py`) — брендің браузер мен іздеуді тартып алу векторлары.
- **EXTENDED** (`main_extended.py`) — VANCED істейтінінің бәрі, сонымен қатар брендтегі біріктірілген өнімдер (почта клиенттері, бұлттық дискілер, дүкендер, жергілікті деректер маусандары).

## 🧩 Брендтер

| dir | анықтау модулі | Архивтелген форк |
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

Әр бренд маусаны `<brand>_detect.py` қозғалтқышын, барлық бренд тұрақтылары бар `BrandConfig`-ті және `main.py` / `main_extended.py` енгізу нүктелерін сақтайды. Ядро **тек** `BrandConfig`-тан оқиды — анықтау қозғалтқышы оның тыс жеріндегі жалғыз бренд-спецификалық код.

## 🛡️ Қауіпсіздік моделі

- 💾 **Жою алдында резервтік көшірме** — тіркелгі, жоспарланған тапсырмалар және файлдар резервтік маусанға суреттеледі; **Қалпына келтіру** бәрін қайта импорттайды.
- 🚫 **Телеметрия жоқ** — қосымша ешқашан сыртқа дербес дерек жібермейді; жалғыз желілік шақыру — таңдалмалы GitHub реліз тексеруі.
- 🔐 **Саясат үшін тек әкімші құқықтары** — сканалау әкімшісіз істейді; тіркелгі/саясат амалдары әкімшіні қажет етеді.
- 🏠 **Жалғыз жергілікті** — бүкіл жағдай `%APPDATA%\AntiVancedCore\` астында (резервтік көшірмелер, ерекшелендіру, есептер).

Толық философия: [About](ABOUT.md) · Көмек және баг-хаттар: [Support](SUPPORT.md)

## ❓ Жиі қойылатын сұрақтар

**С: Иске қосу үшін әкімші құқықтары керек пе?**
Ж: Жоқ. Сканалау және есептерді экспорттау қарапайым пайдаланушы ретінде істейді. Тек кәсіпорын саясатын жазу және тіркелгіні тазалау әкімшіні қажет етеді. Толық функционал үшін EXE-ні әкімші ретінде іске қосыңыз.

**С: Саттың келесі жаңартуы тартып алуды қайта әкеле ме?**
Ж: Watchdog-сіз — иә, саттың жаңартуы өз векторларын қайта тіркеуі мүмкін. **Watchdog-ты** (Maintenance бөлімі) қосып, іздеу саясатын күн сайын қайта қолдануға мүмкіндік беріңіз; ол сол үшін ғана қажет.

**С: Бірдеңе қателессе, жүйе қорғалған ба?**
Ж: Иә — әр жоя сессиясы алдымен резервтік көшірме жасайды. **Backup-ты қалпына келтіру** соңғы сессияның тіркелгі кілттерін, жоспарланған тапсырмаларын және файлдарын қайта импорттайды. Қолмен қалпына келтіру жолы үшін [Support](SUPPORT.md) қараңыз.

**С: Ол сыртқа дерек жібер ме?**
Ж: Жоқ. Телеметрия және автожаңарту жоқ. Жалғыз желілік сұраныс — бәрін елемеуге немесе өшіруге болатын «жаңа нұсқа бар» тексеруі.

**С: 11- брендті қоса аламын ба?**
Ж: Иә. `brands/<name>/`-ті `BrandConfig` және `<name>_detect.py` қозғалтқышымен жасап, `load_all_brands()`, `pyproject.toml` және құрастыру скриптілерінде тіркеңіз — ядро өзгермейді.

## 📥 Орнату

**Дайын EXE (үлкен):** [releases](https://github.com/retvil/antivancedcore/releases) даялыңыз — `antivancedcore.exe` (барлық 10 бренд) немесе нақты бренд үшiн `baidu-vanced.exe` т.б.

**Пайда болған кодтан (әзірлеушілер / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Көз қосымшадан құрастыру

```bash
python build_all.py --clean         # барлық 10 бренд -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # таңдалған брендтер ғана
python build_all.py --extended      # EXTENDED нұсқасының енгізу нүктелері
python build_all.py --multi         # жалпы көп бренд EXE
python verify_build.py --skip-gui   # dist/ ішіндегі әр EXE-ге түтіндеулік тест
python -m pytest tests/ -q          # 22 тест: i18n теңдігі + бренд қосылуы
```

## 🤝 Үлес қосу

- Багалар мен функция сұрауларын [GitHub Issues](https://github.com/retvil/antivancedcore/issues) арқылы хабарлаңыз
- Аудармалар — `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` және `antivancedcore/translations.py`
- Жаңа брендтерді (`BrandConfig` + анықтау қозғалтқышы) немесе жаңа скандалау векторларын ұсыныңыз

## 👤 Автор және қолдау

**Алекс "Nod33Eset" Мясоедов** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Қолдау және баг-хаттар:** [қолдау нұсқауы](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Нұсқа тарихы

[Changelog](../CHANGELOG.md) — әр реліз, барлық 12 тіл.

## 📄 Лицензия

MIT — [LICENSE](LICENSE) көріңіз.
