#!/usr/bin/env python3
"""Dump plane binaries for q=16/32 (lines.bin, ptlines.bin, meta.json)."""
import sys, json, struct
sys.path.insert(0, 'scripts')
from capmin2 import Plane, field_selftest

q = int(sys.argv[1])
field_selftest(q)
P = Plane(q)
assert q in (16, 32)
with open(sys.argv[2], 'wb') as f:
    for ln in P.lines:
        assert len(ln) == q
        for p in ln:
            f.write(struct.pack('<H', P.idx[p]))
pt_lines = [[] for _ in range(P.n)]
for li, ln in enumerate(P.lines):
    for p in ln:
        pt_lines[P.idx[p]].append(li)
with open(sys.argv[3], 'wb') as f:
    for i in range(P.n):
        assert len(pt_lines[i]) == q + 1
        for li in pt_lines[i]:
            f.write(struct.pack('<H', li))
json.dump({'q': q, 'n': P.n, 'nlines': len(P.lines)}, open(sys.argv[4], 'w'))
print('dumped q=%d n=%d lines=%d' % (q, P.n, len(P.lines)))
