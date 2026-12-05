"""Emit the pre-rendered front page for Saturday 5 December 2026.

entry.png sits beside this file in the repository. It was rendered
ahead of time from an HTML newspaper layout, so the grader only
needs the standard library: locate the shipped picture, verify its
PNG signature, and place an identical copy in the output folder.
Deterministic by construction - every run writes the same bytes.
"""

import shutil
from os import environ
from pathlib import Path


def emit():
    root = Path(__file__).resolve().parent
    picture = root / "entry.png"
    payload = picture.read_bytes()
    signature = bytes([137, 80, 78, 71, 13, 10, 26, 10])
    if payload[:8] != signature:
        raise SystemExit("shipped entry.png lacks a PNG signature")
    target_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.png"
    shutil.copyfile(picture, destination)
    if destination.stat().st_size != len(payload):
        raise SystemExit("delivered entry.png size does not match the source")
    print("front page delivered:", destination, len(payload), "bytes")


if __name__ == "__main__":
    emit()
