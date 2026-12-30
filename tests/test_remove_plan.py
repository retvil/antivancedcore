"""Tests for antivancedcore.remove_plan (multi-brand removal routing, P1-2)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from antivancedcore import remove_plan  # noqa: E402
from antivancedcore.brand import BrandConfig  # noqa: E402


def _cfg(name: str) -> BrandConfig:
    return BrandConfig(
        name=name,
        detect_module=f"{name.lower()}_detect",
        repo="x/x",
        appdata_dir=name,
        product_names={},
    )


def test_split_tagged_groups_and_strips():
    got = remove_plan.split_tagged(
        ["[Baidu] Install path: X", "Install path: Y", "[QQ] DNS: Z"]
    )
    assert got == {
        "Baidu": ["Install path: X"],
        "": ["Install path: Y"],
        "QQ": ["DNS: Z"],
    }


def test_split_tagged_multibrand_prefixes():
    got = remove_plan.split_tagged(
        ["[Tencent Video] Cookies: a", "[Tencent Video] Cookies: b", "Roaming: c"]
    )
    assert got["Tencent Video"] == ["Cookies: a", "Cookies: b"]
    assert got[""] == ["Roaming: c"]


def test_resolve_brand_case_insensitive():
    registry = {"baidu": _cfg("Baidu"), "qq": _cfg("QQ")}
    assert remove_plan.resolve_brand("baidu", registry) is registry["baidu"]
    assert remove_plan.resolve_brand("QQ", registry) is registry["qq"]
    assert remove_plan.resolve_brand("Unknown", registry) is None
    assert remove_plan.resolve_brand("", registry) is None


def test_plan_removal_routes_each_tag_to_its_brand():
    baidu, qq = _cfg("Baidu"), _cfg("QQ")
    registry = {"baidu": baidu, "qq": qq}
    plan = remove_plan.plan_removal(
        ["[Baidu] Install path: X", "[QQ] DNS: Z", "Roaming: c"],
        registry,
        default_cfg=baidu,
    )
    by_id = {id(cfg): items for cfg, items in plan}
    assert by_id[id(baidu)] == ["Install path: X", "Roaming: c"]
    assert by_id[id(qq)] == ["DNS: Z"]


def test_plan_removal_drops_unknown_brand_tag():
    registry = {"baidu": _cfg("Baidu")}
    plan = remove_plan.plan_removal(
        ["[NoSuchBrand] Install path: X", "[Baidu] Install path: Y"], registry
    )
    flat = [i for _cfg, items in plan for i in items]
    assert "Install path: X" not in flat
    assert "Install path: Y" in flat


def test_plan_removal_single_brand_untagged_uses_default():
    baidu = _cfg("Baidu")
    registry = {"baidu": baidu}
    plan = remove_plan.plan_removal(
        ["Install path: X", "DNS: Z"], registry, default_cfg=baidu
    )
    assert len(plan) == 1
    assert plan[0][0] is baidu
    assert plan[0][1] == ["Install path: X", "DNS: Z"]


def test_plan_removal_untagged_dropped_without_default():
    registry = {"baidu": _cfg("Baidu")}
    plan = remove_plan.plan_removal(
        ["[Baidu] Install path: X", "Roaming: c"], registry
    )
    flat = [i for _cfg, items in plan for i in items]
    assert "Roaming: c" not in flat
    assert "Install path: X" in flat
