#!/usr/bin/env python3
"""Teal Ledger Three: Friday 4 December 2026 world news in one image.

Standard library only. The image was rendered at build time by gen.py and
ships in this repository as entry.png; this program copies it to the
output directory the harness provides."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
