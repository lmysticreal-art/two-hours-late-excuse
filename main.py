#!/usr/bin/env python3
"""Writes one late-for-work excuse text to /output/entry.txt.

Revision: the money-escalation draft ran 27 words (over the 25-word brief)
and only stated the two hours. Final (candidate #1) accounts for all
120 minutes in exact chunks (40+50+30), keeps kid+wife+boss, and ends on
the confession twist instead of an ETA, at exactly 25 words.
"""
import os

ENTRY = (
    "Boss, sorry: 40 min negotiating my 6-year-old out of my shoes, "
    '50 min my wife hid my keys "for safety," 30 min I believed her.'
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
