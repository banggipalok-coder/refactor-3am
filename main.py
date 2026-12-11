#!/usr/bin/env python3
"""No Rollback Needed — one commit message, about 25 words.

Reads entry.txt, prints it, and copies it to output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Standard library only.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_WORDS = 30  # brief asks for about 25 words; hard cap keeps it honest
MIN_WORDS = 20


def validate(line: str) -> None:
    if not line or "\n" in line:
        raise ValueError("entry must be exactly one non-empty line")
    words = len(line.split())
    if not MIN_WORDS <= words <= MAX_WORDS:
        raise ValueError(f"entry is {words} words; limit is about 25 ({MIN_WORDS}-{MAX_WORDS})")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a single period")


def main() -> int:
    root = Path(__file__).resolve().parent
    entry = root / "entry.txt"
    try:
        line = entry.read_text(encoding="utf-8").strip()
        validate(line)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(line)
    print(f"({len(line.split())} words)")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", root / "output"))
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry, dest / "entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
