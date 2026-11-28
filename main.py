"""Entry point for the news-image-20261127 bounty (Node-free, Python 3.13).

The image is drawn by build_poster.py and shipped as entry.png beside
this file. This program only places that exact file at the output path
the grader reads, so both runs write identical bytes.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
size = os.path.getsize(DST)
if size > 1048576:
    sys.exit(f"entry.png is {size} bytes, over the 1 MiB limit")
print(f"wrote {DST} ({size} bytes)")
