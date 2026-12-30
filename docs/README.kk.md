# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Anti\<Brand\>Vanced отбасы үшін жалғыз расмь дерек көзі** — бір ортақ ядро (`antivancedcore/`) және `brands/` ішінде әр бренд үшін жұқа бір қаптама. Саттың браузер мен іздеуді тартып алудың векторларын жойып, Windows кәсіпорын саясаттары арқылы таңбалған іздеу жүйесін қатты бекітеді.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | **[🇰🇿 Қазақша](README.kk.md)** | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇯🇵 日本語](README.ja.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Не істейді

- 🧪 **Тартып алу векторларын анықтайды** — сатты орнатқан браузер таңбалары, іздеу қайтару тіркелгісі кілті, іске қосу тапсырмалары, қызметтер және іздеу жүйесінің «келісім» белгілері — 10 Азия нарығының саттысы арқылы (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Резервтік көшірмемен жояды** — әр жоя сессиясы алдымен толық резервтік көшірме жасайды (тіркелгі кілттері, тапсырмалар, файлдар); бір басу арқылы қалпына келтіруге болады.
- 🔒 **Таңбалы іздеу жүйесін қатты бекітеді** — Windows кәсіпорын саясатын (`HKLM` SearchFilter) қолданады, саттың жаңартушысы іздеу өрісін сыбай-жүрмеген қайта ала алмасын.
- 👁️ **Таңдалмалы watchdog** — күнделікті жоспарланған тапсырма саясатты қайта қолданады; саттың түндегі жаңартуы қару жарысын жеңе алмайды.
- 📄 **Есептер және ерекшелендіру** — толық аудит есебін экспорттай аласыз; белгіленбеген нәрселер тұрақты ерекшеленуді қосады, болашақ скандаларда автоматты түрде алынады.

## 📖 Қалай қолдану керек

Дайын бінарлар: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (бір бренд немесе бірнеше бренд)

```
antivancedcore.exe                     # жалпы EXE: 10 бренден кез келгенін іске қосқанда таңдаңыз
antivancedcore.exe --list-engines      # біріктірілген бренд қозғалтқыштарының тізімі
```

Брендтерге арналған бөлек EXE-лер (`baidu-vanced.exe`, …) де бар — төмендегі [Брендтер кестесі](#-брендтер) көріңіз.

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
- 🚫 **Телеметрия жоқ** — қосымша ешқашан «үйге қоңырауласпау»; жалғыз желілік шақыру — таңдалмалы GitHub реліз тексеруі.
- 🔐 **Саясат үшін тек әкімші құқықтары** — сканалау әкімшісіз істейді; тіркелгі/саясат амалдары әкімшіні қажет етеді.
- 🏠 **Жалғыз жергілікті** — бүкіл жағдай `%APPDATA%\AntiVancedCore\` астында (резервтік көшірмелер, ерекшелендіру, есептер).

Толық философия: [About](docs/ABOUT.md) · Көмек және баг-хаттар: [Support](docs/SUPPORT.md)

## 💻 Көз қосымшадан құрастыру

```bash
pip install -e ".[dev]"
python build_all.py --clean         # барлық 10 бренд -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # таңдалған брендтер ғана
python build_all.py --extended       # EXTENDED нұсқасының енгізу нүктелері
python build_all.py --multi         # жалпы көп бренд EXE
python verify_build.py --skip-gui   # dist/ ішіндегі әр EXE-ге түтіндеулік тест
python -m pytest tests/ -q          # 16 тест: i18n теңдігі + бренд қосылуы
```

## 📊 Changelog · 🤝 Support

- [Changelog](CHANGELOG.md) — әр реліз, барлық 12 тіл.
- [Support](docs/SUPPORT.md) — баг-хат үлгісі, «мен жүйемді бұздым ба?» нұсқауы.
- [About](docs/ABOUT.md) — бұл не және 10 форк бір репозиторий болғаны үшін.

## 📝 Лicensия

MIT — [LICENSE](LICENSE) көріңіз.
