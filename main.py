#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM (make.fun, free entry).

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os

# The fridge has seen things. Mostly cheese-related things.
LINE = (
    "Family update: the cheese has been visited four times tonight, "
    "and at this point I'm not a fridge, I'm an accomplice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
