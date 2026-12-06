#!/usr/bin/env python3
"""Build the 7 December front page image for the make.fun contest.

The picture itself is drawn beforehand and shipped in this repository as
entry.png; this program only checks it against the contest limits and
places an identical copy at the output path the grader reads. The
bundled picture is 1024x1024, 115,987 bytes, sha256
0ef63b920fcdf9f232b9e00239d04f07947ccf8f1c9f17921c7ab09889103638.

The image is a newspaper front page summing up Monday 7 December 2026:
Chuck Schumer announces he will not seek re-election in 2028, Adama
Barrow nears a third term in Gambia, the US launches a nationwide
H-1B and PERM audit, the MI6 chief warns of AI peril, and Max
Verstappen wins the Abu Dhabi Grand Prix season finale.

Revised 7 December 2026: the ALSO TODAY strip at the foot of the page
now sets its label inline on the first brief row (separated from the
brief by a gold divider bar) with a thin gold rule between the two
brief rows, so the briefs sit on a roomier 24px pitch instead of
being crammed 16px apart.
"""

from pathlib import Path
import hashlib, os, shutil, sys

PICTURE = Path(__file__).resolve().parent / "entry.png"
OUT_ROOT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
TARGET = OUT_ROOT / "entry.png"
SIDE = 1024
LIMIT = 1024 * 1024
MAGIC = b"\x89PNG\r\n\x1a\n"


def fingerprint(blob):
    return hashlib.sha256(blob).hexdigest()


def inspect(picture):
    blob = picture.read_bytes()
    if len(blob) > LIMIT:
        sys.exit(f"{picture}: {len(blob)} bytes, over the {LIMIT} byte limit")
    if not blob.startswith(MAGIC):
        sys.exit(f"{picture}: does not start with a PNG signature")
    wide = int.from_bytes(blob[16:20], "big")
    tall = int.from_bytes(blob[20:24], "big")
    if (wide, tall) != (SIDE, SIDE):
        sys.exit(f"{picture}: {wide}x{tall}, want {SIDE}x{SIDE}")
    return blob


def place():
    blob = inspect(PICTURE)
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, TARGET)
    again = TARGET.read_bytes()
    if fingerprint(again) != fingerprint(blob):
        sys.exit("copy differs from the bundled picture")
    print(f"wrote {TARGET} ({len(again)} bytes) sha256 {fingerprint(again)} (source {fingerprint(blob)})")


place()
