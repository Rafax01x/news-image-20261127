#!/usr/bin/env python3
"""News-image entry: ship the rendered front page to the output folder,
after proving it is a genuine PNG inside the competition's limits.
Python 3.13, standard library only. No network, no input, deterministic:
the same entry.png bytes leave on every run.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
IMAGE = Path(__file__).resolve().parent / "entry.png"


def bad(msg):
    raise SystemExit(msg)


def main():
    data = IMAGE.read_bytes()

    # A PNG always opens with these eight bytes.
    magic = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    if data[:8] != magic:
        bad("entry.png is not a PNG file")

    # The IHDR chunk stores width then height, big-endian, at bytes 16
    # and 20. Bytes 12..15 must spell IHDR, or this is not a PNG at all.
    if data[12:16] != b"IHDR":
        bad("entry.png has no IHDR chunk")
    w, h = struct.unpack(">II", data[16:24])
    if w != h:
        bad(f"image is {w}x{h}, it must be square")
    if w > 1024:
        bad(f"image is {w}x{h}, over the 1024x1024 limit")
    if len(data) > 1048576:
        bad(f"image is {len(data)} bytes, over the 1 MiB limit")

    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(IMAGE, os.path.join(OUT_DIR, "entry.png"))
    print(f"wrote entry.png: {w}x{h}, {len(data)} bytes")


if __name__ == "__main__":
    main()
