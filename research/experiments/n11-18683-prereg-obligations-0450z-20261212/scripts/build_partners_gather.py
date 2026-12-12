#!/usr/bin/env python3
# build_partners_gather.py -- pack the 3 partner-side raw sets (the backward
# dup obligations of the class-18683 lane, rows r6666-r6723) into a single
# byte-exact gather file for publication.
#
# Format (identical to the 11779 obligations-prereg kit gather): for each
# file, a header line "==> <name> <size>" followed by exactly <size> bytes
# of content. Byte-exact reconstruction: the parser takes the next <size>
# bytes after each header.
#
# Partner sides (primary lane output dirs, knowledge root, read-only):
#   r1964  class 16686  (backward dup of 18683 r6675; measured by the
#                        208th class-16686 lane AFTER the 180th lane was
#                        staged -- the r6675 obligation is NEW value
#                        registration in this kit)
#   r860   class 16901  (backward dup of 18683 r6677; measured by the
#                        153rd class-16901 lane; pin carried in the staged
#                        180th lane README)
#   r888   class 19749  (backward dup of 18683 r6706; measured by the
#                        153rd class-19749 lane; pin carried in the staged
#                        180th lane README)
# 8 files per partner row: pp1-pp4 .out, .done, third.A, third.B, third.done.

import hashlib
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTNERS = os.path.join(BASE, "partners")
OUT = os.path.join(BASE, "input", "partners-gather-18683.txt")
PINS = os.path.join(BASE, "input", "partners-sha256-pins.txt")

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
    with open(PINS, "w") as f:
        for rel, content in entries:
            f.write("%s %s\n" % (hashlib.sha256(content).hexdigest(), rel))
    print("%s: %d files, %d content bytes, blob %d bytes, sha256 %s"
          % (os.path.basename(out_path), len(entries), total, len(blob),
             hashlib.sha256(blob).hexdigest()))
    return len(entries), total, hashlib.sha256(blob).hexdigest()


if __name__ == "__main__":
    n = gather(PARTNERS, OUT)
    print("partner files=%d bytes=%d" % (n[0], n[1]))
