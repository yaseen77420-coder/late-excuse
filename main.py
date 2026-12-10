#!/usr/bin/env python3
"""Entry for "The Funniest One-Line Excuse for Being Late".

Writes exactly one line (at most 120 characters) to /output/entry.txt:
the funniest excuse for being late.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 120  # the sealed scorer's limit for this bounty

LINE = "I was on time, but my GPS took a shortcut through 2019."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
