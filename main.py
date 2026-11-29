#!/usr/bin/env python3
"""news-image-20261129 entrypoint — "The World in One Day".

Copies the broadsheet this repository ships (entry.png, drawn by render.py
in this same build session) into the grader's output directory.

The run is fully deterministic on purpose: the image is a fixed file in the
repo, so both grader runs write the same bytes. It needs no network, reads
nothing outside this repository, and writes only entry.png inside the output
directory named by MAKEFUN_OUTPUT_DIR (default: output). Standard library
only; Python 3.13.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1048576  # the gate's 1 MiB cap


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    # Fail loudly instead of shipping an oversized file that would score
    # Valid 0 at the gate.
    size = dst.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
