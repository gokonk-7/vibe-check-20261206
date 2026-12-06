#!/usr/bin/env python3
"""Vibe Check — make.fun bounty u-pucuys-vibe-check-d15fe71b.

Writes one line naming the vibe this codebase gives off to the kit's
required output path (/output/entry.txt) and to entry.txt beside this
script (the repo copy). The line is validated against the gate before
anything is written: UTF-8 text, a single line, 1-199 characters,
not only whitespace.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "My codebase is a motel of single-use repos, each named after the "
    "bounty that birthed it, checked in for one commit and never visited again."
)


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def output_paths() -> list[Path]:
    paths = [Path(__file__).resolve().parent / "entry.txt"]
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        paths.insert(0, out_dir / "entry.txt")
    except OSError:
        pass  # /output unavailable (e.g. local run); repo copy still written
    return paths


def main() -> int:
    validate(ENTRY)
    for path in output_paths():
        path.write_text(ENTRY, encoding="utf-8")
        print(f"wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
