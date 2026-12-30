# ℹ️ Über AntiVancedCore

[🇬🇧 English](docs/ABOUT.md) | [🇷🇺 Русский](ABOUT.ru.md) | [🇺🇦 Українська](ABOUT.uk.md) | [🇰🇿 Қазақша](ABOUT.kk.md) | **[🇩🇪 Deutsch](ABOUT.de.md)** | [🇫🇷 Français](ABOUT.fr.md) | [🇪🇸 Español](ABOUT.es.md) | [🇵🇱 Polski](ABOUT.pl.md) | [🇹🇷 Türkçe](ABOUT.tr.md) | [🇨🇳 中文](ABOUT.zh.md) | [🇯🇵 日本語](ABOUT.ja.md) | [🇹🇼 繁體中文](ABOUT.zh-TW.md)

## Was „Vanced" in diesem Kontext bedeutet

„Vanced" bedeutet hier das *En-Vance* der Anbieter-Standardwerte zurück zu deiner Wahl. Zehn Software-Anbieter des asiatischen Markts (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group) installieren oder aktualisieren ihre Browser, Such-Toolbars und „Such-Redirect"-Komponenten, die:

- deinen **Standardsuchanbieter** zu ihrem eigenen umschreiben,
- **Browser-Standard- und Startmenü-Hijack-Vektoren** registrieren,
- **geplante Tasks & Dienste** installieren, die den Hijack nach Neustarts erneut anwenden,
- **Consent-Marker & lokale Datenverzeichnisse** hinterlassen, die den Hijack über Updates hinweg am Leben halten.

AntiVancedCore findet all das, entfernt es sauber und **sperrt den Standardsuchanbieter fest** mit einer Windows-Unternehmensrichtlinie, damit das nächste Update des Anbieters es nicht still zurückerobern kann.

## Warum 10 Marken in einem Repo

Ursprünglich war dieses Projekt **10 separate GitHub-Forks** (einer pro Marke), jeweils eine Copy-Paste desselben Kerns mit ausgetauschten Marken-Konstanten. Das bedeutete 10× Wartung für einen Codebase und 10× die Fehlerfläche. Im November 2026 wurden alle Forks archiviert und die Entwicklung in ein einzelnes Monorepo verlegt:

- `antivancedcore/` — der marken-unabhängige Kern: Engines, Richtlinien, Backup, Ausnahmen, Wiederherstellung, Updater, Watchdog, Produkterkennung, Profile, Berichte, CLI, GUI und 12-Sprachen-Übersetzungen — alles angetrieben von einer `BrandConfig`.
- `brands/<name>/` — ein dünner Wrapper pro Marke: seine Detect-Engine + `BrandConfig`-Konstanten + die zwei Entry Points (VANCED / EXTENDED).
- `tools/` — Konsistenzprüfer, die beweisen, dass der Kern↔Detect-Vertrag bei jeder Änderung für jede Marke hält.

Ein Codebase, zwei Editionen (VANCED / EXTENDED), zehn Marken, zwölf Sprachen — und ein einziger Unified-Marken-EXE, den man in der Tasche tragen kann.

## Designprinzipien

| Prinzip | Was es in der Praxis bedeutet |
|---|---|
| **Nur lokal** | Keine Telemetrie, keine Auto-Update-Downloads, keine Daten verlassen dein System. Der einzige Netzwerkaufruf ist die optionale GitHub-Release-Prüfung, die du selbst auslöst. |
| **Backup vor Löschung** | Jede Entfernungssitzung nimmt zuerst die Registrierungstasten, geplanten Tasks und Dateien, die sie berühren soll, in einem Snapshot auf. Mit einem Klick wird alles wiederhergestellt. |
| **Admin-Rechte nur für Richtlinie** | Scan & Bericht laufen als normaler Nutzer. Nur das Schreiben der Unternehmensrichtlinie und die Registrierungsaufräumung benötigen Administrator. |
| **Ausnahmen statt Zwang** | Alles, was du im Auswahldialog abwählst, wird zu einer dauerhaften Ausnahme — zukünftige Scans respektieren sie automatisch, statt zu nerven. |
| **Watchdog, optional** | Ein täglicher geplanter Task, der deine Suchrichtlinie erneut anwendet, ist Opt-in. Wenn du ihn ausschaltest, werden keine verborgenen Tasks zurückgelassen. |
| **Consent-first für personenbezogene Daten** | Einträge, die Nutzerdaten tragen (Cloud-Dateien, IME-Verlauf, Cookies, AV-Ausnahmen) erhalten immer eine explizite „dauerhaft löschen?"-Bestätigung, bevor irgendetwas entfernt wird. |

## Wie es im Inneren funktioniert

1. **Detect** — die `<brand>_detect.py`-Engine der Marke durchläuft ihre bekannten Vektoren (Registrierungstasten, `HKLM/HKCU`-Startup- & Run-Einträge, geplante Tasks, Dienste, Appx-Pakete, DNS-Overrides, Consent-Präfixe) und liefert eine Liste von Befunden.
2. **Backup** — `backup.py` snapshotted alles, was die gewählten Befunde referenzieren, nach `%APPDATA%\AntiVancedCore\backup\<session>\`.
3. **Remove** — Befunde werden gelöscht; alles, was der Nutzer abgewählt hat, kommt stattdessen auf die Ausnahmeliste.
4. **Policy** — `policies.py` schreibt die `HKLM`-Enterprise-Suchfilter-Richtlinie für den gewählten Engine; der optionale Watchdog wendet sie täglich erneut an.
5. **Report** — ein vollständiger, exportierbarer Nachweis über gefunden, entfernt und übersprungen — deine Audit-Spur.

## Wo deine Daten liegen

Gesamter lokaler Zustand (Backups, Ausnahmen, Berichte, die letzte Backup-Sitzung für die Wiederherstellung) liegt unter:

```
%APPDATA%\AntiVancedCore\
```

Kein Register, kein Netzwerk, keine Cloud. Lösche diesen Ordner und die App ist wieder im Auslieferungszustand.
