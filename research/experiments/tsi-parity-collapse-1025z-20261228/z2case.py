#!/usr/bin/env python3
"""z2case.py — analysis of the z=2 boundary case in the TSI proof.
At z=2 the C-child of (R,X,2) is c = 1^H(R-1,X,1), while (R-2,X,0) has no
C-child. TSI at z=2 (H(R,X,2)=H(R-2,X,0)) holds iff mex(S u {c}) = mex(S),
i.e. c in S or c > mex(S), where S = A/B option values of (R-2,X,0).
This script counts which condition holds (c == mex(S) would break TSI)."""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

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

def children_AB(R, X, z):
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
    return opts

def mex(S):
    g = 0
    while g in S:
        g += 1
    return g

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    inS = greater = equal_mex = other = 0
    for s in range(3, smax + 1):
        for X in partitions(s):
            for R in range(4, s + 1):
                c = 1 ^ H(R - 1, X, 1)
                S = children_AB(R - 2, X, 0)
                m = mex(S)
                if c in S: inS += 1
                elif c > m: greater += 1
                elif c == m: equal_mex += 1
                else: other += 1
    tot = inS + greater + equal_mex + other
    print(f'z=2 case s<={smax}: states={tot} c-in-S={inS} c>mex={greater} c==mex={equal_mex} other={other}')
    print('TSI z=2 holds in all tested states' if equal_mex == 0 and other == 0 else 'TSI z=2 BROKEN')

if __name__ == '__main__':
    main()
