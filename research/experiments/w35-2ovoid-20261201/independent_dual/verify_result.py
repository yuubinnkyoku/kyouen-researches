#!/usr/bin/env python3
"""Read-back audit of independent_dual/result.json.

Rebuilds only the Q(4,5) board model from scratch and re-checks the declared 52
translated lines without using any internal structure of dual_translate.py:
each line must be exactly a projective line of PG(4,5) all of whose 25 linear
combinations are isotropic for Q(x) = x0*x1 + x2*x3 + x4^2, the 52 must be
distinct, every Q-point must lie on exactly two of them, the pairwise
intersection statistics must match the reported ones, and the complement must
be a 4-cover.
"""

import itertools
import json
from collections import Counter
from pathlib import Path

P = 5
HERE = Path(__file__).resolve().parent
RES = json.loads((HERE / "result.json").read_text(encoding="utf-8"))
SRC = (HERE.parents[1] / "cis-constant-intersection-20261201"
       / "output" / "w35_ovoid.json")
OV = json.loads(SRC.read_text(encoding="utf-8"))


def canon(v):
    for c in v:
        if c % P:
            inv = pow(int(c), P - 2, P)
            return tuple((inv * x) % P for x in v)
    raise ValueError("zero vector")


def QQ(x):
    return (x[0] * x[1] + x[2] * x[3] + x[4] * x[4]) % P


def betaQ(x, y):
    return (x[0] * y[1] + x[1] * y[0] + x[2] * y[3] + x[3] * y[2]
            + 2 * x[4] * y[4]) % P


Qp = sorted({canon(v) for v in itertools.product(range(P), repeat=5)
             if any(v) and QQ(v) == 0})
Qidx = {p: i for i, p in enumerate(Qp)}
assert len(Qp) == 156 and len(Qidx) == 156

# --- independent enumeration of all 156 lines of Q(4,5)
Qlines = set()
for i in range(156):
    for j in range(i + 1, 156):
        if betaQ(Qp[i], Qp[j]) != 0:
            continue
        sp = frozenset(
            Qidx[canon(tuple((a * Qp[i][k] + b * Qp[j][k]) % P for k in range(5)))]
            for a in range(P) for b in range(P) if (a, b) != (0, 0))
        assert all(QQ(Qp[k]) == 0 for k in sp)
        Qlines.add(sp)
assert len(Qlines) == 156
deg = Counter()
for L in Qlines:
    for p in L:
        deg[p] += 1
assert set(deg.values()) == {6}
print("PASS  fresh Q(4,5): 156 points, 156 totally singular lines, 6 lines/point")

# --- source ovoid indices
S_src = sorted(set(OV["points"]))
assert RES["w_source_points"] == S_src, "source point list mismatch"
assert len(S_src) == 52
print("PASS  w_source_points equals the 52 indices in w35_ovoid.json")

# --- translated lines are genuine generators, exactly as declared
lines = RES["translated_lines"]
declared = [frozenset(L) for L in lines]
assert len(lines) == 52
assert all(len(L) == 6 and len(set(L)) == 6 for L in lines)
assert len(set(declared)) == 52, "duplicate lines"
assert all(L in Qlines for L in declared), "a declared line is not a line of Q"
for L in lines:
    vecs = [Qp[i] for i in L]
    u, v = vecs[0], vecs[1]
    projectivisation = set()
    for a in range(P):
        for b in range(P):
            if a == 0 and b == 0:
                continue
            w = tuple((a * u[k] + b * v[k]) % P for k in range(5))
            assert QQ(w) == 0, f"line {L}: span vector {w} is not isotropic"
            projectivisation.add(canon(w))
    assert projectivisation == set(vecs), f"line {L} is not a full projective line"
print("PASS  52 declared lines are distinct generators, each exactly the "
      "projective line on its 6 declared points")

# --- 2-cover
cover = Counter()
for L in lines:
    for p in L:
        cover[p] += 1
cover_hist = Counter(cover.values())
assert set(cover) == set(range(156)), "Q-point not covered"
assert cover_hist == Counter({2: 156}), cover_hist
assert RES["point_cover_histogram"] == {"2": 156}
print(f"PASS  every one of the 156 Q-points lies on exactly 2 of the 52 lines "
      f"(histogram {dict(cover_hist)})")

# --- pairwise intersections
meet = skew = 0
meet_at = Counter()
for L1, L2 in itertools.combinations(range(52), 2):
    inter = declared[L1] & declared[L2]
    if len(inter) == 1:
        meet += 1
        meet_at[next(iter(inter))] += 1
    elif len(inter) == 0:
        skew += 1
    else:
        raise AssertionError("distinct lines share more than one point")
assert meet + skew == 52 * 51 // 2
assert meet == 156 and skew == 1170
assert set(meet_at.values()) == {1} and len(meet_at) == 156
rep = RES["pairwise_intersection_distribution"]
assert rep["meet_in_one_point"] == meet and rep["skew"] == skew
assert rep["pairs"] == meet + skew
print(f"PASS  pairwise intersections: {meet} pairs meet in one point (each of "
      f"the 156 Q-points hosts exactly one meeting pair), {skew} pairs skew")

# --- complement is a 4-cover
chosen = set(declared)
comp = [L for L in Qlines if L not in chosen]
assert len(comp) == 104
comp_cover = Counter()
for L in comp:
    for p in L:
        comp_cover[p] += 1
assert Counter(comp_cover.values()) == Counter({4: 156})
assert RES["complement"]["point_cover_histogram"] == {"4": 156}
print("PASS  the 104 non-chosen lines form a 4-cover (dual complement of the "
      "W(3,5) 4-ovoid)")

print("\nAUDIT OK: result.json is consistent with a direct board-model check.")
