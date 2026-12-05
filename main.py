#!/usr/bin/env python3
"""Entry point for news-image-20261204 (Python 3.13, standard library only).

Copies the poster committed in this repository to the output directory
as entry.png, then prints the gate limits it satisfies so a local run
shows problems before submit.
"""
import os
import shutil
import struct
import sys
import zlib

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return (width, height)


def png_chunks_ok(path):
    """True when every PNG chunk's CRC matches and the file ends with IEND.

    The gate refuses a truncated file, so check the whole structure here
    instead of only the header: walk the chunks, verify each CRC, and
    require the IEND chunk as the last one.
    """
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    pos, seen_iend = 8, False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return False
        (crc,) = struct.unpack(">I", data[end - 4:end])
        if zlib.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF != crc:
            return False
        if ctype == b"IEND":
            seen_iend = True
            return seen_iend and end == len(data)
        pos = end
    return False


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "poster.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    dims = png_size(dst)
    print(f"copied poster.png -> {dst} ({size} bytes, {dims[0]}x{dims[1]} px)")
    problems = []
    if size > MAX_BYTES:
        problems.append(f"over 1 MiB: {size} bytes")
    if dims and (dims[0] > MAX_SIDE or dims[1] > MAX_SIDE):
        problems.append(f"over 1024x1024: {dims[0]}x{dims[1]}")
    if not dims:
        problems.append("not a PNG")
    elif not png_chunks_ok(dst):
        problems.append("PNG chunks fail CRC or lack a trailing IEND")
    if problems:
        print("gate would refuse entry.png: " + "; ".join(problems), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
