# 📋 Changelog

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | **[🇩🇪 Deutsch](CHANGELOG.de.md)** | [🇫🇷 Français](CHANGELOG.fr.md) | [🇪🇸 Español](CHANGELOG.es.md) | [🇯🇵 日本語](CHANGELOG.ja.md) | [🇵🇱 Polski](CHANGELOG.pl.md) | [🇹🇷 Türkçe](CHANGELOG.tr.md) | [🇨🇳 中文](CHANGELOG.zh.md) | [🇹🇼 繁體中文](CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ Hinzugefügt & Verbessert

- 🌍 **GUI in 12 Sprachen** — Japanisch (`日本語`) und Traditionelles Chinesisch (`繁體中文`) im Sprachauswahl-Menü; die Autodetection ordnet die Systemsprache zh-Hant-TW (LANGID 10404) der neuen Sprache `zh-TW` zu, statt sie in vereinfachtes Chinesisch aufzulösen.
- 📋 **Lokalisierte Dokumentation** — README, Changelog, About und Support sind jetzt in allen 12 Sprachen verfügbar; ein Paritätstest stellt sicher, dass keine Sprache hinterherhinkt.

## 🚀 [1.3.0] - 2026-11-24

### ✨ Hinzugefügt & Verbessert

- 🧩 **Mehrfachmarken-Auswahl** — mehrere Anbieter auf einmal auswählen und **„Gewählte scannen"** drücken; ein Scanlauf über alle gewählten Marken.
- 🎨 **Kartenlayout-Neuauflage** — 2×2-Quick-Action-Raster, Marken-Herauswahl, Live-„Gefunden"-Zähler; die gesamte GUI liest sich als Karten statt gestapelter Formulare.

## 🚀 [1.2.0] - 2026-11-23

### ✨ Hinzugefügt & Verbessert

- 📦 **Unified-EXE für alle Marken** — `antivancedcore.exe` bündelt alle 10 Marken in einer einzigen Binary mit einem Marken-Wähler zur Laufzeit (`--list-engines` zum Prüfen); kein separater Download pro Marke.
- 🏭 **Batch-Build** — `build_all.py` baut alle Marken (VANCED + EXTENDED) in einem Lauf, dazu `verify_build.py` mit Smoke-Test jeder EXE.

## 🚀 [1.1.0] - 2026-11-22

### 🔧 Behoben

- Der 10-Marken-Kern-Refactor ist vollständig: zehn latente Laufzeit-Bugs in den Marken-Wrapper und dem geteilten Kern gefunden und behoben.
- Konsistenzprüfer (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) an einen stabilen Ort verlegt und in CI eingebunden.

## 🚀 [1.0.0] - 2026-11-20

### ✨ Hinzugefügt & Verbessert

- 🏗️ **Monorepo-Grundlage** — ein geteilter Kern (`antivancedcore/`) plus ein dünner Marken-Wrapper pro Brand unter `brands/`; ersetzt die früheren 10 separaten GitHub-Forks als einzige Quelle der Wahrheit.
- 🏷️ **Alle 10 Marken an Bord** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, jede mit einem `BrandConfig`-getriebenen Engine.
- 🧪 **Marken-Verkabelungstests** — `test_brand.py` validiert Konfiguration und Detect-Modul jeder Marke; `test_core_wiring.py` führt den echten Scan für alle 10 Marken × 2 Profile aus.
- 💾 **Backup & Wiederherstellung** — jede Entfernungssitzung nimmt zuerst ein Backup; mit einem Klick werden Registrierungstasten, Tasks und Dateien zurückimportiert.
- 🛡️ **Ausnahmen** — unmarkierte Einträge kommen auf eine dauerhafte Ausnahmeliste und werden bei zukünftigen Scans automatisch abgewählt.
- 👁️ **Watchdog** — optionale tägliche Task, die die Suchrichtlinie erneut anwendet, damit der Anbieter-Update nicht gewinnen kann.
- 📄 **Berichtsexport** — ein vollständiger Scan/Entfernungsbericht wird als Datei exportiert, für Audit oder Support.

- 🌍 **i18n** — GUI in 12 Sprachen lokalisiert, Schlüsselvollständigkeit durch Tests gesichert.
## [0.9.0] - 2026-11-20

- 🔧 Fixed-EXE-Behebungen: Auflösung des Marken-Detect-Moduls und qualifizierte Kern-Imports, damit jeder PyInstaller-Build eigenständig funktioniert.
- 📚 README mit vollständigen Build- und Release-Anleitungen (`build_all.py`, `verify_build.py`, Editionstabelle) erweitert.
- 🏭 Marken-EXE-Builds: 10 Marken-Logos + CI/Release-GitHub-Workflows.

## [0.1.0] - 2026-11-20

- 🎉 Erste Version des AntiVancedCore-Monorepos.
