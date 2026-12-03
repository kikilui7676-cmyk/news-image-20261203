"""news-image-20261203: front page of 3 December 2026 world news.

The entry image is a finished 1024x1024 PNG (45 stories, 11 regions).
This program does no rendering: it copies the finished image into the
directory named by MAKEFUN_OUTPUT_DIR and verifies the copy byte for byte
against the known SHA-256 digest before reporting success.

Standard library only.
"""

import hashlib
import os
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

CHUNK_BYTES = 1 << 16


@dataclass(frozen=True)
class EntrySpec:
    """Everything that identifies the finished entry image."""

    filename: str
    sha256: str
    size_bytes: int = 151773


ENTRY = EntrySpec(
    filename="entry.png",
    sha256=(
        "d0b12e1c362ea469e2564e2e8710757754714921a62f94740018591218164455"
    ),
)


def prepare_output_dir() -> Path:
    """Return the output directory from the environment, creating it."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    target = Path(raw)
    target.mkdir(parents=True, exist_ok=True)
    return target


def find_source(spec: EntrySpec) -> Path:
    """Return the path of the entry image next to this script."""
    here = Path(__file__).resolve().parent
    source = here / spec.filename
    if not source.is_file():
        raise SystemExit(f"entry image not found: {source}")
    return source


def sha256_of(path: Path) -> str:
    """Return the hex SHA-256 digest of a file, read in chunks."""
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(CHUNK_BYTES)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def require_digest(path: Path, expected: str, label: str) -> str:
    """Return the digest of path, aborting unless it matches expected."""
    actual = sha256_of(path)
    if actual != expected:
        raise SystemExit(
            f"{label} digest mismatch: expected {expected}, got {actual}"
        )
    return actual


def place_entry(source: Path, destination: Path) -> Path:
    """Copy the entry image to the destination path and return it."""
    shutil.copyfile(source, destination)
    return destination


def verify_pair(spec: EntrySpec, source: Path, destination: Path) -> None:
    """Abort unless source and destination both match the known digest."""
    require_digest(source, spec.sha256, "source entry.png")
    require_digest(destination, spec.sha256, "output entry.png")


def main() -> int:
    out_dir = prepare_output_dir()
    source = find_source(ENTRY)
    destination = out_dir / ENTRY.filename

    place_entry(source, destination)
    verify_pair(ENTRY, source, destination)

    print(f"wrote {destination} ({ENTRY.sha256[:12]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
