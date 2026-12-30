# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Single source of truth for the Anti\<Brand\>Vanced family** — one shared core (`antivancedcore/`) plus one thin per-brand wrapper under `brands/`. Removes a vendor's browser/search hijack vectors and hard-locks the default search engine via Windows enterprise policies.

**[🇬🇧 English](README.md)** | [🇷🇺 Русский](docs/README.ru.md) | [🇺🇦 Українська](docs/README.uk.md) | [🇰🇿 Қазақша](docs/README.kk.md) | [🇩🇪 Deutsch](docs/README.de.md) | [🇫🇷 Français](docs/README.fr.md) | [🇪🇸 Español](docs/README.es.md) | [🇯🇵 日本語](docs/README.ja.md) | [🇵🇱 Polski](docs/README.pl.md) | [🇹🇷 Türkçe](docs/README.tr.md) | [🇨🇳 中文](docs/README.zh.md) | [🇹🇼 繁體中文](docs/README.zh-TW.md)

## ✨ What it does

- 🧪 **Detects hijack vectors** — vendor-installed browser defaults, search-redirect registry keys, startup tasks, services, and search-engine "consent" markers across 10 Asian-market vendors (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Removes them with a backup** — every removal session first writes a full backup (registry keys, tasks, files); one click restores it.
- 🔒 **Hard-locks your default search engine** — applies a Windows enterprise policy (`HKLM` SearchFilter) so a vendor's updater can't silently take the search box back.
- 👁️ **Optional watchdog** — a daily scheduled task re-applies the policy; a vendor's nightly update can't win the arms race.
- 📄 **Reports & exclusions** — export a full audit report; anything you leave unchecked becomes a persistent exclusion, auto-deselected on future scans.

## 🚀 How to Use

Prebuilt binaries: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (single-brand or multi-brand)

```
antivancedcore.exe                     # unified EXE: pick any of the 10 brands at runtime
antivancedcore.exe --list-engines      # list bundled brand engines
```

Per-brand EXEs (`baidu-vanced.exe`, …) also exist — see the [Brand table](#-brands) below.

### CLI (non-interactive, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Editions

One codebase, two entry points per brand:

- **VANCED** (`main.py`) — the brand's browser and search hijack vectors.
- **EXTENDED** (`main_extended.py`) — everything VANCED does, plus the brand's bundled products (mail clients, cloud drives, stores, local data dirs).

## 🧩 Brands

| dir | detect module | Archived fork |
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

Each brand directory holds its `<brand>_detect.py` engine, a `BrandConfig` with all brand constants, and the `main.py` / `main_extended.py` entry points. The core reads **only** from the `BrandConfig` — the detect engine is the sole brand-specific code outside it.

## 🛡️ Safety model

- 💾 **Backup before delete** — registry, scheduled tasks and files are snapshotted into a backup folder; **Restore** re-imports everything.
- 🚫 **No telemetry** — the app never phones home; the only network call is the optional GitHub release check.
- 🔐 **Admin rights only for policy** — scan works without admin; registry/policy actions need administrator.
- 🏠 **Local-only** — all state lives under `%APPDATA%\AntiVancedCore\` (backups, exclusions, reports).

Full philosophy: [About](docs/ABOUT.md) · Help & bug reports: [Support](docs/SUPPORT.md)

## ❓ FAQ

**Q: Do I need administrator rights to run it?**
A: No. Scanning and exporting reports work as a normal user. Only the enterprise-policy write and the registry clean-up need administrator. Run the EXE as admin for the full feature set.

**Q: Will the vendor's next update bring the hijack back?**
A: Without the watchdog, yes — a vendor update can re-register its vectors. Enable **Watchdog** (Maintenance section) to re-apply your search policy daily; that's what it's for.

**Q: Is my system protected if something goes wrong?**
A: Yes — every removal session takes a backup first. **Restore backup** re-imports the last session's registry keys, scheduled tasks and files. See [Support](docs/SUPPORT.md) for the manual-restore path.

**Q: Does it phone home?**
A: No. There is no telemetry and no auto-update. The only network request is the optional "new version available" check, which you can ignore or disable.

**Q: Can I add an 11th brand?**
A: Yes. Add a `brands/<name>/` with a `BrandConfig` and a `<name>_detect.py` engine, register it in `load_all_brands()`, `pyproject.toml` and the build scripts — the core is unchanged.

## 📥 Install

**Prebuilt EXE (recommended):** download from [releases](https://github.com/retvil/antivancedcore/releases) — `antivancedcore.exe` (all 10 brands) or a per-brand `baidu-vanced.exe`, …

**From source (developers / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Build from source

```bash
python build_all.py --clean         # all 10 brands -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # selected brands only
python build_all.py --extended      # EXTENDED edition entry points
python build_all.py --multi         # unified multi-brand EXE
python verify_build.py --skip-gui   # smoke-test every EXE in dist/
python -m pytest tests/ -q          # 22 tests: i18n docs parity + brand wiring
```

## 🤝 Contributing

- Report bugs / feature requests via [GitHub Issues](https://github.com/retvil/antivancedcore/issues)
- Contribute translations to `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` and `antivancedcore/translations.py`
- Suggest new brands (a `BrandConfig` + detect engine) or new scan vectors

## 👤 Author & support

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Support & bug reports:** [Support guide](docs/SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Changelog

[Changelog](CHANGELOG.md) — every release, all 12 languages.

## 📄 License

MIT — see [LICENSE](LICENSE).
