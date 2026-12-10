#!/usr/bin/env python3
"""Write a one-line joke about robots taking over daily life."""

import os

def get_joke():
    return "My kettle won't boil until I've passed my morning performance review — apparently my sleep score was 'below expectations.'"


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(get_joke())


if __name__ == "__main__":
    main()
