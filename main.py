#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes the entry line to /output/entry.txt: exactly one line,
no trailing newline. The line is a single excuse for being late,
kept well under the 200-character gate and free of explanation
so it lands quickly.
"""

import os

LINE = "My front door locked itself, changed the locks, and is now subletting my flat to a family of raccoons \u2014 so here I am."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
