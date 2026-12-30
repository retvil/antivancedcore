# ℹ️ O projekcie AntiVancedCore

[🇬🇧 English](docs/ABOUT.md) | [🇷🇺 Русский](ABOUT.ru.md) | [🇺🇦 Українська](ABOUT.uk.md) | [🇰🇿 Қазақша](ABOUT.kk.md) | [🇩🇪 Deutsch](ABOUT.de.md) | [🇫🇷 Français](ABOUT.fr.md) | [🇪🇸 Español](ABOUT.es.md) | [🇯🇵 日本語](ABOUT.ja.md) | **[🇵🇱 Polski](ABOUT.pl.md)** | [🇹🇷 Türkçe](ABOUT.tr.md) | [🇨🇳 中文](ABOUT.zh.md) | [🇹🇼 繁體中文](ABOUT.zh-TW.md)

## Czym jest "Vanced" w tym kontekście

"Vanced" w tym miejscu oznacza *od-vancing*, czyli przywracanie ustawień dostawcy do Twojego wyboru. Dziesięciu dostawców oprogramowania z rynków azjatyckich (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group) instaluje lub aktualizuje swoje przeglądarki, paski narzędzi wyszukiwania i komponenty "przekierowania wyszukiwania", które:

- przepisują **domyślną wyszukiwarkę** na ich własną,
- rejestrują **wektory przechwycenia domyślności przeglądarki i menu Start**,
- instalują **zadania zaplanowane i usługi**, które ponownie stosują przechwycenie po ponownym uruchomieniu,
- pozostawiają **znaki zgody i lokalne katalogi danych**, które utrzymują przechwycenie w następności aktualizacji.

AntiVancedCore znajduje to wszystko, czysto usuwa i **sztywno blokuje** domyślną wyszukiwarkę za pomocą firmowej polityki Windows, dzięki czemu następna aktualizacja dostawcy nie może jej w cichy sposób odzyskać.

## Dlaczego 10 marek w jednym repozytorium

Początkowo ten projekt to były **10 osobnych forków GitHub** (po jednym per marka), każdy będący kopiowaniem i wklejaniem tego samego rdzenia z podmienionymi stałymi marki. Oznaczało to 10× większą konserwację dla jednej bazy kodu i 10× większą powierzchnię błędów. W listopadzie 2026 wszystkie forków zarchiwizowano, a rozwój przeniósł się tutaj, do pojedynczego monorepozytorium:

- `antivancedcore/` — rdzeń niezależny od marki: silniki, polityki, kopia zapasowa, wykluczenia, przywracanie, updater, watchdog, detekcja produktów, profile, raportowanie, CLI, GUI i tłumaczenia na 12 języków — wszystko sterowane przez `BrandConfig`.
- `brands/<name>/` — jeden cienki sarmułek per marka: jej silnik detekcji + stałe `BrandConfig` + dwa punkty wejścia (VANCED / EXTENDED).
- `tools/` — kontrolki spójności dowodzące, że kontrakt rdzeń↔detekcja trzyma się dla każdej marki przy każdej zmianie.

Jedna baza kodu, dwie edycje (VANCED / EXTENDED), dziesięć marek, dwanaście języków — i jeden zjednoczony EXE wielomarkowy, który możesz nosić w kieszeni.

## Zasady projektowe

| Zasada | Co to znaczy w praktyce |
|---|---|
| **Tylko lokalnie** | Brak telemetrii, brak automatycznego pobierania aktualizacji, brak danych opuszczających Twojego komputera. Jedynym wywołaniem sieciowym jest opcjonalna kontrola wersji GitHub, którą sam inicjujesz. |
| **Kopia zapasowa przed usunięciem** | Każda sesja usuwania najpierw robi migawkę kluczy rejestru, zadań zaplanowanych i plików, do których zamierza dotknąć. Jedno kliknięcie przywraca całość. |
| **Uprawnienia administratora tylko dla polityki** | Skan i raport działają jako zwykły użytkownik. Tylko zapisanie polityki firmowej i czyszczenie rejestru wymaga administratora. |
| **Wykluczenia, nie przymus** | Wszystko, czego odznaczysz w oknie wyboru, staje się trwałym wykluczeniem — przyszłe skanowania respektują to automatycznie, zamiast nachodzić. |
| **Watchdog, opcjonalnie** | Codzienne zaplanowane zadanie ponownie stosujące Twoją politykę wyszukiwania jest opt-in. Jeśli wyłączysz, nie zostawi ukrytych zadań. |
| **Zgoda dla danych osobowych** | Elementy zawierające dane użytkownika (pliki dysku chmurowego, historia IME, ciasteczka, wykluczenia AV) zawsze dostają wprostne potwierdzenie "usunąć trwale?" przed jakimkolwiek usunięciem. |

## Jak działa pod spodem

1. **Detekcja** — silnik `<brand>_detect.py` marki przechodzi po znanych wektorach (klucze rejestru, wpisy startowe i Run `HKLM/HKCU`, zadania zaplanowane, usługi, pakiety Appx, nadpisania DNS, prefiksy zgody) i emituje listę detekcji.
2. **Kopia zapasowa** — `backup.py` anansuje wszystko, do czego odnoszą się zaznaczone detekcje, do `%APPDATA%\AntiVancedCore\backup\<session>\`.
3. **Usunięcie** — detekcje są usuwane; wszystko, czego użytkownik odznaczył, zamiast tego wstępuje na listę wykluczeń.
4. **Polityka** — `policies.py` zapisuje firmową politykę filtra wyszukiwania `HKLM` dla wybranego silnika; opcjonalny watchdog ponownie stosuje ją codziennie.
5. **Raport** — pełny, eksportowalny zapis: co znaleziono, co usunięto i co pominięto — Twój ślad audytu.

## Gdzie znajdują się Twoje dane

Cały lokalny stan (kopie zapasowe, wykluczenia, raporty, ostatnia sesja kopii zapasowej do przywracania) znajduje się pod:

```
%APPDATA%\AntiVancedCore\
```

Brak rejestru, brak sieci, brak chmury. Usuń ten folder, a aplikacja wróci do stanu fabrycznego.
