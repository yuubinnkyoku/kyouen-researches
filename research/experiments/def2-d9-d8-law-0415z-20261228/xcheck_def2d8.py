#!/usr/bin/env python3
# Independent xcheck for the DEF2-D8 law: H(s-2, X, s-10), sum(X)=s>=10.
# - Engine: RAW mex recursion (base cases only, no empty-fiber shortcut).
# - Law: independent Python port written from the law statement.
# Usage: python3 xcheck_def2d8.py SMIN SMAX
import sys

memo = {}
def H(R, X, z):
    if R == 0: return 0
    key = (R, X, z)
    if key in memo: return memo[key]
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
    g = 0
    while g in opts: g += 1
    memo[key] = g
    return g

def parp(s): return 2 * (s % 2)

def law(s, X):
    # X: tuple sorted descending, sum == s >= 10
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if len(Y) == 0: return parp(s)                                  # ones
    if len(Y) == 1:                                                   # m1
        m = Y[0]
        if m == 2: return 1
        if r in (1, 3): return 1
        if r in (0, 2): return 0
        return parp(s)
    if all(y == 2 for y in Y):                                        # p2
        if r == 3: return 1
        return parp(s)
    if all(y == 3 for y in Y):                                        # p3
        if r == 2: return 0
        if r == 3: return 1
        return parp(s)
    if r >= 5: return parp(s)                                         # uniform tail
    mu = Y[-1]
    if mu >= 5:                                                       # mu5
        if r in (0, 2): return 0
        if r in (1, 3): return 1
        return parp(s)
    if mu == 4:                                                       # mu4
        if r in (0, 4): return parp(s)
        if r in (1, 3): return 1
        return 0
    n3 = sum(1 for y in Y if y == 3)
    if mu == 3:
        R = tuple(y for y in Y if y != 3)
        if n3 == 1:                                                   # mu3n1
            if r == 0: return 1
            if r == 2: return 0
            if r == 3: return 1
            return parp(s)
        # mu3R
        if r == 0:
            if R == (4,): return 1
            return parp(s)
        if r == 2: return 0
        if r == 3: return 1
        return parp(s)
    # mu2
    R = tuple(y for y in Y if y != 2)
    j = len(Y) - len(R)
    sig = sum(R) % 2
    mn = R[-1]
    if r == 0:
        if j == 1:
            if mn == 3: return 0 if sig == 0 else 2
            return 1
        if sig == 0: return 0
        return 2 if R in ((3, 3, 3), (4, 3), (5,)) else 0
    if r == 1:
        if sig == 1: return 0
        return 0 if j == 1 else 2
    if r == 2: return parp(s)
    if r == 3: return 1
    return parp(s)

def partitions(s):
    fams = []
    def rec(rem, mx, cur):
        if rem == 0:
            fams.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return fams

def main():
    smin, smax = int(sys.argv[1]), int(sys.argv[2])
    tot = 0; bad = 0
    for s in range(smin, smax + 1):
        for X in partitions(s):
            tot += 1
            v = H(s - 2, X, s - 10)
            c = law(s, X)
            if v != c:
                bad += 1
                if bad <= 20: print('BAD s=%d X=%s v=%d law=%d' % (s, ','.join(map(str, X)), v, c))
        print('s=%d done (cum tot=%d bad=%d)' % (s, tot, bad))
    print('XCHECK s=%d..%d tot=%d bad=%d' % (smin, smax, tot, bad))

main()
