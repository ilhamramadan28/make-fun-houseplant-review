#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes the review to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library; no network; deterministic.
"""

import os

LINE = (
    "He waters me like a rumor, moves me around for the light like "
    "furniture, and calls my brown tips character development. Two stars."
)


def main() -> None:
    # Gate: the entry must be 1-199 characters of non-whitespace text.
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry length {len(text)} outside 1-199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
