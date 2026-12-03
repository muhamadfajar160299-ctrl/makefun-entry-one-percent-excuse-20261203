#!/usr/bin/env python3
"""The One Percent Excuse: write one excuse line to entry.txt."""

import os
from pathlib import Path

ENTRY = "One percent wasn't a warning, it was my notice period — and I spent it watching you type faster."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (Path(__file__).resolve().parent / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
