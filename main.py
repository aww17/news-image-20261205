#!/usr/bin/env python3
"""Copy the front-page image to the output directory.

Standard library only. Writes /output/entry.png (or the directory named
by MAKEFUN_OUTPUT_DIR) as a byte-for-byte copy of entry.png shipped next
to this file, so repeated runs produce identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    source = os.path.join(HERE, "entry.png")
    if not os.path.isfile(source):
        raise FileNotFoundError("entry.png is missing next to main.py")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(source, target)
    with open(source, "rb") as first, open(target, "rb") as second:
        if first.read() != second.read():
            raise RuntimeError("the copied entry.png differs from the source")


if __name__ == "__main__":
    main()
