#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one line (a one-sentence product review of being an adult)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic, no network.
"""
import os
import sys

LINE = "Two stars: the free trial ended at 18 and nobody told me the subscription was $3,200 a month, and it auto-renews."

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if len(LINE.split()) > MAX_WORDS:
        raise SystemExit(f"line is {len(LINE.split())} words, must be at most {MAX_WORDS}")
    if not LINE.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
