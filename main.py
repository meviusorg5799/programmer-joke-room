#!/usr/bin/env python3
"""Write the one-line programmer joke entry to the output directory."""

import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(f"error: entry source file not found: {source}", file=sys.stderr)
        return 1

    text = source.read_text(encoding="utf-8")
    line = text.rstrip("\r\n")

    if "\n" in line or "\r" in line:
        print("error: entry.txt must contain a single line", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry.txt must not be empty or only whitespace", file=sys.stderr)
        return 1
    if len(line) > 140:
        print(
            f"error: entry is {len(line)} characters; maximum is 140",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
