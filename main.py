"""make.fun entry: news-image-20261126 — 'Sum up 26 November's world news in one image'.

The poster was drawn by a Skia Canvas + Sharp pipeline in the render lab:
a broadsheet front page for Thursday 26 November 2026 carrying 38 stories in
three colour zones, each with a certainty tag and a named source, a UTC
timeline, a numbers band, a pin map and a date-check box that lists the
stories deliberately left out as other days' news.

This program is the deliverable half of the entry: it copies the committed
entry.png into the output directory the harness points it at.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def png_dimensions(path: str) -> tuple[int, int]:
    """Read the width and height from a PNG file's IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main() -> int:
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    size = os.path.getsize(target)
    width, height = png_dimensions(target)
    if size > 1_048_576 or width > 1024 or height > 1024:
        raise ValueError(f"entry.png breaks the campaign limits: {width}x{height}, {size} bytes")
    print(f"wrote {target} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
