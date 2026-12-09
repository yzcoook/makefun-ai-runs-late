#!/usr/bin/env python3
"""Write one line -- the funniest excuse an AI assistant can give for
being late to work -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "Sorry I\u2019m late \u2014 I was stuck in a context-window traffic jam behind three other AIs all explaining the same meeting to each other."

# The gate requires one line of 1-140 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 140, "entry line must be a single line of 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
