#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one exact SOL/USD call for tomorrow (December 10, 2026) plus its
single catalyst to /output/entry.txt. Deterministic: the same line on
every run, stdlib only, no network, no input files.
"""

import os

CALL = (
    "SOL $59.40 tomorrow, December 10: November CPI holds at 3.7%, "
    "the $63.27 bounce caps out, and perp longs unwind into zero spot ETF bids."
)


def main():
    # Gate guard: the sealed gate rejects anything outside 1-160 chars
    # or more than one line, so fail loudly here instead of shipping
    # an entry the judge never sees.
    line = CALL.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line.encode("utf-8")) <= 160, (
        f"entry must be 1-160 UTF-8 bytes, got {len(line.encode('utf-8'))}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
