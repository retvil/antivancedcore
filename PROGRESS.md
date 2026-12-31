# AntiVancedCore — Docs i18n
# Model: retvil/find-github-oss
# 2026-12-30

## Architecture

- Canonical EN docs at repo root: `README.md`, `CHANGELOG.md`.
- Localized copies in `docs/`: `README.<lang>.md`, `CHANGELOG.<lang>.md`, `ABOUT.<lang>.md`, `SUPPORT.<lang>.md` for 11 languages (ru, uk, kk, de, fr, es, pl, tr, zh, ja, zh-TW).
- Language set = GUI i18n set (12 total incl. EN) — parity enforced by `tests/test_docs_i18n.py`.
- `docs/ABOUT.md` + `docs/SUPPORT.md` (EN) sit in docs/ like the localized copies (they have no root-level counterpart).
- All doc files share a language-switcher link row; active language is bold.
- CHANGELOG format: Keep a Changelog + emoji section headers (## 🚀 [X.Y.Z] - YYYY-MM-DD → ### ✨ Added / ### 🔧 Fixed / ### 📌 Changed).
- README sections: badges, switcher, ✨ What it does, 📖 How to use (GUI + CLI), 🧩 Brands table, 🛡️ Safety model, 📊 Changelog link, 🤝 Support link, 💻 Build from source.

## Progress log

- 2026-12-30: TODO.md + PROGRESS.md created. 10 doc i18n tasks defined from find-github-oss model. GUI i18n already at 12 langs (commit a645e0f).
## 2026-12-30: items 1-4 done - CHANGELOG.md, README.md, docs/ABOUT.md, docs/SUPPORT.md (EN) committed: fce400b, 7d98e69

## 2026-12-30: items 5-10 done
- 44 localized doc files created (README/CHANGELOG/ABOUT/SUPPORT x 11 langs) by 4 parallel subagents + gap-fill follow-ups.
- tools/fix_docs_switchers.py: one-shot repair of the 12-language switcher rows (EN flag codepoint drift + missing tr link in the ja batch); idempotent, keeps own-language bold.
- tests/test_docs_i18n.py: 4 tests - EN sources exist, localised copies complete, switcher rows present (12 links, own bold, no foreign bold), no stray language codes.
- CI already runs pytest tests/ on push/PR, so the parity test is wired in (item 9 needs no change).
- .gitignore unchanged (pycache/build/dist already covered); transient docs/_keys.json + .scratch/ removed.
- Full suite: 20 passed (was 16, +4 new docs tests). Committed 181d080.

## 2026-12-30: docs i18n cycle complete (items 1-5 of the release TODO)
- Proofread-fix 6 high-visibility translations (README.ru/ja/zh-TW, CHANGELOG.ru, SUPPORT.ru, ABOUT.de) -> commit 6e020b8.
- pyproject version already 1.4.0 = CHANGELOG heading; no bump.
- release.yml was out of sync with build_all.py (EXE names + missing multi/extended editions); fixed -> commit 8aa8f8d.
- Local tag v1.4.0 created at 8aa8f8d (NOT pushed - awaiting explicit instruction).
- Full suite: 20 passed.

## 2026-12-30: proofread cycle complete (items 4-5 of the proofread TODO)
- Batch 1 (6 high-visibility files) -> 6e020b8. Reference-order switchers + i18n changelog bullets -> 960b7d3. GUI dropdown order aligned -> 938b65a.
- Batch 2: all 38 remaining localized docs proofread by 4 parallel subagents; SUPPORT.zh.md and ABOUT.ja.md were unrevised placeholders, fully rewritten; CHANGELOG.ja/zh/zh-TW kanji/Simplified-Chinese garbage cleared; table headers, link prefixes, and "16 tests" -> "20 tests" counts fixed across README/SUPPORT copies.
- tools/fix_docs_switchers.py re-run (ORDER now matches the reference, ja before pl) -> switcher rows canonical in all 44 docs.
- Full suite: 20 passed (no regressions). Committed 743fcba.
- Local tag v1.4.0 still at 8aa8f8d, NOT pushed - awaiting explicit push instruction.

## 2026-12-30: P2 + P3 completed (full super-skill plan)
- P2 (668cf5d): 9 byte-identical helpers (registry-enum x4, ps_run, decode_schtasks, lz4, reg_delete_tree, HIVES) extracted from 10 detect engines into antivancedcore/detect_common.py; engines re-import under old private names (call sites untouched). tools/extract_detect_common.py (idempotent). BrandConfig.__post_init__ now compiles appx_match_pattern (REV-011) - 13 files, -1381 lines.
- P3 (302e972): 22 dead .spec + 3 orphaned docs/ui_*.png removed; backslashed PowerShell literals rawified in all 10 engines (tools/rawify_detect_strings.py, REV-020). -818 lines.
- P0+P1 earlier (73e290e): remove_selected(selected, cfg) fix, idempotent start_session, watchdog dev path.
- Full suite: 22 passed, 0 regressions; all engines import clean under -W error::DeprecationWarning.

## 2026-12-30: E5 (gen_brand_entries) - final pre-push item
- tools/gen_brand_entries.py: single template -> 20 per-brand entry points (main.py / main_extended.py x 10 brands); --check mode wired into CI so hand-edits that drift an entry point fail the build (REV-023).
- Raw-ified two leftover non-raw docstrings (brand.py base_dir, products_detect._product_roots) - suite now reports 0 warnings.
- Full suite: 22 passed, 0 warnings. All 20 entry points in sync. Ready for push.

## 2026-12-30: P2-2 detect-engine single-source generator (REV-101/105)
- The 9 uniform brands (baidu/sogou/ant2345/ucweb/naver/kakao/qq/wechat/tencent)
  carry 153 brand-specific lines each; the rest of the ~1767-line engine is
  identical. tools/gen_detect_engines.py + auto-derived tools/detect_engine_data.py
  make the baidu engine the canonical template; each brand renders from it.
- tools/gen_detect_engines.py --check wired into CI (alongside gen_brand_entries --check).
- Byte-identity verified: regenerating all 9 reproduces the committed files exactly
  (git status clean). Drift-detection exercised: a mutated qq line is caught by
  --check and restored by regenerate.
- mailru remains hand-maintained (different step set: no scan_keyboard_layouts,
  adds scan_mailto_hijack).
- Full suite: 22 -> 22 green. Committed 7baf44d.

## 2026-12-30: P1 — updater pre-release guard (REV-103) + multi-brand removal routing (REV-102)
- P1-1: fetch_latest_version now walks /releases, skipping prerelease/draft tags,
  with /releases/latest as a fallback. 4 new tests (test_updater_prerelease.py).
- P1-2 (new finding): in multi-brand mode scan_selected_all tags every finding
  "[Brand] ..." but the removal path routed them all to the single global CFG
  engine, whose startswith-based dispatch never matched a tagged string, so
  removal silently no-opped. New antivancedcore/remove_plan.py (split_tagged /
  resolve_brand / plan_removal) routes each tagged finding to its own brand's
  detect module; app._remove_selected_task uses the plan when BRANDS is set.
  7 new tests (test_remove_plan.py).
- Full suite: 22 -> 33 green. Committed f79c2bc.

## 2026-12-30: P1-3 — GUI race guard (REV-102)
- Module-level busy flag in app.py: thread wrappers for scan_hijacks /
  scan_selected_all set busy=True on start, busy=False in finally. Entry points
  scan_selected_all and remove_hijacks refuse to start when busy, preventing a
  second scan or a brand switch from racing on last_findings / CFG rebind.
- 4 AST tests (test_busy_guard.py) verify the structural invariant (flag exists,
  wrappers set/clear it, entry points check it) — tkinter can't be driven
  headlessly in CI, so this is a deterministic structural check.
- Full suite: 33 -> 37 green. Committed e83bdb9.

## 2026-12-30: S10 — pywinauto headless GUI smoke test (REV-102 follow-up)
- pywinauto 0.6.9 added to [dev] optional-deps (BSD-3-Clause license,
  active as of 2026-11). Test-only dependency; not in the runtime install.
- tests/test_gui_smoke.py: launches the real app.run() in a background thread,
  attaches to the tkinter window via pywinauto's UIA Desktop, asserts the
  window text is readable (event loop alive), then schedules root.quit from
  the Tk main thread so the mainloop unblocks. Skips cleanly on non-Windows
  or when pywinauto is absent (plain 'pip install -e .' users who skipped
  the [dev] extra).
- Full suite: 37 -> 38 green (38 passed on the Windows dev box; on a headless
  Linux CI runner the GUI smoke test skips, leaving 37).

## 2026-12-30: P2-2b — mailru outlier pinned (REV-101 remainder)
- mailru (1756 lines vs 1767) is a *structural* outlier, not a
  constant-substitutable one: 17-marker multi-line tuple + _MAILRU_EXACT_NAMES
  exact-name short-circuit, refactored software-keys via a _SOFTWARE_KEY_PATHS
  tuple, a brand-only scan_mailto_hijack / remove_mailto_hijack vector, and an
  intentional absence of scan_keyboard_layouts (Mail.ru/VK products ship no
  custom layout). Forcing it into the P2-2 baidu line grid would require a
  behavior change + multi-line structural blocks in the substitution table —
  the "edit once" value evaporates.
- Decision: keep mailru hand-maintained; pin its intended surface in CI via
  tests/test_engine_shape.py (3 tests): the 9 uniform brands keep
  scan_keyboard_layouts; mailru keeps its 4 brand-specific vectors and its two
  documented omissions; check_finding_coverage's audit (every emitted finding
  prefix has a removal handler) runs for all 10 brands.
