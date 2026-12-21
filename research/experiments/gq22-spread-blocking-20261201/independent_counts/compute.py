#!/usr/bin/env python3
"""Independent counts of partial spreads of the doily GQ(2,2).

Model
-----
points = the 15 two-element subsets (edges) of {1,...,6}
lines  = the 15 partitions of {1,...,6} into three pairs
two points are collinear  <=>  the two 2-subsets are disjoint

Under this model a "partial spread" (task definition: a set of pairwise
non-collinear points) is exactly a set of pairwise intersecting edges of K6.
A spread is a partial spread of size 5.

Method 1: brute force over all C(15,k) subsets, check pairwise intersecting.
Method 2: closed form from the star/triangle classification
          (Erdos-Ko-Rado / Hilton-Milner for 2-subsets).

Both methods are computed here and compared; result.json is written next to
this script.  No file outside this directory is touched.
"""

import json
from itertools import combinations
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent

VERTICES = (1, 2, 3, 4, 5, 6)
POINTS = [frozenset(p) for p in combinations(VERTICES, 2)]
N = len(POINTS)

# ---------------------------------------------------------------- lines ----
# A line is a partition of {1..6} into three 2-sets: 3 pairwise disjoint
# points.  Three pairwise disjoint 2-subsets of a 6-set automatically cover
# it, so "pairwise disjoint" is enough.
LINES = []
for idx in combinations(range(N), 3):
    pts = [POINTS[i] for i in idx]
    if all(a.isdisjoint(b) for a, b in combinations(pts, 2)):
        assert frozenset().union(*pts) == frozenset(VERTICES)
        LINES.append(idx)

assert len(POINTS) == 15, len(POINTS)
assert len(LINES) == 15, len(LINES)

# GQ(2,2) sanity: each point on 3 lines, 6 points collinear with it.
for p in range(N):
    on_lines = [L for L in LINES if p in L]
    perp = {q for L in on_lines for q in L}
    assert len(on_lines) == 3, (p, len(on_lines))
    assert len(perp) == 7, (p, len(perp))


def intersecting(family):
    """True iff the indexed points are pairwise collinear-free (edges meet)."""
    return all(POINTS[a] & POINTS[b] for a, b in combinations(family, 2))


# ------------------------------------------------- method 1: brute force ---
brute = {}
families = {}
for k in range(0, 6):
    fams = [S for S in combinations(range(N), k) if intersecting(S)]
    families[k] = fams
    brute[k] = len(fams)

# ------------------------------------------------- classification check ----
# Every pairwise-intersecting edge family is either a subset of a star
# (all edges through one vertex) or a subset of a triangle (the 3 edges of
# some K3).  Verify directly on every family found by brute force, and
# record the exact type.
type_counts = {k: {"star": 0, "triangle": 0} for k in range(6)}
for k, fams in families.items():
    for S in fams:
        edges = [POINTS[i] for i in S]
        common = set.intersection(*[set(e) for e in edges]) if edges else set(VERTICES)
        if common:                       # contained in the star at some vertex
            type_counts[k]["star"] += 1
        else:                            # must be exactly a triangle
            assert k == 3, (k, S)
            assert len(set().union(*[set(e) for e in edges])) == 3, S
            type_counts[k]["triangle"] += 1


# --------------------------------------------- maximal / extendability ----
def maximal(S):
    """No further point can be added while keeping pairwise non-collinearity."""
    rest = set(range(N)) - set(S)
    return not any(intersecting(tuple(S) + (e,)) for e in rest)


def extends_to_spread(S):
    """Is there a spread (size-5 partial spread) containing S?"""
    if len(S) == 5:
        return True
    rest = [e for e in range(N) if e not in S]
    need = 5 - len(S)
    for add in combinations(rest, need):
        if intersecting(tuple(S) + add):
            return True
    return False


