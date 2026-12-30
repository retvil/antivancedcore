# 🤝 Wsparcie i opinie

[🇬🇧 English](docs/SUPPORT.md) | [🇷🇺 Русский](SUPPORT.ru.md) | [🇺🇦 Українська](SUPPORT.uk.md) | [🇰🇿 Қазақша](SUPPORT.kk.md) | [🇩🇪 Deutsch](SUPPORT.de.md) | [🇫🇷 Français](SUPPORT.fr.md) | [🇪🇸 Español](SUPPORT.es.md) | [🇯🇵 日本語](SUPPORT.ja.md) | **[🇵🇱 Polski](SUPPORT.pl.md)** | [🇹🇷 Türkçe](SUPPORT.tr.md) | [🇨🇳 中文](SUPPORT.zh.md) | [🇹🇼 繁體中文](SUPPORT.zh-TW.md)

## 📮 Jak uzyskać pomoc

Nie istnieje płatny kanał wsparcia. Maintainer odpowiada na zgłoszenia w tym repozytorium:

- **Otwórz issue** na [github.com/retvil/antivancedcore](https://github.com/retvil/antivancedcore/issues) — użyj poniższego szablonu.
- **Dołącz raport GUI** — przycisk "Eksportuj raport" produkuje pełny zapis skanowania/usuwania. Dołącz go do każdego zgłoszenia błędu.
- **Dołącz log** — zobacz "Gdzie jest log?" poniżej.

Żaden issue nie zostanie obsłużony bez co najmniej jednego z: wyeksportowanego raportu albo fragmentu logu. Oba znajdują się w szablonie.

## 📝 Szablon zgłoszenia błędu (wklej do swojego issue)

```
--- APP ---
wersja antivancedcore:      (menu O aplikacji / release)
wersja Windows:            (Ustawienia > System > Informacje)
uprawnienia administratora podczas pracy: tak / nie

--- CO SIĘ STAŁO ---
Kroki do odtworzenia:
1. 
2. 

Czego się oczekiwało:
Co faktycznie się stało:

--- DOWODY ---
Załączono wyeksportowany raport: tak / nie   (przycisk Eksportuj raport)
Załączono fragment logu:                     tak / nie
Tekst błędu (dosłownie):     "..."
```

## 🛟 "Czy zepsułem swój system?" — przewodnik przywracania

Aplikacja jest zaprojektowana tak, by być **w pełni odwracalna** dla wszystkiego, co usuwa.

1. **Otwórz aplikację** — dowolna edycja, dowolna marka.
2. Kliknij **Przywróć kopię zapasową** (w sekcji Konserwacja).
3. Potwierdź — aplikacja reimportuje ostatnią sesję kopii zapasowej: klucze rejestru, zadania zaplanowane i pliki są przywracane dokładnie w takim stanie, jaki były.

Jeśli GUI jest niezdatne do użycia, przywróć ręcznie z folderu kopii zapasowej:

```
%APPDATA%\AntiVancedCore\backup\<session>\
```

Każda sesja zawiera import `.reg`, skrypt przywracania zadań i oryginalne pliki. Uruchom je kolejno.

**Czego NIE da się odwrócić:** elementy, które wprost potwierdziłeś do trwałego usunięcia w oknie zgody (pliki użytkownika dysku chmurowego, historia IME, ciasteczka, wykluczenia antywirusa). Znikają one z definicji — potwierdzenie istnieje po to, byś wiedział, w której kategorii jesteś.

## ❓ FAQ

**Czy aplikacja dzwoni do domu?**
Nie. Brak telemetrii, brak automatycznego pobierania aktualizacji. Jedynym wywołaniem sieciowym jest opcjonalna kontrola "dostępna jest nowa wersja", którą możesz wyłączyć; wszystko inne jest lokalne.

**Dlaczego niektóre operacje zawodzą bez administratora?**
Skanowanie, raportowanie i lista wykluczeń działają jako zwykły użytkownik. Czyszczenie rejestru i zapis firmowej polityki wyszukiwania w `HKLM` wymagają administratora. Uruchom EXE jako administrator, by uzyskać pełny zestaw funkcji.

**Czy następna aktualizacja dostawcy przywróci przechwycenie?**
Bez watchdoga — tak: aktualizacja dostawcy może ponownie zarejestrować swoje wektory. Włącz **Watchdog** (sekcja Konserwacja), by codziennie ponownie stosować Twoją politykę wyszukiwania; to jest do tego.

**Czy mogę używać tego na Windows 10?**
Tak, wspierane są Windows 10 i 11. Mechanizm firmowej polityki jest w obu taki sam.

**Mój język nie ma w wyborze.**
GUI dostarcza 12 języków. Jeśli Twojego tam nie ma, otwórz issue z przykładem preferowanych przez Ciebie łańcuchów znaków — zostanie dodany.

**Czy to narzędzie do usuwania wirusów?**
Nie. Usuwa *wektory przechwycenia* (domyślności przeglądarki, przekierowania wyszukiwania, bloki polityczne). Nie skanuje i nie usuwa złośliwego oprogramowania. Do tego użyj dedykowanego AV/EDR.

## 🗂️ Gdzie jest log / raport?

- **Wyeksportowany raport** — wybierasz ścieżkę zapisu, klikając "Eksportuj raport"; to jest zwykły zapis sesji w tekście.
- **Log aplikacji** — `%APPDATA%\AntiVancedCore\log.txt` (rotacyjny).
- **Kopie zapasowe** — `%APPDATA%\AntiVancedCore\backup\`.

## ⚖️ Uwaga prawna

Narzędzie to modyfikuje polityki systemowe na Twoim komputerze na Twoje życzenie. Zapisy firmowej polityki to standardowa administracja Windows. Używaj na maszynach, którymi jesteś właścicielem lub administrujesz. Zarchiwizowane fork per marka (zobacz tabelę w [README](../README.md)) są zachowane dla historii; cały aktywny rozwój i wsparcie dzieją się tutaj.
