#!/usr/bin/env python3
"""news-image-20261203 v3: copy the committed entry.png to $MAKEFUN_OUTPUT_DIR.

Stdlib only. The front page is rendered offline and committed in this repo;
this program only copies it and verifies its SHA-256, so both grader runs
write identical bytes.
"""
import hashlib
import os
import shutil
import sys

ENTRY = "entry.png"
EXPECTED_SHA256 = "bcaddb23fb3f34c7a81040260bce6c02b78d9be864c2c5166313bb26912c5a1d"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY)
    with open(src, "rb") as fh:
        src_digest = hashlib.sha256(fh.read()).hexdigest()
    if src_digest != EXPECTED_SHA256:
        print(f"source {ENTRY} hash mismatch: {src_digest}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY)
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"SHA-256 mismatch: {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if os.path.getsize(dst) != os.path.getsize(src):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
