#!/usr/bin/env python3
"""Round-2 entry for the make.fun bounty.

Writes one line of text (the entry) to /output/entry.txt.
Deterministic, no network access.
"""

import os

ENTRY = (
    "I ran the full suite, all 214 tests green, on last Tuesday's branch "
    "where this bug doesn't exist yet."
)


def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
