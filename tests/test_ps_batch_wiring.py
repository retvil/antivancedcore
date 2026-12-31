"""REV-111: the two in-engine PowerShell scans (firewall + Defender) share one
process startup via ps_run_many + a scan-scoped cache, instead of two
`powershell -NoProfile` launches per scan. These tests prove the wiring
without actually launching PowerShell (the ps_run_many import is monkeypatched).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def _import_det(brand: str):
    from brands.baidu.brand_config import CFG as _  # noqa: F401  (warms imports)
    import importlib

    mod = importlib.import_module(f"brands.{brand}.{brand}_detect")
    importlib.reload(mod)
    return mod


def test_scan_all_shares_one_ps_process_between_fw_and_df():
    """Within a single scan_all, the firewall and Defender steps must both
    read from the combined cache (one ps_run_many call), not fire two
    separate powershell processes."""
    det = _import_det("baidu")

    # Spy on the batched runner: record how many times ps_run_many is called.
    calls: list[int] = []

    def fake_ps_run_many(sections):
        calls.append(len(sections))
        # Return empty outputs (no real PowerShell in the test).
        return ["" for _ in sections]

    det._ps_run_many = fake_ps_run_many
    det._FW_DFD_CACHE = None

    # Force a scan that includes both firewall and defender steps.
    # 'extended' profile contains both scan_firewall_rules and
    # scan_defender_exclusions.
    det.scan_all("extended")

    # Exactly ONE combined call should have been made for the whole scan
    # (both steps read from the cache populated by that single call).
    assert calls and calls[0] == 2, (
        f"expected a single combined ps_run_many with 2 sections, got {calls}"
    )
    assert len(calls) == 1, f"expected 1 call, got {len(calls)} (cache not shared?)"


def test_cache_resets_between_scans():
    """Each scan_all must re-run the combined scripts (no stale findings
    across scans) - i.e. the cache is cleared at the start of the scan."""
    det = _import_det("baidu")
    calls: list[int] = []

    def fake_ps_run_many(sections):
        calls.append(1)
        return ["" for _ in sections]

    det._ps_run_many = fake_ps_run_many
    det._FW_DFD_CACHE = None

    det.scan_all("extended")
    first = len(calls)
    assert first >= 1

    det.scan_all("extended")
    second = len(calls)
    # A second scan must trigger a fresh combined run (cache was reset).
    assert second > first, "cache was not reset between scans"


def test_direct_scan_firewall_populates_cache():
    """Calling scan_firewall_rules directly (e.g. from a test or CLI step)
    still works and populates the combined cache; a subsequent
    scan_defender_exclusions reuses it without a new process."""
    det = _import_det("baidu")
    calls: list[int] = []

    def fake_ps_run_many(sections):
        calls.append(len(sections))
        return ["", ""]

    det._ps_run_many = fake_ps_run_many
    det._FW_DFD_CACHE = None

    det.scan_firewall_rules()
    assert len(calls) == 1, "first call should run the combined script"
    det.scan_defender_exclusions()
    assert len(calls) == 1, "second call must reuse the cache (no new process)"
