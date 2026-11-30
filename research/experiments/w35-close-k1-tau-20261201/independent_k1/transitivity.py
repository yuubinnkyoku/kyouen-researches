"""Verify Aut(W(3,5)) is transitive on the 156 points, using symplectic
transvections tau_v(x)=x+B(x,v)v (all preserve B since B is alternating).

Transitivity justifies the symmetry reduction: all graphs H_p (induced on the
non-neighbours of p) are isomorphic, so alpha(G) = 1 + alpha(H_p0).
"""

from __future__ import annotations

import itertools
import json

import numpy as np

P = 5
Jm = np.zeros((4, 4), dtype=int)
Jm[0, 1] = 1
Jm[1, 0] = -1
Jm[2, 3] = 1
Jm[3, 2] = -1


def B(u, v):
    return int((np.array(u) @ Jm @ np.array(v)) % P)


def canon(v):
    for x in v:
        if x % P:
            inv = pow(int(x), -1, P)
            return tuple((inv * int(y)) % P for y in v)
    raise ValueError


points = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
idx = {p: i for i, p in enumerate(points)}
PTS = [np.array(p, dtype=int) for p in points]

# all nonzero vectors up to the vectors themselves (transvections need vectors)
vecs = [np.array(v, dtype=int) for v in itertools.product(range(P), repeat=4) if any(v)]
mats = []
for v in vecs:
    Jv = (Jm @ v) % P
    M = (np.eye(4, dtype=int) + np.outer(v, Jv)) % P
    assert ((M.T @ Jm @ M - Jm) % P == 0).all()
    mats.append(M)
print("transvections:", len(mats), "all symplectic")

# BFS orbit of p0 under the generated group
start = canon(tuple(PTS[idx[(1, 0, 0, 0)]]))
seen = {start}
frontier = [start]
steps = 0
while frontier:
    steps += 1
    new = []
    for p in frontier:
        v = np.array(p, dtype=int)
        for M in mats:
            q = canon(tuple(int(c) for c in (M @ v) % P))
            if q not in seen:
                seen.add(q)
                new.append(q)
    frontier = new
print("orbit size:", len(seen), "of", len(points), "BFS layers:", steps)
assert len(seen) == len(points), "transitivity check failed"
print("Aut(W(3,5)) transitive on points: verified by explicit transvections")
json.dump(
    {"orbit_size": len(seen), "transitive": True},
    open(
        "research/experiments/w35-close-k1-tau-20261201/independent_k1/transitivity.json",
        "w",
        encoding="utf-8",
    ),
    indent=1,
)
