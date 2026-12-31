"""REV-109: watchdog.remove backs up the scheduled-task definition before
deleting it, so restore() can re-register it. Pairs with the detect engines'
remove_scheduled_tasks (save_task_xml + schtasks /delete).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from antivancedcore import backup, watchdog  # noqa: E402
from antivancedcore.brand import BrandConfig  # noqa: E402


def _cfg(appdata_dir: str) -> BrandConfig:
    return BrandConfig(
        name=appdata_dir,
        detect_module=f"{appdata_dir.lower()}_detect",
        repo="x/x",
        appdata_dir=appdata_dir,
        product_names={},
        task_name=r"\AntiTest\Watchdog",
    )


def _reset_backup_state() -> None:
    backup._session_dir = None
    backup._session_cfg = None


def test_watchdog_remove_backs_up_task_definition(monkeypatch, tmp_path):
    """watchdog.remove must save the task XML into the session before
    schtasks /delete, so restore() can re-register it. We stub out the
    actual schtasks call (no real task exists on the test machine) and
    assert the XML file lands in the backup session."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiTestVanced")

    session = backup.start_session(cfg)

    # Stub the subprocess so no real schtasks call is made.
    calls: list[list[str]] = []

    def fake_run(args, **kw):
        calls.append(list(args))
        class P:
            returncode = 0
            stdout = b"<Task><TaskName>" + cfg.task_name.encode() + b"</TaskName></Task>"
        return P()

    monkeypatch.setattr(watchdog.subprocess, "run", fake_run)

    watchdog.remove(cfg)

    # The session folder must now contain a task XML for the watchdog task.
    task_xmls = list(session.glob("task_*.xml"))
    assert task_xmls, (
        f"watchdog.remove did not back up the task XML; "
        f"session contents = {list(session.iterdir())}"
    )
    # The XML must correspond to cfg.task_name.
    safe = cfg.task_name.strip("\\").replace("\\", "_").replace("/", "_")
    assert any(safe in p.name for p in task_xmls), (
        f"no task XML named for {safe!r}; got {[p.name for p in task_xmls]}"
    )
    # And the delete call still happened (reversibility is added, not instead of).
    assert any("schtasks" in " ".join(a) and "/delete" in " ".join(a) for a in calls), \
        f"watchdog.remove did not call schtasks /delete: {calls}"


def test_watchdog_remove_is_safe_with_no_task_installed(monkeypatch, tmp_path):
    """Even when the task doesn't exist on the machine, remove() still opens
    a session and attempts the backup (save_task_xml is no-op if the query
    fails); the delete call is attempted and never raises."""
    _reset_backup_state()
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    cfg = _cfg("AntiTestVanced")

    import subprocess

    def fake_run(args, **kw):
        class P:
            returncode = 1 if "/query" in " ".join(args) or "/delete" in " ".join(args) else 0
            stdout = b""
            stderr = b"task not found"
        return P()

    monkeypatch.setattr(watchdog.subprocess, "run", fake_run)

    # Must not raise.
    watchdog.remove(cfg)
    # Session was opened.
    assert backup._session_dir is not None, "remove() should open a session"
