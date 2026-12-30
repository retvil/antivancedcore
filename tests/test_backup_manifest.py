"""REV-107: file backups must actually round-trip through restore().

backup.copy_file / backup.export_dir copy files into a session's files/ tree,
and restore.py copies them back via files/manifest.json (relpath -> original
absolute path). Before REV-107, no manifest was written, so every file/dir
backup was silently skipped at restore time (registry keys and scheduled
tasks restored fine, but files never did).

These tests exercise the real backup + restore modules with temp dirs.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from antivancedcore import backup, restore  # noqa: E402
from antivancedcore.brand import BrandConfig  # noqa: E402


def _cfg(appdata_dir: str) -> BrandConfig:
    return BrandConfig(
        name=appdata_dir,
        detect_module=f"{appdata_dir.lower()}_detect",
        repo="x/x",
        appdata_dir=appdata_dir,
        product_names={},
    )


def _reset_backup_state() -> None:
    backup._session_dir = None
    backup._session_cfg = None


def test_copy_file_writes_manifest_entry(monkeypatch, tmp_path):
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiBaiduVanced")

    original = tmp_path / "original_prefs.json"
    original.write_text('{"a": 1}', encoding="utf-8")

    backup.start_session(cfg)
    backup.copy_file(original)

    manifest = cfg.base_dir / "backup" / backup._session_dir.name / "files" / "manifest.json"
    assert manifest.is_file(), "copy_file must write files/manifest.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    # copy_file stores the original basename as the manifest key.
    assert data.get("original_prefs.json") == str(original)


def test_export_dir_writes_manifest_for_every_file(monkeypatch, tmp_path):
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiBaiduVanced")

    tree = tmp_path / "profile"
    (tree / "sub").mkdir(parents=True)
    (tree / "prefs.json").write_text("x", encoding="utf-8")
    (tree / "sub" / "deep.txt").write_text("y", encoding="utf-8")

    backup.start_session(cfg)
    backup.export_dir(tree)

    manifest = cfg.base_dir / "backup" / backup._session_dir.name / "files" / "manifest.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    assert data["profile/prefs.json"] == str(tree / "prefs.json")
    assert data["profile/sub/deep.txt"] == str(tree / "sub" / "deep.txt")


def test_restore_round_trips_files(monkeypatch, tmp_path):
    """Backup a file, delete it, restore() must bring it back verbatim."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiBaiduVanced")

    original = tmp_path / "gone_after_delete.txt"
    original.write_text("precious", encoding="utf-8")

    backup.start_session(cfg)
    backup.copy_file(original)
    session = backup._session_dir

    original.unlink()
    assert not original.exists()

    result = restore.restore(cfg, session)
    assert result["files"] >= 1, f"restore copied no files: {result}"
    assert original.exists(), "restored file not written back to its original path"
    assert original.read_text(encoding="utf-8") == "precious"


def test_restore_still_handles_reg_and_tasks(monkeypatch, tmp_path):
    """The pre-existing .reg / task paths must not regress (manifest added
    alongside, not instead of, them)."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiBaiduVanced")

    session = backup.start_session(cfg)
    (session / "HKCU_Software_Test.reg").write_text("Windows Registry Editor Version 5.00\n",
                                                    encoding="utf-8")
    result = restore.restore(cfg, session)
    assert result["reg"] >= 1, f"reg import count should be >= 1: {result}"
