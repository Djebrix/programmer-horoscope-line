#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single original horoscope line to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

LINE = (
    "Mercury enters your standup this week: the stars say your pull request "
    "will be approved, but only after the reviewer finds the bug you already "
    "fixed twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
