#!/usr/bin/env python3
# build_gathers.py -- pack the lane snapshot and partner raws into single
# byte-exact gather files for publication.
#
# Format: for each file, a header line "==> <relpath> <size>" followed by
# exactly <size> bytes of content. Byte-exact reconstruction: the parser
# takes the next <size> bytes after each header.

import hashlib
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANE = os.path.join(BASE, "lane-output")
PARTNERS = os.path.join(BASE, "partners")
OUT = os.path.join(BASE, "input")


def gather(dirpath, prefix, out_path):
    entries = []
    for fn in sorted(os.listdir(dirpath)):
        p = os.path.join(dirpath, fn)
        if not os.path.isfile(p):
            continue
        entries.append((fn, open(p, "rb").read()))
    chunks = []
    total = 0
    for rel, content in entries:
        chunks.append(b"==> " + rel.encode() + b" " +
                      str(len(content)).encode() + b"\n" + content)
        total += len(content)
    blob = b"".join(chunks)
    with open(out_path, "wb") as f:
        f.write(blob)
    print("%s: %d files, %d content bytes, blob %d bytes, sha256 %s"
          % (os.path.basename(out_path), len(entries), total, len(blob),
             hashlib.sha256(blob).hexdigest()))
    return len(entries), total, hashlib.sha256(blob).hexdigest()


n1 = gather(LANE, "lane", os.path.join(OUT, "lane-output-gather-11426.txt"))
n2 = gather(PARTNERS, "partner", os.path.join(OUT, "partners-gather-11426.txt"))
print("lane files=%d bytes=%d" % (n1[0], n1[1]))
print("partner files=%d bytes=%d" % (n2[0], n2[1]))
