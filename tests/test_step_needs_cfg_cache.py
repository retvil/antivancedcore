"""REV-110: _step_needs_cfg caches its result per function name.

scan_all runs ~30 steps; previously each step re-ran
inspect.signature(fn). The cache makes that a one-shot reflection per
function name. These tests pin the cache's correctness (a function with
a 'cfg' parameter reports True, one without reports False, and repeated
calls hit the cache rather than re-reflecting).
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from brands.baidu.brand_config import CFG as BAIDU  # noqa: E402


def test_step_needs_cfg_positive_for_cfg_functions():
    det = BAIDU.load_detect_module()
    # A step that takes cfg.
    assert det._step_needs_cfg(det.scan_store_apps) is True
    assert det._step_needs_cfg(det.scan_dns_servers) is True


def test_step_needs_cfg_negative_for_plain_functions():
    det = BAIDU.load_detect_module()
    # A step that takes no arguments.
    assert det._step_needs_cfg(det.scan_install_paths) is False
    assert det._step_needs_cfg(det.scan_keyboard_layouts) is False


def test_step_needs_cfg_is_cached():
    """Repeated calls hit the cache, not inspect.signature, and the cache
    grows only with distinct function names."""
    det = BAIDU.load_detect_module()
    det._NEEDS_CFG_CACHE.clear()
    det._step_needs_cfg(det.scan_store_apps)
    det._step_needs_cfg(det.scan_install_paths)
    # Two distinct names cached.
    assert len(det._NEEDS_CFG_CACHE) == 2
    assert "scan_store_apps" in det._NEEDS_CFG_CACHE
    assert "scan_install_paths" in det._NEEDS_CFG_CACHE

    # A third call with the same function adds nothing.
    det._step_needs_cfg(det.scan_store_apps)
    assert len(det._NEEDS_CFG_CACHE) == 2

    # Repeated calls must be fast (cache hit) - time 1000 calls.
    t0 = time.perf_counter()
    for _ in range(1000):
        det._step_needs_cfg(det.scan_store_apps)
    elapsed = time.perf_counter() - t0
    # 1000 cache hits should be well under 100ms; a re-reflection each time
    # would be an order of magnitude slower.
    assert elapsed < 0.1, f"cache-hit loop took {elapsed*1000:.0f}ms (should be <100ms)"


def test_scan_all_populates_cache_once():
    """Running scan_all fills the cache for every step it dispatches, and a
    second scan_all does not grow it (the cache is stable)."""
    det = BAIDU.load_detect_module()
    det._NEEDS_CFG_CACHE.clear()
    det.scan_all("vanced")
    after_first = len(det._NEEDS_CFG_CACHE)
    assert after_first > 0, "scan_all should reflect on each step once"
    det.scan_all("vanced")
    after_second = len(det._NEEDS_CFG_CACHE)
    assert after_second == after_first, (
        f"cache grew across scans: {after_first} -> {after_second}"
    )
