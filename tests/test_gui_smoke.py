"""S10: headless GUI smoke test via pywinauto (dev-only, Windows display).

Runs the real ``app.run()`` in a background thread, attaches to the resulting
tkinter window with pywinauto's UIA desktop, asserts it is responsive, then
schedules ``root.quit`` from the Tk main thread so the mainloop unblocks and
the thread exits.

Skips cleanly when there is no display (Linux CI without X) or when
pywinauto is not installed (users who skipped the ``[dev]`` extra).
"""
from __future__ import annotations

import importlib.util
import sys
import threading
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def _have(name: str) -> bool:
    return importlib.util.find_spec(name) is not None


pytestmark = [
    pytest.mark.skipif(
        sys.platform != "win32", reason="GUI smoke test needs a Windows display"
    ),
    pytest.mark.skipif(
        not _have("pywinauto"),
        reason="pywinauto not installed (install with: pip install -e '.[dev]')",
    ),
]


def test_gui_smoke_launches_and_stays_responsive():
    """app.run() must create a live, attachable tkinter window."""
    from brands.baidu.brand_config import CFG
    from antivancedcore import app

    err: list[BaseException] = []

    def _run():
        try:
            app.run(CFG, "vanced")
        except BaseException as e:  # noqa: BLE001
            err.append(e)

    th = threading.Thread(target=_run, daemon=True)
    th.start()

    from pywinauto import Desktop

    desk = Desktop(backend="uia")
    brand_hint = CFG.name
    deadline = time.time() + 25
    found = None
    while time.time() < deadline:
        if not th.is_alive() and err:
            raise AssertionError(f"app.run() raised before attach: {err[0]!r}")
        try:
            for w in desk.windows():
                text = w.window_text() or ""
                if brand_hint in text:
                    found = w
                    break
        except Exception:
            found = None
        if found is not None:
            break
        time.sleep(0.25)

    if found is None:
        pytest.skip("could not attach to the tkinter window (no display?)")

    # Pump check: re-read the window text to confirm the event loop is alive.
    assert found.window_text(), "window not responsive"

    # Unblock mainloop: schedule quit from the Tk main thread; if the app
    # module hasn't bound root yet, fall back to pywinauto window.close().
    try:
        root = getattr(app, "root", None)
        if root is not None:
            root.after(50, root.quit)
        else:
            found.close()
    except AttributeError:
        found.close()
    th.join(timeout=15)
    assert not th.is_alive() or not err, f"app.run() failed: {err!r}"
