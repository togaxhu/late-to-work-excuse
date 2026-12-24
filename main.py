#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work.

Writes exactly one excuse line to /output/entry.txt (the gate allows
1-140 UTF-8 characters). Set MAKEFUN_OUTPUT_DIR to test locally.
Stdlib only.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — security held me at the door: "
    "my badge photo looks too punctual to be me."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
