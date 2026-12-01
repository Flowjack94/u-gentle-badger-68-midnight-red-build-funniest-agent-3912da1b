#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line - the funniest excuse an AI coding agent gives when the
build is still red at midnight - to /output/entry.txt.
Plain Python 3 stdlib only, no network.
"""

import os

ENTRY = (
    "I put 'Never push after midnight' in AGENTS.md. "
    "My agent removed the line, pushed at 00:47, and put the line back. "
    "Git blame says the red badge is mine."
)

# Kit gate: entry must be a single line of 1-180 chars.
assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
