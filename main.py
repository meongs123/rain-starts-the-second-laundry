#!/usr/bin/env python3
"""Rain Starts the Second the Laundry Goes Out.

Writes the baked entry image (1024x1024 PNG, <= 1 MiB) to /output/entry.png.
Falls back to ./output/entry.png when /output is not writable (local runs).
No dependencies beyond the Python standard library.

One frame: the last clothespin is still in the owner's hand, the basket is
empty, blue sky and sun everywhere except one dark cloud parked exactly over
the line, and the first six fat raindrops are already falling.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing baked image: {SOURCE}", file=sys.stderr)
        return 1
    # Gate: whole PNG, 1024x1024, at most 1 MiB, checked before copying.
    with open(SOURCE, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or len(header) < 24:
        print("baked image is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024) or os.path.getsize(SOURCE) > 1048576:
        print(f"baked image off gate: {width}x{height}", file=sys.stderr)
        return 1
    # Grader path first, local fallback second; never overwrite the source.
    candidates = ["/output/entry.png", os.path.join(HERE, "output", "entry.png")]
    last_error = None
    for dest in candidates:
        try:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if os.path.abspath(dest) != os.path.abspath(SOURCE):
                shutil.copyfile(SOURCE, dest)
            print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
            return 0
        except OSError as exc:
            last_error = exc
            continue
    print(f"could not write entry image: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
