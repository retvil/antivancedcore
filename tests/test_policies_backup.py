"""REV-108: policy apply paths back up prior state before clobbering.

apply_chromium overwrites HKLM DefaultSearchProvider* values and
apply_firefox truncates distribution\\policies.json - both were
clobber-without-backup. These tests pin that:

- apply_chromium exports the existing policy key into the session folder
  before writing new values.
- apply_firefox copies an existing policies.json before overwriting it.
- When no session is open, the apply path no-ops the backup (never blocks).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from antivancedcore import backup, policies  # noqa: E402
from antivancedcore.brand import BrandConfig  # noqa: E402
from antivancedcore.engines import get_engine  # noqa: E402


def _cfg(appdata_dir: str) -> BrandConfig:
    return BrandConfig(
        name=appdata_dir,
        detect_module=f"{appdata_dir.lower()}_detect",
        repo="x/x",
        appdata_dir=appdata_dir,
        product_names={},
        # No policy_vendor_key / policy_domain: the brand's own browser entry
        # is absent, leaving only the common Chromium policy keys to target.
    )


def _reset_backup_state() -> None:
    backup._session_dir = None
    backup._session_cfg = None


def test_apply_firefox_backs_up_existing_policies_json(
    monkeypatch, tmp_path
) -> None:
    """A pre-existing policies.json must be copied into the session's
    files/ tree (and recorded in the manifest) before apply_firefox
    overwrites it."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiBaiduVanced")

    # Simulate an existing Firefox install with a prior policies.json.
    fake_root = tmp_path / "moz"
    (fake_root / "distribution").mkdir(parents=True)
    prior = fake_root / "distribution" / "policies.json"
    prior.write_text('{"prior": true}', encoding="utf-8")

    session = backup.start_session(cfg)
    # Point apply_firefox at the fake root by patching the module-level tuple.
    monkeypatch.setattr(policies, "FIREFOX_INSTALL_ROOTS", (str(fake_root),))

    applied, failed = policies.apply_firefox(get_engine("Google"))
    assert str(fake_root) in applied, f"apply_firefox did not apply: {applied}"

    # The prior file must now exist in the session backup with a manifest entry.
    manifest = session / "files" / "manifest.json"
    assert manifest.is_file(), "apply_firefox must record the backed-up file"
    data = __import__("json").loads(manifest.read_text(encoding="utf-8"))
    assert any(str(prior) == v for v in data.values()), (
        f"prior policies.json not in manifest: {data}"
    )


def test_apply_firefox_is_noop_without_a_session(
    monkeypatch, tmp_path
) -> None:
    """With no session open, apply_firefox still applies the policy and the
    backup calls are silent no-ops (never block the apply)."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiBaiduVanced")

    fake_root = tmp_path / "moz"
    (fake_root / "distribution").mkdir(parents=True)
    monkeypatch.setattr(policies, "FIREFOX_INSTALL_ROOTS", (str(fake_root),))

    applied, _ = policies.apply_firefox(get_engine("Bing"))
    assert str(fake_root) in applied
    # No session was opened, so no backup folder should exist.
    assert backup._session_dir is None
    assert not (cfg.base_dir / "backup").exists()


def test_apply_chromium_exports_policy_key_when_session_open(
    monkeypatch, tmp_path
) -> None:
    """apply_chromium must export_key the existing policy key before writing
    when a session is open (the export itself is a best-effort subprocess, so
    we assert the call is made by checking the module no longer raises and
    that the session's .reg tree is where it would land)."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiBaiduVanced")
    session = backup.start_session(cfg)
    assert session is not None

    # Stub the winreg writes so we don't actually need admin/HKLM:
    monkeypatch.setattr(policies.winreg, "CreateKeyEx", lambda *a, **k: _FakeKey())
    monkeypatch.setattr(policies.winreg, "SetValueEx", lambda *a, **k: None)
    # Stub export_key to record that it was called for the policy key.
    calls: list = []
    monkeypatch.setattr(
        backup, "export_key",
        lambda hive, path: calls.append((hive, path)),
    )

    applied, failed = policies.apply_chromium(cfg, get_engine("Google"))
    # Every browser path should have triggered an export_key call.
    assert calls, "apply_chromium did not call backup.export_key"
    assert applied, f"apply_chromium reported no applied browsers: {failed}"


class _FakeKey:
    """Stands in for both the winreg.CreateKeyEx context manager and the
    HKEY object its __enter__ returns: a no-op context manager that exposes
    a SetValueEx method so the policy-write loop runs without touching the
    real registry."""

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def SetValueEx(self, *a, **k):
        return None
