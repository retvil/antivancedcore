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

## 📖 Verwendung

Vorkompilierte Binärdateien: [Releases](https://github.com/retvil/antivancedcore/releases).

### GUI (Einzel- oder Mehrmarken)

```
antivancedcore.exe                     # Unified EXE: wähle zur Laufzeit eine der 10 Marken
antivancedcore.exe --list-engines      # eingebundene Marken-Engines auflisten
```

Auch Marken-spezifische EXEs existieren (`baidu-vanced.exe`, …) — siehe [Markentabelle](#-brands) unten.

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

## 💻 Build aus dem Quellcode

```bash
pip install -e ".[dev]"
python build_all.py --clean         # alle 10 Marken -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # nur ausgewählte Marken
python build_all.py --extended       # Entry Punkte der EXTENDED-Edition
python build_all.py --multi         # Unified EXE für alle Marken
python verify_build.py --skip-gui   # Smoke-Test aller EXEs in dist/
python -m pytest tests/ -q          # 16 Tests: i18n-Paarigkeit + Marken-Verkabelung
```

## 📊 Changelog · 🤝 Support

- [Changelog](../CHANGELOG.md) — jede Version, alle 12 Sprachen.
- [Support](SUPPORT.md) — Vorlage für Bug-Berichte, „Habe ich mein System kaputt gemacht?"-Anleitung.
- [About](ABOUT.md) — was das ist und warum 10 Forks zu einem Repo wurden.

## 📝 Lizenz

MIT — siehe [LICENSE](../LICENSE).