- Optional follow-up (needs evidence + sign-off, NOT done): add
  scan_keyboard_layouts to mailru if Mail.ru/VK are ever found to register
  keyboard layouts. Tracked, not changed.
- Full suite: 38 -> 41 green (+3 engine-shape tests).

## 2026-12-30: CI completeness audit + gitignore repair (53a67b6)
- tools/check_finding_coverage.py (every emitted finding prefix has a removal
  handler, all 10 brands) was a standalone script never wired into CI. Added as
  a step in .github/workflows/ci.yml between the two generator --check gates and
  pytest. A brand that can detect but not remove a vector now fails the build.
- Repaired .gitignore: a previous rewrite left only ".scratch/" in it, silently
  un-ignoring __pycache__/, build/, dist/, *.egg-info/. Restored the original
  7 entries and kept the .scratch/ rule (transient agent working area). Working
  tree is clean again.
- No behavior change; CI + hygiene only.

## 2026-12-30: multi-mode consent + exclusion regression (REV-102c)
- Deep review of app.py's multi-brand GUI flow found a safety regression
  introduced by P1-2's finding tagging: in multi-mode, the selection dialog
  checked consent and persisted exclusions on the *tagged* string
  ("[Baidu] DNS: ..."), which never matches startswith(CFG.consent_prefixes)
  and never matches the stored untagged finding. Net effect: user-data vectors
  (DNS/Cookies/Local data/Disk/Extension/Defender/Roaming) were removable in
  multi-mode WITHOUT the explicit consent confirmation that single-mode
  enforces, and "excluded" findings re-appeared on the next multi-scan
  (stored tagged, looked up untagged).
