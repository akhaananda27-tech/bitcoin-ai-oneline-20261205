#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Print the one-line Bitcoin + AI agents prediction for next week.

Reads entry.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt),
then prints it to stdout.
"""

import os
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.txt"


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / ENTRY_FILENAME).read_text(encoding="utf-8")
    text = text.strip() + "\n"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / ENTRY_FILENAME).write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
