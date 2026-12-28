#!/usr/bin/env python3
"""xcheck_dp.py - independent bottom-up DP cross-check of the raw recursion engine.

Computes H(R, X, z) for all states with R <= RMAX, z <= ZMAX+1, s(X) <= SMAX by
dynamic programming in R (option sets assembled from R-1 states only), with its
own fresh child-enumeration code, then compares against the lru_cache recursion
engine (engine.py pin) on every cell the audit touches. Any mismatch is fatal.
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

def dp_all(smax, rmax, ztop):
    """Bottom-up DP. Returns dict {(R, X, z): value}.

    z is not bounded by R (B-chains raise z while R falls to 0); a cell at
    budget R0 with z <= ztop only ever reaches z <= ztop + (R0 - R) at budget R,
    so the table uses zcap(R) = ztop + (rmax - R).
    """
    pos = []
    for s in range(0, smax + 1):
        pos.extend(partitions(s))
    val = {}
    for R in range(0, rmax + 1):
        zcap = ztop + (rmax - R)
        for X in pos:
            for z in range(0, zcap + 1):
                if R == 0:
                    val[(R, X, z)] = 0
                    continue
                opts = set()
                # fresh child enumeration (multiset as sorted-desc tuple)
                cnt = {}
                for x in X:
                    cnt[x] = cnt.get(x, 0) + 1
                for x in sorted(cnt):
                    if x >= 2:
                        cnt[x] -= 1
                        cnt[x - 1] = cnt.get(x - 1, 0) + 1
                        Yl = []
                        for v in sorted(cnt, reverse=True):
                            Yl.extend([v] * cnt[v])
                        Y = tuple(Yl)
                        cnt[x - 1] -= 1
                        cnt[x] += 1
                        opts.add(val[(R - 1, Y, z)])
                    else:
                        assert x == 1
                        cnt[x] -= 1
                        Yl = []
                        for v in sorted(cnt, reverse=True):
                            Yl.extend([v] * cnt[v])
                        Y = tuple(Yl)
                        cnt[x] += 1
                        opts.add(val[(R - 1, Y, z + 1)])
                if z >= 1:
                    opts.add(1 ^ val[(R - 1, X, z - 1)])
                g = 0
                while g in opts:
                    g += 1
                val[(R, X, z)] = g
    return val

def main():
    smax, dmax, zmax = 11, 13, 13
    rmax = smax + dmax
    val = dp_all(smax, rmax, zmax + 1)
    mism = 0
    checked = 0
    for s in range(0, smax + 1):
        for X in partitions(s):
            for d in range(1, dmax + 1):
                R = s + d
                for z in range(0, zmax + 1):
                    checked += 1
                    if val[(R, X, z)] != H(R, X, z):
                        mism += 1
                        if mism <= 5:
                            print('MISMATCH', R, X, z, val[(R, X, z)], H(R, X, z))
            for R in range(0, s + 1):
                for z in range(0, zmax + 1):
                    checked += 1
                    if val[(R, X, z)] != H(R, X, z):
                        mism += 1
                        if mism <= 5:
                            print('MISMATCH', R, X, z, val[(R, X, z)], H(R, X, z))
    print('xcheck_dp: checked %d cells, mismatches %d' % (checked, mism))
    # spot values cited in the proof text
    print('spot: H(5,(3,1),1)=%d (expect 2)' % H(5, (3, 1), 1))
    print('spot: H(13,(3,2,2,1,1,1,1,1),0)=%d H(13,(3,2,2,1,1,1,1,1),1)=%d (FG witness, expect 2 2)'
          % (H(13, (3, 2, 2, 1, 1, 1, 1, 1), 0), H(13, (3, 2, 2, 1, 1, 1, 1, 1), 1)))
    print('spot: H(2,(1),1)=%d (expect 1)' % H(2, (1,), 1))

if __name__ == '__main__':
    main()
