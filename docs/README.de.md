# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Eine einzige Quelle der Wahrheit für die Anti\<Brand\>Vanced-Familie** — ein gemeinsamer Kern (`antivancedcore/`) plus ein dünner Marken-Wrapper pro Brand unter `brands/`. Entfernt Browser- und Such-Hijack-Vektoren von Anbietern und sperrt den Standardsuchanbieter über Windows-Unternehmensrichtlinien fest.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | **[🇩🇪 Deutsch](README.de.md)** | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Was es leistet

- 🧪 **Erkennt Hijack-Vektoren** — vom Anbieter installierte Browser-Standardwerte, Such-Redirect-Registrierungsschlüssel, Autostart-Einträge, Dienste und Suchanbieter-„Consent"-Marker bei 10 Anbietern aus dem asiatischen Markt (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Entfernt sie mit Backup** — jede Entfernungssitzung schreibt zuerst ein komplettes Backup (Registrierungstasten, Tasks, Dateien); mit einem Klick ist alles wiederhergestellt.
- 🔒 **Sperren den Standardsuchanbieter fest** — wendet eine Windows-Unternehmensrichtlinie (SearchFilter `HKLM`) an, damit der Updater des Anbieters die Suchleiste nicht still zurückerobern kann.
- 👁️ **Optionaler Watchdog** — ein täglicher geplanter Task wendet die Richtlinie erneut an; ein nächtlicher Anbieter-Update kann den Wettrüsten nicht gewinnen.
- 📄 **Berichte & Ausnahmen** — ein vollständiger Audit-Bericht kann exportiert werden; alles, was unmarkiert bleibt, wird zur dauerhaften Ausnahme und wird bei zukünftigen Scans automatisch abgewählt.

## 🚀 Verwendung

Vorkompilierte Binärdateien: [Releases](https://github.com/retvil/antivancedcore/releases).

### GUI (Einzel- oder Mehrmarken)

```
antivancedcore.exe                     # Unified EXE: wähle zur Laufzeit eine der 10 Marken
antivancedcore.exe --list-engines      # eingebundene Marken-Engines auflisten
```

Auch Marken-spezifische EXEs existieren (`baidu-vanced.exe`, …) — siehe [Markentabelle](#-marke) unten.

### CLI (nicht interaktiv, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Editionen

Ein Codebase, zwei Entry Points pro Marke:

- **VANCED** (`main.py`) — die Browser- und Such-Hijack-Vektoren der Marke.
- **EXTENDED** (`main_extended.py`) — alles, was VANCED leistet, plus die gebündelten Produkte der Marke (Mail-Client, Cloud-Speicher, Stores, lokale Verzeichnisse).

## 🧩 Marken

| dir | detect-Modul | Archivierte Fork |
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

Jedes Marken-Verzeichnis enthält seine `<brand>_detect.py`-Engine, eine `BrandConfig` mit allen Marken-Konstanten und die Entry Points `main.py` / `main_extended.py`. Der Kern liest **ausschließlich** aus der `BrandConfig` — die Detect-Engine ist der einzige markenspezifische Code außerhalb davon.

## 🛡️ Sicherheitsmodell

- 💾 **Backup vor Löschung** — Registrierung, geplante Tasks und Dateien werden in einem Backup-Ordner gesichert; **Wiederherstellen** importiert alles zurück.
- 🚫 **Keine Telemetrie** — die App meldet sich nie extern; der einzige Netzwerkaufruf ist die optionale GitHub-Release-Prüfung.
- 🔐 **Administrationsrechte nur für die Richtlinie** — der Scan funktioniert ohne Admin; Registrierung/Richtlinie benötigen Administrator.
- 🏠 **Nur lokal** — der gesamte Zustand liegt unter `%APPDATA%\AntiVancedCore\` (Backups, Ausnahmen, Berichte).

Volles Konzept: [About](ABOUT.md) · Hilfe & Bug-Berichte: [Support](SUPPORT.md)

## ❓ FAQ

**F: Benötige ich Administratorrechte, um es auszuführen?**
A: Nein. Scannen und Exportieren von Berichten funktioniert als normaler Benutzer. Nur das Schreiben der Unternehmensrichtlinie und die Registry-Bereinigung benötigen Administrator. Führe die EXE als Administrator aus, um den vollen Funktionsumfang zu nutzen.

**F: Bringt das nächste Anbieter-Update den Hijack zurück?**
A: Ohne den Watchdog, ja — ein Anbieter-Update kann seine Vektoren neu registrieren. Aktivieren Sie den **Watchdog** (Bereich Wartung), um Ihre Suchrichtlinie täglich erneut anzuwenden; genau dafür ist er da.

**F: Ist mein System geschützt, wenn etwas schiefgeht?**
A: Ja — jede Entfernungssitzung nimmt zuerst ein Backup auf. **Backup wiederherstellen** importiert die Registrierungstasten, geplanten Tasks und Dateien der letzten Sitzung zurück. Den manuellen Wiederherstellungsweg finden Sie unter [Support](SUPPORT.md).

**F: Meldet es sich extern (phone home)?**
A: Nein. Es gibt keine Telemetrie und kein automatisches Update. Die einzige Netzwerkanfrage ist der optionale „neue Version verfügbar"-Check, den Sie ignorieren oder deaktivieren können.

**F: Kann ich eine 11. Marke hinzufügen?**
A: Ja. Fügen Sie ein `brands/<name>/` mit einer `BrandConfig` und einer `<name>_detect.py`-Engine hinzu, registrieren Sie es in `load_all_brands()`, `pyproject.toml` und den Build-Skripten — der Kern bleibt unverändert.

## 📥 Installation

**Vorgefertigte EXE (empfohlen):** Herunterladen von [Releases](https://github.com/retvil/antivancedcore/releases) — `antivancedcore.exe` (alle 10 Marken) oder eine Marken-spezifische `baidu-vanced.exe`, …

**Aus dem Quellcode (Entwickler / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Build aus dem Quellcode

```bash
python build_all.py --clean         # alle 10 Marken -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # nur ausgewählte Marken
python build_all.py --extended      # Entry Punkte der EXTENDED-Edition
python build_all.py --multi         # Unified EXE für alle Marken
python verify_build.py --skip-gui   # Smoke-Test aller EXEs in dist/
python -m pytest tests/ -q          # 22 Tests: i18n-Dokumenten-Paarigkeit + Marken-Verkabelung
```

## 🤝 Mitwirken

- Fehler / Funktionswünsche über [GitHub Issues](https://github.com/retvil/antivancedcore/issues) melden
- Übersetzungen zu `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` und `antivancedcore/translations.py` beitragen
- Neue Marken (eine `BrandConfig` + Detect-Engine) oder neue Scan-Vektoren vorschlagen

## 👤 Autor & Support

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Support & Bug-Berichte:** [Support-Anleitung](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Changelog

[Changelog](../CHANGELOG.md) — jede Version, alle 12 Sprachen.

## 📄 Lizenz

MIT — siehe [LICENSE](../LICENSE).
