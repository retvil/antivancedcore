# 🤝 Support & Feedback

[🇬🇧 English](docs/SUPPORT.md) | [🇷🇺 Русский](SUPPORT.ru.md) | [🇺🇦 Українська](SUPPORT.uk.md) | [🇰🇿 Қазақша](SUPPORT.kk.md) | [🇩🇪 Deutsch](SUPPORT.de.md) | [🇫🇷 Français](SUPPORT.fr.md) | [🇪🇸 Español](SUPPORT.es.md) | [🇵🇱 Polski](SUPPORT.pl.md) | [🇹🇷 Türkçe](SUPPORT.tr.md) | **[🇨🇳 中文](SUPPORT.zh.md)** | [🇯🇵 日本語](SUPPORT.ja.md) | [🇹🇼 繁體中文](SUPPORT.zh-TW.md)

## 📮 How to get help

There is no paid support channel. The maintainer answers issue reports in this repository:

- **Open an issue** on [github.com/retvil/antivancedcore](https://github.com/retvil/antivancedcore/issues) — use the template below.
- **Attach the GUI report** — the "Export report" button produces a complete record of the scan/removal. Include it for any bug report.
- **Attach the log** — see "Where is the log?" below.

No issue will be acted on without at least one of: the exported report, or the log excerpt. Both are in the template.

## 📝 Bug-report template (paste into your issue)

```
--- APP ---
antivancedcore version:      (menu About / release)
Windows version:            (Settings > System > About)
Admin rights during run:    yes / no

--- WHAT HAPPENED ---
Steps to reproduce:
1. 
2. 

What you expected:
What actually happened:

--- EVIDENCE ---
Exported report attached:   yes / no   (Export report button)
Log excerpt attached:       yes / no
Error text (verbatim):      "..."
```

## 🛟 "Did I break my system?" — restore guide

The app is designed to be **fully reversible** for everything it removes.

1. **Open the app** — any edition, any brand.
2. Click **Restore backup** (in the Maintenance section).
3. Confirm — the app re-imports the last backup session: registry keys, scheduled tasks, and files are restored exactly as they were.

If the GUI is unusable, restore manually from the backup folder:

```
%APPDATA%\AntiVancedCore\backup\<session>\
```

Each session contains an `.reg` import, a task-restore script, and the original files. Run them in order.

**What is NOT reversible:** items you explicitly confirmed for permanent deletion in the consent dialog (cloud-disk user files, IME history, cookies, antivirus exclusions). Those are gone by design — the confirmation exists so you know which category you're in.

## ❓ FAQ

**Does the app phone home?**
No. No telemetry, no auto-update downloads. The only network request is the optional "new version available" check you can turn off; everything else is local.

**Why do some actions fail without admin?**
Scanning, reporting, and the exclusion list work as a normal user. Registry clean-up and the enterprise search policy write to `HKLM`, which requires administrator. Run the EXE as admin for the full feature set.

**Will the vendor's next update bring the hijack back?**
Without the watchdog, yes — a vendor update can re-register its vectors. Enable **Watchdog** (Maintenance section) to re-apply your search policy daily; that's what it's for.

**Can I use it on Windows 10?**
Yes, Windows 10 and 11 are supported. The enterprise-policy mechanism is the same on both.

**My language is missing from the picker.**
The GUI ships 12 languages. If yours isn't there, open an issue with a sample of your preferred strings and it will be added.

**Is this a virus-removal tool?**
No. It removes *hijack vectors* (browser defaults, search redirects, policy locks). It does not scan for or remove malware. For that use a dedicated AV/EDR.

## 🗂️ Where is the log / report?

- **Exported report** — choose a save path when you click "Export report"; it's a plain-text record of the session.
- **App log** — `%APPDATA%\AntiVancedCore\log.txt` (rotated).
- **Backups** — `%APPDATA%\AntiVancedCore\backup\`.

## ⚖️ Legal note

This tool modifies system policies on your own machine at your request. Enterprise-policy writes are standard Windows administration. Use on machines you own or administer. The archived per-brand forks (see the [README](../../README.md) table) are preserved for history; all active development and support happen here.