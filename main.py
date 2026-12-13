#!/usr/bin/env python3
"""Writes one game character's Yelp review of its player to entry.txt.

The joke lands from the village guard's perspective: years of loyal
service repaid with looting, a marriage of convenience, and the bill.
"""
import os

LINE = (
    "★☆☆☆☆ Three years I've guarded this village. He arrived, looted my house, "
    "married my sister for a buff, and left me the wedding bill."
)


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
