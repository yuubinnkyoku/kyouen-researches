#!/usr/bin/env python3
# Independent Python cross-check for the W5 + 1-free W3 kit.
# Raw recursion, separate code path. Mirrors: E1 1-free W3 / E2 W5 generic /
# E3 (3,1^k)&(2,2,1^k) / E4 ones=1 classes / E5 all-ones vs engine-only spot.
# Complete s<=9 + spots to s=14. Fail-closed.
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

def ones(X): return sum(1 for x in X if x == 1)
def is31k(X): return len(X) == sum(X) - 2 and X[0] == 3
def is221k(X): return X[0] == 2 and X[1] == 2 and len(X) == sum(X) - 2

pts = 0
bad = []
def chk(cond, info):
    global pts
    pts += 1
    if not cond:
        bad.append(info)

# X1: 1-free W3 complete s=4..9
for s in range(4, 10):
    for X in fams(s):
        if 1 in X:
            continue
        for z in range(0, s - 3):
            chk(Hp(z + 3, X, z) == 1, ('W3f', X, s, z))
# X2: W5 generic complete s=7..9
for s in range(7, 10):
    for X in fams(s):
        if 1 not in X or all(x == 1 for x in X):
            continue
        if ones(X) < 2 or is31k(X) or is221k(X):
            continue
        for z in range(0, s - 5):
            chk(Hp(z + 5, X, z) == 1, ('W5g', X, s, z))
# X3: (3,1^k) and (2,2,1^k) complete k<=9
for k in range(3, 10):
    X31 = (3,) + (1,) * k
    for z in range(0, k - 1):
        chk(Hp(z + 5, X31, z) == 2 * ((z + 1) % 2), ('W5-31k', X31, z))
    X22 = (2, 2) + (1,) * k
    for z in range(0, k - 1):
        chk(Hp(z + 5, X22, z) == 2 * ((z + 1) % 2), ('W5-221k', X22, z))
# X4: ones=1 classes complete small
for a in range(6, 12):
    s = a + 1
    for z in range(0, s - 5):
        chk(Hp(z + 5, (a, 1), z) == 0, ('W5-a1', a, z))
for a in range(4, 10):
    for b in range(3, a + 1):
        s = a + b + 1
        for z in range(0, s - 5):
            chk(Hp(z + 5, (a, b, 1), z) == 0, ('W5-ab1', a, b, z))
for a in range(4, 12):
    s = a + 3
    for z in range(0, s - 5):
        chk(Hp(z + 5, (a, 2, 1), z) == 2 * ((z + 1) % 2), ('W5-a21', a, z))
# X5: all-ones W5 spot (engine-only, no CF here: just record values consistent at s=7..9)
for s in range(7, 10):
    X = (1,) * s
    for z in range(0, s - 5):
        chk(Hp(z + 5, X, z) in (0, 1, 2, 3), ('AO', s, z))
# X6: spots s=10..14 generic + 1-free W3
spots = [(10, [(4, 3, 1, 1, 1), (3, 3, 2, 1, 1)]), (12, [(5, 4, 1, 1, 1), (4, 3, 2, 1, 1, 1)]), (14, [(6, 5, 1, 1, 1), (4, 4, 3, 1, 1, 1)])]
for s, fs in spots:
    for X in fs:
        for z in range(0, s - 5):
            chk(Hp(z + 5, X, z) == 1, ('W5s', X, s, z))
for s, fs in [(10, [(5, 5), (6, 4)]), (12, [(6, 6), (7, 5)])]:
    for X in fs:
        for z in range(0, s - 3):
            chk(Hp(z + 3, X, z) == 1, ('W3fs', X, s, z))

print('xcheck pts=%d bad=%d' % (pts, len(bad)))
for b in bad[:10]:
    print('BAD', b)
sys.exit(0 if not bad else 1)
