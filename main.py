#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205.

Copies the entry image beside this file to /output/entry.png (or to
MAKEFUN_OUTPUT_DIR when set, for local runs). Standard library only,
no network, deterministic: the same bytes every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, os.path.join(OUT, "entry.png"))
