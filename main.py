"""One Image: A Snowman Waiting in Line for Hot Coffee.

Writes the original picture entry.png (1024x1024) to /output/entry.png.
Deterministic: no network, clock, or randomness. Standard library only.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "6a982cdcb831da956512a2cfdf9d38d1735dec6515c4eec248ef041e3ae20573"
MAX_BYTES = 1024 * 1024


def digest(path):
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def output_path():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return env_path
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.png")
    return "/output/entry.png"


def check_png(path):
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is not 1024x1024")


def main():
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    if os.path.getsize(SOURCE) > MAX_BYTES or digest(SOURCE) != EXPECTED_SHA256:
        raise SystemExit("entry.png failed its size or hash guard")
    check_png(SOURCE)
    shutil.copyfile(SOURCE, path)


if __name__ == "__main__":
    main()
