#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261205 bounty.

Writes the poster image to /output/entry.png (or to the directory in
MAKEFUN_OUTPUT_DIR when that is set). Standard library only, no
network, no randomness: the image bytes come from entry.png.b64, the
single-line base64 file shipped next to this program, so every run
writes exactly the same bytes.
"""
import base64
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    encoded = (HERE / "entry.png.b64").read_text(encoding="ascii").strip()
    data = base64.b64decode(encoded)
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png.b64 does not decode to a PNG image")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
