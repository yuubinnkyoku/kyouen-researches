#!/usr/bin/env python3
"""xcheck.py — independent verification of the S10 D10 shape-universality law.
Engine: raw mex recursion H(R;X;z) implemented from the game definition
(A: x>=2 -> x-1; B: 1 -> remove, z+1; C: z>=1 -> z-1, XOR 1; H(0;X;z)=0),
no empty-fiber shortcut. Law: hand-ported from the law spec (not transliterated
from shape_d10.js). DEFk-D10 = H(s-k, X, s-k-10), P = par(s) if k odd else parp(s).
Usage: xcheck.py <kmin> <kmax> <smax>"""
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)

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

def par(s):    # P for odd kappa
    return 2 * ((s + 1) % 2)

def parp(s):   # P for even kappa
    return 2 * (s % 2)

def s10(s, X, P):
    r = X.count(1)
    Y = [y for y in X if y != 1]
    if not Y:
        return P(s)                                             # ones
    if len(Y) == 1:                                             # m1
        m = Y[0]
        if m == 2: return 0
        if m == 4: return 1
        if r < 5: return r % 2
        return P(s)
    if all(y == 2 for y in Y):                                  # p2
        j = len(Y)
        if j == 3: return 1
        if r == 1: return 1
        if r == 4: return 0
        return P(s)
    if all(y == 3 for y in Y):                                  # p3
        if r == 0: return 0
        if r == 3: return 1
        if r == 4: return 0
        return P(s)
    mu = Y[-1]
    if r >= 5:                                                  # uniform tail
        if mu == 2:
            R0 = [y for y in Y if y != 2]
            if len(R0) == 1 and R0[0] == 3 and len(Y) - len(R0) == 1:
                return 1                                        # [3,2,1^r]
        return P(s)
    if mu >= 5:                                                 # mu5
        if r == 0: return P(s) if mu == 5 else 0
        if r == 1: return 1
        if r == 2: return 0
        if r == 3: return 1
        return 0                                               # r == 4
    if mu == 4:                                                 # mu4
        n4 = Y.count(4)
        R = [y for y in Y if y != 4]
        if r == 0:
            if n4 == 1: return 1
            if len(R) == 1 and R[0] == 5: return 1
            if not R and n4 == 3: return 1                      # [4,4,4]
            return P(s)
        if r == 2: return 0
        if r == 3: return 1
        if r == 4: return 0
        return P(s)                                             # r == 1
    n3 = Y.count(3)
    if mu == 3:
        R = [y for y in Y if y != 3]
        rk = ','.join(map(str, R))
        if n3 == 1:                                             # mu3n1
            if r == 0:
                if rk in ('4,4', '5,4'): return 1
                return P(s) if 4 in R else 1
            if r == 1: return 0
            if r == 3: return 1
            if r == 4: return 0
            return P(s)                                         # r == 2
        # mu3R (n3 >= 2)
        if r == 0:
            if rk == '5' and n3 == 2: return 1
            if rk in ('6', '5,4', '4,4,4'): return P(s)
            return 0
        if r == 1:
            if rk == '4': return 0
            return P(s)
        if r == 3: return 1
        if r == 4: return 0
        return P(s)                                             # r == 2
    # mu2
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    sig = sum(R) % 2
    mn = R[-1]
    rk = ','.join(map(str, R))
    if r == 3: return P(s)
    if r == 4: return 0
    if r == 0:
        if j == 1:
            if mn == 3: return 0
            if mn == 4:
                if rk == '5,4': return 1
                return P(s)
            return 1
        if j == 2: return 0
        if rk == '3,3': return 0
        if rk == '4': return 0
        return P(s)
    if r == 1:
        if j == 1:
            if mn == 3: return P(s)
            return 0
        if sig == 1 and mn == 3 and rk in ('4,3', '3,3,3'): return P(s)
        if sig == 1 and mn == 5 and rk == '5': return P(s)
        return 1
    # r == 2
    if j == 1: return 1
    if rk == '3': return 1
    return P(s)

def main():
    kmin, kmax, smax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    grand_bad = 0
    for k in range(kmin, kmax + 1):
        P = par if k % 2 == 1 else parp
        tot = bad = 0
        for s in range(10 + k, smax + 1):
            for X in partitions(s):
                tot += 1
                if H(s - k, X, s - k - 10) != s10(s, X, P):
                    bad += 1
                    if bad <= 5:
                        print(f'  BAD k={k} s={s} X={list(X)}')
        print(f'xcheck DEF{k}-D10 s={10+k}..{smax} fams={tot} bad={bad}')
        grand_bad += bad
    print('XCHECK ' + ('PASS' if grand_bad == 0 else f'FAIL ({grand_bad})'))
    sys.exit(0 if grand_bad == 0 else 1)

if __name__ == '__main__':
    main()
