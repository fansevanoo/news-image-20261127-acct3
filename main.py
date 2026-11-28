#!/usr/bin/env python3
"""Entry point for news-image-20261127, account 3 (fansevanoo).

Copies the pre-drawn entry.png sitting next to this file into the output
directory. No network, no randomness: every run writes the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
