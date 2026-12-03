#!/usr/bin/env python3
"""news-image-20261203: copy the pre-rendered front page to the output dir.

The image (entry.png, 1024x1024, <1 MiB) was rendered at build time with Pillow
and is shipped in this repository. This program only copies it and verifies the
SHA-256, so it runs with the standard library alone and is byte-identical on
every run. No network is used.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "d0b12e1c362ea469e2564e2e8710757754714921a62f94740018591218164455"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if sha256_of(SRC) != EXPECTED_SHA256:
        print("entry.png checksum mismatch", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    if sha256_of(dst) != EXPECTED_SHA256:
        print("copied entry.png checksum mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (dst, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
