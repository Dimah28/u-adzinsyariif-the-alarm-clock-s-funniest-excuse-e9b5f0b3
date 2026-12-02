#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — one-line entry for make.fun.

The alarm clock speaks for itself: it did ring, but after the ninth
snooze its button unionized and went on strike. One line, one voice,
no excuses from anyone else.

Writes exactly one line (78 characters, inside the 1-100 gate) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Standard library only; deterministic; no network access.
"""

import os

ENTRY = "I did ring, but after the ninth snooze my button unionized and went on strike."


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 100):
        raise ValueError("entry must be 1-100 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
