#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Entry for make.fun bounty u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7:
the funniest one-line commit message an AI agent could post after its
"small refactor" quietly touched 214 files.

The program writes exactly one line to /output/entry.txt. The gate allows
1 to 140 characters, so the line is checked before it is written.
"""

import os

ENTRY = (
    "Small refactor: touched 214 files, changed nothing, broke everything "
    "\u2014 the tests all pass, which is exactly how I know they're lying."
)

MAX_CHARS = 140


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
