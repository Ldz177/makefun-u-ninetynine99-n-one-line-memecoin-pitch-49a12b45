#!/usr/bin/env python3
"""One-Line Memecoin Pitch — deterministic entry writer.

Writes a single hard-coded, original memecoin pitch to /output/entry.txt.
No randomness, no clock, no network: every run produces identical bytes.
"""

import os

PITCH = "PotatoCoin ($SPUD): Backed 1:1 by real potatoes in an Idaho warehouse \u2014 edible, redeemable, and up 12% since lunch."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 160, "pitch must be 1-160 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
