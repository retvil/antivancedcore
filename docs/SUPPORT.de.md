# 🤝 Support & Feedback

[🇬🇧 English](docs/SUPPORT.md) | [🇷🇺 Русский](SUPPORT.ru.md) | [🇺🇦 Українська](SUPPORT.uk.md) | [🇰🇿 Қазақша](SUPPORT.kk.md) | **[🇩🇪 Deutsch](SUPPORT.de.md)** | [🇫🇷 Français](SUPPORT.fr.md) | [🇪🇸 Español](SUPPORT.es.md) | [🇯🇵 日本語](SUPPORT.ja.md) | [🇵🇱 Polski](SUPPORT.pl.md) | [🇹🇷 Türkçe](SUPPORT.tr.md) | [🇨🇳 中文](SUPPORT.zh.md) | [🇹🇼 繁體中文](SUPPORT.zh-TW.md)

## 📮 So erhältst du Hilfe

Es gibt keinen kostenpflichtigen Support-Kanal. Der Maintainer beantwortet Issue-Berichte in diesem Repository:

- **Issue öffnen** auf [github.com/retvil/antivancedcore](https://github.com/retvil/antivancedcore/issues) — verwende die Vorlage unten.
- **GUI-Bericht anhängen** — der „Export report"-Knopf erzeugt eine vollständige Aufzeichnung des Scans/der Entfernung. In jeden Bug-Bericht aufnehmen.
- **Log anhängen** — siehe „Wo ist das Log?" unten.

Ohne mindestens eines davon wird kein Issue bearbeitet: den exportierten Bericht oder den Log-Auszug. Beide stehen in der Vorlage.

## 📝 Bug-Berichtsvorlage (in dein Issue kopieren)

```
--- APP ---
antivancedcore version:      (Menü About / release)
Windows version:            (Einstellungen > System > Info)
Admin-Rechte während der Ausführung:  ja / nein

--- WAS PASSIERT IST ---
Schritte zur Reproduktion:
1. 
2. 

Was erwartet wurde:
Was tatsächlich passierte:

--- BEWEIS ---
Exportierter Bericht angehängt:   ja / nein   (Knopf „Export report")
Log-Auszug angehängt:             ja / nein
Fehlermeldung (wörtlich):         "..."
```

## 🛟 „Habe ich mein System kaputt gemacht?" — Wiederherstellungs-Anleitung

Die App ist dafür designed, für alles, was sie entfernt, **vollständig rückgängig machbar** zu sein.

1. **Die App öffnen** — jede Edition, jede Marke.
2. Klicke auf **Restore backup** (im Abschnitt Maintenance).
3. Bestätigen — die App importiert die letzte Backup-Sitzung zurück: Registrierungstasten, geplante Tasks und Dateien werden exakt wie zuvor wiederhergestellt.

Wenn die GUI nicht benutzbar ist, manuell aus dem Backup-Ordner wiederherstellen:

```
%APPDATA%\AntiVancedCore\backup\<session>\
```

Jede Sitzung enthält ein `.reg`-Import, ein Task-Wiederherstellungsskript und die Originaldateien. In dieser Reihenfolge ausführen.

**Was NICHT rückgängig ist:** Einträge, die im Consent-Dialog ausdrücklich zur dauerhaften Löschung bestätigt wurden (Cloud-Dateien des Nutzers, IME-Verlauf, Cookies, AV-Ausnahmen). Diese sind per Design weg — die Bestätigung existiert, damit du weißt, in welcher Kategorie du bist.

## ❓ FAQ

**Meldet sich die App extern?**
Nein. Keine Telemetrie, keine Auto-Update-Downloads. Die einzige Netzwerk- Anfrage ist die optionale „neue Version verfügbar"-Prüfung, die du ausschalten kannst; alles andere ist lokal.

**Warum schlagen manche Aktionen ohne Admin fehl?**
Scan, Bericht und Ausnahmeliste funktionieren als normaler Nutzer. Die Registrierungsaufräumung und die Enterprise-Suchrichtlinie schreiben nach `HKLM`, was Administrator erfordert. Die EXE als Admin ausführen für die volle Funktionsmenge.

**Bringt das nächste Anbieter-Update den Hijack zurück?**
Ohne den Watchdog, ja — ein Anbieter-Update kann seine Vektoren erneut registrieren. **Watchdog** aktivieren (Abschnitt Maintenance), um die Suchrichtlinie täglich erneut anzuwenden; genau dafür ist er da.

**Kann ich sie unter Windows 10 verwenden?**
Ja, Windows 10 und 11 werden unterstützt. Der Mechanismus der Unternehmensrichtlinie ist auf beiden gleich.

**Meine Sprache fehlt im Auswahlmenü.**
Die GUI bringt 12 Sprachen mit. Wenn deine nicht dabei ist, öffne ein Issue mit einer Stichprobe deiner bevorzugten Strings und sie wird hinzugefügt.

**Ist das ein Virus-Entfernungstool?**
Nein. Es entfernt *Hijack-Vektoren* (Browser-Standardwerte, Such-Redirects, Richtline-Sperren). Es scannt nicht auf und entfernt keine Malware. Dafür einen dedizierten AV/EDR verwenden.

## 🗂️ Wo ist das Log / der Bericht?

- **Exportierter Bericht** — einen Speicherpfad wählen, wenn du auf „Export report" klickst; es ist eine Textdatei-Aufzeichnung der Sitzung.
- **App-Log** — `%APPDATA%\AntiVancedCore\log.txt` (rotiert).
- **Backups** — `%APPDATA%\AntiVancedCore\backup\`.

## ⚖️ Rechtlicher Hinweis

Dieses Tool ändert Systemrichtlinien auf deiner eigenen Maschine auf deine Bitte hin. Unternehmensrichtlinie-Schreibaktionen sind Standard-Windows-Administration. Auf Maschinen verwenden, die dir gehören oder die du administrierst. Die archivierten Marken-Forks (siehe [README](../../README.md)-Tabelle) werden der Historie wegen erhalten; die gesamte aktive Entwicklung und der Support geschehen hier.
