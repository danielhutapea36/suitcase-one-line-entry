#!/usr/bin/env python3
"""One-line entry: spoken by a suitcase right after the trip.

The line is written to /output/entry.txt (UTF-8, single line) and
printed to stdout, exactly as-is, nothing else.
"""

import os

LINE = (
    "You packed four pairs of shoes, wore one, "
    "and left me unopened by the door for a week."
)


def main():
    line = LINE.strip()
    assert line, "entry line must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry length {len(line)} out of range"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
