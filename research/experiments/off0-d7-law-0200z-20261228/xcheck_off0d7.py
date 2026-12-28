#!/usr/bin/env python3
"""Independent cross-check for the OFF0-D7 law (Python port, written from the
law statement, plus a raw mex-recursion engine with no shortcuts).

OFF0-D7 point: family X (partition of s, s>=1), value = H(s, X, s-7),
i.e. surplus 0 (kappa=1), offset -7: z = s - 7 - (moves so far) ... in Hraw
parameterization: Hraw(R, X, z) with R = s (stones budget), z = s - 7.

Law (empirical, census s=1..24 + OOS s=25..30, all bad=0):
  r = number of 1s in X; Y = X without 1s; cP(s) = 2 if s odd else 0.
  - Y empty (ones)     -> 1 if s in {1,3} else 0
  - r >= 3 (uniform tail): 1 if (Y=[2], r=3) or (Y=[3]) or (Y=[2,2]); else cP(s)
  - Y = [m] (m1):
      m=2: r<=3 -> r%2 ; r>=4 -> cP(s)
      m=4: r<=1 -> r%2 ; else general
      m=6: r=0 -> 0 ; else general
      general: r in {0,2} -> 1 ; r=1 -> 0 ; (r>=3 handled by tail: m=3 -> 1, else cP)
  - Y all 2s (p2, j): r=0: 0 if j in {2,3} else 1 ; r=1,2 -> 1
  - Y all 3s (p3, j): r=0 -> 0 ; r=1: 0 if j=2 else cP(s) ; r=2 -> 1
  - min(Y) in {4,5+} (mu4, mu5): r in {0,2} -> 1 ; r=1 -> 0
  - min(Y) = 3 (mu3): r=2 -> 1 ; r in {0,1} -> cP(s)
  - min(Y) = 2 (mu2; R = non-2 parts, k = #2s, minR = min(R)):
      r=2 -> 1
      r=1: cP(s) if R=[3] or [4] with k=1 ({3,2,1},{4,2,1}); else 1
      r=0: R=[m] (mu2a): m=4 -> 0; k=1 & m>=5 -> 0; m=3 & k=2 -> 0; else 1
           R=[a,b] (mu2ab): [3,3] -> 0; k=1: b=3 -> cP(s), b>=4 -> 0; k>=2 -> 1
           |R|>=3 (mu2R3): k=1: minR=3 -> cP(s), minR>=4 -> 0; k>=2 -> 1
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

def cP(s): return 2 if s % 2 == 1 else 0

def law(s, X):
    X = sorted(X, reverse=True)
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return 1 if s in (1, 3) else 0
    if r >= 3:
        if len(Y) == 1 and Y[0] == 2 and r == 3: return 1
        if len(Y) == 1 and Y[0] == 3: return 1
        if all(y == 2 for y in Y) and len(Y) == 2: return 1
        return cP(s)
    if len(Y) == 1:
        m = Y[0]
        if m == 2 and r <= 3: return r % 2
        if m == 4 and r <= 1: return r % 2
        if m == 6 and r == 0: return 0
        if r in (0, 2): return 1
        if r == 1: return 0
        return cP(s)
    if all(y == 2 for y in Y):
        j = len(Y)
        if r == 0: return 0 if j in (2, 3) else 1
        return 1
    if all(y == 3 for y in Y):
        j = len(Y)
        if r == 0: return 0
        if r == 1: return 0 if j == 2 else cP(s)
        return 1
    mu = Y[-1]
    if mu >= 4:
        if r in (0, 2): return 1
        return 0
    if mu == 3:
        if r == 2: return 1
        return cP(s)
    # mu == 2
    R = [y for y in Y if y != 2]
    k = len(Y) - len(R)
    if r == 2: return 1
    if r == 1:
        if len(R) == 1 and k == 1 and R[0] in (3, 4): return cP(s)
        return 1
    # r == 0
    if len(R) == 1:
        m = R[0]
        if m == 4: return 0
        if k == 1 and m >= 5: return 0
        if m == 3 and k == 2: return 0
        return 1
    if len(R) == 2:
        if R == [3, 3]: return 0
        if k == 1: return cP(s) if R[1] == 3 else 0
        return 1
    if k == 1: return cP(s) if R[-1] == 3 else 0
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
            v = Hraw(s, X, s-7)
            w = law(s, X)
            if v != w:
                bad += 1
                if bad <= 20: print(f'BAD {",".join(map(str,X))} v={v} law={w} s={s}')
        print(f's={s} tot={tot} bad={bad}', file=sys.stderr)
    print(f'XCHECK-D7 s={smin}..{smax} tot={tot} bad={bad}')
