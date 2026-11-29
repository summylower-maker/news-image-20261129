#!/usr/bin/env python3
"""Entrypoint for the news-image bounty (news-image-20261129).

Copies the bundled entry.png byte-for-byte to /output/entry.png.
Falls back to a local output/ directory beside this file when
/output is not writable. Deterministic: no network, no randomness,
no timestamps.
"""

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main():
    if not SOURCE.is_file():
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    target = Path("/output") / "entry.png"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, target)
    except OSError:
        target = HERE / "output" / "entry.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
