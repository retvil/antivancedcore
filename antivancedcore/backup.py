"""Backup and operation log for destructive actions.

Every registry key / file about to be modified or deleted is first exported
into a per-session backup folder under ``<BrandConfig.base_dir>\\backup\\``.
All actions are appended to a plain-text log for support purposes.

All functions are best-effort: a backup failure never blocks the removal.
Brand-specific paths are read from a :class:`~antivancedcore.brand.BrandConfig`
so this module is shared verbatim by every Anti<Brand>Vanced product.
"""

import json
import os
import shutil
import subprocess
import winreg
from datetime import datetime
from pathlib import Path

from antivancedcore.brand import BrandConfig

_HIVE_NAMES = {
    winreg.HKEY_LOCAL_MACHINE: "HKLM",
    winreg.HKEY_CURRENT_USER: "HKCU",
}

_session_dir: Path | None = None
_session_cfg: BrandConfig | None = None


def start_session(cfg: BrandConfig, force_new: bool = False) -> Path:
    """Open a backup session folder (one per removal run).

    Idempotent per *brand*: a second call with the same ``cfg`` within one
    run reuses the active session so the CLI and the detect engine don't each
    allocate a fresh timestamped dir. A call with a *different* brand's
    ``cfg`` (multi-brand removal) opens its own session under that brand's
    ``base_dir`` instead of silently reusing the first brand's folder.
    Pass ``force_new=True`` to start a brand-new session regardless.
    """
    global _session_dir, _session_cfg
    if _session_dir is not None and not force_new and _session_cfg is cfg:
        return _session_dir
    _session_dir = _new_session_path(cfg)
    _session_dir.mkdir(parents=True, exist_ok=True)
    _session_cfg = cfg
    return _session_dir


def _new_session_path(cfg: BrandConfig) -> Path:
    """Pick a free <base_dir>/backup/<stamp> folder.

    Two opens within the same second (force_new, or two different brands)
    would otherwise collide on the timestamp; a -N suffix keeps them distinct.
    """
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = cfg.base_dir / "backup"
    path = base / stamp
    n = 1
    while path.exists():
        path = base / f"{stamp}-{n}"
        n += 1
    path.mkdir(parents=True, exist_ok=True)
    return path


def _ensure_session() -> Path:
    global _session_dir
    if _session_dir is None:
        raise RuntimeError("no active backup session — call start_session(cfg)")
    assert _session_dir is not None
    return _session_dir


def log_action(cfg: BrandConfig, message: str) -> None:
    """Append a timestamped line to the operation log (best-effort)."""
    try:
        cfg.base_dir.mkdir(parents=True, exist_ok=True)
        with open(cfg.log_file, "a", encoding="utf-8") as fh:
            fh.write(f"{datetime.now():%Y-%m-%d %H:%M:%S}  {message}\n")
    except OSError:
        pass


def export_key(hive: int, path: str) -> None:
    """Export a registry key (with subkeys) to a .reg file (best-effort).

    No-op when no session is open.
    """
    if _session_dir is None:
        return
    try:
        dest = _session_dir
        dest.mkdir(parents=True, exist_ok=True)
        hive_name = _HIVE_NAMES.get(hive, "HKU")
        safe = path.replace("\\", "_")
        out = dest / f"{hive_name}_{safe}.reg"
        subprocess.run(
            ["reg", "export", f"{hive_name}\\{path}", str(out), "/y"],
            capture_output=True,
            check=True,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        pass


def copy_file(path: str | os.PathLike) -> None:
    """Copy a file into the backup session folder (best-effort).

    The file's original absolute path is recorded in files/manifest.json so
    restore() can copy it back to exactly where it came from. No-op when no
    session is open.
    """
    if _session_dir is None:
        return
    try:
        src = Path(path)
        if not src.is_file():
            return
        dest = _session_dir / "files"
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest / src.name)
        _record_file(dest / src.name, src)
    except OSError:
        pass


def export_dir(path: str | os.PathLike) -> None:
    """Copy every file under a directory into the backup session folder.

    Relative structure is preserved under files/<dir name>/ so name
    collisions between subdirectories cannot overwrite each other. Every
    copied file is recorded in the manifest with its original absolute path.
    No-op when no session is open.
    """
    if _session_dir is None:
        return
    try:
        src_root = Path(path)
        if not src_root.is_dir():
            return
        dest_root = _session_dir / "files" / src_root.name
        for src in src_root.rglob("*"):
            if src.is_file():
                dest = dest_root / src.relative_to(src_root)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dest)
                _record_file(dest, src)
    except OSError:
        pass


def _record_file(dest: Path, original: Path) -> None:
    """Append one {relpath-under-files/ : original-absolute-path} entry to
    files/manifest.json (best-effort; a manifest failure never blocks a copy)."""
    if _session_dir is None:
        return
    files_root = _session_dir / "files"
    rel = dest.relative_to(files_root).as_posix()
    manifest = files_root / "manifest.json"
    data: dict[str, str] = {}
    if manifest.is_file():
        try:
            loaded = json.loads(manifest.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                data = {k: v for k, v in loaded.items()
                        if isinstance(k, str) and isinstance(v, str)}
        except (OSError, ValueError):
            data = {}
    data[rel] = str(original)
    try:
        manifest.write_text(json.dumps(data, ensure_ascii=False, indent=2),
                            encoding="utf-8")
    except OSError:
        pass


def save_task_xml(task_name: str) -> None:
    """Save a scheduled task definition as XML before deleting it.

    No-op when no session is open.
    """
    if _session_dir is None:
        return
    try:
        dest = _session_dir
        dest.mkdir(parents=True, exist_ok=True)
        safe = task_name.strip("\\").replace("\\", "_").replace("/", "_")
        out = dest / f"task_{safe}.xml"
        proc = subprocess.run(
            ["schtasks", "/query", "/tn", task_name, "/xml"],
            capture_output=True,
            timeout=30,
        )
        if proc.returncode == 0:
            out.write_bytes(proc.stdout)
    except (OSError, subprocess.SubprocessError):
        pass
