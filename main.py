#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line cat review of its human to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: local out/entry.txt).
Deterministic, stdlib only, no network.
"""

import os
import sys

REVIEW = (
    "Great lap warmer, excellent 3 a.m. door service, but you keep "
    "sitting in my sunbeam — four stars."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = REVIEW.strip()
    if not (1 <= len(text) <= 120):
        print(f"entry out of gate: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
