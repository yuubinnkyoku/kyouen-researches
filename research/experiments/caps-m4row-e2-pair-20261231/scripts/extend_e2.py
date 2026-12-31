#!/usr/bin/env python3
"""extend_e2.py — extend the e(2)/e(3)/m(2) map to a=65..72 to characterize
the post-(60,61)-pair regime (first +3 increments observed at a=62, 64).
Same definitions as judge_e2_pair.py."""
import json
from math import comb

def _vadd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]

def _vmul(p, q):
    new = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            new[i + j] += x * y
    return new

def build_NumL_a(a):
    def lin(c1, c0, j): return [[-j], [c1, c0]]
    NL = lambda j: lin(1, 1, j)
    TV = lambda i: lin(0, 1, i)
    T1 = [[0], [1]]; Tm1 = [[-1], [1]]; Tma = [[-a], [1]]
    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0] for _ in range(len(r) + len(f) - 1)]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = _vadd(new[i + jj], _vmul(x, y))
            r = new
        return r
    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])
    def tadd(p, q):
        n = max(len(p), len(q))
        return [_vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]) for i in range(n)]
    def tscale(p, c): return [[c * x for x in row] for row in p]
    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)), tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(c == 0 for c in num[-1]): num.pop()
    return num

def pval(cs, x):
    r = 0
    for c in reversed(cs): r = r * x + c
    return r

def tpoly_at(cs, t, v):
    r = 0
    for c in reversed(cs): r = r * t + pval(c, v)
    return r

def tpoly_delta(cs):
    out = [None] * len(cs)
    for j in range(len(cs)):
        acc = [0]
        for i in range(j + 1, len(cs)):
            if any(x != 0 for x in cs[i]):
                acc = _vadd(acc, [x * comb(i, j) for x in cs[i]])
        out[j] = acc
    return out

T_CAP = 40000
rows = []
for a in range(65, 73):
    num = build_NumL_a(a)
    deg = len(num) - 1
    cs = list(num)
    d2 = []
    for k in range(deg + 1):
        d2.append(sum(pval(cs[j], 2) * 4 ** j for j in range(len(cs))))
        cs = tpoly_delta(cs)
    m2 = max((k for k in range(len(d2)) if d2[k] > 0), default=None)
    e2 = None
    for t in range(4, T_CAP):
        if tpoly_at(num, t, 2) < 0:
            e2 = t - 1
            break
    e3 = None
    for t in range(4, T_CAP):
        if tpoly_at(num, t, 3) < 0:
            e3 = t - 1
            break
    rows.append({"a": a, "e2": e2, "e3": e3, "m2": m2})
    print(f"a={a}: e2={e2} e3={e3} m2={m2} m2law={a-5-(a-22)//8}")

with open(__file__.replace("scripts/extend_e2.py", "output/extend_e2.json"), "w") as f:
    json.dump(rows, f, indent=1)
print("saved")
