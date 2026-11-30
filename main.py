#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Writes the pre-generated cute dog picture to /output/entry.png.

Standard library only: the grading sandbox has no third-party packages
(the scorer environment does not provide Pillow), so the picture is
shipped pre-computed as dog.png and copied verbatim.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print("Wrote %s (%d bytes)" % (OUTPUT, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
