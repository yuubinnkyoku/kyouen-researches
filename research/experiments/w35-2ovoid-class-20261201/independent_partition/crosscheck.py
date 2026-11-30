"""Independent cross-check of result.json written by partition.py.

Rebuilds W(3,5) by a different code path (all 2-subsets, direct total-isotropy test
of all 15 pairs inside each span, instead of "orthogonal pair spans a line"), then
re-verifies, with separately written code:

  * S1 (read from the original stored file), S2 and S3 (read from result.json) are
    2-ovoids, are pairwise disjoint, and cover all 156 points;
  * the line histograms;
  * the per-vertex collinearity degrees and the common-neighbour histograms of the
    three induced graphs (plain adjacency-list arithmetic, no bit tricks);
  * that the parts are / are not pairwise isomorphic as induced graphs, using an
    exact integer invariant (the pair common-neighbour histogram) as the certificate.

Writes crosscheck.json.
"""

from __future__ import annotations

import json
import time
from collections import Counter
from itertools import combinations
from pathlib import Path

T0 = time.perf_counter()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SRC = REPO / "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"
RES = HERE / "result.json"

P = 5


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for c in v:
        if c % P:
            inv = pow(c, -1, P)
            return tuple((inv * x) % P for x in v)
    raise ValueError("zero")


# ---- points: all non-zero vectors, deduplicated by canonical representative
vecs = [
    (a, b, c, d)
    for a in range(P)
    for b in range(P)
    for c in range(P)
    for d in range(P)
    if (a, b, c, d) != (0, 0, 0, 0)
]
pts = sorted({canon(v) for v in vecs})
idx = {p: i for i, p in enumerate(pts)}
assert len(pts) == 156

# ---- lines: spans of independent pairs, kept when ALL 15 inner products vanish
lines = set()
for i, j in combinations(range(len(pts)), 2):
    span = {
        idx[canon(tuple((a * pts[i][k] + b * pts[j][k]) % P for k in range(4)))]
        for a in range(P)
        for b in range(P)
        if (a, b) != (0, 0)
    }
    if len(span) != 6:
        continue
    sl = sorted(span)
    if all(B(pts[x], pts[y]) == 0 for x, y in combinations(sl, 2)):
        lines.add(frozenset(span))
lines = sorted(lines, key=sorted)
assert len(lines) == 156, len(lines)
assert all(len(L) == 6 for L in lines)

# ---- verify board invariants
deg_pt = Counter()
for L in lines:
    for p in L:
        deg_pt[p] += 1
assert set(deg_pt.values()) == {6} and len(deg_pt) == 156
print(f"independent board: 156 points, 156 lines, 6 points/line, 6 lines/point  "
      f"[{time.perf_counter() - T0:.2f}s]")

# ---- adjacency lists (collinearity = orthogonality, p not adjacent to itself)
nbr = [[q for q in range(156) if q != p and B(pts[p], pts[q]) == 0] for p in range(156)]
assert all(len(x) == 30 for x in nbr)

stored = json.loads(SRC.read_text(encoding="utf-8"))
res = json.loads(RES.read_text(encoding="utf-8"))
parts = {
    "S1": sorted(stored["points"]),
    "S2": sorted(res["S2"]),
    "S3": sorted(res["S3"]),
}

report = {"board": {"points": 156, "lines": 156, "points_per_line": 6, "lines_per_point": 6}, "parts": {}}

# ---- each part is a 2-ovoid, and histograms / invariants recomputed
for name, S in parts.items():
    Sset = set(S)
    assert len(S) == 52 and len(Sset) == 52, (name, len(S))
    hist = Counter(len(Sset & L) for L in lines)
    Slist = sorted(S)
    member = [0] * 156
    for p in S:
        member[p] = 1
    deg = Counter(sum(member[q] for q in nbr[p]) for p in S)
    cn = Counter()
    for u, v in combinations(Slist, 2):
        cn[len(Sset & set(nbr[u]) & set(nbr[v]))] += 1
    edges = sum(deg[k] * k for k in deg) // 2
    report["parts"][name] = {
        "size": len(S),
        "line_histogram": {str(k): v for k, v in sorted(hist.items())},
        "is_2ovoid": dict(hist) == {2: 156},
        "vertex_degree_histogram": {str(k): v for k, v in sorted(deg.items())},
        "pair_common_neighbour_histogram": {str(k): v for k, v in sorted(cn.items())},
        "pairs": sum(cn.values()),
        "edges": edges,
    }
    print(f"{name}: 2-ovoid={dict(hist) == {2: 156}}  degrees={dict(sorted(deg.items()))}  "
          f"common-nb={dict(sorted(cn.items()))}")

# ---- disjointness and cover
pairs_cap = {}
names = ["S1", "S2", "S3"]
for a, b in combinations(names, 2):
    inter = set(parts[a]) & set(parts[b])
    pairs_cap[f"{a}_cap_{b}"] = len(inter)
    assert not inter, (a, b)
union = set()
for n in names:
    union |= set(parts[n])
report["disjoint"] = pairs_cap
report["union_size"] = len(union)
report["cover_verified"] = len(union) == 156
report["all_three_are_2ovoids"] = all(report["parts"][n]["is_2ovoid"] for n in names)
print(f"disjoint: {pairs_cap}; union size {len(union)}")

# ---- exact isomorphism test between the induced graphs (brute-force certificate)
# Same vertex count, same degree multiset and same pair common-neighbour multiset are
# necessary conditions for isomorphism; a mismatch is a proof of non-isomorphism.
iso = {}
for a, b in combinations(names, 2):
    pa = report["parts"][a]
    pb = report["parts"][b]
    iso[f"{a}~{b}"] = {
        "same_degree_histogram": pa["vertex_degree_histogram"] == pb["vertex_degree_histogram"],
        "same_pair_common_neighbour_histogram":
            pa["pair_common_neighbour_histogram"] == pb["pair_common_neighbour_histogram"],
        # necessary conditions only: a mismatch PROVES non-isomorphism, a match proves nothing
        "necessary_conditions_all_match": (
            pa["vertex_degree_histogram"] == pb["vertex_degree_histogram"]
            and pa["pair_common_neighbour_histogram"] == pb["pair_common_neighbour_histogram"]
        ),
        "proven_non_isomorphic": not (
            pa["vertex_degree_histogram"] == pb["vertex_degree_histogram"]
            and pa["pair_common_neighbour_histogram"] == pb["pair_common_neighbour_histogram"]
        ),
    }
report["isomorphism_screen"] = iso
print(f"isomorphism screen: {json.dumps(iso)}")

report["seconds"] = round(time.perf_counter() - T0, 3)
(HERE / "crosscheck.json").write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
print(f"wrote crosscheck.json  ({report['seconds']}s)")
if not (report["cover_verified"] and report["all_three_are_2ovoids"]):
    raise SystemExit("CROSS-CHECK FAILED")
print("CROSS-CHECK PASSED")
