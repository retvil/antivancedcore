"""Insert the crypto block (verbatim from the reference repos) into all 11
localised README Author sections, right before the Changelog heading.
Idempotent: files already carrying the BTC address are skipped."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ["ru", "uk", "kk", "de", "fr", "es", "pl", "tr", "zh", "ja", "zh-TW"]
BTC = "bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97"

BLOCK = (
    "**Crypto:**\n\n"
    f"- ₿ BTC: `{BTC}`\n"
    "- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`\n"
    "- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`\n"
    "- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`\n"
    "- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`\n\n"
)


def main() -> None:
    for lang in LANGS:
        p = ROOT / "docs" / f"README.{lang}.md"
        text = p.read_text(encoding="utf-8")
        if BTC in text:
            print(f"{lang}: already present, skipped")
            continue
        m = re.search(r"^## (?:📊|📄|📝) ", text, re.M)
        if not m:
            print(f"{lang}: no anchor, skipped")
            continue
        text = text[: m.start()] + BLOCK + text[m.start():]
        p.write_text(text, encoding="utf-8")
        print(f"{lang}: inserted")


if __name__ == "__main__":
    main()
