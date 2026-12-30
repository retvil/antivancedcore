# ℹ️ About AntiVancedCore

[🇬🇧 English](docs/ABOUT.md) | [🇷🇺 Русский](ABOUT.ru.md) | [🇺🇦 Українська](ABOUT.uk.md) | [🇰🇿 Қазақша](ABOUT.kk.md) | [🇩🇪 Deutsch](ABOUT.de.md) | [🇫🇷 Français](ABOUT.fr.md) | [🇪🇸 Español](ABOUT.es.md) | [🇯🇵 日本語](ABOUT.ja.md) | [🇵🇱 Polski](ABOUT.pl.md) | [🇹🇷 Türkçe](ABOUT.tr.md) | **[🇨🇳 中文](ABOUT.zh.md)** | [🇹🇼 繁體中文](ABOUT.zh-TW.md)

## What is "Vanced" in this context

"Vanced" here means *un-vancing* a vendor's defaults back to your choice. Ten Asian-market software vendors (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group) install or upgrade their browsers, search toolbars, and "search redirect" components that:

- rewrite your **default search engine** to their own,
- register **browser-default and Start-menu hijack vectors**,
- install **scheduled tasks & services** that re-apply the hijack after reboots,
- leave **consent markers & local data dirs** that keep the hijack alive across updates.

AntiVancedCore finds all of that, removes it cleanly, and **hard-locks** the default search engine with a Windows enterprise policy so the vendor's next update can't silently win it back.

## Why 10 brands in one repo

Originally this project was **10 separate GitHub forks** (one per brand), each a copy-paste of the same core with brand constants swapped. That meant 10× the maintenance for one codebase and 10× the bug surface. In November 2026 all forks were archived and development moved here, into a single monorepo:

- `antivancedcore/` — the brand-agnostic core: engines, policies, backup, exclusions, restore, updater, watchdog, product-detection, profiles, reporting, CLI, GUI, and 12-language translations — all driven by a `BrandConfig`.
- `brands/<name>/` — one thin wrapper per brand: its detect engine + `BrandConfig` constants + the two entry points (VANCED / EXTENDED).
- `tools/` — consistency checkers that prove the core↔detect contract holds for every brand on every change.

One codebase, two editions (VANCED / EXTENDED), ten brands, twelve languages — and a single unified multi-brand EXE you can carry in your pocket.

## Design principles

| Principle | What it means in practice |
|---|---|
| **Local-only** | No telemetry, no auto-update downloads, no data leaving your machine. The only network call is the optional GitHub release check you trigger yourself. |
| **Backup before delete** | Every removal session first snapshots the registry keys, scheduled tasks, and files it is about to touch. One click restores all of it. |
| **Admin rights only for policy** | Scan & report run as a normal user. Only the enterprise-policy write and the registry clean-up need administrator. |
| **Exclusions, not force** | Anything you uncheck in the selection dialog becomes a persistent exclusion — future scans respect it automatically instead of nagging. |
| **Watchdog, optional** | A daily scheduled task that re-applies your search policy is opt-in. No hidden tasks are left behind if you turn it off. |
| **Consent-first for personal data** | Items that carry user data (cloud-disk files, IME history, cookies, AV exclusions) always get an explicit "delete permanently?" confirmation before anything is removed. |

## How it works under the hood

1. **Detect** — the brand's `<brand>_detect.py` engine walks its known vectors (registry keys, `HKLM/HKCU` startup & Run entries, scheduled tasks, services, Appx packages, DNS overrides, consent prefixes) and emits a list of findings.
2. **Backup** — `backup.py` snapshots everything the selected findings reference into `%APPDATA%\AntiVancedCore\backup\<session>\`.
3. **Remove** — findings are deleted; anything the user unchecked joins the exclusion list instead.
4. **Policy** — `policies.py` writes the `HKLM` enterprise search-filter policy for the chosen engine; the optional watchdog re-applies it daily.
5. **Report** — a full, exportable record of what was found, what was removed, and what was skipped — your audit trail.

## Where your data lives

All local state (backups, exclusions, reports, the last backup session for restore) lives under:

```
%APPDATA%\AntiVancedCore\
```

No registry, no network, no cloud. Delete that folder and the app is back to factory state.