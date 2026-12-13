#!/usr/bin/env python3
"""Write one exact Bitcoin price call for Friday 18 Dec 2026.

The line pairs a single checkable USD figure with one concrete
positioning reason: the Dec 18 weekly options expiry pins max pain
near $52,000, which pulls spot upward into settlement. The output
is a fixed literal, so every run writes identical bytes.
"""

import os
import sys

ENTRY = (
    "BTC $51,400 on Fri Dec 18: $2.33B of Dec 18 weekly options "
    "pin max pain at $52,000 into the 08:00 UTC expiry."
)


def check(entry: str) -> None:
    """Fail loudly rather than write a line the gate would refuse."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} chars, gate allows 1-160")
    if not entry.strip():
        raise ValueError("entry is only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    check(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
