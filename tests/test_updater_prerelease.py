"""P1-1: updater must ignore pre-release / draft tags (REV-103).

fetch_latest_version() should skip releases flagged prerelease or draft and
return the newest *stable* tag. Offline (OSError) yields None, never a false
positive. The HTTP layer is monkeypatched; no network is touched.
"""
from __future__ import annotations

import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from brands.baidu.brand_config import CFG  # noqa: E402
from antivancedcore import updater  # noqa: E402


def _fake_urlopen(payloads: dict[str, "object"], offline: set[str] = frozenset()):
    """Build a stand-in urlopen that maps URL -> payload, or raises OSError."""

    def urlopen(req, timeout=None):
        url = req.full_url if hasattr(req, "full_url") else str(req)
        if url in offline:
            raise OSError("offline")
        if url not in payloads:
            raise OSError("unexpected url: " + url)
        data = payloads[url]
        if isinstance(data, (dict, list)):
            body = json.dumps(data).encode("utf-8")
        else:
            body = data
        resp = io.BytesIO(body)

        class _Resp:
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def read(self):
                return body

        return _Resp()

    return urlopen


def test_prerelease_latest_is_skipped(monkeypatch):
    """A pre-release `latest` must not be reported as the update target."""
    base = f"https://api.github.com/repos/{CFG.repo}"
    payloads = {
        f"{base}/releases": [
            {"tag_name": "v9.9.9", "prerelease": True, "draft": False},
            {"tag_name": "v1.4.1", "prerelease": False, "draft": False},
        ],
    }
    monkeypatch.setattr(updater.urllib.request, "urlopen", _fake_urlopen(payloads))
    got = updater.fetch_latest_version(CFG)
    assert got == "v1.4.1", f"expected stable v1.4.1, got {got!r}"
    assert updater.is_newer(CFG, got) is True


def test_only_prerelease_available_yields_none(monkeypatch):
    """If every release is a prerelease/draft, no stable target exists."""
    base = f"https://api.github.com/repos/{CFG.repo}"
    payloads = {
        f"{base}/releases": [
            {"tag_name": "v9.9.9", "prerelease": True, "draft": False},
            {"tag_name": "v0.0.1", "prerelease": False, "draft": True},
        ],
    }
    monkeypatch.setattr(updater.urllib.request, "urlopen", _fake_urlopen(payloads))
    got = updater.fetch_latest_version(CFG)
    assert got is None, f"expected None (no stable release), got {got!r}"
    assert updater.is_newer(CFG, got) is False


def test_latest_endpoint_dict_payload(monkeypatch):
    """The /releases/latest single-object form is still honored when stable."""
    base = f"https://api.github.com/repos/{CFG.repo}"
    # /releases list is offline; /releases/latest returns a stable dict.
    offline = {f"{base}/releases"}
    payloads = {
        f"{base}/releases/latest": {
            "tag_name": "v2.0.0", "prerelease": False, "draft": False,
        },
    }
    monkeypatch.setattr(
        updater.urllib.request, "urlopen", _fake_urlopen(payloads, offline)
    )
    got = updater.fetch_latest_version(CFG)
    assert got == "v2.0.0", f"expected v2.0.0, got {got!r}"


def test_offline_returns_none(monkeypatch):
    """Total offline -> None, and is_newer() must not report an update."""
    base = f"https://api.github.com/repos/{CFG.repo}"
    offline = {f"{base}/releases", f"{base}/releases/latest"}
    monkeypatch.setattr(
        updater.urllib.request, "urlopen", _fake_urlopen({}, offline)
    )
    got = updater.fetch_latest_version(CFG)
    assert got is None
    assert updater.is_newer(CFG, got) is False
