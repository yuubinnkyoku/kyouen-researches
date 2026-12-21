#!/usr/bin/env python3
"""Freeze the mid-flight state of the 11426 lane (rows done at freeze time).

Captures the sha256 of every output file belonging to the rows that are
DONE at freeze time, plus the k18cal files. The lane log is NOT hashed as a
whole (it is append-only); instead the frozen-row log lines are hashed as an
extracted concatenation. Output: freeze manifest CSV on stdout.

Pure stdlib. Deterministic given the lane state at freeze time.
"""
import hashlib
import os
import re
import sys

LANE = "/home/user/knowledge/kyouen-research/_n11-187th-class11426-lane"
OUT = os.path.join(LANE, "output")
LOG = os.path.join(OUT, "lane11426.log")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    rows = []
    for name in sorted(os.listdir(OUT)):
        m = re.match(r"^r(\d+)\.done$", name)
        if m:
            rows.append(int(m.group(1)))
    rows.sort()
    frozen = [r for r in rows if os.path.exists(os.path.join(OUT, "r%d.third.done" % r))]
    print("# freeze-manifest class-11426 lane, mid-flight")
    print("# frozen rows (gate done AND third done at freeze): %s" % " ".join("r%d" % r for r in frozen))
    print("# relpath,size,sha256")
    entries = []
    for r in frozen:
        for name in sorted(os.listdir(OUT)):
            if name.startswith("r%d." % r) or name.startswith("r%d." % (r,)) or name.startswith("r%d " % r):
                entries.append(name)
    # exact prefix match r<row>. to avoid r7781 matching r77810-style collisions
    entries = []
    for name in sorted(os.listdir(OUT)):
        m = re.match(r"^r(\d+)\.", name)
        if m and int(m.group(1)) in frozen:
            entries.append(name)
    for name in sorted(entries):
        p = os.path.join(OUT, name)
        print("%s,%d,%s" % (name, os.path.getsize(p), sha256_file(p)))
    for name in sorted(os.listdir(OUT)):
        if name.startswith("k18cal"):
            p = os.path.join(OUT, name)
            print("%s,%d,%s" % (name, os.path.getsize(p), sha256_file(p)))
    # frozen-row log lines (extracted, order-preserving)
    pat = re.compile(r"^(\d\d:\d\d:\d\d) (START r(\d+) |r(\d+) )")
    lines = []
    with open(LOG, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            mm = re.search(r"r(\d+)\b", line)
            if mm and int(mm.group(1)) in frozen:
                lines.append(line)
    blob = "".join(lines).encode("utf-8")
    print("lane11426.log.frozenrows,%d,%s" % (len(blob), hashlib.sha256(blob).hexdigest()))


if __name__ == "__main__":
    main()
