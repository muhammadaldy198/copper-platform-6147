#!/usr/bin/env python3
"""Write one short late-excuse line to the entry output file."""
import os

LINE = "Running late: the man ahead of me at the till is paying for forty items in coupons and small triumphs."


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
