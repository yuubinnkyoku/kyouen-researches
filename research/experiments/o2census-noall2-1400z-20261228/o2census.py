#!/usr/bin/env python3
"""o2census.py - deep census of the z=0 row option-set law O(X,d) != {2} (even R).

The EV theorem (K3640) proves: even R => O never contains both 0 and 1; odd R =>
O subset {0,1}. The only census-grade residue is O != {2} at even R
(all children equal 2). This census pushes the range: s <= 20, d <= 16 (z=0 row),
plus a z=1-row type census at s <= 14, d <= 12 for exotic option-set types.
Reports: O-type counts by R parity, {2} and {0,1,2} flags, and the minimum
"distance" structure (how many children values differ from 2 when 2 in O).
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

@lru_cache(maxsize=None)
def H(R, X, z):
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
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

def achildren(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen or x < 2:
            continue
        seen.add(x)
        Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
        out.append(Y)
    return out

def bchild(X):
    if 1 in X:
        i = X.index(1)
        return tuple(sorted(X[:i] + X[i+1:], reverse=True))
    return None

def oset(X, d, z):
    s = sum(X)
    S = set()
    for Y in achildren(X):
        S.add(H(s - 1 + d, Y, z))
    B = bchild(X)
    if B is not None:
        S.add(H(s - 1 + d, B, z + 1))
    if z >= 1:
        S.add(1 ^ H(s - 1 + d, X, z - 1))
    return S

def otype(S):
    return '{' + ','.join(str(v) for v in sorted(S)) + '}'

def main():
    # ---- z=0 row: s <= 20, d <= 16 ----
    census = {}
    o2 = 0
    o012 = 0
    near = 0   # even R, 2 in O, |O| == 1 would be {2}; count also "all children 2" close calls
    allc2 = 0  # even R cells where every child value == 2 (i.e. O subset {2}); O=={2} iff nonempty
    total = 0
    for s in range(0, 21):
        for X in partitions(s):
            B = bchild(X)
            for d in range(1, 17):
                R = s + d
                vals = [H(s - 1 + d, Y, 0) for Y in achildren(X)]
                if B is not None:
                    vals.append(H(s - 1 + d, B, 1))
                O = set(vals)
                total += 1
                census[(R % 2, otype(O))] = census.get((R % 2, otype(O)), 0) + 1
                if O == {2}:
                    o2 += 1
                    print('O={2} WITNESS: s=%d X=%s d=%d R=%d' % (s, X, d, R))
                if O == {0, 1, 2}:
                    o012 += 1
                    print('O={0,1,2} WITNESS: s=%d X=%s d=%d R=%d' % (s, X, d, R))
                if R % 2 == 0 and vals and all(v == 2 for v in vals):
                    allc2 += 1
    print('z=0 row census: %d cells (s<=20, d<=16)' % total)
    print('O={2} occurrences: %d ; O={0,1,2} occurrences: %d' % (o2, o012))
    print('even-R cells with ALL children == 2: %d (each would be an O={2} iff O nonempty)' % allc2)
    for (par, t), n in sorted(census.items()):
        print('  R %s: %-10s x%d' % ('odd' if par else 'even', t, n))
    # ---- z=1 row type census: s <= 14, d <= 12 ----
    print()
    census1 = {}
    for s in range(0, 15):
        for X in partitions(s):
            for d in range(1, 13):
                R = s + d
                S = oset(X, d, 1)
                census1[(R % 2, otype(S))] = census1.get((R % 2, otype(S)), 0) + 1
    print('z=1 row option-set census (s<=14, d<=12):')
    for (par, t), n in sorted(census1.items()):
        print('  R %s: %-10s x%d' % ('odd' if par else 'even', t, n))

if __name__ == '__main__':
    main()
