"""Characterisation of the W(3,5) 2-ovoid: plane intersections and local degrees.

A 2-ovoid of W(3,5) is a 52-point set meeting every one of the 156 lines in
exactly 2 points.  Here we record how it meets the 156 hyperplanes (planes) of
PG(3,5), the number of its points collinear with each of its points, and the
induced collinearity graph.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

P = 5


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
pidx = {p: k for k, p in enumerate(points)}
NP = len(points)

lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            continue
        lines.add(
            frozenset(
                pidx[canon(vadd(smul(a, points[i]), smul(b, points[j])))]
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )
lines = sorted(lines, key=sorted)

# planes (3-dimensional subspaces) = orthogonal complements of points (non-degenerate B)
planes = []
for p in points:
    planes.append(frozenset(i for i, q in enumerate(points) if B(p, q) == 0))
planes = sorted(set(planes), key=sorted)
assert len(planes) == 156, len(planes)

data = json.loads(
    (
        Path(__file__).resolve().parents[2]
        / "cis-constant-intersection-20261201"
        / "output"
        / "w35_ovoid.json"
    ).read_text(encoding="utf-8")
)
S = set(data["points"])
print("2-ovoid size:", len(S))

line_hist = Counter(len(S & set(L)) for L in lines)
print("line intersections:", dict(line_hist))
assert dict(line_hist) == {2: 156}

plane_hist = Counter(len(S & set(pl)) for pl in planes)
print("plane intersections:", dict(sorted(plane_hist.items())))

coll = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            coll[i] |= 1 << j
            coll[j] |= 1 << i

deg = Counter(bin(coll[p] & sum(1 << q for q in S)).count("1") for p in S)
print("collinear partners of a point of S:", dict(sorted(deg.items())))

m = sum(1 << q for q in S)
edges = sum(bin(coll[p] & m).count("1") for p in S) // 2
tri = 0
for p in S:
    nb = coll[p] & m
    q = nb
    while q:
        low = q & -q
        q ^= low
        v = low.bit_length() - 1
        tri += bin(coll[v] & nb).count("1")
tri //= 6
print("induced graph: vertices", len(S), "edges", edges, "triangles", tri)

# polar-plane correspondence: the 52 low-value planes must be exactly p^perp for p in S
inside = Counter()
outside = Counter()
perp_of = {}
for i, pt in enumerate(points):
    perp = frozenset(j for j, q in enumerate(points) if B(pt, q) == 0)
    perp_of[perp] = i
    (inside if i in S else outside)[len(perp & S)] += 1
print("p in S -> |S cap p^perp|:", dict(inside))
print("p not in S -> |S cap p^perp|:", dict(outside))

result = {
    "size": len(S),
    "polar_plane_inside_histogram": {str(k): v for k, v in sorted(inside.items())},
    "polar_plane_outside_histogram": {str(k): v for k, v in sorted(outside.items())},
    "line_histogram": {str(k): v for k, v in line_hist.items()},
    "plane_histogram": {str(k): v for k, v in sorted(plane_hist.items())},
    "plane_histogram_two_valued": len(plane_hist) == 2,
    "collinear_partners_histogram": {str(k): v for k, v in sorted(deg.items())},
    "induced_graph": {"vertices": len(S), "edges": edges, "triangles": tri},
    "planes_total": len(planes),
}
(OUT / "w35_2ovoid_characterisation.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "w35_2ovoid_characterisation.json")
print(json.dumps(result, indent=1))
