#!/usr/bin/env python3
"""Independent cross-check for the DEF1-D9 law (Python port, written from the
law statement, plus a raw mex-recursion engine with no shortcuts).

DEF1-D9 point: family X (partition of s, s>=10), value = H(s-1, X, s-10).

Law (empirical; census s=10..30 + OOS s=31..37, all bad=0):
  r = number of 1s in X; Y = X without 1s; par(s) = 2 if s even else 0.
  - Y empty (ones)     -> 1
  - Y = [m] (m1)       -> m=3: 0; else (r odd and r<=3): 0 else 1
  - Y all 2s (p2, j)   -> j=2: 0; r>=4: 1; (j=4, r=2): 2; r=0: 1; r in {1,2,3}: 0
  - Y all 3s (p3)      -> r=3: 0 else 1
  - mu>=5              -> (r odd and r<=3): 0 else 1
  - mu=4 (Y=[R,4^n4])  -> r>=2: (r odd and r<=3): 0 else 1;
                          r=0: 0 if R empty (n4>=3) else par(s); r=1: par(s)
  - mu=3, n3>=2 (mu3R) -> r=0: par(s) if R in {[5],[4,4]} else (0 if R=[4],n3=2 else 1);
                          r=3: 0; other r>=1: 1
  - mu=3, n3=1 (mu3n1) -> r>=1: r=3?0:1; r=0: 2 if (4 in R and sum(R) odd) else 0
  - mu=2 (Y=[R,2^j])   -> r>=4: 1;
     sig=sum(R) odd:  j=1: [1,1,0,2] if min(R)=3 else [0,1,0,2]; j>=2: [1,2,0,2]
     sig even: j=1: min>=5: [0,1,2,0]; min=4: [2,1,2,0] except R=[4,4]: [0,1,2,0];
                min=3: [1,1,2,0] except R=[5,3]: [2,1,2,0]
            j>=2: [1,1,2,0] if R=[3,3] or R=[4] else [1,0,2,0]
     (vectors indexed by r=0..3)
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(200000)

def par(s): return 2 if s % 2 == 0 else 0

def law(s, X):
    X = sorted(X, reverse=True)
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return 1
    if len(Y) == 1:
        m = Y[0]
        if m == 3: return 0
        return 0 if (r % 2 == 1 and r <= 3) else 1
    mu = Y[-1]
    if all(y == 2 for y in Y):
        j = len(Y)
        if j == 2: return 0
        if r >= 4: return 1
        if j == 4 and r == 2: return 2
        if r == 0: return 1
        return 0
    if all(y == 3 for y in Y):
        return 0 if r == 3 else 1
    if mu >= 5:
        return 0 if (r % 2 == 1 and r <= 3) else 1
    if mu == 4:
        if r >= 2:
            return 0 if (r % 2 == 1 and r <= 3) else 1
        R = [y for y in Y if y > 4]
        if r == 0 and not R: return 0
        return par(s)
    if mu == 3:
        n3 = sum(1 for y in Y if y == 3)
        R = [y for y in Y if y > 3]
        if n3 >= 2:
            if r == 0:
                if R == [5] or R == [4, 4]: return par(s)
                if R == [4] and n3 == 2: return 0
                return 1
            return 0 if r == 3 else 1
        if r >= 1:
            return 0 if r == 3 else 1
        return 2 if (4 in R and sum(R) % 2 == 1) else 0
    # mu == 2
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    if r >= 4: return 1
    sig_even = (sum(R) % 2 == 0)
    mn = R[-1]
    if not sig_even:
        vec = [1, 1, 0, 2] if mn == 3 else [0, 1, 0, 2] if j == 1 else [1, 2, 0, 2]
        if j >= 2: vec = [1, 2, 0, 2]
    else:
        if j == 1:
            if mn >= 5: vec = [0, 1, 2, 0]
            elif mn == 4: vec = [0, 1, 2, 0] if R == [4, 4] else [2, 1, 2, 0]
            else: vec = [2, 1, 2, 0] if R == [5, 3] else [1, 1, 2, 0]
        else:
            vec = [1, 1, 2, 0] if R == [3, 3] or R == [4] else [1, 0, 2, 0]
    return vec[r]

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
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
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
            v = Hraw(s-1, X, s-10)
            w = law(s, X)
            if v != w:
                bad += 1
                if bad <= 20: print(f'BAD {",".join(map(str,X))} v={v} law={w} s={s}')
        print(f'... s={s} done (running tot={tot} bad={bad})', flush=True)
    print(f'XCHECK s={smin}..{smax} tot={tot} bad={bad}')
