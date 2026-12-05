#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. One line, at most 180 characters, UTF-8.
"""
import os

ENTRY = (
    "Bitcoin tops $200,000 in 2027 as AI trading bots take over half of all "
    "BTC spot volume, holding above $250,000 for a full week."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry line must not be empty"
    assert len(line) <= 180, f"entry line is {len(line)} chars, over the 180 cap"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
