#!/usr/bin/env python3
"""k5map.py — float failure map for k=5 (discovery only; boundaries are later
certified by Sturm). W, D via brute over all C(22,5) subsets, float arithmetic.
"""
import math, sys, json
from itertools import combinations

DEG = 10

def zpoly(j, k=5):
    def cmul(p, q):
        pr, pi = p; qr, qi = q
        n = len(pr) + len(qr) - 1
        re = [0]*n; im = [0]*n
        for i, a in enumerate(pr):
            for jj, b in enumerate(qr): re[i+jj] += a*b
            for jj, b in enumerate(qi): im[i+jj] += a*b
        for i, a in enumerate(pi):
            for jj, b in enumerate(qr): im[i+jj] += a*b
            for jj, b in enumerate(qi): re[i+jj] -= a*b
        return (re, im)
    z = ([1], [0])
    for _ in range(2*k - j): z = cmul(z, ([0,1],[-1,0]))
    for _ in range(j): z = cmul(z, ([0,1],[1,0]))
    return z

M = {}
for j in range(6):
    re, im = zpoly(j)
    M['H%d' % (5-j)] = re
    M['x%d' % (5-j)] = im

PXf = []; PYf = []
def neg(p): return [-c for c in p]
PXp = [[0]*11, [0]*11]; PYp = [M['H0'], neg(M['H0'])]
for r in range(1, 6):
    for (sx, sy) in ((1,1),(1,-1),(-1,1),(-1,-1)):
        PXp.append(M['x%d' % r] if sx > 0 else neg(M['x%d' % r]))
        PYp.append(M['H%d' % r] if sy > 0 else neg(M['H%d' % r]))

def pev(p, t):
    r = 0.0
    for c in reversed(p): r = r*t + c
    return r

SUBSETS = list(combinations(range(22), 5))

def WD(t):
    X = [pev(p, t) for p in PXp]
    Y = [pev(p, t) for p in PYp]
    RU = [X[i]-Y[i] for i in range(22)]
    RV = [X[i]+Y[i] for i in range(22)]
    W = 1e300; D = 1e300
    for idx in SUBSETS:
        a = X[idx[0]]; b = X[idx[1]]; c = X[idx[2]]; d = X[idx[3]]; e = X[idx[4]]
        xs = a if a>b else b
        xs = xs if xs > c else c
        xs = xs if xs > d else d
        xs = xs if xs > e else e
        xn = a if a<b else b
        xn = xn if xn < c else c
        xn = xn if xn < d else d
        xn = xn if xn < e else e
        a = Y[idx[0]]; b = Y[idx[1]]; c = Y[idx[2]]; d = Y[idx[3]]; e = Y[idx[4]]
        ys = a if a>b else b
        ys = ys if ys > c else c
        ys = ys if ys > d else d
        ys = ys if ys > e else e
        yn = a if a<b else b
        yn = yn if yn < c else c
        yn = yn if yn < d else d
        yn = yn if yn < e else e
        v = xs - xn
        v2 = ys - yn
        if v2 > v: v = v2
        if v < W: W = v
        a = RU[idx[0]]; b = RU[idx[1]]; c = RU[idx[2]]; d = RU[idx[3]]; e = RU[idx[4]]
        us = a if a>b else b
        us = us if us > c else c
        us = us if us > d else d
        us = us if us > e else e
        un = a if a<b else b
        un = un if un < c else c
        un = un if un < d else d
        un = un if un < e else e
        a = RV[idx[0]]; b = RV[idx[1]]; c = RV[idx[2]]; d = RV[idx[3]]; e = RV[idx[4]]
        vs = a if a>b else b
        vs = vs if vs > c else c
        vs = vs if vs > d else d
        vs = vs if vs > e else e
        vn = a if a<b else b
        vn = vn if vn < c else c
        vn = vn if vn < d else d
        vn = vn if vn < e else e
        v = us - un
        v2 = vs - vn
        if v2 > v: v = v2
        if v < D: D = v
    return W, D

def isfail(t):
    W, D = WD(t)
    return abs(W - D) <= 1e-9 * max(1.0, abs(W))

if __name__ == '__main__':
    lo = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    hi = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
    step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
    t = lo + step
    prev = None
    out = []
    while t < hi:
        f = isfail(t)
        if prev is not None and f != prev:
            out.append((t - step/2, t + step/2, '->FAIL' if f else '->ok'))
            print(f"transition near {t:.4f}: {'enter' if f else 'exit'}", flush=True)
        prev = f
        t += step
    print("done", out)
