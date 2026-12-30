"""REV-104: backup sessions are per-brand, not one global folder.

In multi-brand removal each brand's remove_selected() -> backup.start_session
opened exactly one session process-wide. The first brand to call it created
a session under its own base_dir; every other brand silently reused that
same folder, so their backups landed in the first brand's directory
(claim of "reversible, per-brand backup" broken).

start_session() is now keyed on the config that opened it: same cfg ->
idempotent reuse (the CLI-vs-engine case the docstring describes); a
different cfg -> a fresh timestamped folder under that cfg's base_dir.

These tests exercise the real module. BrandConfig.base_dir reads %APPDATA%,
so the tests point APPDATA at a temp dir and give each "brand" its own
appdata_dir (hence its own base_dir).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from antivancedcore import backup  # noqa: E402
from antivancedcore.brand import BrandConfig  # noqa: E402


def _reset_backup_state() -> None:
    """Each test starts from a cold backup module (no active session)."""
    backup._session_dir = None
    backup._session_cfg = None


def _cfg(appdata_dir: str) -> BrandConfig:
    return BrandConfig(
        name=appdata_dir,
        detect_module=f"{appdata_dir.lower()}_detect",
        repo="x/x",
        appdata_dir=appdata_dir,
        product_names={},
    )


def test_two_brands_get_distinct_session_folders(monkeypatch, tmp_path):
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path))
    baidu = _cfg("AntiBaiduVanced")
    qq = _cfg("AntiQQVanced")

    s1 = backup.start_session(baidu)
    s2 = backup.start_session(qq)

    assert s1 != s2, "two brands must not share one backup session"
    assert s1.parent == tmp_path / "AntiBaiduVanced" / "backup"
    assert s2.parent == tmp_path / "AntiQQVanced" / "backup"


def test_same_brand_is_idempotent_within_a_run(monkeypatch, tmp_path):
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path))
    baidu = _cfg("AntiBaiduVanced")
    s1 = backup.start_session(baidu)
    s2 = backup.start_session(baidu)
    assert s1 == s2, "same-cfg calls must reuse the session"


def test_force_new_opens_a_fresh_folder(monkeypatch, tmp_path):
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path))
    baidu = _cfg("AntiBaiduVanced")
    s1 = backup.start_session(baidu)
    s2 = backup.start_session(baidu, force_new=True)
    assert s1 != s2, "force_new must allocate a new session"


def test_session_lands_under_own_brand_base_dir(monkeypatch, tmp_path):
    """A QQ removal must not write into Baidu's backup tree."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path))
    baidu = _cfg("AntiBaiduVanced")
    qq = _cfg("AntiQQVanced")

    backup.start_session(baidu)
    qq_session = backup.start_session(qq)

    assert str(qq_session).startswith(str(tmp_path / "AntiQQVanced")), (
        f"QQ session {qq_session} escaped its own base_dir"
    )
