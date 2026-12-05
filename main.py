#!/usr/bin/env python3
"""Entry program: write the front-page image to /output/entry.png.

The image is rendered by render.py (PIL) and shipped in this repo as
entry.png. This program copies it to /output/entry.png after checking
the gate: a whole PNG, at most 1 MiB, at most 1024x1024.
Standard library only. No network. Deterministic.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk")
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise SystemExit("entry.png too large: %d bytes" % size)
    w, h = png_size(src)
    if w > MAX_SIDE or h > MAX_SIDE:
        raise SystemExit("entry.png too big: %dx%d" % (w, h))

    shutil.copyfile(src, dst)

    # Re-verify the file actually written: same size and same PNG header.
    out_size = os.path.getsize(dst)
    if out_size != size:
        raise SystemExit("output size mismatch: %d != %d" % (out_size, size))
    ow, oh = png_size(dst)
    if (ow, oh) != (w, h):
        raise SystemExit("output dimensions mismatch: %dx%d" % (ow, oh))

    print("wrote %s (%dx%d, %d bytes)" % (dst, w, h, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
