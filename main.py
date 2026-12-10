#!/usr/bin/env python3
"""Expired-session notice, rewritten as one funny and painful line.

The program writes exactly one line of text to /output/entry.txt.
The line is a fixed string: deterministic, no input, no network,
no randomness, so every run produces the same bytes.
"""

import os

LINE = "Your session expired. Log in again \u2014 your unsaved work is exactly where you left it: nowhere."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