maximal_by_size = {}
extendable_by_size = {}
nonextendable_examples = {}
for k in range(6):
    mx = [S for S in families[k] if maximal(S)]
    maximal_by_size[k] = len(mx)
    good = [S for S in families[k] if extends_to_spread(S)]
    extendable_by_size[k] = len(good)
    bad = [S for S in families[k] if not extends_to_spread(S)]
    if bad:
        nonextendable_examples[k] = [
            sorted(tuple(sorted(POINTS[i])) for i in S) for S in bad[:3]
        ]

spreads_count = brute[5]

# ----------------------------------------------------- line spreads too ---
# Cross-check of the "15" in the brief: dual notion = a spread of LINES
# (5 pairwise disjoint lines covering the 15 points) = 1-factorization of K6.
line_spreads = []
for combo in combinations(range(len(LINES)), 5):
    pts = [p for li in combo for p in LINES[li]]
    if len(set(pts)) == 15:
        line_spreads.append(combo)
line_spreads_count = len(line_spreads)

# ----------------------------------------- method 2: closed form ---------
def formula(k):
    """Star/triangle closed form, derived in SUMMARY.md."""
    if k == 0:
        return 1                                   # empty family
    if k == 1:
        return comb(6, 2)                          # one edge: C(6,2)
    # k >= 2: every size-k family lies in at most one star, so
    # 6 * C(5,k) star families, no overcount among them.
    total = 6 * comb(5, k)
    # triangle-only families: exactly the C(6,3) full triangles at k = 3.
    if k == 3:
        total += comb(6, 3)
    return total


closed = {k: formula(k) for k in range(6)}
match = all(closed[k] == brute[k] for k in range(6))

closed_forms = [
    "N(0) = 1  (the empty partial spread)",
    "N(1) = 6*C(5,1)/2 = 6*5/2 = 15 = C(6,2)  (each edge lies in exactly two stars, so divide by 2)",
    "N(2) = 6*C(5,2) = 6*10 = 60  (two distinct intersecting edges share exactly one vertex, so each family is a subset of exactly one star: no overcount)",
    "N(3) = 6*C(5,3) + C(6,3) = 6*10 + 20 = 60 + 20 = 80  (star-triples plus the 20 triangles, which are in no star)",
    "N(4) = 6*C(5,4) = 30  (a 4-edge intersecting family is a star subset; it cannot fit in two stars)",
    "N(5) = 6*C(5,5) = 6  (the six full stars = the six spreads/ovoids of GQ(2,2))",
    "Uniform: N(k) = 6*C(5,k) + C(6,3)*[k=3] for k >= 2; N(1) = C(6,2); N(0) = 1",
    "Classification (EKR/Hilton-Milner, k=2, n=6): any pairwise-intersecting family of 2-subsets is a star or a triangle; a non-star family is exactly the edge set of one of the C(6,3)=20 triangles",
]

# ---------------------------------------------------------------- output ---
print("k | subsets C(15,k) | method1 brute | method2 closed | flag")
print("--+-----------------+---------------+----------------+--------")
for k in range(6):
    flag = "MATCH" if closed[k] == brute[k] else "DIFFER"
    print(f"{k:1d} | {comb(15,k):15d} | {brute[k]:13d} | {closed[k]:14d} | {flag}")
print()
print("max size =", max(k for k in brute if brute[k] > 0))
print("maximal partial spreads by size:", maximal_by_size)
print("partial spreads that extend to a spread, by size:", extendable_by_size)
print("spreads (size-5 partial spreads):", spreads_count)
print("line spreads / 1-factorizations of K6 (dual cross-check):", line_spreads_count)
print("families by type (star / triangle):", type_counts)
print("non-extendable examples per size:", nonextendable_examples)
print("method 1 == method 2:", match)

result = {
    "bruteforce_by_size": {str(k): brute[k] for k in range(6)},
    "formula_by_size": {str(k): closed[k] for k in range(6)},
    "match": bool(match),
    "maximal_by_size": {str(k): maximal_by_size[k] for k in range(6)},
    "spreads_count": spreads_count,
    "closed_forms": closed_forms,
}
(HERE / "result.json").write_text(
    json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print("wrote", HERE / "result.json")
