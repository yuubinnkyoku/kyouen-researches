#!/usr/bin/env python3
# build_gathers_11779.py -- pack the 11779 lane snapshot into a single
# byte-exact gather file for publication (same format as the 11426 kit:
# "==> <relpath> <size>\n" + exactly <size> bytes).
import hashlib
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANE_OUT = "/home/user/knowledge/kyouen-research/_n11-188th-class11779-lane/output"
OUT = os.path.join(BASE, "input")

entries = []
for fn in sorted(os.listdir(LANE_OUT)):
    p = os.path.join(LANE_OUT, fn)
    if not os.path.isfile(p):
        continue
    entries.append((fn, open(p, "rb").read()))
chunks = []
for rel, content in entries:
    chunks.append(b"==> " + rel.encode() + b" " +
                  str(len(content)).encode() + b"\n" + content)
blob = b"".join(chunks)
out_path = os.path.join(OUT, "lane-output-gather-11779.txt")
with open(out_path, "wb") as f:
    f.write(blob)
print("lane-output-gather-11779.txt: %d files, blob %d bytes, sha256 %s"
      % (len(entries), len(blob), hashlib.sha256(blob).hexdigest()))
