#!/usr/bin/env python3
"""Independent cross-check for the DEF1-D10 law (Python port, written from the
law statement, plus a raw mex-recursion engine with no shortcuts).

DEF1-D10 point: family X (partition of s, s>=11), value = H(s-1, X, s-11).

Law (empirical, census s=11..30 + OOS s=31..34, all bad=0):
  r = number of 1s in X; Y = X without 1s; par(s) = 2 if s even else 0.
  - Y empty            -> par(s)
  - Y = [m] (single)   -> m=2: 0; m=4: 1; r<5: r%2; else par(s)
  - Y all 2s (p2, j)   -> j=3: 1; r>=6: par(s); else [2,1,2,0,0,0][r]
  - Y all 3s (p3, j)   -> j odd: r<5: [0,2,0,1,0][r]; j even: r<6: [0,0,2,1,0,0][r]; else par(s)
  - mu>=5              -> r=0: 2 if (s even and Y contains a 5) else 0; 1<=r<5: r%2; r>=5: par(s)
  - mu=4 (Y=[R,4^n4])  -> r=0: 1 if n4=1 or R=[5] or (R empty and n4=3) else par(s);
                          r=1: par(s); r=2: 0; r=3: 1; r=4: 0; r>=5: par(s)
  - mu=3, one 3 (Y=[R,3]) -> r=0: 1 if min(R)>=5 or R in {[4,4],[5,4]} else par(s);
                              r=1: 0; r=2: par(s); r=3: 1; r=4: 0; r>=5: par(s)
  - mu=3, n3>=2 (mu3R) -> r=0: par(s) if R in {[5,4],[4,4,4],[6]} else (1 if R=[5],n3=2 else 0);
                          r=1: 0 if R=[4] else par(s); r=2: par(s); r=3: 1; r=4: 0; r>=5: par(s)
  - mu=2 (Y=[R,2^j])   -> r>=5: 1 if Y=[3,2] else par(s); r=3: par(s); r=4: 0;
                          r<3: special Rs: [3]:011, [4]:012, [5]:020 (mu2a, all j);
                               [3,3]:012 (all j), [4,3]:020 (j>=2), [5,4]:101 (j=1), [3,3,3]:020 (j>=2);
                               general by (sigma=sum(R) parity, j, min(R)):
                                 sigma even: j=1: min=3:001, min=4:201, min>=5:101; j=2: 012; j>=3: 212
                                 sigma odd:  j=1: min=3:021, min=4:001, min>=5:101; j>=2: 010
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
        if m == 2: return 0
        if m == 4: return 1
        return (r % 2) if r < 5 else par(s)
    if all(y == 2 for y in Y):
        j = len(Y)
        if j == 3: return 1
        if r >= 6: return par(s)
        return [2,1,2,0,0,0][r]
    if all(y == 3 for y in Y):
        j = len(Y)
        if j % 2 == 1:
            if r < 5: return [0,2,0,1,0][r]
        else:
            if r < 6: return [0,0,2,1,0,0][r]
        return par(s)
    if r >= 5:
        R0 = [y for y in Y if y != 2]
        if len(R0) == 1 and R0[0] == 3 and len(Y) - len(R0) == 1: return 1  # Y=[3,2]
        return par(s)
    mu = Y[-1]
    if mu >= 5:
        if r == 0:
            return 2 if (s % 2 == 0 and 5 in Y) else 0
        return r % 2
    if mu == 4:
        if r == 0:
            n4 = sum(1 for y in Y if y == 4)
            R = [y for y in Y if y > 4]
            if n4 == 1 or R == [5] or (not R and n4 == 3): return 1
            return par(s)
        return {1: par(s), 2: 0, 3: 1, 4: 0}[r]
    if mu == 3:
        n3 = sum(1 for y in Y if y == 3)
        R = [y for y in Y if y > 3]
        if n3 == 1:
            if r == 0:
                if R and min(R) >= 5: return 1
                if R in ([4,4], [5,4]): return 1
                return par(s)
            return {1: 0, 2: par(s), 3: 1, 4: 0}[r]
        # mu3R
        if r == 0:
            if R in ([5,4], [4,4,4]) or R == [6]: return par(s)
            if R == [5] and n3 == 2: return 1
            return 0
        if r == 1:
            return 0 if R == [4] else par(s)
        return {2: par(s), 3: 1, 4: 0}[r]
    # mu == 2
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    if r >= 3:
        return par(s) if r == 3 else 0  # r=4
    spec = None
    if len(R) == 1:
        spec = {3: (0,1,1), 4: (0,1,2), 5: (0,2,0)}.get(R[0])
    if spec is None and len(R) == 2:
        if R == [3,3]: spec = (0,1,2)
        elif R == [4,3] and j >= 2: spec = (0,2,0)
        elif R == [5,4] and j == 1: spec = (1,0,1)
    if spec is None and len(R) == 3 and R == [3,3,3] and j >= 2: spec = (0,2,0)
    if spec is None:
        sig_even = (sum(R) % 2 == 0)
        mn = R[-1]
        if sig_even:
            if j == 1: spec = {3:(0,0,1), 4:(2,0,1)}.get(mn, (1,0,1))
            elif j == 2: spec = (0,1,2)
            else: spec = (2,1,2)
        else:
            if j == 1: spec = {3:(0,2,1), 4:(0,0,1)}.get(mn, (1,0,1))
            else: spec = (0,1,0)
    return spec[r]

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
            v = Hraw(s-1, X, s-11)
            w = law(s, X)
            if v != w:
                bad += 1
                if bad <= 20: print(f'BAD {",".join(map(str,X))} v={v} law={w} s={s}')
    print(f'XCHECK s={smin}..{smax} tot={tot} bad={bad}')
