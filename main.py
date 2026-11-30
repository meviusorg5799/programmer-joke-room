#!/usr/bin/env python3
"""Write the one-line programmer joke entry to the output directory."""

import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(
            f"error: entry source file not found: {source}\n"
            "hint: entry.txt must exist next to main.py and contain the one-line joke",
            file=sys.stderr,
        )
        return 1

    text = source.read_text(encoding="utf-8")
    line = text.rstrip("\r\n")

    if "\n" in line or "\r" in line:
        print(
            "error: entry.txt must be exactly one line (no newline or carriage return inside the joke)",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print(
            "error: entry.txt is empty or whitespace-only; provide a 1-140 character joke line",
            file=sys.stderr,
        )
        return 1
    if len(line) > 140:
        print(
            f"error: entry is {len(line)} characters; maximum allowed is 140 (gate is 1-140 chars)",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
