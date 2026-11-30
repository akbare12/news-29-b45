#!/usr/bin/env python3
"""Entry program for news-image-20261129 (b45): copy the rendered front
page to the output directory. Standard library only, so it runs in the
grader's stdlib-only sandbox with no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")

os.makedirs(os.path.dirname(DST), exist_ok=True)
shutil.copyfile(SRC, DST)  # byte-identical copy; draw.py already rendered it
