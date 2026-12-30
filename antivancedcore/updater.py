"""Lightweight update check against the GitHub releases API.

No third-party deps: uses urllib. Best-effort — any failure (offline,
non-standard hosts, timeouts) returns None so the GUI can silently skip.
The target release URL is built from ``BrandConfig.repo``.

Pre-release and draft releases are ignored: a user is never nudged toward a
tag the maintainer has not marked final.
"""

import json
import re
import urllib.request

from antivancedcore.brand import BrandConfig


def _iter_releases(cfg: BrandConfig):
    """Yield release payloads newest-first; tolerate offline / bad responses."""
    base = f"https://api.github.com/repos/{cfg.repo}"
    for url in (f"{base}/releases", f"{base}/releases/latest"):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": f"{cfg.name}Vanced/{cfg.app_version}",
                    "Accept": "application/vnd.github+json",
                },
            )
            with urllib.request.urlopen(req, timeout=6) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, dict):
                yield data
            elif isinstance(data, list):
                yield from data
            return
        except (OSError, ValueError, TimeoutError):
            continue


def fetch_latest_version(cfg: BrandConfig) -> str | None:
    """Return the newest *stable* release tag (e.g. 'v1.3.0') or None."""
    for release in _iter_releases(cfg):
        if release.get("draft") or release.get("prerelease"):
            continue
        tag = (release.get("tag_name") or "").strip()
        if tag:
            return tag
    return None


def _parse(tag_or_version: str) -> tuple[int, int, int]:
    m = re.match(r"v?(\d+)\.(\d+)\.(\d+)", tag_or_version)
    if not m:
        return (0, 0, 0)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)))


def is_newer(cfg: BrandConfig, latest_tag: str | None) -> bool:
    """True when ``latest_tag`` (e.g. 'v1.3.0') is greater than cfg.app_version."""
    if not latest_tag:
        return False
    return _parse(latest_tag) > _parse(cfg.app_version)
