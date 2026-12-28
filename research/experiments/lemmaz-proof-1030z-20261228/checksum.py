#!/usr/bin/env python3
"""checksum.py — same value-mixing checksum as xcheck_js.js, raw Python engine."""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)
@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0: return 0
    opts = set(); seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1: opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    return g
def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0: out.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, []); return out
smax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
chk = 0
def mix(v):
    global chk
    chk = (chk * 1000003 + v + 1) & 0xFFFFFFFF
    if chk >= 2**31: chk -= 2**32  # emulate JS 32-bit
for s in range(1, smax + 1):
    for X in partitions(s):
        for R in range(0, s + 1):
            for z in range(0, min(R + 2, 20) + 1):
                v = H(R, X, z); mix(v); mix(R); mix(z)
        for t in range(0, s):
            h1, g = H(t + 1, X, 1), H(t, X, 0)
            mix(h1 * 4 + g)
print('PYTHON CHECKSUM=%d (smax=%d)' % (chk, smax))
