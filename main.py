"""Salute and Snack: the world's worst guard dog, happily on duty."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "artwork.png")
TARGET = "/output/entry.png"
LIMIT = 1024 * 1024


def main():
    size = os.path.getsize(SOURCE)
    assert 0 < size <= LIMIT, f"artwork is {size} bytes, limit {LIMIT}"
    with open(SOURCE, "rb") as fh:
        assert fh.read(8) == b"\x89PNG\r\n\x1a\n", "artwork is not a PNG"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    assert os.path.getsize(TARGET) == size


if __name__ == "__main__":
    main()
