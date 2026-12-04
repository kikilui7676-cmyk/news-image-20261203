#!/usr/bin/env python3
"""news-image-20261203 entrypoint: publish the bundled front page.

The front page is rendered offline and shipped in this repository as
entry.png. This program only copies that file into MAKEFUN_OUTPUT_DIR and
verifies the copy byte-for-byte, so the run is deterministic and needs no
network, no fonts and no third-party packages.
"""

import hashlib
import os
import shutil
import sys


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("error: bundled entry.png is missing from the repository",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if sha256_file(source) != sha256_file(target):
        print("error: copied entry.png does not match the bundled file",
              file=sys.stderr)
        return 1
    print("wrote " + target + " sha256=" + sha256_file(target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
