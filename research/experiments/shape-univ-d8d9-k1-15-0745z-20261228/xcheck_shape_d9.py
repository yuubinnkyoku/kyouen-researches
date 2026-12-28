#!/usr/bin/env python3
# xcheck_shape_d9.py — independent Python raw-recursion xcheck for the S9
# shape law (V27) at kappa=3 (odd, P=par) and kappa=4 (even, P=parp), D9.
import sys
KAP = int(sys.argv[1])
SMAX = int(sys.argv[2])
SMIN = KAP + 9

def mex(vals):
    g = 0; s = set(vals)
    while g in s: g += 1
    return g

memo = {}
def H(R, X, z):
    if R == 0 or len(X) == 0: return 0
    key = (R, X, z)
    v = memo.get(key)
    if v is not None: return v
    childs = set(); seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = list(X[:i]) + [x - 1] + list(X[i+1:])
            Y.sort(reverse=True)
            childs.add(H(R - 1, tuple(Y), z))
        else:
            Y = [t for j, t in enumerate(X) if j != i]
            childs.add(H(R - 1, tuple(Y), z + 1))
    if z >= 1:
        childs.add(H(R - 1, X, z - 1) ^ 1)
    v = mex(childs); memo[key] = v
    return v

def partitions(s):
    res = []
    def rec(rem, mx, cur):
        if rem == 0:
            res.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return res

def par(s): return 2 * (1 - s % 2)
def parp(s): return 2 * (s % 2)
P = par if KAP % 2 == 1 else parp

def s9(s, X):
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if len(Y) == 0: return 1
    if len(Y) == 1:
        m = Y[0]
        if m == 2: return 1
        if m == 3: return 0
        if r == 1 or r == 3: return 0
        return 1
    if all(y == 2 for y in Y):
        j = len(Y)
        if j == 2: return 0
        if r == 2: return 0 if j >= 5 else P(s)
        if r == 1 or r == 3: return P(s)
        return 1
    if all(y == 3 for y in Y):
        if r == 3: return 0
        return 1
    mu = min(Y)
    if mu >= 5:
        if r == 1 or r == 3: return 0
        return 1
    if mu == 4:
        if r == 0:
            if all(y == 4 for y in Y): return 0
            return P(s)
        if r == 1: return P(s)
        if r == 3: return 0
        return 1
    n3 = sum(1 for y in Y if y == 3)
    if mu == 3:
        R = tuple(y for y in Y if y != 3)
        if n3 == 1:
            if r == 0:
                if len(R) == 2 and R[0] == 4 and R[1] == 4: return 0
                return P(s) if 4 in R else 0
            if r == 3: return 0
            return 1
        if r == 0:
            if len(R) == 1 and R[0] == 4 and n3 == 2: return 0
            rk = ','.join(map(str, R))
            return P(s) if (rk == '5' or rk == '4,4') else 1
        if r == 3: return 0
        return 1
    R = tuple(y for y in Y if y != 2)
    j = len(Y) - len(R)
    mn = min(R)
    rk = ','.join(map(str, R))
    if r == 0:
        if j == 1:
            if mn == 3:
                if len(R) == 2 and R[0] == 5 and R[1] == 3: return P(s)
                return 1
            if mn == 4:
                if len(R) == 2 and R[0] == 4 and R[1] == 4: return 0
                return P(s)
            return 0
        return 1
    if r == 1:
        if j == 1: return 1
        return 1 if (rk == '4' or rk == '3,3') else P(s)
    if r == 2 or r == 3: return P(s)
    return 1

tot = bad = 0
first = None
for s in range(SMIN, SMAX + 1):
    for X in partitions(s):
        tot += 1
        v = H(s - KAP, X, s - KAP - 9)
        w = s9(s, X)
        if v != w:
            bad += 1
            if first is None:
                first = 's=%d X=%s v=%d shape=%d' % (s, ','.join(map(str, X)), v, w)
print('PY XCHECK S9 kap=%d: s=%d..%d fams=%d bad=%d %s' % (KAP, SMIN, SMAX, tot, bad, first or ''))
sys.exit(0 if bad == 0 else 1)
