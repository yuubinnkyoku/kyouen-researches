#!/usr/bin/env python3
"""Independent cross-check for the DEF1-D8 law (Python port, written from the
law statement, plus a raw mex-recursion engine with no shortcuts).

DEF1-D8 point: family X (partition of s, s>=11), value = H(s-1, X, s-9).

Law (empirical, census s=11..24 + OOS s=25..30, all bad=0):
  r = number of 1s in X; Y = X without 1s; par(s) = 2 if s even else 0.
  - Y empty (ones)     -> par(s)
  - Y = [m] (m1)       -> 1 if m=2; else r in {0,2} -> 0, r in {1,3} -> 1,
                          r>=4 -> par(s)
  - Y all 2s (p2)      -> r=0,1 -> 0; r=2 -> 2; r=3 -> 1; r>=4 -> par(s)
  - Y all 3s (p3)      -> r=0,1 -> par(s); r=2 -> 0; r=3 -> 1; r>=4 -> par(s)
  - r>=4 (any other)   -> par(s)   [uniform tail]
  - min(Y) >= 5 (mu5)  -> r in {0,2} -> 0; r in {1,3} -> 1
  - min(Y) = 4 (mu4)   -> r=0 -> par(s); r in {1,3} -> 1; r=2 -> 0
  - min(Y) = 3, one 3 (mu3n1) -> r=0 -> 1; r=1 -> par(s); r=2 -> 0; r=3 -> 1
  - min(Y) = 3, n3>=2 (mu3R)  -> r=0: 1 if non-3 parts = [4] else par(s);
                                 r=1 -> par(s); r=2 -> 0; r=3 -> 1
  - min(Y) = 2 (mu2; R = non-2 parts, k = #2s, minR = min(R)):
      r=0: k=1 -> (minR=3: par(s), minR>=4: 1); k>=2 -> 0
      r=1: k=1 -> 0; R=[3] -> 0; else par(s)
      r=2 -> par(s); r=3 -> 1
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

def par(s): return 2 if s % 2 == 0 else 0

def law(s, X):
    X = sorted(X, reverse=True)
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return par(s)
    if len(Y) == 1:
        m = Y[0]
        if m == 2: return 1
        if r <= 3: return r % 2
        return par(s)
    if all(y == 2 for y in Y):
        if r in (0, 1): return 0
        if r == 2: return 2
        if r == 3: return 1
        return par(s)
    if all(y == 3 for y in Y):
        if r in (0, 1): return par(s)
        if r == 2: return 0
        if r == 3: return 1
        return par(s)
    mu = Y[-1]
    if r >= 4: return par(s)
    if mu >= 5:
        return r % 2
    if mu == 4:
        if r == 0: return par(s)
        return r % 2
    n3 = sum(1 for y in Y if y == 3)
    if mu == 3:
        if n3 == 1:
            if r == 0: return 1
            if r == 1: return par(s)
            return r % 2
        R = [y for y in Y if y != 3]
        if r == 0: return 1 if R == [4] else par(s)
        if r == 1: return par(s)
        return r % 2
    # mu == 2
    R = [y for y in Y if y != 2]
    k = len(Y) - len(R)
    minR = R[-1]
    if r == 0:
        if k == 1: return par(s) if minR == 3 else 1
        return 0
    if r == 1:
        if k == 1: return 0
        if R == [3]: return 0
        return par(s)
    if r == 2: return par(s)
    return 1

@lru_cache(maxsize=None)
def Hraw(R, X, z):
    if R == 0: return 0
    opts = set()
    seen = set()
    for i in range(len(X)):
        x = X[i]
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            opts.add(Hraw(R-1, Y, z))
        else:
            Y = tuple(X[:i] + X[i+1:])
            opts.add(Hraw(R-1, Y, z+1))
    if z >= 1: opts.add(1 ^ Hraw(R-1, X, z-1))
    g = 0
    while g in opts: g += 1
    return g

def partitions(s):
    res = []
    def rec(rem, mx, cur):
        if rem == 0: res.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem-x, x, cur); cur.pop()
    rec(s, s, [])
    return res

if __name__ == '__main__':
    smin, smax = int(sys.argv[1]), int(sys.argv[2])
    tot = bad = 0
    for s in range(smin, smax+1):
        for X in partitions(s):
            tot += 1
            v = Hraw(s-1, X, s-9)
            w = law(s, X)
            if v != w:
                bad += 1
                if bad <= 20: print(f'BAD {",".join(map(str,X))} v={v} law={w} s={s}')
        print(f's={s} tot={tot} bad={bad}', file=sys.stderr)
    print(f'XCHECK-D8 s={smin}..{smax} tot={tot} bad={bad}')
