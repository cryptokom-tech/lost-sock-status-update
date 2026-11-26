"""Funniest Lost Sock Status Update entry.

Writes one status update, in the voice of a lost sock, to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 120 characters
that is not only white space; the guard below refuses to write anything
that would fail that gate.
"""

import os
import sys

MAX_CHARS = 120

ENTRY = "Day 3 behind the dryer. My partner got folded. I got promoted to dust."


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
