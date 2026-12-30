"""P1-3: scan/remove thread wrappers must toggle the module-level ``busy`` flag.

A brand switch (or a second scan) while a scan thread is in flight is the
root cause of REV-102's stale-state races. The guard is a single ``busy``
boolean that each background task sets True on start and False on completion,
with the entry points refusing to start while busy.

This test AST-checks that the guard actually exists in the thread wrappers
(we can't drive tkinter headlessly, so we verify the structural invariant).
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def _fn_source(name: str, tree: ast.Module) -> str | None:
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.unparse(node)
    return None


def test_busy_flag_is_module_level():
    src = (ROOT / "antivancedcore" / "app.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    # The flag must exist as a module-level annotated assignment.
    found = False
    for node in tree.body:
        if isinstance(node, ast.AnnAssign) and node.target.id == "busy":
            found = True
    assert found, "module-level 'busy' flag not found in app.py"


def test_scan_hijacks_task_wrapped_in_busy_guard():
    src = (ROOT / "antivancedcore" / "app.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    # scan_hijacks must define an inner wrapper that sets busy True/False.
    body = _fn_source("scan_hijacks", tree)
    assert body is not None
    assert "busy = True" in body, "scan_hijacks wrapper does not set busy=True"
    assert "finally:" in body, "scan_hijacks wrapper missing finally clause"
    assert "busy = False" in body, "scan_hijacks wrapper does not clear busy"


def test_scan_selected_all_refuses_when_busy():
    src = (ROOT / "antivancedcore" / "app.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    body = _fn_source("scan_selected_all", tree)
    assert body is not None
    assert "if busy:" in body, "scan_selected_all does not refuse when busy"


def test_remove_hijacks_refuses_when_busy():
    src = (ROOT / "antivancedcore" / "app.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    body = _fn_source("remove_hijacks", tree)
    assert body is not None
    assert "if busy:" in body, "remove_hijacks does not refuse when busy"
