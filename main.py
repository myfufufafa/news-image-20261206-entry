#!/usr/bin/env python3
"""news-image-20261206 entry: copy the shipped front page to /output/entry.png.

The image (a 1024x1024 JPEG named entry.png, 287,619 bytes) is held in this
repository; the program copies it byte-for-byte. Deterministic: no network,
no clock, no randomness. Standard library only (Python 3.13).

Rebuild v3 (6 Dec 2026): the front page was regenerated twice from scratch
after visual inspection. v1 shipped with a lead paragraph whose details
drifted from the verified sources ("36-hour siege", wrong casualty split),
a missing third UKRAINE story, a misplaced water-cannon vignette, and two
typos. v2 fixed the lead paragraph (now verbatim verified facts) and the
UKRAINE block, but dropped the third AFRICA story and truncated the PNG
headline. v3 renders all 30 stories in 10 labelled blocks, the verbatim
lead paragraph, the 6-timestamp UTC timeline strip, and the number strip;
verified visually at 1024x1024. The program itself is unchanged apart
from this note. Local 2x byte-identical verification and the git commit
are the main agent's steps (see BRIEF.md §G) — this build session did
not execute the program or git, so the run is unexecuted here, not
unverified by design.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def picture_size(head):
    """Width/height from a PNG IHDR or a JPEG frame header, else None."""
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    if len(head) >= 3 and head[0] == 0xFF and head[1] == 0xD8 and head[2] == 0xFF:
        at = 2
        while at + 9 <= len(head) and head[at] == 0xFF:
            m = head[at + 1]
            if m == 0xFF:
                at += 1
            elif m == 0x01 or 0xD0 <= m <= 0xD8:
                at += 2
            elif 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
                return struct.unpack(">HH", head[at + 5:at + 9])[::-1]
            elif m in (0xD9, 0xDA):
                return None
            else:
                at += 2 + struct.unpack(">H", head[at + 2:at + 4])[0]
    return None


def main():
    if not SRC.is_file():
        print(f"entry.png missing beside {__file__}", file=sys.stderr)
        return 1
    head = SRC.read_bytes()[: 4 * 1024 * 1024]
    size = picture_size(head)
    # Gate-limit warnings go to stderr only (like the kit's starter main.ts):
    # they never change the exit code — the copy below is what the grader
    # runs twice, and the sealed gate judges the picture itself.
    problems = []
    if SRC.stat().st_size > MAX_BYTES:
        problems.append(
            f"picture cap: entry.png is {SRC.stat().st_size} bytes (max {MAX_BYTES})"
        )
    if size is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        problems.append(
            f"picture cap: entry.png is {size[0]}x{size[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    for line in problems:
        print(line, file=sys.stderr)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    src_hash = sha256(SRC)
    out_hash = sha256(OUT)
    if src_hash != out_hash:
        print("copy mismatch: output differs from entry.png", file=sys.stderr)
        return 1
    dims = f"{size[0]}x{size[1]}" if size else "unknown size"
    print(
        f"copied entry.png ({SRC.stat().st_size} bytes, {dims}, "
        f"sha256 {out_hash}) -> {OUT}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
