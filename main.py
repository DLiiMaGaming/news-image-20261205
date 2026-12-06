#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205.

The entry image ships as base64 text in entry.png.b64 (the GitHub push
path mangles raw binary, so the image travels as text); this program
decodes it and writes it to /output/entry.png (or to MAKEFUN_OUTPUT_DIR
when set, for local runs). Standard library only, no network,
deterministic: the same bytes every run.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
with open(SRC, "rb") as handle:
    data = base64.b64decode(handle.read())
with open(os.path.join(OUT, "entry.png"), "wb") as handle:
    handle.write(data)
