#!/usr/bin/env python3
"""Entry point for the make.fun bounty
"u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8".

Copies the pre-rendered entry image (entry.png, committed in this
repository) to /output/entry.png.

STDLIB ONLY: the grader runs python3.13 with no third-party packages
(no Pillow), so this file imports nothing beyond the standard library.
The picture itself is drawn by draw.py (Python + Pillow) at build time;
this entry point only ships the finished PNG.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing from repository", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(DST)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST, os.path.getsize(DST), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