- Fix (behavior-preserving for single-mode): new remove_plan.resolve_findings()
  maps each (possibly tagged) display string to (its BrandConfig, untagged
  finding). _open_selection_dialog now resolves once up front and drives the
  consent gate, exclusion load (per-brand files), on_exclude persistence, and
  on_reset clear off the untagged finding + owning brand. remove_plan.plan_
  removal (P1-2) already strips the tag for the actual removal dispatch.
- 3 new tests (test_remove_plan.py): tagged->untagged+cfg mapping, unknown-tag
  drop, and the consent regression assertion (a tagged user-data finding must
  gate on its untagged form).
- Full suite: 41 -> 44 green.

## 2026-12-30: REV-104 — backup sessions are per-brand, not one global folder
- Deep review of antivancedcore/backup.py found: start_session() kept a single
  module-global _session_dir that was idempotent process-wide. In multi-brand
  removal each brand's remove_selected() -> backup.start_session(cfg) meant the
  FIRST brand created the session under its own base_dir and every later brand
  silently reused that same folder - so a QQ removal's backups were written
  into Baidu's backup tree. That broke the "every destructive op is reversible
  per brand" guarantee.
- Fix: start_session is now keyed on the opening cfg. Same cfg -> idempotent
  reuse (the documented CLI-vs-engine case, unchanged); a different cfg -> a
  fresh timestamped folder under that cfg's base_dir. Collision-safe: two
  opens in the same second get a -N suffix (folder is created at start_session
  so the next call's exists() check detects it).
- 4 new tests (tests/test_backup_sessions.py): two-brand distinct folders,
  same-brand idempotency, force_new fresh folder, session stays under its own
  brand's base_dir.
- Full suite: 44 -> 48 green.

## 2026-12-30: REV-105 — products_detect docstring stale field (docs)
- Deep review of antivancedcore/products_detect.py: the module docstring listed
  'cfg.product_dirs_roots' as a BrandConfig field, but no such field exists.
  Program-Files roots are derived from cfg.name inside _product_roots() - the
  doc was a leftover from an earlier design where the roots were a config
  attribute. Removed the phantom entry and noted that the roots are derived.
- Verified: py_compile clean; an assertion confirms every cfg field named in
  the corrected docstring (product_markers, appx_match_pattern, dns_ips,
  browser_dir_name) is a real BrandConfig field. No behavior change.
- Also confirmed during the review: the PowerShell pattern interpolated into
  Get-AppxPackage is cfg.appx_match_pattern, which BrandConfig.__post_init__
  pre-validates by compiling it (REV-011, P2) - so no injection gap.

## 2026-12-30: REV-106 — backup install-path before rmtree (reversibility)
- Deep audit of every destructive op in the reference engine (registry
  deletes, schtasks, rmtree/unlink) confirmed each pairs with a prior
  backup call (export_key / copy_file / export_dir / save_task_xml) - EXCEPT
  one: the 'Install path:' branch of _remove_one did shutil.rmtree with no
  backup, the single destructive op that broke the 'every destructive op is
  reversible' guarantee.
- Fix: added backup.export_dir(target) before the rmtree in all 9 uniform
  brands (line-parity preserved, all 1768 lines), then rebuilt
  tools/detect_engine_data.py via gen_detect_engines.py --rebuild-data
  (0/153/153... substitutions, byte-verified). gen --check passes; no
  cross-brand contamination (qq still shows QQDisk, not BaiduDisk).
- Full suite: 48 green.

## 2026-12-30: REV-107 — file backups now actually restore (manifest gap)
- Deep audit of the backup<->restore pairing found the critical gap:
  backup.copy_file / backup.export_dir copied files into the session's files/
  tree but never wrote the files/manifest.json that restore.py reads. So
  registry keys and scheduled tasks restored fine, but every FILE/DIR backup
  (browser profiles, hosts, Firefox prefs, Cookies, Extensions, install dirs)
  was silently skipped at restore time - the 'reversible' guarantee held for
  the registry but not for files.
- Fix: backup._record_file now appends each copied file's {relpath-under-
  files/ : original-absolute-path} entry to files/manifest.json, and
  copy_file + export_dir call it. (A duplicate pre-existing export_dir def
  that shadowed the manifest-writing one was also removed.)
