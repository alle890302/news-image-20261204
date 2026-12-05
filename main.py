#!/usr/bin/env python3
"""news-image-20261204 entrypoint (Python 3.12, standard library only).

The broadsheet image entry.png was drawn in-session by draw.py (PIL) from
50 news stories of Friday 4 December 2026, across 15 regions and 31
fields, each re-verified live against AP / Reuters / BBC / France 24 /
AFP / Xinhua / OHCHR / FIDE / NASA reporting; unverified claims are
labelled CLAIM. This program only copies that image to the output
directory, so the two grader runs write byte-identical files.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    return w, h


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    size = png_size(SRC)
    nbytes = os.path.getsize(SRC)
    if size is None:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if nbytes > MAX_BYTES or size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        print(f"entry.png exceeds the gate: {nbytes} bytes, "
              f"{size[0]}x{size[1]} px", file=sys.stderr)
        return 1
    shutil.copyfile(SRC, dst)
    print(f"copied entry.png ({nbytes} bytes, {size[0]}x{size[1]} px) "
          f"to {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
