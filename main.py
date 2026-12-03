#!/usr/bin/env python3
"""Write the 3 December 2026 front page to the output directory.

entry.png sits next to this file; it was drawn in the build session by
draw.py. This program is standard library only — no Pillow, no system
fonts, no network — so it runs in the grader's minimal Python image.
"""
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def clear_directory(path):
    path.mkdir(parents=True, exist_ok=True)
    for item in path.iterdir():
        if item.is_file():
            item.unlink()


def main():
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    clear_directory(outdir)
    shutil.copyfile(SOURCE, outdir / "entry.png")


if __name__ == "__main__":
    main()
