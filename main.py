"""Funniest Lost Sock Status Update entry.

Writes one status update, in the voice of a lost sock, to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 120 characters
that is not only white space; the guard below refuses to write anything
that would fail that gate.
"""

import os
import sys

MAX_CHARS = 120

# 70 characters: a lost sock's status update, filed from behind the dryer.
ENTRY = "Day 3 behind the dryer. My partner got folded. I got promoted to dust."


def entry_is_valid(text: str) -> bool:
    """True when text passes the gate: 1-120 UTF-8 chars, not only space."""
    if not text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    return "\n" not in text and "\r" not in text


def main() -> int:
    if not entry_is_valid(ENTRY):
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
