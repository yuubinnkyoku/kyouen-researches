#!/usr/bin/env python3
# Independent Python cross-check for the F4 kit (1-free window+4).
import sys
from functools import lru_cache

@lru_cache(maxsize=None)
def Hp(R, X, z):
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(Hp(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(Hp(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ Hp(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def fams(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            if len(cur) >= 2:
                out.append(tuple(sorted(cur, reverse=True)))
            return
        for p in range(min(mx, rem), 0, -1):
            rec(rem - p, p, cur + (p,))
    rec(s, s, ())
    return out

pts = 0
bad = []
def chk(cond, info):
    global pts
    pts += 1
    if not cond:
        bad.append(info)

# F3 regression + F4 complete s<=9, spots to s=14
for s in range(4, 10):
    for X in fams(s):
        if 1 in X:
            continue
        for z in range(0, s - 3):
            chk(Hp(z + 3, X, z) == 1, ('F3', X, s, z))
        for z in range(0, s - 4):
            e = 2 * (z % 2) if 2 in X else 0
            chk(Hp(z + 4, X, z) == e, ('F4', X, s, z))
spots = [(10, [(5, 5), (6, 4), (5, 3, 2)]), (12, [(6, 6), (7, 5), (5, 4, 3)]), (14, [(7, 7), (8, 6), (5, 5, 4)])]
for s, fs in spots:
    for X in fs:
        for z in range(0, s - 4):
            e = 2 * (z % 2) if 2 in X else 0
            chk(Hp(z + 4, X, z) == e, ('F4s', X, s, z))

print('xcheck pts=%d bad=%d' % (pts, len(bad)))
for b in bad[:10]:
    print('BAD', b)
sys.exit(0 if not bad else 1)
