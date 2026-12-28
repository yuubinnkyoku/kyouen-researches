#!/usr/bin/env python3
# Independent Python port xcheck for DEF2-D7 claim: H(s-2, X, s-9), s=9..24.
# Raw recursion engine (independent of JS engine), independent law port.
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

def partitions(s):
    fams = []
    def rec(rem, mx, cur):
        if rem == 0:
            fams.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return fams

@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0: return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + X[i+1:] + (x - 1,), reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    return g

def parp(s): return 2 * (s % 2)

def law(s, X):
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if len(Y) == 0: return 0
    if len(Y) == 1:
        if r == 0: return 1
        if r == 1: return 0
        if r == 2: return 1
        if Y[0] == 3: return 1
        return parp(s)
    mu = Y[-1]
    if all(y == 2 for y in Y):
        j = len(Y)
        if j == 2: return 1
        if r <= 2: return 1
        return parp(s)
    if all(y == 3 for y in Y):
        if r == 0: return 0
        if r == 2: return 1
        return parp(s)
    if mu >= 5:
        if r == 0: return 1
        if r == 1: return 0
        if r == 2: return 1
        return parp(s)
    if mu == 4:
        if r == 0: return 1
        if r == 1: return 0
        if r == 2: return 1
        return parp(s)
    if mu == 3:
        if r == 2: return 1
        return parp(s)
    # mu2
    R = tuple(y for y in Y if y != 2)
    j = len(Y) - len(R)
    if r >= 3: return parp(s)
    if r in (1, 2): return 1
    # r == 0
    if j == 1:
        sig = sum(R)
        return 2 if (R[-1] == 3 and sig % 2 == 1) else 0
    if R == (3, 3) or R == (4,): return 0
    return 1

tot = bad = 0
for s in range(9, 25):
    for X in partitions(s):
        tot += 1
        v = H(s - 2, X, s - 9)
        p = law(s, X)
        if v != p:
            bad += 1
            if bad <= 10: print('BAD s=%d X=%s engine=%d law=%d' % (s, X, v, p))
print('DEF2-D7 python xcheck: s=9..24 fams=%d bad=%d' % (tot, bad))
sys.exit(0 if bad == 0 else 1)
