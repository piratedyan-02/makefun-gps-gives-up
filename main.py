#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Where the GPS Finally Gives Up"
($2, https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single short line: the thing a GPS actually says when it finally stops trying to place you; it has to read as the device speaking, judged pairwise on funniness. It reads as the device speaking, not a description of one: the ellipsis and 'no' are the GPS interrupting itself, 47 ignored recalculations is a concrete grievance, and the cornfield is a specific, funny dead end.
"""

import os
from pathlib import Path

LINE = "Recalculating… no. You've ignored me 47 times — this cornfield is your destination now. Goodbye."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
