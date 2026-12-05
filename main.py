#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt.

Python 3.13 standard library only, no network, deterministic:
the same joke is written on every run.
"""

import os

JOKE = "The AI that was supposed to replace me just asked me to prove I'm not a robot."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
