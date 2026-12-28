#!/usr/bin/env python3
# xcheck_shape.py — independent Python re-implementation of the raw engine
# recursion (no JS), cross-checked against the S5/S6 shape laws (V24/V25).
# Usage: python3 xcheck_shape.py <5|6> <kappa> <smax>
import sys
from functools import lru_cache

WHICH = sys.argv[1]
KAP = int(sys.argv[2])
SMAX = int(sys.argv[3])
D = 5 if WHICH == '5' else 6
SMIN = KAP + D

def mex(vals):
    g = 0
    s = set(vals)
    while g in s:
        g += 1
    return g

memo = {}
def H(R, X, z):
    # X: tuple sorted descending
    if R == 0 or len(X) == 0:
        return 0
    key = (R, X, z)
    v = memo.get(key)
    if v is not None:
        return v
    childs = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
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
    v = mex(childs)
    memo[key] = v
    return v

def partitions(s):
    res = []
    def rec(rem, mx, cur):
        if rem == 0:
            res.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return res

def par(s): return 2 * (1 - s % 2)
def parp(s): return 2 * (s % 2)
P = par if KAP % 2 == 1 else parp

def s5(s, X):
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if len(Y) == 0: return 1
    if len(Y) == 1:
        if r == 1: return 0
        if Y[0] == 3: return P(s)
        return 1
    if all(y == 2 for y in Y):
        if r == 0: return 0
        if r == 1: return P(s)
        if len(Y) == 2: return P(s)
        return 1
    mu = min(Y)
    if mu >= 3:
        return 0 if r == 1 else 1
    return P(s) if r <= 1 else 1

def s6(s, X):
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if len(Y) == 0: return P(s)
    if len(Y) == 1:
        m = Y[0]
        if m == 2: return 0
        if r == 0: return 0
        if r == 1: return 1
        if r == 2: return 0
        return P(s)
    if all(y == 2 for y in Y):
        if r == 2: return 0
        return P(s)
    if all(y == 3 for y in Y):
        if r == 1: return 1
        if r == 2: return 0
        return P(s)
    mu = min(Y)
    R2 = tuple(y for y in Y if y != 2)
    j = len(Y) - len(R2)
    if mu >= 4:
        if r == 0: return 0
        if r == 1: return 1
        if r == 2: return 0
        return P(s)
    if mu == 3:
        if r == 1: return 1
        if r == 2: return 0
        return P(s)
    if r == 1: return P(s)
    if r == 2: return 0
    if r >= 3: return P(s)
    if j == 1: return 1
    if len(R2) == 1 and R2[0] == 3: return 1
    return P(s)

shape = s5 if WHICH == '5' else s6
tot = bad = 0
first = None
for s in range(SMIN, SMAX + 1):
    for X in partitions(s):
        tot += 1
        v = H(s - KAP, X, s - KAP - D)
        w = shape(s, X)
        if v != w:
            bad += 1
            if first is None:
                first = 's=%d X=%s v=%d shape=%d' % (s, ','.join(map(str, X)), v, w)
print('PY XCHECK S%s kap=%d: s=%d..%d fams=%d bad=%d %s' % (WHICH, KAP, SMIN, SMAX, tot, bad, first or ''))
sys.exit(0 if bad == 0 else 1)
