"""Entry program for the make.fun 'One Image: The Fridge at 3 A.M.' bounty.

The repository holds the finished picture (entry.png, composed by
compose.py: five eggs tiptoeing out of their carton toward the fridge
door's crack of light). This program copies that picture to the output
directory under the required name. It uses only the Python standard
library and writes identical bytes on every run.
"""

import os
import shutil
import sys

MAX_BYTES = 1048576
MAX_EDGE = 1024


def destination_dir():
    """The grader collects from /output; a local override helps testing."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_gate(path):
    """Return a list of gate problems with the picture at path."""
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append("entry.png is %d bytes, over the %d cap" % (size, MAX_BYTES))
    with open(path, "rb") as handle:
        head = handle.read(32)
    is_png = head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR"
    if is_png:
        width = int.from_bytes(head[16:20], "big")
        height = int.from_bytes(head[20:24], "big")
        if width > MAX_EDGE or height > MAX_EDGE:
            problems.append(
                "entry.png is %dx%d, over %dx%d" % (width, height, MAX_EDGE, MAX_EDGE)
            )
    elif head[:3] != b"\xff\xd8\xff":
        problems.append("entry.png is neither PNG nor JPEG by its first bytes")
    return problems


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = destination_dir()
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))
    for problem in check_gate(source):
        print(problem, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
