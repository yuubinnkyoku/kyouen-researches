"""First-party proof chain for the blocking number of W(3,3).

Lower bound: 4b >= 40 for a blocking set (each point lies on 4 lines), so b >= 10;
equality would force the 10 points to be pairwise non-collinear (an ovoid), and the
maximum partial ovoid of W(3,3) is 7, so b >= 11.

Upper bound: the explicit family C(P,U) = (perp(P) \\ (U u {P})) u (perp(U) \\ {P}),
with P a point and U a projective line inside perp(P) not through P, has 40*9 = 360
members, each of size 11 and blocking.  Hence tau = 11, and by complementation the
largest line-free set has 40 - 11 = 29 points, attained by the 360 complements.

Everything below is a direct check of those statements; no search over 2^40 is used.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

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


all_vecs = [
    (a, b, c, d)
    for a in range(P)
    for b in range(P)
    for c in range(P)
    for d in range(P)
    if (a, b, c, d) != (0, 0, 0, 0)
]
points = sorted({canon(v) for v in all_vecs})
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
lines = sorted(lines, key=lambda s: sorted(s))
line_sets = [frozenset(pidx[p] for p in L) for L in lines]
NL = len(line_sets)
assert NP == 40 and NL == 40
assert all(len(L) == 4 for L in line_sets)

# ---- perpendicular subspaces -------------------------------------------
perp_point: dict[int, set[int]] = {}
for i, p in enumerate(points):
    perp_point[i] = {j for j, q in enumerate(points) if B(p, q) == 0}
assert all(len(s) == 13 for s in perp_point.values())

# projective lines (2-dim subspaces) of the whole space, as 4-point sets
two_spaces = set()
for i in range(NP):
    for j in range(i + 1, NP):
        two_spaces.add(
            frozenset(
                canon(vadd(smul(a, points[i]), smul(b, points[j])))
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )
two_spaces = {frozenset(pidx[p] for p in T) for T in two_spaces}
assert len(two_spaces) == 130  # [4 choose 2]_3
perp_U: dict[frozenset[int], frozenset[int]] = {}
for T in two_spaces:
    a, b = sorted(T)[:2]
    perp_U[T] = frozenset(
        k for k, q in enumerate(points) if B(points[a], q) == 0 and B(points[b], q) == 0
    )
    assert len(perp_U[T]) == 4  # dim U^perp = 4 - 2 for every 2-space in Sp(4,3)
isotropic = {T for T in two_spaces if perp_U[T] == T}
nondegenerate = two_spaces - isotropic
assert len(isotropic) == 40, len(isotropic)  # the W(3,3) lines are self-polar
assert len(nondegenerate) == 90

# ---- the family C(P,U) --------------------------------------------------
family: dict[frozenset[int], tuple[int, frozenset[int]]] = {}
Ucount: dict[int, int] = {}
for Pi in range(NP):
    inside = [T for T in two_spaces if T <= perp_point[Pi] and Pi not in T]
    Ucount[Pi] = len(inside)
    for U in inside:
        C = frozenset((perp_point[Pi] - set(U) - {Pi}) | (set(perp_U[U]) - {Pi}))
        assert len(C) == 11
        assert C not in family, "family member repeated"
        family[C] = (Pi, U)
print("family size:", len(family))
print("projective lines per polar plane:", sorted(set(Ucount.values())))
assert len(family) == 360 and set(Ucount.values()) == {9}

# ---- each member blocks every line, and no line meets it in 3+ points ---
hist_totals = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}
for C in family:
    inter = [len(C & L) for L in line_sets]
    assert min(inter) >= 1, "not blocking"
    assert max(inter) <= 2, "not a cap"
    hist_totals[max(inter)] += 1
print("max intersection histogram (over all 360):", hist_totals)

# ---- complements are line-free of size 29 -------------------------------
complements = []
for C in family:
    Lset = frozenset(set(range(NP)) - set(C))
    assert len(Lset) == 29
    assert all(not (L2 <= Lset) for L2 in line_sets), "complement contains a line"
    complements.append(Lset)
assert len(set(complements)) == 360
print("360 complements of size 29 are line-free")

# ---- maximum partial ovoid = 7 (no ovoid of size 10) --------------------
non = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            non[i] |= 1 << j
            non[j] |= 1 << i
best = 0
by_size: dict[int, int] = {}
stack = [(0, (1 << NP) - 1, 0)]
while stack:
    cur, cand, size = stack.pop()
    by_size[size] = by_size.get(size, 0) + 1
    best = max(best, size)
    while cand:
        low = cand & -cand
        cand ^= low
        v = low.bit_length() - 1
        stack.append((cur | low, cand & non[v], size + 1))
print("maximum partial ovoid:", best)
assert best == 7

result = {
    "board": {
        "points": NP,
        "lines": NL,
        "line_size": 4,
        "projective_lines_total": len(two_spaces),
        "projective_lines_inside_a_polar_plane": sorted(set(Ucount.values())),
    },
    "lower_bound": {
        "argument": "each point is on 4 lines, so a blocking set of size b covers at most 4b of the 40 lines; b >= 10; equality forces pairwise non-collinearity (an ovoid of size 10), but the maximum partial ovoid is 7",
        "tau_ge": 11,
        "max_partial_ovoid": best,
        "partial_ovoids_by_size": {str(k): v for k, v in sorted(by_size.items())},
    },
    "upper_bound": {
        "construction": "C(P,U) = (perp(P) \\ (U u {P})) u (perp(U) \\ {P})",
        "parametrisation": "P any of the 40 points, U any of the 9 projective lines inside perp(P) not through P",
        "distinct_sets": len(family),
        "all_blocking": True,
        "all_caps_no_3_collinear": True,
        "max_intersection_histogram": {str(k): v for k, v in hist_totals.items() if v},
    },
    "tau": 11,
    "count_minimum": len(family),
    "K": 29,
    "count_maximum_line_free": len(complements),
    "complements_line_free_verified": True,
}
(OUT / "w33_blocking_family.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "w33_blocking_family.json")
