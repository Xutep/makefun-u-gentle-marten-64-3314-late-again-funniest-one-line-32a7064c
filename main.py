#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single line -- the funniest excuse for being late to work --
to /output/entry.txt. Deterministic, standard library only: the text is
a fixed constant, so every run produces byte-identical output.
"""

import os
import sys

EXCUSE = (
    "My smart lock decided I was an intruder, so I spent the morning "
    "proving to customer support that I live in my own flat."
)


def main() -> int:
    text = EXCUSE
    if not (1 <= len(text) <= 159):
        print(f"entry is {len(text)} characters, must be 1-159", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
