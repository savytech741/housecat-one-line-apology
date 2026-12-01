#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

make.fun bounty entry (program/v1). Writes one single sentence - the
apology a housecat gives after knocking a full cup of coffee onto a
keyboard, with no genuine regret anywhere in it - to stdout and to
$MAKEFUN_OUTPUT_DIR/entry.txt (./entry.txt when run locally).
"""

import os

SENTENCE = (
    "I knocked your full cup of coffee onto the keyboard because it was "
    "squatting on my warm spot, and your password was due for a change anyway."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
