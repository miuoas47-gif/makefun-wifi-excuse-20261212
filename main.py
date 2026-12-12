#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping."""

import os

# The router's own defence: first person, specific, and entirely unrepentant.
LINE = (
    "I didn't drop you — I clocked out for 30 seconds because your fridge, microwave, "
    "and 47 smart bulbs all started shouting over me like a family group chat at 2 a.m."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
