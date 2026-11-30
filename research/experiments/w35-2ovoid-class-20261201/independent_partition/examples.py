"""Explicit examples of two *different* kinds of 3-partition, verified end to end.

  (A, A, B)  -- the partition reported in result.json (stored S1, its partner S2,
                and the forced remainder S3);
  (B, B, B)  -- a partition all of whose parts share one invariant class, found by
                starting the census from a class-B 2-ovoid.

Board construction here is the "all pairs + test all 15 inner products" route, i.e.
the same independent code path as crosscheck.py, not the route used by partition.py.
Writes examples.json.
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
P = 5


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for c in v:
        if c % P:
            inv = pow(c, -1, P)
            return tuple((inv * x) % P for x in v)
    raise ValueError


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
assert len(lines) == 156

NBR_MASK = [sum(1 << q for q in range(156) if q != p and B(pts[p], pts[q]) == 0) for p in range(156)]
LM = [sum(1 << q for q in L) for L in lines]
ALL = (1 << 156) - 1


def signature(mask):
    ps = [i for i in range(156) if (mask >> i) & 1]
    deg = Counter((mask & NBR_MASK[p]).bit_count() for p in ps)
    cn = Counter((mask & NBR_MASK[u] & NBR_MASK[v]).bit_count() for u, v in combinations(ps, 2))
    return (tuple(sorted(deg.items())), tuple(sorted(cn.items())))


def fmt(sig):
    deg, cn = sig
    return json.dumps(
        {"degrees": {str(k): v for k, v in deg}, "common_neighbours": {str(k): v for k, v in cn}},
        sort_keys=True,
    )


def check(name, S):
    m = sum(1 << p for p in S)
    assert len(S) == 52 == len(set(S)), (name, len(S))
    hist = Counter((LM[L] & m).bit_count() for L in range(156))
    assert dict(hist) == {2: 156}, (name, dict(hist))
    return m


def describe(parts):
    masks = [sum(1 << p for p in S) for S in parts]
    sizes = [len(S) for S in parts]
    inter = [len(set(parts[i]) & set(parts[j])) for i, j in combinations(range(3), 2)]
    union = set(parts[0]) | set(parts[1]) | set(parts[2])
    sigs = [signature(m) for m in masks]
    return {
        "sizes": sizes,
        "line_histograms": [
            {str(k): v for k, v in sorted(Counter((LM[L] & m).bit_count() for L in range(156)).items())}
            for m in masks
        ],
        "pairwise_intersections": inter,
        "union_size": len(union),
        "pairwise_disjoint_and_cover": inter == [0, 0, 0] and len(union) == 156,
        "common_neighbour_histograms": [
            {str(k): v for k, v in dict(s[1]).items()} for s in sigs
        ],
        "vertex_degree_histograms": [{str(k): v for k, v in dict(s[0]).items()} for s in sigs],
        "classes": [fmt(s) for s in sigs],
        "all_same_class": len(set(fmt(s) for s in sigs)) == 1,
    }


res = json.loads((HERE / "result.json").read_text(encoding="utf-8"))
stored = json.loads(
    (REPO / "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json").read_text(
        encoding="utf-8"
    )
)
cc = json.loads((HERE / "complete_count.json").read_text(encoding="utf-8"))
ccB = json.loads((HERE / "complete_count_from_classB.json").read_text(encoding="utf-8"))
Bstart = sorted(json.loads((HERE / "classB_start.json").read_text(encoding="utf-8"))["points"])

S1 = sorted(stored["points"])
S2 = sorted(res["S2"])
S3 = sorted(res["S3"])

# result.json's S2 must be one of the 4 solutions of the complete census
assert any(S2 == sorted(s) for s in cc["solutions"]), "result.json S2 is not among the enumerated solutions"
print("result.json S2 is one of the 4 enumerated disjoint partners")

masks = [check("S1", S1), check("S2", S2), check("S3", S3)]
tri_AAB = describe([S1, S2, S3])
print("(A,A,B) triple:", json.dumps({k: tri_AAB[k] for k in
      ("sizes", "pairwise_intersections", "union_size", "pairwise_disjoint_and_cover",
       "common_neighbour_histograms", "all_same_class")}, indent=1))

# (B,B,B): start from a class-B 2-ovoid; take a solution whose S2 and S3 are both B
bb = None
for row in ccB["solution_classes"]:
    if "780" in row["S2_class"] and "780" in row["S3_class"]:
        bb = row
        break
assert bb is not None
p2 = sorted(ccB["solutions"][bb["index"]])
p3 = sorted(p for p in range(156) if not ((sum(1 << q for q in Bstart) | sum(1 << q for q in p2)) >> p) & 1)
check("Bstart", Bstart)
check("B2", p2)
check("B3", p3)
tri_BBB = describe([Bstart, p2, p3])
tri_BBB["index_in_census"] = bb["index"]
print("(B,B,B) triple:", json.dumps({k: tri_BBB[k] for k in
      ("sizes", "pairwise_intersections", "union_size", "pairwise_disjoint_and_cover",
       "common_neighbour_histograms", "all_same_class")}, indent=1))

out = {
    "board": {"points": 156, "lines": 156},
    "AAB": {"S1": S1, "S2": S2, "S3": S3, **tri_AAB},
    "BBB": {"S1": Bstart, "S2": p2, "S3": p3, **tri_BBB},
    "seconds": round(time.perf_counter() - T0, 3),
}
(HERE / "examples.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(f"wrote examples.json ({out['seconds']}s)")
