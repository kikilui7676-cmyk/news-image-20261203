#!/usr/bin/env python3
"""news-image-20261203 entry: copy the pre-rendered front page to the output dir.

The entry image (entry.png, 1024x1024, a broadsheet front page summing up the
world news of Thursday 3 December 2026: 46 stories across 12 regions) is built
ahead of time and shipped in this repository. This program only copies it to
$MAKEFUN_OUTPUT_DIR/entry.png and verifies the copy, using the standard
library only, so it runs identically in the grader's offline environment.

Checks performed before and after the copy:
  * the file starts with the PNG signature and ends with the IEND chunk,
  * its IHDR chunk reports width/height within the 1024x1024 gate,
  * its size is at most 1 MiB (1048576 bytes),
  * the bytes written to the output path hash to the same SHA-256 as the source.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576          # 1 MiB image gate
MAX_DIMENSION = 1024         # 1024x1024 image gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Return (width, height) from the IHDR chunk of a PNG byte string."""
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    if data[-12:] != struct.pack(">I4s", 0, b"IEND") + data[-4:]:
        raise ValueError("not a whole PNG file: IEND trailer missing")
    length, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a PNG file: first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    dest_path = os.path.join(out_dir, "entry.png")

    with open(source_path, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        raise SystemExit(
            "entry.png is %d bytes, over the %d-byte gate" % (len(data), MAX_BYTES)
        )
    width, height = png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit(
            "entry.png is %dx%d, over the %dx%d gate"
            % (width, height, MAX_DIMENSION, MAX_DIMENSION)
        )

    os.makedirs(out_dir, exist_ok=True)
    with open(dest_path, "wb") as handle:
        handle.write(data)

    with open(dest_path, "rb") as handle:
        written = handle.read()
    if sha256_hex(written) != sha256_hex(data):
        raise SystemExit("output hash mismatch: copy is not byte-identical")
    out_width, out_height = png_dimensions(written)
    if (out_width, out_height) != (width, height):
        raise SystemExit("output dimensions mismatch: copy is not identical")

    print("entry.png: %dx%d, %d bytes" % (width, height, len(data)))
    print("sha256: %s" % sha256_hex(data))
    print("wrote %s" % dest_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
