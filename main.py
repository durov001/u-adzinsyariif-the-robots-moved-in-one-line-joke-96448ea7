#!/usr/bin/env python3
"""Robots one-line joke entry: write the joke to /output/entry.txt.

The joke: one specific household gadget quietly takes over, and the
punchline lands on its final words. Deterministic: the same bytes
every run. Standard library only. Gate: 1 to 240 characters, one line;
this entry is 134 characters, no trailing newline.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

JOKE = (
    "My rice cooker has started seasoning the rice itself and leaving me "
    "notes about my technique \u2014 last night's was signed 'with concern.'"
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
