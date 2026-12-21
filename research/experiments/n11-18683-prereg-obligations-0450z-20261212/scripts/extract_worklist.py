#!/usr/bin/env python3
# extract_worklist.py -- deterministic extract of the probe worklist rows
# needed to independently verify the class-18683 prereg obligations from
# published kit bytes only:
#   - the 58 class rows 6666..6723 (the lane segment), and
#   - the 7 cross-class partner rows 1964, 860, 888 (backward, measured)
#     and 6810, 8225, 6927, 6869 (forward, unmeasured at prereg time).
# Source: input/probe-worklist.csv of the staged 180th class-18683 lane
# (sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
# byte-identical to every prior lane's copy and to the pinned census
# worklist). The extract keeps the original header and column layout;
# rows are emitted in probe_order ascending order.

import hashlib
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "partners-worklist", "probe-worklist.csv")
OUT = os.path.join(BASE, "input", "worklist-extract-18683.txt")

WANT = set(range(6666, 6724)) | {1964, 860, 888, 6810, 8225, 6927, 6869}

rows = []
with open(SRC) as f:
    header = f.readline()
    for line in f:
        p = line.rstrip("\n").split(",")
        if p[0].isdigit() and int(p[0]) in WANT:
            rows.append((int(p[0]), line))
rows.sort()
assert len(rows) == 65, "expected 65 rows, got %d" % len(rows)
assert sorted(r for r, _ in rows) == sorted(WANT)
blob = header + "".join(l for _, l in rows)
with open(OUT, "w") as f:
    f.write(blob)
print("worklist-extract-18683.txt: %d rows, %d bytes, sha256 %s"
      % (len(rows), len(blob.encode()), hashlib.sha256(blob.encode()).hexdigest()))