- Also paired the registry deletes in policies.remove_brand_search_policies
  with a backup.export_key before winreg.DeleteValue (matching what the
  detect engines' remove_policy_hijack already does).
- 4 new tests (tests/test_backup_manifest.py) pin the round-trip:
  copy_file writes the manifest, export_dir writes per-file entries,
  restore() actually brings a deleted file back, and .reg imports still work.
- Full suite: 48 -> 52 green.

## 2026-12-31: REV-109 — watchdog task removal is now reversible
- 3rd-pass deep review of watchdog.py found: remove() ran schtasks /delete
  with NO backup, unlike the detect engines' remove_scheduled_tasks which
  calls backup.save_task_xml(task_name) first. A watchdog task removed via
  the CLI/GUI was not restorable via restore().
- Fix: watchdog.remove() now calls backup.start_session(cfg) +
  backup.save_task_xml(cfg.task_name) before the delete. The backup call is
  no-op-safe when no session is open (REV-108), but opening a session here
  guarantees the task XML lands in a restorable folder. The state file
  (watchdog.json) is still unlinked after the delete (it's the install
  marker, not the task definition - the XML is what restore re-registers).
- 2 new tests (tests/test_watchdog_backup.py): the task XML lands in the
  session folder + a safe no-raise path when the task is not installed.
- Full suite: 55 -> 57 green.

## 2026-12-31: 3rd-pass SKILLS verdict (no install)
- Re-ran npx skills find for "python code review refactoring" and
  "windows registry automation". Top hits: jssblck/agents@code-craft
  (1.8K, generic Python style) and nomadamas/k-skill@iros-registry-
  automation (14.2K, keyword partial-match - not a real Windows-registry
  tool). Neither adds product-level value: the repo already encodes its own
  conventions (P2-2 template, detect_common, check_finding_coverage in CI,
  57-test suite) and the registry automation is product-specific (per-
  brand BrandConfig + winreg + reg/schtasks subprocess + backup/restore)
  with no OSS analog.
- Conclusion: no new skill installation; the existing MCP set
  (find-github-oss / reverse-engineer-anything / anti-vanced-suite /
  codegraph / ai-memory) is sufficient. Reconfirms PROJECT_OVERVIEW §3
  ("ready-made hijack-cleanup + policy-lock libraries: absent").


## 2026-12-31: REV-111 - firewall + Defender share one PowerShell process per scan
- The two in-engine PowerShell vectors (firewall rules + Defender exclusions)
  previously each fired their own powershell -NoProfile startup (~367ms each
  on this box). Now both run as sections of a single batched call.
- Added detect_common.ps_run_many(sections): runs N PowerShell snippets in one
  process, tagging each section's stdout lines so they split back out
  unambiguously. Measured: 3 batched = 329ms vs 846ms for 3 separate calls
  (saves 2 of 3 startups).
- Wired into all 9 uniform brands in lock-step (line parity 1782 -> 1811):
  a scan-scoped _FW_DFD_CACHE + _combined_fw_df() runs the two scripts via one
  ps_run_many call; scan_all resets the cache at the top of every scan so
  findings stay fresh per scan while the two steps share the single process.
- tools/detect_engine_data.py rebuilt via --rebuild-data (byte-verified);
  --check passes.
- 3 new tests (tests/test_ps_batch_wiring.py): both steps share one combined
  call within a scan, the cache resets between scans, and a direct
  scan_firewall_rules call populates the cache reused by a subsequent
  scan_defender_exclusions.
- Full suite: 61 -> 64 passed, 0 warnings.
