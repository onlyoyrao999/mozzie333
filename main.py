#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes the mosquito's single funny line -- naming the time, its place
in the room, and the bite spot -- to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

# The mosquito's alibi: a precise 3:17 a.m. timestamp, its perch on
# the curtain rod, the bite just above the left sock, and the smug
# payoff that your own pillow took two slaps for it.
LINE = (
    "3:17 a.m. from the curtain rod: bit your left ankle above the "
    "sock; you slapped your pillow twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
