#!/usr/bin/env python3
"""tsi.py — Two-Step Invariance test: H(R,X,z) == H(R-2,X,z-2)
for all X, 2 <= R <= s(X), z >= 2. Also demonstrates the sharp boundary:
the identity FAILS for R > s(X) (first counterexample s=1 X=[1] R=2 z=2).
Usage: tsi.py <smax> <zmode>
  zmode 'diag'  : z in 2..R+2
  zmode 'flat'  : z in 2..30 (no upper bound)"""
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

def main():
    smax = int(sys.argv[1]); zmode = sys.argv[2]
    tot = bad = 0
    exs = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(2, s + 1):
                zhi = R + 2 if zmode == 'diag' else 30
                for z in range(2, zhi + 1):
                    tot += 1
                    if H(R, X, z) != H(R - 2, X, z - 2):
                        bad += 1
                        if len(exs) < 5:
                            exs.append(f's={s} X={list(X)} R={R} z={z}: {H(R,X,z)} vs {H(R-2,X,z-2)}')
    print(f'TSI s<={smax} zmode={zmode}: states={tot} bad={bad}')
    for e in exs: print('  ' + e)
    # boundary demonstration: R > s fails
    btot = bbad = 0
    for s in range(1, min(smax, 10) + 1):
        for X in partitions(s):
            for R in range(s + 1, s + 6):
                for z in range(2, min(12, R) + 1):
                    btot += 1
                    if H(R, X, z) != H(R - 2, X, z - 2):
                        bbad += 1
    print(f'boundary R>s(X) (s<=min({smax},10), R in s+1..s+5, z<=12): states={btot} bad={bbad}')
    print('first R>s counterexample: s=1 X=[1] R=2 z=2: H=1 vs H(0,[1],0)=0')
    sys.exit(0 if bad == 0 and bbad > 0 else 1)

if __name__ == '__main__':
    main()
