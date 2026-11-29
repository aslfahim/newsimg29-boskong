#!/usr/bin/env python3
"""news-image-20261129 entrypoint for @boskong.

24-HOUR CLOCK DIAL: the world news of Sunday 29 November 2026 as one
day on a clock face, with 38 dated stories in UTC hour order.

Stdlib only. Copies the pre-rendered entry.png shipped in this repo
into $MAKEFUN_OUTPUT_DIR after checking its PNG magic bytes, its IHDR
dimensions (at most 1024x1024) and its size (at most 1 MiB).
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        return fail("entry.png missing from repository")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % size)

    with open(src, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        return fail("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        return fail("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # Re-check the copy we actually wrote, so a partial write is caught.
    if os.path.getsize(dst) != size:
        return fail("copied entry.png has the wrong size")
    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
