"""Final spot-checks for the current K1473 sections (board rebuilt from scratch)."""
from __future__ import annotations

import itertools
import json
import math
import os

from s10_recompute import PrimeField, span_points, symplectic

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
EXP = os.path.join(ROOT, "research", "experiments", "w35-2ovoid-class-20261201")

F = PrimeField(5)
pts, lines, B = symplectic(F)
index = {p: i for i, p in enumerate(pts)}
v = len(pts)

two = set()
for i in range(v):
    for j in range(i + 1, v):
        two.add(frozenset(index[p] for p in span_points([pts[i], pts[j]], F)))
two = sorted(two, key=lambda s: sorted(s))
print("2-spaces in PG(3,5):", len(two), "isotropic lines:", len(lines))

with open(os.path.join(ROOT, "research", "experiments",
                       "cis-constant-intersection-20261201", "output",
                       "w35_ovoid.json"), "r", encoding="utf-8") as fh:
    S = set(json.load(fh)["points"])

tri = 0
for sp in two:
    c = len(S & sp)
    if c >= 3:
        tri += math.comb(c, 3)
print("collinear triples of S (all PG(3,5) lines):", tri)

planes = []
for r in pts:
    planes.append(frozenset(index[p] for p in pts if B(r, p) == 0))
lhs = sum(math.comb(len(S & pl), 3) for pl in planes)
print("sum_planes C(|S cap pi|,3):", lhs,
      " C(52,3)+5*", tri, "=", math.comb(52, 3) + 5 * tri,
      " ok:", lhs == math.comb(52, 3) + 5 * tri)
print("non-collinear triples:", math.comb(52, 3) - tri,
      " check 21,580 + 6*520 =", 21580 + 6 * 520)

# n2 (2-common-neighbour pairs) vs standard 4-cycle count
adj = [0] * v
for L in lines:
    for a, b in itertools.combinations(L, 2):
        adj[a] |= 1 << b
        adj[b] |= 1 << a
Slist = sorted(S)
n2 = 0
for a, b in itertools.combinations(Slist, 2):
    c = bin(adj[a] & adj[b]).count("1")
    n2 += c * (c - 1) // 2
print("n2 = sum C(c,2) over pairs:", n2, " standard 4-cycle count n2/2:", n2 // 2)

# the (A,A,B) partition from independent_partition/examples.json
p = os.path.join(EXP, "independent_partition", "examples.json")
if os.path.exists(p):
    with open(p, "r", encoding="utf-8") as fh:
        ex = json.load(fh)
    for key in ("AAB", "BBB"):
        if key not in ex:
            continue
        S1 = set(ex[key]["S1"]); S2 = set(ex[key]["S2"]); S3 = set(ex[key]["S3"])
        ok = all(len(len_S & set(L)) == 2 for len_S in (S1, S2, S3) for L in lines)
        disjoint = (S1 & S2 == S2 & S3 == S1 & S3 == set())
        union = len(S1 | S2 | S3)
        print(f"{key}: sizes {len(S1)},{len(S2)},{len(S3)} all-2-ovoids={ok} "
              f"disjoint={disjoint} union={union}")
