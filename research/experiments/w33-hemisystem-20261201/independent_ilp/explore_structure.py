#!/usr/bin/env python3
# coding: utf-8
"""Auxiliary structural probe for W(3,3) maximum sets (read-only on result.json).

Checks:
  * is the collinearity graph induced on a maximum set bipartite?
    (if yes, each maximum set splits into two disjoint 10-point ovoids)
  * does W(3,3) have an ovoid (10 points meeting every line in exactly 1)?
  * how many ovoids are there, and do any two disjoint ovoids exist?
"""
import itertools
import json
import os
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

T0 = time.time()
OUT = os.path.dirname(os.path.abspath(__file__))


def canon(v):
    for a in v:
        a %= 3
        if a:
            inv = 1 if a == 1 else 2
            return tuple((x * inv) % 3 for x in v)
    raise ValueError


points = sorted({canon(v) for v in itertools.product(range(3), repeat=4) if any(v)})
P = {p: i for i, p in enumerate(points)}


def symp(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % 3


def span2(u, v):
    return frozenset(canon(tuple((a * u[k] + b * v[k]) % 3 for k in range(4)))
                     for a in range(3) for b in range(3) if (a, b) != (0, 0))


spaces2 = {}
for i in range(40):
    for j in range(i + 1, 40):
        s = span2(points[i], points[j])
        spaces2[s] = spaces2.get(s, 0) + 1
lines = sorted(tuple(sorted(P[x] for x in s)) for s in spaces2
               if symp(*sorted(s)[:2]) == 0)
assert len(lines) == 40

A = np.zeros((40, 40), dtype=np.int64)
for li, L in enumerate(lines):
    for p in L:
        A[li, p] = 1
Acol = (A.T @ A)  # 4 on diagonal, 1 iff collinear

d = json.load(open(os.path.join(OUT, "result.json"), encoding="utf-8"))
sets = d["maximum_sets"]
print("maximum sets:", len(sets))


def bipartition(S):
    """Return (is_bipartite, side0, side1) of the collinearity graph induced on S."""
    Sset = set(S)
    color = {}
    for s in S:
        if s in color:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            p = stack.pop()
            for q in S:
                if q != p and Acol[p, q] == 1:
                    if q not in color:
                        color[q] = 1 - color[p]
                        stack.append(q)
                    elif color[q] == color[p]:
                        return False, None, None
    side0 = sorted(p for p in S if color[p] == 0)
    side1 = sorted(p for p in S if color[p] == 1)
    return True, side0, side1


n_bip = 0
for S in sets:
    bip, s0, s1 = bipartition(S)
    if bip:
        n_bip += 1
print("bipartite induced graphs: %d / %d" % (n_bip, len(sets)))
if n_bip:
    bip, s0, s1 = bipartition(sets[0])
    print("example split sizes:", len(s0), len(s1))
    # each side must meet every line exactly once (an ovoid) by the counting argument
    for name, side in (("side0", s0), ("side1", s1)):
        counts = [sum(x in set(side) for x in L) for L in lines]
        print(name, "line incidences:", sorted(set(counts)), "size", len(side))

# ---- ovoid ILP: max independent set w.r.t. collinearity (A x <= 1) ----
Acsr = csr_matrix(A.astype(float))
res = milp(c=-np.ones(40),
           constraints=LinearConstraint(Acsr, -np.inf, 1.0),
           integrality=np.ones(40), bounds=Bounds(np.zeros(40), np.ones(40)))
print("ovoid ILP: alpha(W(3,3)) =", int(round(-res.fun)))
alpha = int(round(-res.fun))
ovoids = []
if alpha == 10:
    cuts = []
    while True:
        cons = [LinearConstraint(Acsr, -np.inf, 1.0)]
        if cuts:
            cons.append(LinearConstraint(np.array(cuts, dtype=float), -np.inf,
                                         np.full(len(cuts), 9.5)))
        r = milp(c=-np.ones(40), constraints=cons, integrality=np.ones(40),
                 bounds=Bounds(np.zeros(40), np.ones(40)))
        if not r.success or -r.fun < 9.5:
            break
        x = np.round(r.x).astype(np.int64)
        ovoids.append(sorted(int(i) for i in np.nonzero(x)[0]))
        cuts.append(x.astype(float))
        if len(ovoids) > 20000 or time.time() - T0 > 120:
            break
    print("number of ovoids:", len(ovoids))
    # disjoint pairs
    osets = [frozenset(o) for o in ovoids]
    pairs = 0
    for i in range(len(osets)):
        for j in range(i + 1, len(osets)):
            if not (osets[i] & osets[j]):
                pairs += 1
    print("disjoint ovoid pairs:", pairs)
    if pairs:
        for i in range(len(osets)):
            for j in range(i + 1, len(osets)):
                if not (osets[i] & osets[j]):
                    print("example disjoint ovoids:", sorted(osets[i]), sorted(osets[j]))
                    raise SystemExit
print("elapsed %.2fs" % (time.time() - T0))
