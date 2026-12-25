#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import os

"""Print a one-line excuse for being late to work.

The excuse is a single line of at most 140 characters (121 as written).
When an /output directory exists (the make.fun runner), the same line is
also written to /output/entry.txt.
"""

EXCUSE = (
    "Sorry, my badge died at the turnstile, so security gave me a "
    "visitor sticker, a paper map, and directions to my own desk."
)


def main():
    # Gate rules: UTF-8, exactly one line, 1-140 characters.
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert 0 < len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars, limit 140"
    print(EXCUSE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
