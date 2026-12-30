---
name: anti-vanced-suite
description: Shared structure and conventions for the 10 Anti<Brand>Vanced fork repos under D:\Project (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, TencentVideo, VKGroup) plus the local AntiYandexVanced reference. Use when changing code, docs, builds, or releases across these forks.
---

# Anti-Vanced Suite

One codebase pattern, 10 GitHub forks + 1 local reference. Each repo removes a
brand's browser/search hijack vectors and hard-locks the default search engine
via Windows enterprise policies. All share the same module layout and version
(1.3.0 as of 2026-11-05).

## Repo map

| Local dir (D:\Project\…) | GitHub | detect module | exe names |
|---|---|---|---|
| AntiBaiduVanced | retvil/AntiBaiduVanced | `baidu_detect` | AntiBaiduVanced / AntiBaiduExtended |
| AntiSogouVanced | retvil/AntiSogouVanced | `sogou_detect` | AntiSogouVanced / AntiSogouExtended |
| Anti2345Vanced | retvil/Anti2345Vanced | `ant2345_detect` | Anti2345Vanced / Anti2345Extended |
| AntiUCWebVanced | retvil/AntiUCWebVanced | `ucweb_detect` | AntiUCVanced / AntiUCExtended |
| AntiNaverVanced | retvil/AntiNaverVanced | `naver_detect` | AntiNaverVanced / AntiNaverExtended |
| AntiKakaoVanced | retvil/AntiKakaoVanced | `kakao_detect` | AntiKakaoVanced / AntiKakaoExtended |
| AntiQQVanced | retvil/AntiQQVanced | `qq_detect` | AntiQQVanced / AntiQQExtended |
| AntiWeChatVanced | retvil/AntiWeChatVanced | `wechat_detect` | AntiWeChatVanced / AntiWeChatExtended |
| AntiTencentVideoVanced | retvil/AntiTencentVideoVanced | `tencent_detect` (alias TENCENT_PATHS) | AntiTencentVanced / AntiTencentExtended |
| AntiVKGroupVanced | retvil/AntiVKGroupVanced | `mailru_detect` | AntiVKGroupVanced / AntiVKGroupExtended |
| AntiYandexVanced (no remote) | — | `yandex_detect` | local reference only |

## Module layout (every fork)

- `main.py` / `main_extended.py` — entry points (VANCED / EXTENDED profile).
  With CLI flags → `cli.main()` (non-interactive); without → GUI.
- `app.py` — shared GUI + logic (buttons, scan, selection dialog, policy,
  restore/watchdog/export actions, update check, single dropdown for language).
- `<brand>_detect.py` — brand scan/removal (the ONLY brand-specific module
  besides constants in app.py: `BRAND_PATHS = <detect>.<BRAND>_PATHS`,
  kill-list, consent prefixes).
- `products_detect.py` — Store apps + local data dirs (Extended edition).
- `policies.py` / `engines.py` — 10 search engines, HKLM + Firefox policies.
- `backup.py` — per-session backup session under %APPDATA%\<App>\backup\
  (.reg, task XML, files). `restore.py` replays the last session.
- `watchdog.py` — daily schtasks task re-applying the engine policy
  (task name `\Anti<Brand>\PolicyWatch`).
- `report.py` — JSON/HTML export to %APPDATA%\<App>\reports\.
- `updater.py` — GitHub releases/latest check (urllib, no deps).
- `cli.py` — argparse wrapper (`--scan-only`, `--apply --yes`,
  `--apply-policy ENGINE`, `--restore`, `--install-watchdog ENGINE`,
  `--remove-watchdog`, `--report`, `--html-report`, `--list-engines`).
- `translations.py` — 10 languages (en ru uk kk de fr es pl tr zh);
  `tests/test_i18n.py` enforces key parity.
- `profiles.py` — VANCED vs EXTENDED scan-step sets.
- `docs/` — localized README.*.md + CHANGELOG.*.md + screenshot.png +
  lang_icons/. Root has README.md + CHANGELOG.md (en).
- `.github/workflows/ci.yml` (pytest + i18n) and `release.yml`
  (tag v* → build all *.spec → upload dist/*.exe).

## Conventions (keep these when editing)

- Shared code is intentionally brand-agnostic: use `BRAND_PATHS`,
  `profiles.PRODUCT_NAMES[PROFILE]`, `GITHUB_URL`, `APP_VERSION`,
  `APP_AUTHOR` — never hardcode "Baidu" in shared modules.
- `app.py` brand constants live at the top: `BRAND_PATHS`, kill-list,
  `baidu`/brand function names (in forks they may still read `*_brand_*`).
- i18n: any new UI string → add the key to ALL 10 languages in
  translations.py (test_i18n fails otherwise).
- Builds: two `.spec` files per repo (Vanced + Extended); PyInstaller
  onefile + `--hidden-import=psutil --collect-all ttkbootstrap
  --icon=logo.ico --add-data "logo.ico;."`. Building 2+ in parallel can OOM —
  run sequentially.
- Releases: tag `vX.Y.Z` on main; release.yml auto-publishes, OR
  `gh release create` + upload `dist\*.exe` (2 assets per release:
  `<Name>Vanced.exe` + `<Name>Extended.exe`). Keep exactly 2 assets.
- Language UI: single Combobox dropdown only (the flag-icon strip and
  FLAG_LINE were removed in a "ui: single language dropdown" commit).
- Crypto addresses in README "Author & support" are NOT translated;
  original-idea credit stays on TheCawa/AntiYandex in that section only.
- Git: plain `git` works; some forks have no remote (Yandex). Use
  `python -X utf8` to avoid cp1251 console mojibake.

## When making changes

1. Change the pattern in AntiBaiduVanced first, run
   `python -m pytest tests/ -q` (43 passed; VKGroup has 45).
2. Replicate to the 9 forks — prefer the helper scripts in
   `D:\Project\_tools\` (replicate_features.py, fix_brand_consts.py,
   fix_brand_paths.py, add_i18n_keys.py) or copy the brand-agnostic modules
   and re-apply brand constants (`_detect` module name, `<BRAND>_PATHS`,
   kill names, watchdog task name, APPDATA dir, repo URL).
3. `python -m compileall -q` + pytest per fork; commit + push per repo.
4. Bump version → update app.py APP_VERSION, README badges, CHANGELOG top
   section; rebuild EXEs sequentially; `gh release` with exactly 2 assets.

## Known gotchas

- `import 2345_detect` is illegal Python — module is `ant2345_detect`.
- TencentVideo detect module is `tencent_detect` (not tencentvideo_detect);
  its path tuple is `TENCENT_PATHS`.
- VKGroup detect module is `mailru_detect` (Mail.ru), paths `MAILRU_PATHS`.
- PyInstaller onefile: the bootloader process has MainWindowHandle=0; the real
  GUI window belongs to the child process (use Get-CimInstance
  Win32_Process ParentProcessId for smoke tests).
- `git status` in some forks shows untracked `*.spec` — commit them
  (`git add -f *.spec`).
