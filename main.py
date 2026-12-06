#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205 (v2).

Writes the pre-rendered front page to the output directory. The image
is shipped in this repository as base64 text (entry.png.b64) because
the upload path cannot carry binary files; decoding is deterministic,
so both grader runs write identical bytes. Standard library only.
No network is used; the program only reads the bundled file.
"""

import base64
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png.b64"), "r", encoding="ascii") as f:
        raw = base64.b64decode("".join(f.read().split()))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(raw)


if __name__ == "__main__":
    main()
