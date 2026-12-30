# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Jedyne wiarygodne źródło dla rodziny Anti\<Brand\>Vanced** — jeden wspólny rdzeń (`antivancedcore/`) oraz jeden cienki wrapper per marka pod `brands/`. Usuwa wektory przechwycenia przeglądarki/wyszukiwania instalowane przez dostawcę oraz sztywno blokuje domyślną wyszukiwarkę za pomocą firmowych polityk Windows.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | **[🇵🇱 Polski](README.pl.md)** | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Co robi

- 🧪 **Wykrywa wektory przechwycenia** — ustawienia domyślne przeglądarki zainstalowane przez dostawcę, klucze rejestru przekierowujące wyszukiwanie, zadania startowe, usługi i znaki zgody na silnik wyszukiwania u 10 dostawców z rynków azjatyckich (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Usuwa je z kopią zapasową** — każda sesja usuwania najpierw zapisuje pełną kopię zapasową (klucze rejestru, zadania, pliki); jednym kliknięciem ją przywracasz.
- 🔒 **Sztywno blokuje domyślną wyszukiwarkę** — aplikuje firmową politykę Windows (`HKLM` SearchFilter), dzięki czemu updater dostawcy nie może w cichy sposób zabrać pól wyszukiwania.
- 👁️ **Opcjonalny watchdog** — codzienne zaplanowane zadanie ponownie stosuje politykę; nocna aktualizacja dostawcy nie wygra wyścigu zbrojeń.
- 📄 **Raporty i wykluczenia** — eksportujesz pełny raport audytowy; wszystko, czego nie zaznaczysz, staje się trwałym wykluczeniem i jest automatycznie odznaczane w przyszłych skanowaniach.

## 🚀 Jak korzystać

Polecane pliki binarne: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (jedna lub wiele marek)

```
antivancedcore.exe                     # zjednoczony EXE: wybierz dowolną z 10 marek w trakcie uruchomienia
antivancedcore.exe --list-engines      # wyświetl dołączone silniki marek
```

Istnieją też EXE per marka (`baidu-vanced.exe`, …) — zobacz [tabelę marek](#-marki) poniżej.

### CLI (nieinteraktywny, Intune)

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

| dir | moduł detect | Fork archiwalny |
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

- 💾 **Kopia zapasowa przed usunięciem** — rejestr, zadania zaplanowane i pliki są zapisywane do folderu kopii zapasowej; **Przywróć** zaimportuje wszystko.
- 🚫 **Brak telemetrii** — aplikacja nigdy nie dzwoni do domu; jedynym wywołaniem sieciowym jest opcjonalna kontrola wersji GitHub.
- 🔐 **Uprawnienia administratora tylko dla polityki** — skan działa bez administratora; operacje rejestru/polityki wymagają administratora.
- 🏠 **Tylko lokalnie** — cały stan znajduje się pod `%APPDATA%\AntiVancedCore\` (kopie zapasowe, wykluczenia, raporty).

Pełna filozofia: [O projekcie](ABOUT.md) · Pomoc i zgłoszenia błędów: [Wsparcie](SUPPORT.md)

## ❓ FAQ

**Pytanie: Czy potrzebuję uprawnień administratora, aby to uruchomić?**
Nie. Skanowanie i eksportowanie raportów działają jako zwykły użytkownik. Tylko zapis firmowej polityki i czyszczenie rejestru wymagają administratora. Uruchom EXE jako administrator dla pełnego zestawu funkcji.

**Pytanie: Czy następna aktualizacja dostawcy przywróci przechwycenie?**
Tak, bez watchdoga — aktualizacja dostawcy może ponownie zarejestrować swoje wektory. Włącz **Watchdog** (sekcja Konserwacja), aby codziennie ponownie stosować swoją politykę wyszukiwania; do tego służy.

**Pytanie: Czy mój system jest chroniony, gdyby coś poszło nie tak?**
Tak — każda sesja usuwania najpierw tworzy kopię zapasową. **Przywróć kopię zapasową** ponownie importuje klucze rejestru, zadania zaplanowane i pliki z ostatniej sesji. Patrz [Wsparcie](SUPPORT.md) dla ścieżki ręcznego przywracania.

**Pytanie: Czy dzwoni do domu (phone-home)?**
Nie. Nie ma telemetrii ani automatycznych aktualizacji. Jedynym żądaniem sieciowym jest opcjonalne sprawdzenie „dostępna nowa wersja", które możesz zignorować lub wyłączyć.

**Pytanie: Czy mogę dodać 11. markę?**
Tak. Dodaj `brands/<name>/` z `BrandConfig` i silnikiem `<name>_detect.py`, zarejestruj w `load_all_brands()`, `pyproject.toml` i skryptach build — rdzeń pozostaje nietknięty.

## 📥 Instalacja

**Gotowy EXE (zalecane):** pobierz z [releases](https://github.com/retvil/antivancedcore/releases) — `antivancedcore.exe` (wszystkie 10 marek) lub per-markowy `baidu-vanced.exe`, …

**Ze źródła (deweloperzy / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Budowanie ze źródła

```bash
python build_all.py --clean         # wszystkie 10 marek -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # tylko wybrane marki
python build_all.py --extended      # punkty wejścia edycji EXTENDED
python build_all.py --multi         # zjednoczony EXE wielomarkowy
python verify_build.py --skip-gui   # test dymny każdego EXE w dist/
python -m pytest tests/ -q          # 22 testy: spójność i18n + podpięcie marek
```

## 🤝 Wkład

- Zgłaszaj błędy / prośby o funkcje przez [GitHub Issues](https://github.com/retvil/antivancedcore/issues)
- Wnosz tłumaczenia do `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` oraz `antivancedcore/translations.py`
- Proponuj nowe marki (`BrandConfig` + silnik detekcji) lub nowe wektory skanowania

## 👤 Autor i wsparcie

**Alex „Nod33Eset” Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Wsparcie i zgłoszenia błędów:** [Przewodnik wsparcia](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Historia zmian

[Historia zmian](../CHANGELOG.md) — każda wersja, wszystkie 12 języków.

## 📝 Licencja

MIT — zobacz [LICENSE](../LICENSE).
