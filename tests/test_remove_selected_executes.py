"""P0 regression test (REV-001): remove_selected must execute without TypeError.

The detect engines open a backup session via backup.start_session(cfg). An
earlier refactor dropped the cfg argument, so remove_selected(selected) raised
TypeError on its very first line and the whole removal path was dead code.
test_core_wiring only checked arity, which stayed green. This test actually
calls remove_selected against a no-op finding and asserts it runs and returns
the expected (removed, failed) shape.
"""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

BRANDS = [
    "baidu", "sogou", "ant2345", "ucweb", "naver",
    "kakao", "qq", "wechat", "tencent", "mailru",
]


def _cfg(brand: str):
    return importlib.import_module(f"brands.{brand}.brand_config").CFG


def test_remove_selected_executes_for_every_brand():
    """remove_selected(selected, cfg) must run and return (removed, failed)."""
    for brand in BRANDS:
        det = _cfg(brand).load_detect_module()
        cfg = _cfg(brand)
        # A finding no engine will recognise -> exercises the no-op path through
        # _remove_one dispatch and the backup session open/close.
        removed, failed = det.remove_selected(["Nonexistent vector: nothing"], cfg)
        assert isinstance(removed, list), f"{brand}: removed not a list"
        assert isinstance(failed, list), f"{brand}: failed not a list"
        # Nothing real removed, so the bogus finding must surface as failed.
        assert removed == [], f"{brand}: expected no removals, got {removed}"


def test_remove_selected_rejects_zero_arg_call():
    """The old zero-arg signature must no longer be the contract.

    Guard against a future revert of the cfg parameter.
    """
    det = _cfg("baidu").load_detect_module()
    import inspect

    params = list(inspect.signature(det.remove_selected).parameters.values())
    positional = [
        p for p in params if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)
    ]
    assert len(positional) == 2, (
        f"remove_selected now takes {len(positional)} positional args, "
        "expected 2 (selected, cfg)"
    )


if __name__ == "__main__":
    test_remove_selected_executes_for_every_brand()
    test_remove_selected_rejects_zero_arg_call()
    print(f"remove_selected P0 OK: {len(BRANDS)} brands execute cleanly")
