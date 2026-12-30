# ℹ️ Über AntiVancedCore

[🇬🇧 English](docs/ABOUT.md) | [🇷🇺 Русский](ABOUT.ru.md) | [🇺🇦 Українська](ABOUT.uk.md) | [🇰🇿 Қазақша](ABOUT.kk.md) | **[🇩🇪 Deutsch](ABOUT.de.md)** | [🇫🇷 Français](ABOUT.fr.md) | [🇪🇸 Español](ABOUT.es.md) | [🇵🇱 Polski](ABOUT.pl.md) | [🇹🇷 Türkçe](ABOUT.tr.md) | [🇨🇳 中文](ABOUT.zh.md) | [🇯🇵 日本語](ABOUT.ja.md) | [🇹🇼 繁體中文](ABOUT.zh-TW.md)

## Was „Vanced" in diesem Kontext bedeutet

„Vanced" bedeutet hier: die Anbieter-Standardwerte zurück in deine Wahl zu versetzen (*Un-Vancing*). Zehn Software-Anbieter des asiatischen Markts (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group) installieren oder aktualisieren ihre Browser, Such-Toolbars und „Such-Redirect"-Komponenten, die:

- deinen **Standardsuchanbieter** zu ihrem eigenen umschreiben,
- **Browser-Standard- und Startmenü-Hijack-Vektoren** registrieren,
- **geplante Aufgaben & Dienste** installieren, die den Hijack nach einem Neustart erneut anwenden,
- **Einwilligungs-Marker & lokale Datenverzeichnisse** hinterlassen, die den Hijack auch über Updates hinweg am Leben halten.

AntiVancedCore findet all das, entfernt es sauber und **sperrt den Standardsuchanbieter fest** mit einer Windows-Unternehmensrichtlinie, damit das nächste Update des Anbieters es nicht still wiedergewinnen kann.

## Warum 10 Marken in einem Repo

Ursprünglich war dieses Projekt **10 separate GitHub-Forks** (einer pro Marke), jeweils eine Copy-Paste desselben Kerns mit ausgetauschten Marken-Konstanten. Das bedeutete 10× Wartung für eine Codebasis und 10× die Fehlerfläche. Im November 2026 wurden alle Forks archiviert und die Entwicklung in ein einzelnes Monorepo verlegt:

- `antivancedcore/` — der marken-unabhängige Kern: Engines, Richtlinien, Backup, Ausnahmen, Wiederherstellung, Updater, Watchdog, Produkterkennung, Profile, Berichte, CLI, GUI und 12-Sprachen-Übersetzungen — alles angetrieben von einer `BrandConfig`.
- `brands/<name>/` — ein dünner Wrapper pro Marke: seine Detect-Engine + `BrandConfig`-Konstanten + die zwei Entry Points (VANCED / EXTENDED).
- `tools/` — Konsistenzprüfer, die beweisen, dass der Kern↔Detect-Vertrag bei jeder Änderung für jede Marke hält.

Eine Codebasis, zwei Editionen (VANCED / EXTENDED), zehn Marken, zwölf Sprachen — und ein einziges einheitliches Multi-Marken-EXE, das man in der Hosentasche tragen kann.

## Designprinzipien

| Prinzip | Was es in der Praxis bedeutet |
|---|---|
| **Nur lokal** | Keine Telemetrie, keine Auto-Update-Downloads, keine Daten verlassen dein System. Der einzige Netzwerkaufruf ist die optionale GitHub-Release-Prüfung, die du selbst auslöst. |
| **Backup vor Löschung** | Jede Entfernungssitzung nimmt zuerst die Registrierungstasten, geplanten Aufgaben und Dateien, die sie verändern soll, in einem Snapshot auf. Mit einem Klick wird alles wiederhergestellt. |
| **Admin-Rechte nur für Richtlinie** | Scan & Bericht laufen als normaler Nutzer. Nur das Schreiben der Unternehmensrichtlinie und die Registrierungsaufräumung benötigen Administrator. |
| **Ausnahmen statt Zwang** | Alles, was du im Auswahldialog abwählst, wird zu einer dauerhaften Ausnahme — zukünftige Scans respektieren sie automatisch, statt zu nerven. |
| **Watchdog, optional** | Ein täglicher geplanter Task, der deine Suchrichtlinie erneut anwendet, ist Opt-in. Wenn du ihn abschaltst, bleiben keine versteckten Aufgaben zurück. |
| **Consent-first für personenbezogene Daten** | Einträge, die Nutzerdaten tragen (Cloud-Dateien, IME-Verlauf, Cookies, AV-Ausnahmen) erhalten immer eine explizite „dauerhaft löschen?"-Bestätigung, bevor irgendetwas entfernt wird. |

## Wie es im Inneren funktioniert

1. **Detect** — die `<brand>_detect.py`-Engine der Marke durchläuft ihre bekannten Vektoren (Registrierungstasten, `HKLM/HKCU`-Startup- & Run-Einträge, geplante Aufgaben, Dienste, Appx-Pakete, DNS-Overrides, Consent-Präfixe) und liefert eine Liste von Befunden.
2. **Backup** — `backup.py` legt ein Snapshot von allem an, was die ausgewählten Befunde referenzieren, unter `%APPDATA%\AntiVancedCore\backup\<session>\`.
3. **Remove** — Befunde werden gelöscht; alles, was der Nutzer abgewählt hat, kommt stattdessen auf die Ausnahmeliste.
4. **Policy** — `policies.py` schreibt die `HKLM`-Enterprise-Suchfilter-Richtlinie für die gewählte Engine; der optionale Watchdog wendet sie täglich erneut an.
5. **Report** — ein vollständiger, exportierbarer Nachweis über das Gefundene, das Entfernte und das Übersprungene — deine Audit-Spur.

## Wo deine Daten liegen

Gesamter lokaler Zustand (Backups, Ausnahmen, Berichte, die letzte Backup-Sitzung für die Wiederherstellung) liegt unter:

```
%APPDATA%\AntiVancedCore\
```

Keine Registrierung, kein Netzwerk, keine Cloud. Lösche diesen Ordner und die App ist wieder im Auslieferungszustand.
