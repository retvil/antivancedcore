# 📋 Historia zmian

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | [🇩🇪 Deutsch](CHANGELOG.de.md) | [🇫🇷 Français](CHANGELOG.fr.md) | [🇪🇸 Español](CHANGELOG.es.md) | [🇯🇵 日本語](CHANGELOG.ja.md) | **[🇵🇱 Polski](CHANGELOG.pl.md)** | [🇹🇷 Türkçe](CHANGELOG.tr.md) | [🇨🇳 中文](CHANGELOG.zh.md) | [🇹🇼 繁體中文](CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ Dodano i ulepszono

- 🌍 **Interfejs GUI w 12 językach** — do wyboru języka dodano japoński (`日本語`) i chiński tradycyjny (`繁體中文`); autodetekcja mapuje systemową lokalizację zh-Hant-TW (LANGID 10404) na nowy język `zh-TW` zamiast łączyć go z chińskim uproszczonym.
- 📋 **Zlokalizowana dokumentacja** — README, historia zmian, "O projekcie" i "Współpraca" dostępne teraz we wszystkich 12 językach; test spójności wymusza, żaden język nie odstaje.

## 🚀 [1.3.0] - 2026-11-24

### ✨ Dodano i ulepszono

- 🧩 **Wybór wielu marek** — zaznacz kilku dostawców naraz i kliknij **"Skanuj zaznaczone"**; jeden przebieg skanowania obejmuje wszystkie wybrane marki.
- 🎨 **Odświeżony układ kartowy** — siatka 2×2 szybkich akcji, centralny wybór marki, naoczny licznik "znalezionych"; cały GUI czyta się jako karty, nie jako nałożone formularze.

## 🚀 [1.2.0] - 2026-11-23

### ✨ Dodano i ulepszono

- 📦 **Zjednoczony EXE wielomarkowy** — `antivancedcore.exe` zbiera wszystkie 10 marek w jednym binarzu z wyborem marki w trakcie uruchomienia (`--list-engines` do inspekcji); bez osobnego pobierania per marka.
- 🏭 **Budowanie wsadowe** — `build_all.py` buduje każdą markę (VANCED + EXTENDED) w jednym przebiegu, plus `verify_build.py` testujący dymnie każdy EXE.

## 🚀 [1.1.0] - 2026-11-22

### 🔧 Poprawiono

- Ukończono refaktoryzację rdzenia 10 marek: znaleziono i naprawiono ukryte błędy czasu działania rozrzucone po sarmułkach marek i wspólnym rdzeniu.
- Kontrolki spójności (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) przeniesiono do stabilnego miejsca i wpięto do CI.

## 🚀 [1.0.0] - 2026-11-20

### ✨ Dodano i ulepszono

- 🏗️ **Fundament monorepozytorium** — jeden wspólny rdzeń (`antivancedcore/`) oraz jeden cienki sarmułek per marka pod `brands/`; zastępuje poprzednie 10 osobnych forków GitHub jako pojedyncze źródło prawdy.
- 🏷️ **Przyjęcie wszystkich 10 marek** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, każda z silnikiem sterowanym przez `BrandConfig`.
- 🧪 **Testy podpięcia marek** — `test_brand.py` waliduje konfigurację i moduł detekcji każdej marki; `test_core_wiring.py` wykonuje rzeczywisty skan dla wszystkich 10 marek × 2 profile.
- 💾 **Kopia i przywracanie** — każda sesja usuwania najpierw robi kopię; jedno-klikowe przywracanie reimportuje klucze rejestru, zadania i pliki.
- 🛡️ **Wykluczenia** — odznaczone elementy trafiają na trwałą listę wykluczeń, automatycznie odznaczane w przyszłych skanowaniach.
- 👁️ **Watchdog** — opcjonalne codzienne zadanie ponownie stosuje politykę wyszukiwarki, by updater dostawcy nie mógł wygrać.
- 📄 **Eksport raportu** — pełny raport skanowania/usuwania eksportowany do pliku do celów audytowych lub wsparcia.

- 🌍 **i18n** — GUI w 12 językach, pełność kluczy egzekwowana testami.
## [0.9.0] - 2026-11-20

- 🔧 Poprawki zamrożonego EXE: rozwiązywanie modułu detekcji marki i kwalifikowane importy rdzenia, by każdy build PyInstaller działał samodzielnie.
- 📚 Rozszerzono README o pełne instrukcje budowania i wydawania (`build_all.py`, `verify_build.py`, tabela edycji).
- 🏭 Budowanie EXE marek: 10 logo per marka + workflow GitHub CI/release.

## [0.1.0] - 2026-11-20

- 🎉 Wstępne wydanie monorepozytorium AntiVancedCore.
