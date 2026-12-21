#!/usr/bin/env python3
# build_partners_gather.py -- pack the 6 partner-side raw sets (the dup
# obligations of the class-11779 lane, rows r7899-r7957) into a single
# byte-exact gather file for publication.
#
# Format (identical to the 11426 final-census kit gathers): for each file,
# a header line "==> <name> <size>" followed by exactly <size> bytes of
# content. Byte-exact reconstruction: the parser takes the next <size>
# bytes after each header.
#
# Partner sides (primary lane output dirs, knowledge root, read-only):
#   r1738  class 6040   (backward dup of 11779 r7901)
#   r1697  class 5535   (backward dup of 11779 r7903)
#   r6416  class 8583   (backward dup of 11779 r7906)
#   r1899  class 14338  (backward dup of 11779 r7911)
#   r7679  class 9001   (cross-pair A first side; 11779 r7904 second side)
#   r7822  class 11426  (cross-pair C first side; 11779 r7931 second side)
# 8 files per partner row: pp1-pp4 .out, .done, third.A, third.B, third.done.

import hashlib
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTNERS = os.path.join(BASE, "partners")
OUT = os.path.join(BASE, "input", "partners-gather-11779.txt")

ARROW = chr(61) + chr(61) + chr(62) + " "


def gather(dirpath, out_path):
    entries = []
    for fn in sorted(os.listdir(dirpath)):
        p = os.path.join(dirpath, fn)
        if not os.path.isfile(p):
            continue
        entries.append((fn, open(p, "rb").read()))
    chunks = []
    total = 0
    for rel, content in entries:
        chunks.append(ARROW.encode() + rel.encode() + b" " +
                      str(len(content)).encode() + b"\n" + content)
        total += len(content)
    blob = b"".join(chunks)
    with open(out_path, "wb") as f:
        f.write(blob)
    print("%s: %d files, %d content bytes, blob %d bytes, sha256 %s"
          % (os.path.basename(out_path), len(entries), total, len(blob),
             hashlib.sha256(blob).hexdigest()))
    return len(entries), total, hashlib.sha256(blob).hexdigest()


if __name__ == "__main__":
    n = gather(PARTNERS, OUT)
    print("partner files=%d bytes=%d" % (n[0], n[1]))
