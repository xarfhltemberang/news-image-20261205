"""Write the 5 December 2026 world-news image to the output directory.

The image (entry.png, 1024x1024) ships in this repository, rendered
beforehand from an HTML newspaper layout with a headless browser.
This program only copies those exact bytes to the output directory,
so repeated grader runs are byte-identical. Standard library only,
no network access, no third-party packages.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    with open(dst, "wb") as f:
        f.write(data)
    print(f"wrote {dst} ({len(data)} bytes) - world news, 5 Dec 2026")
    return 0


if __name__ == "__main__":
    sys.exit(main())
