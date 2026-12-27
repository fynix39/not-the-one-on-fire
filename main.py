#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — one-line entry.

Writes the detector's review of Friday's dinner to entry.txt in the
output directory the grader provides (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os

LINE = (
    "★☆☆☆☆ Fourth Friday running: the bacon's cremated, the chef's on a "
    "chair waving a tea towel at me — sweetheart, I'm not the one on fire."
)


def check(line: str) -> None:
    # Gate: UTF-8 text of 1..180 characters, one line, not only whitespace.
    if not 1 <= len(line) <= 180 or "\n" in line or not line.strip():
        raise ValueError(f"line fails the gate: {len(line)} chars")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
