"""Cross-check the plane-intersection histogram of the W(3,5) 2-ovoid.

Two independent identities must hold for a point set S in PG(3,q):
  sum_planes |S cap pi|      = |S| (q^2+q+1)
  sum_planes C(|S cap pi|,3) = C(|S|,3) + q * sum_lines C(|S cap L|,3)
The second one counts (triple, plane) incidences.
"""

from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path

P = 5


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for x in v:
        if x % P:
            inv = pow(x, -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError


vecs = [
    (a, b, c, d)
    for a in range(P)
    for b in range(P)
    for c in range(P)
    for d in range(P)
    if (a, b, c, d) != (0, 0, 0, 0)
]
points = sorted({canon(v) for v in vecs})
NP = len(points)

planes = []
for i, p in enumerate(points):
    planes.append(frozenset(j for j, q in enumerate(points) if B(p, q) == 0))
planes = sorted(set(planes), key=sorted)
print("planes:", len(planes), "size:", {len(pl) for pl in planes})

lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            continue
        lines.add(
            frozenset(
                tuple(
                    (a * points[i][d] + b * points[j][d]) % P for d in range(4)
                )
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )


def canonize(S):
    return {canon(x) for x in S}


idx = {p: k for k, p in enumerate(points)}
line_sets = [frozenset(idx[canon(x)] for x in L) for L in lines]

stored = json.loads(
    (
        Path("research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json")
    ).read_text(encoding="utf-8")
)
S = set(stored["points"])
print("size:", len(S))

hist = Counter(len(S & pl) for pl in planes)
print("plane histogram:", dict(sorted(hist.items())))
print("sum |S cap pi| =", sum(len(S & pl) for pl in planes), "expected", len(S) * (P * P + P + 1))

lh = Counter(len(S & L) for L in line_sets)
print("line histogram:", dict(sorted(lh.items())))

# triple incidences
lhs = sum(math.comb(len(S & pl), 3) for pl in planes)
collinear_triples = sum(math.comb(len(S & L), 3) for L in line_sets)
rhs = math.comb(len(S), 3) + P * collinear_triples
print("sum C(|S cap pi|,3) =", lhs, " expected =", rhs, " match:", lhs == rhs)
