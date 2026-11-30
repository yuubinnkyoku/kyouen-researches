"""Stronger lower bound on the number of 18-point partial ovoids by sampling
random symplectic automorphisms (products of transvections)."""

from __future__ import annotations

import itertools
import json
import time

import numpy as np

P = 5
Jm = np.zeros((4, 4), dtype=int)
Jm[0, 1] = 1
Jm[1, 0] = -1
Jm[2, 3] = 1
Jm[3, 2] = -1


def canon_row(r):
    for x in r:
        if x % P:
            inv = pow(int(x), -1, P)
            return tuple((inv * int(y)) % P for y in r)
    raise ValueError


points = sorted({canon_row(v) for v in itertools.product(range(P), repeat=4) if any(v)})
idx = {p: i for i, p in enumerate(points)}
PTS = np.array(points, dtype=int)
W = np.array(
    [points[i] for i in [0, 1, 3, 12, 17, 23, 40, 43, 53, 67, 74, 89, 99, 102, 114, 130, 139, 155]],
    dtype=int,
)

rng = np.random.default_rng(20261201)
vecs = np.array([v for v in itertools.product(range(P), repeat=4) if any(v)], dtype=int)

t0 = time.time()
found = set()
N_SAMPLES = 3000
for _ in range(N_SAMPLES):
    M = np.eye(4, dtype=int)
    for _ in range(8):
        v = vecs[rng.integers(0, len(vecs))]
        v = (v * rng.integers(1, P)) % P
        M = (M @ (np.eye(4, dtype=int) + np.outer(v, (Jm @ v) % P))) % P
    assert ((M.T @ Jm @ M - Jm) % P == 0).all()
    img = (W @ M.T) % P
    found.add(frozenset(canon_row(r) for r in img))
print(f"{N_SAMPLES} random symplectic images -> {len(found)} distinct 18-ovoids "
      f"({time.time()-t0:.1f}s)")
json.dump(
    {"samples": N_SAMPLES, "distinct": len(found), "seconds": round(time.time() - t0, 2)},
    open("research/experiments/w35-close-k1-tau-20261201/independent_k1/count_extra.json", "w"),
    indent=1,
)
