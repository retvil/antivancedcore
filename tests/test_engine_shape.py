"""P2-2b: pin the detect-engine shape so the 9 uniform vs 1 outlier (mailru)
split is CI-enforced rather than tribal knowledge.

The 9 uniform brands (baidu, sogou, ant2345, ucweb, naver, kakao, qq, wechat,
tencent) are byte-reproducible from a single template (tools/gen_detect_engines.py,
wired into CI via --check). mailru is a deliberate structural outlier: a
multi-product vendor (Mail.ru / VK Group) with its own vector set. This test
locks that intended surface down so an accidental drift in either direction
is caught.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

UNIFORM = ["baidu", "sogou", "ant2345", "ucweb", "naver",
           "kakao", "qq", "wechat", "tencent"]
OUTLIER = "mailru"


def _src(brand: str) -> str:
    return (ROOT / "brands" / brand / f"{brand}_detect.py").read_text(encoding="utf-8")


def _has_fn(src: str, name: str) -> bool:
    return re.search(rf"^def {re.escape(name)}\(", src, re.M) is not None


def test_uniform_brands_have_keyboard_layout_vector():
    """All 9 uniform brands scan custom keyboard layouts (IME leftovers)."""
    for brand in UNIFORM:
        assert _has_fn(_src(brand), "scan_keyboard_layouts"), (
            f"{brand}: missing scan_keyboard_layouts"
        )


def test_mailru_outlier_surface():
    """mailru's intended vector set is pinned.

    - brand-specific vectors it adds: mailto: hijack + a refactored
      software-keys scan that iterates a shared key-path tuple.
    - vectors it intentionally omits: keyboard layouts (Mail.ru/VK products
      ship no custom layout) and the products_detect DNS-server re-export.
    """
    src = _src(OUTLIER)
    # Its own vectors.
    for fn in ("scan_mailto_hijack", "remove_mailto_hijack",
               "scan_software_keys", "remove_software_keys"):
        assert _has_fn(src, fn), f"mailru: expected {fn}"
    # Deliberate omissions.
    assert not _has_fn(src, "scan_keyboard_layouts"), (
        "mailru: scan_keyboard_layouts should remain absent "
        "(Mail.ru/VK products ship no custom layout)"
    )
    # No DNS-server re-export (unlike the 9).
    assert "scan_dns_servers" not in src, (
        "mailru: scan_dns_servers re-export should remain absent"
    )


def test_finding_coverage_tool_is_green():
    """Every emitted finding prefix across all 10 brands has a removal handler.

    Runs the same AST/regex audit tools/check_finding_coverage.py uses, so a
    brand that can detect but not remove a vector fails CI.
    """
    import tools.check_finding_coverage as cov

    for brand in UNIFORM + [OUTLIER]:
        src = _src(brand)
        emitted = cov.emitted(src)
        handled = cov.handled(src)
        missing = sorted(
            p for p in (emitted - handled)
            if p not in cov.INFO_ONLY and p not in cov.NOT_FINDINGS
        )
        assert not missing, f"{brand}: findings without a removal handler: {missing}"
