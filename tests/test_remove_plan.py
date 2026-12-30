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


def test_resolve_findings_maps_tagged_to_untagged_with_brand_cfg():
    baidu, qq = _cfg("Baidu"), _cfg("QQ")
    registry = {"baidu": baidu, "qq": qq}
    got = remove_plan.resolve_findings(
        ["[Baidu] DNS: 1", "[QQ] Cookies: 2", "Roaming: 3"], registry, default_cfg=baidu
    )
    assert got["[Baidu] DNS: 1"] == (baidu, "DNS: 1")
    assert got["[QQ] Cookies: 2"] == (qq, "Cookies: 2")
    assert got["Roaming: 3"] == (baidu, "Roaming: 3")


def test_resolve_findings_drops_unknown_tag():
    registry = {"baidu": _cfg("Baidu")}
    got = remove_plan.resolve_findings(
        ["[Ghost] DNS: 1", "[Baidu] DNS: 2"], registry, default_cfg=registry["baidu"]
    )
    assert "[Ghost] DNS: 1" not in got
    assert got["[Baidu] DNS: 2"][0].name == "Baidu"


def test_multi_mode_tagged_userdata_finding_triggers_consent_prefix():
    """A tagged consent-gated finding must resolve to a consent prefix on the
    untagged string + its brand's consent_prefixes (the safety regression)."""
    from brands.baidu.brand_config import CFG as baidu_cfg
    from brands.qq.brand_config import CFG as qq_cfg

    registry = {"baidu": baidu_cfg, "qq": qq_cfg}
    resolved = remove_plan.resolve_findings(
        ["[Baidu] DNS: 77.88.8.1", "[QQ] Cookies: qq.com"],
        registry,
        default_cfg=baidu_cfg,
    )

    def needs_consent(f):
        cfg, untagged = resolved[f]
        return untagged.startswith(cfg.consent_prefixes)

    for f in ("[Baidu] DNS: 77.88.8.1", "[QQ] Cookies: qq.com"):
        # The raw tagged string does NOT start with a consent prefix...
        assert not f.startswith(baidu_cfg.consent_prefixes), "raw tagged string should not match"
        # ...but the untagged form does - the gate the dialog must use.
        assert needs_consent(f), f"{f} should need consent via its untagged form"
