#!/usr/bin/env python3
# Independent Python raw-recursion engine (no JS engine dependency).
import sys
from functools import lru_cache
sys.setrecursionlimit(200000)

def partitions(s):
    fams = []
    def rec(rem, mx, cur):
        if rem == 0:
            fams.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return fams

def mex(opts):
    g = 0
    while g in opts: g += 1
    return g

@lru_cache(maxsize=None)
def H(R, X, z):
    # Raw recursion: NO empty-fiber shortcut (base cases only).
    if R == 0: return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    return mex(opts)
