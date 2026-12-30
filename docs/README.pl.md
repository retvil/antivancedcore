# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Jedyne wiarygodne źródło dla rodziny Anti\<Brand\>Vanced** — jeden wspólny rdzeń (`antivancedcore/`) oraz jeden cienki wrapper per marka pod `brands/`. Usuwa wektory przechwycenia przeglądarki/wyszukiwania instalowane przez dostawcę oraz sztywno blokuje domyślną wyszukiwarkę za pomocą firmowych polityk Windows.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | **[🇵🇱 Polski](README.pl.md)** | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇯🇵 日本語](README.ja.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Co robi

- 🧪 **Wykrywa wektory przechwycenia** — ustawienia domyślne przeglądarki zainstalowane przez dostawcę, klucze rejestru przekierowujące wyszukiwanie, zadania startowe, usługi i znaki zgody na silnik wyszukiwania u 10 dostawców z rynków azjatyckich (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Usuwa je z kopią zapasową** — każda sesja usuwania najpierw zapisuje pełną kopię zapasową (klucze rejestru, zadania, pliki); jednym kliknięciem ją przywracasz.
- 🔒 **Sztywno blokuje domyślną wyszukiwarkę** — aplikuje firmową politykę Windows (`HKLM` SearchFilter), dzięki czemu updater dostawcy nie może w cichy sposób zabrać pól wyszukiwania.
- 👁️ **Opcjonalny watchdog** — codzienne zaplanowane zadanie ponownie stosuje politykę; nocna aktualizacja dostawcy nie wygra wyścigu zbrojeń.
- 📄 **Raporty i wykluczenia** — eksportujesz pełny raport audytowy; wszystko, czego nie zaznaczysz, staje się trwałym wykluczeniem i jest automatycznie odznaczane w przyszłych skanowaniach.

## 📖 Jak korzystać

Polecane pliki binarne: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (jedna lub wiele marek)

```
antivancedcore.exe                     # zjednoczony EXE: wybierz dowolną z 10 marek w trakcie uruchomienia
antivancedcore.exe --list-engines      # wyświetl dołączone silniki marek
```

Istnieją też EXE per marka (`baidu-vanced.exe`, …) — zobacz [tabelę marek](#-marki) poniżej.

### CLI (nielotniczy, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Edycje

Jedna baza kodu, dwa punkty wejścia per marka:

- **VANCED** (`main.py`) — wektory przechwycenia przeglądarki i wyszukiwania tej marki.
- **EXTENDED** (`main_extended.py`) — wszystko co robi VANCED, plus produkty dołączone do marki (klienty pocztowe, dyski w chmurze, sklepy, lokalne katalogi danych).

## 🧩 Marki

| dir | detect module | Archived fork |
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

Każdy katalog marki zawiera silnik `<brand>_detect.py`, `BrandConfig` ze wszystkimi stałymi marki oraz punkty wejścia `main.py` / `main_extended.py`. Rdzeń czyta **wyłącznie** z `BrandConfig` — silnik detekcji to jedyny specyficzny dla marki kod poza nim.

## 🛡️ Model bezpieczeństwa

- 💾 **Kopia zapasowa przed usunięciem** — rejestr, zadania zaplanowane i pliki są zapisywane do folderu kopii zapasowej; **Przywróć** zaimportowuje wszystko.
- 🚫 **Brak telemetrii** — aplikacja nigdy nie dzwoni do domu; jedynym wywołaniem sieciowym jest opcjonalna kontrola wersji GitHub.
- 🔐 **Uprawnienia administratora tylko dla polityki** — skan działa bez administratora; operacje rejestru/polityki wymagają administratora.
- 🏠 **Tylko lokalnie** — cały stan znajduje się pod `%APPDATA%\AntiVancedCore\` (kopie zapasowe, wykluczenia, raporty).

Pełna filozofia: [O projekcie](ABOUT.md) · Pomoc i zgłoszenia błędów: [Współpraca](SUPPORT.md)

## 💻 Budowanie ze źródła

```bash
pip install -e ".[dev]"
python build_all.py --clean         # wszystkie 10 marek -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # tylko wybrane marki
python build_all.py --extended       # punkty wejścia edycji EXTENDED
python build_all.py --multi         # zjednoczony EXE wielomarkowy
python verify_build.py --skip-gui   # test dymny każdego EXE w dist/
python -m pytest tests/ -q          # 16 testów: spójność i18n + podpięcie marek
```

## 📊 Historia zmian · 🤝 Współpraca

- [Historia zmian](../CHANGELOG.md) — każda wersja, wszystkie 12 języków.
- [Współpraca](SUPPORT.md) — szablon zgłoszenia błędu, przewodnik „czy zepsułem swój system?".
- [O projekcie](ABOUT.md) — czym to jest, dlaczego 10 forków stało się jednym repozytorium.

## 📝 Licencja

MIT — zobacz [LICENSE](LICENSE).
