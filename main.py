#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single excuse line to /output/entry.txt.

Deterministic: no clock, no randomness, no network, no file metadata —
the same fixed line is written on every run, byte for byte.

The line is 133 characters, inside the 1-140 character gate.
"""
import os

LINE = "Sorry I'm late — my politeness update installed overnight, so I apologized 312 times to the login screen before it let me start work."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
