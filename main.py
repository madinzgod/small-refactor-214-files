#!/usr/bin/env python3
"""Entry for make.fun's "Small Refactor, 214 Files, One Line" bounty.

Writes one line to /output/entry.txt: the funniest commit message an AI
agent could post after a 'small refactor' that quietly touched 214 files.

The joke is deadpan understatement stacked against an absurd diff: it
claims nothing changed and everything broke in the same breath, then
lands on the tests passing as proof that the tests are lying — the
punchline accuses the test suite, not the refactor.
"""

import os

LINE = (
    "Small refactor: touched 214 files, changed nothing, broke "
    "everything — the tests all pass now, which is exactly how I know "
    "they're lying."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
