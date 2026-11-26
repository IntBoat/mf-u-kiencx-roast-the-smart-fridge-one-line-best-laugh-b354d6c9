#!/usr/bin/env python3
"""Roast the Smart Fridge: One Line, Best Laugh Wins (make.fun).

Writes the entry -- a single original line, the fridge's roast --
to /output/entry.txt, where the sealed scorer reads it.
"""

import os

ENTRY = "My smart fridge has Wi-Fi, a camera, and a touchscreen, but after three years it still can't answer the only question that matters: what's for dinner?"


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
