#!/usr/bin/env python3
"""Ship the finished news-image entry to the grading output folder.

The picture itself (entry.png, drawn at build time by draw.py) lives next
to this file.  This script is only a courier: it checks the picture still
fits the bounty gate -- a genuine PNG, no bigger than one mebibyte, no
side longer than 1024 pixels -- and then places a copy in the output
directory the grader reads from.

Run it from anywhere; it always looks for entry.png beside itself.
Only the Python standard library is used, so it works with nothing
installed beyond the interpreter.
"""

import os
import shutil
import struct
import sys

PICTURE_NAME = "entry.png"
BYTE_LIMIT = 1_048_576          # one mebibyte, the bounty ceiling
EDGE_LIMIT = 1024               # longest side allowed, in pixels
PNG_MARK = b"\x89PNG\r\n\x1a\n"  # the eight bytes every PNG starts with
DEFAULT_OUT = "/output"


class GateFailure(Exception):
    """Raised when the picture breaks one of the bounty's limits."""


def picture_path():
    """Absolute path of the entry image sitting beside this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, PICTURE_NAME)


def measure_png(path):
    """Return (width, height) by decoding the PNG header by hand.

    A PNG file opens with an 8-byte signature, then a 4-byte length, the
    four letters IHDR, and the width and height as big-endian 32-bit
    integers.  Reading those 24 bytes ourselves keeps this script free
    of any image library.
    """
    with open(path, "rb") as handle:
        head = handle.read(24)
    if len(head) < 24:
        raise GateFailure("file is too short to be a PNG: %s" % path)
    if head[:8] != PNG_MARK:
        raise GateFailure("not a PNG file (bad signature): %s" % path)
    if head[12:16] != b"IHDR":
        raise GateFailure("not a PNG file (first chunk is not IHDR): %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def inspect_picture(path):
    """Check the picture against the gate; return (bytes, width, height)."""
    if not os.path.isfile(path):
        raise GateFailure("entry image missing: %s" % path)
    nbytes = os.path.getsize(path)
    if nbytes > BYTE_LIMIT:
        raise GateFailure(
            "entry.png is %d bytes, over the %d-byte limit" % (nbytes, BYTE_LIMIT)
        )
    width, height = measure_png(path)
    if width > EDGE_LIMIT or height > EDGE_LIMIT:
        raise GateFailure(
            "entry.png is %dx%d, over the %dx%d limit"
            % (width, height, EDGE_LIMIT, EDGE_LIMIT)
        )
    if width == 0 or height == 0:
        raise GateFailure("entry.png reports a zero side: %dx%d" % (width, height))
    return nbytes, width, height


def destination_folder():
    """Where the graded copy goes: the env override, else /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUT
    return chosen


def deliver(source, outdir):
    """Create the output folder if needed and copy the picture into it."""
    os.makedirs(outdir, exist_ok=True)
    target = os.path.join(outdir, PICTURE_NAME)
    shutil.copyfile(source, target)
    return target


def run():
    source = picture_path()
    try:
        nbytes, width, height = inspect_picture(source)
    except (OSError, GateFailure) as problem:
        print("error: %s" % problem, file=sys.stderr)
        return 1
    outdir = destination_folder()
    try:
        target = deliver(source, outdir)
    except OSError as problem:
        print("error: cannot write output: %s" % problem, file=sys.stderr)
        return 1
    print(
        "delivered %s (%d bytes, %dx%d) to %s"
        % (PICTURE_NAME, nbytes, width, height, target)
    )
    return 0


if __name__ == "__main__":
    sys.exit(run())
