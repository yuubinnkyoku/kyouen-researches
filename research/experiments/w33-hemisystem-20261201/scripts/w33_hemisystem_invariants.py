"""Structural invariants of the 432 hemisystems of W(3,3).

Reads the exact-t=2 solutions from output/w33_hemisystem.json and reports
  * whether the complement of a hemisystem is again a hemisystem,
  * the distribution of |S ∩ S'| over unordered pairs,
  * the collinearity degree sequence inside a hemisystem,
  * how many of the 90 non-isotropic 2-spaces (maximal partial ovoids of size 4)
    are contained in a hemisystem.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "output"
P = 3


def vadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def smul(c, a):
    return tuple((c * x) % P for x in a)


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
pidx = {p: k for k, p in enumerate(points)}
lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            continue
        lines.add(
            frozenset(
                canon(vadd(smul(a, points[i]), smul(b, points[j])))
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )
line_idx = [frozenset(pidx[p] for p in L) for L in lines]

coll = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            coll[i] |= 1 << j
            coll[j] |= 1 << i

# non-isotropic 2-spaces = maximal partial ovoids of size 4
noniso = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            continue
        noniso.add(
            frozenset(
                pidx[canon(vadd(smul(a, points[i]), smul(b, points[j])))]
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )

data = json.loads((OUT / "w33_hemisystem.json").read_text(encoding="utf-8"))
sets = [frozenset(s) for s in data["exact_t"]["2"]["solutions"]]
print("hemisystems:", len(sets))
FULL = frozenset(range(NP))

complement_closed = all((FULL - S) in set(sets) for S in sets)
print("complement of a hemisystem is a hemisystem:", complement_closed)

inter = Counter()
for i in range(len(sets)):
    for j in range(i + 1, len(sets)):
        inter[len(sets[i] & sets[j])] += 1
print("pairwise |S ∩ S'| histogram:", dict(sorted(inter.items())))

deg = Counter()
for S in sets:
    m = 0
    for p in S:
        m |= 1 << p
    deg[tuple(sorted(bin(coll[p] & m).count("1") for p in S))] += 1
print("collinearity degree sequences inside a hemisystem:", {k: v for k, v in deg.items()})

inside = Counter()
for S in sets:
    inside[sum(1 for T in noniso if T <= S)] += 1
print("number of non-isotropic 2-spaces inside a hemisystem:", dict(sorted(inside.items())))

result = {
    "count_hemisystems": len(sets),
    "complement_closed": complement_closed,
    "pairwise_intersection_histogram": {str(k): v for k, v in sorted(inter.items())},
    "collinearity_degree_sequences": {
        "|".join(map(str, k)): v for k, v in deg.items()
    },
    "nonisotropic_2spaces_inside": {str(k): v for k, v in sorted(inside.items())},
    "nonisotropic_2spaces_total": len(noniso),
}
(OUT / "w33_hemisystem_invariants.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "w33_hemisystem_invariants.json")
