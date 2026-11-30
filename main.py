#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Writes the pre-generated cute dog picture to /output/entry.png.

Standard library only: the grading sandbox has no third-party packages
(the scorer environment does not provide Pillow), so the picture is
shipped pre-computed as dog.png and copied verbatim.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(path):
    """Return (width, height) from a PNG's IHDR chunk, or None."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != PNG_SIGNATURE or len(header) < 33:
        return None
    _length, _ctype = struct.unpack(">I4s", header[8:16])
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print("error: %s not found" % SOURCE, file=sys.stderr)
        return 1
    dims = read_png_dimensions(SOURCE)
    if dims is None:
        print("error: %s is not a valid PNG" % SOURCE, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print("Wrote %s (%d bytes, %dx%d)" % (OUTPUT, size, dims[0], dims[1]))
    return 0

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
