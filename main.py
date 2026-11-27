"""Entry program for the 27 November 2026 news-image bounty.

Copies the finished front page (entry.png, drawn by draw.py at build
time) to the output directory. Standard library only, no network, and
the copy is byte for byte, so two runs write identical files.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os


def copy_bytes(source, target):
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            chunk = src.read(65536)
            if not chunk:
                break
            dst.write(chunk)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    copy_bytes(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
