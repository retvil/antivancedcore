"""P1-2: multi-brand mode must route each tagged finding to its brand engine.

In multi-mode, ``scan_selected_all`` tags every finding with ``[BrandName] ``
(app.py). The removal path must strip that tag and dispatch each finding to
its OWN brand's detect module (``load_detect_module().remove_selected``), not
to the single global CFG engine — otherwise ``_remove_one`` dispatch (which
matches on ``finding.startswith("<vector>")``) never matches a tagged string
and removal silently no-ops.

The routing helper lives here (testable, no tkinter) and app.py calls it.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from antivancedcore.brand import BrandConfig  # noqa: E402

_TAG_RE = re.compile(r"^\[([^\]\s][^]]*)\] (.+)$")


def split_tagged(findings: list[str]) -> dict[str, list[str]]:
    """Group tagged findings by brand name; untagged findings go under key "".

    >>> split_tagged(["[Baidu] Install path: X", "Install path: Y", "[QQ] DNS: Z"])
    {'Baidu': ['Install path: X'], '': ['Install path: Y'], 'QQ': ['DNS: Z']}
    """
    buckets: dict[str, list[str]] = {}
    for finding in findings:
        m = _TAG_RE.match(finding)
        if m:
            brand, rest = m.group(1), m.group(2)
        else:
            brand, rest = "", finding
        buckets.setdefault(brand, []).append(rest)
    return buckets


def resolve_brand(name: str, registry: dict[str, BrandConfig]) -> BrandConfig | None:
    """Map a display name (e.g. 'Baidu') to its BrandConfig via the registry.

    The registry is keyed by brand dir (e.g. 'baidu'); match case-insensitively
    on the config's ``name``. Returns None when no brand matches (so the caller
    can skip the bucket safely).
    """
    if not name:
        return None
    needle = name.lower()
    for cfg in registry.values():
        if cfg.name.lower() == needle:
            return cfg
    return None


def plan_removal(
    findings: list[str],
    registry: dict[str, BrandConfig],
    default_cfg: BrandConfig | None = None,
) -> list[tuple[BrandConfig, list[str]]]:
    """Plan per-brand removal work from (possibly tagged) findings.

    Tagged findings are routed to their brand's config; untagged findings are
    routed to ``default_cfg`` (the active CFG in single-brand mode) and are
    dropped when no default is supplied. Unknown brand tags are dropped.

    Returns a list of ``(cfg, untagged_findings)`` tuples with one entry per
    distinct brand, in first-appearance order; findings for the same brand
    are merged into a single entry.
    """
    buckets = split_tagged(findings)
    plan: list[tuple[BrandConfig, list[str]]] = []

    def _append(cfg: BrandConfig, items: list[str]) -> None:
        for entry_cfg, entry_items in plan:
            if entry_cfg is cfg:
                entry_items.extend(items)
                return
        plan.append((cfg, list(items)))

    for brand, items in buckets.items():
        if brand:
            cfg = resolve_brand(brand, registry)
            if cfg is None:
                continue  # unknown brand tag: skip
            _append(cfg, items)
        elif default_cfg is not None:
            _append(default_cfg, items)
    return plan

def resolve_findings(
    findings: list[str],
    registry: dict[str, BrandConfig],
    default_cfg: BrandConfig | None = None,
) -> dict[str, tuple[BrandConfig, str]]:
    """Map each (possibly tagged) display string to (its BrandConfig, untagged finding).

    Used by the selection dialog so per-brand logic (the consent gate,
    exclusion persistence) operates on the *untagged* finding and the owning
    brand's config - not on the raw tagged display string. A tagged finding
    resolves to its brand's config; an untagged one resolves to default_cfg
    (the active CFG in single-brand mode). Unknown tags are skipped, mirroring
    plan_removal.
    """
    out: dict[str, tuple[BrandConfig, str]] = {}
    for finding in findings:
        m = _TAG_RE.match(finding)
        if m:
            cfg = resolve_brand(m.group(1), registry)
            if cfg is None:
                continue
            out[finding] = (cfg, m.group(2))
        else:
            if default_cfg is None:
                continue
            out[finding] = (default_cfg, finding)
    return out
