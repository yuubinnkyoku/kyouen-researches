"""Probe: verify the stored q=7 objects in the geom37 point ordering, and build
four pairwise disjoint 2-ovoids (a partition) by taking random symplectic images.

Only used to obtain real input objects for triangle_ledger.py.
"""
from __future__ import annotations

import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from triangle_ledger import (P, B, build_points, norm, span2)

ROOT = os.path.abspath(
    os.path.join(HERE, "..", "..", "..")
)
STORED = os.path.join(
    ROOT, "research", "experiments", "w35-2ovoid-class-20261201",
    "independent_w37_m2", "result.json",
)


def build_model():
    pts = build_points()
    index = {q: i for i, q in enumerate(pts)}
    spaces = {}
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            spaces[span2(pts[i], pts[j])] = True
    lines_iso = []
    for sp in spaces:
        x, y = tuple(sp)[0], tuple(sp)[1]
        if B(x, y) == 0:
            lines_iso.append(sorted(index[v] for v in sp))
    return pts, index, lines_iso


def hist(mask, lines):
    h = {}
    for L in lines:
        lm = sum(1 << q for q in L)
        k = (lm & mask).bit_count()
        h[k] = h.get(k, 0) + 1
    return h


def mat_apply(M, v, p=P):
    w = tuple(sum(M[j][i] * v[i] for i in range(4)) % p for j in range(4))
    return norm(w, p)


def Bmat(x, y):
    return B(x, y)


def random_symplectic(rng):
    """S = [x|y|u|v] with B(x,y)=1 and B(u,v)=1, u,v in <x,y>^perp."""
    while True:
        x = tuple(rng.randrange(7) for _ in range(4))
        if any(x):
            break
    x = norm(x)
    for _ in range(4000):
        y = tuple(rng.randrange(7) for _ in range(4))
        if any(y) and B(x, y) == 1:
            break
    else:
        raise RuntimeError("no y")
    perp = []
    for v in itertools.product(range(7), repeat=4):
        if not any(v):
            continue
        if B(v, x) == 0 and B(v, y) == 0:
            perp.append(norm(v))
    perp = sorted(set(perp))
    assert len(perp) == 8, len(perp)  # 2-dim subspace -> 8 projective points
    # find u,v with B(u,v)=1
    for u in perp:
        for v in perp:
            if B(u, v) == 1:
                return [[x[i], y[i], u[i], v[i]] for i in range(4)], (x, y, u, v)
    raise RuntimeError("no hyperbolic pair in perp")


def main():
    rng = random.Random(20261206)
    pts, index, lines_iso = build_model()
    d = json.load(open(STORED, encoding="utf-8"))
    A = sorted(d["ovoid_m2"])
    S6 = sorted(d["ovoid_m6"])
    rep = {"stored": {"m2_size": len(A), "m6_size": len(S6)}}
    rep["stored"]["m2_hist"] = hist(sum(1 << q for q in A), lines_iso)
    rep["stored"]["m6_hist"] = hist(sum(1 << q for q in S6), lines_iso)
    comp6 = sorted(set(range(400)) - set(S6))
    rep["stored"]["complement_of_m6_hist"] = hist(sum(1 << q for q in comp6), lines_iso)

    parts = [A]
    used = set(A)
    if set(comp6).isdisjoint(used):
        parts.append(comp6)
        used |= set(comp6)
    rep["parts_seed"] = len(parts)

    # sample random symplectic images until four disjoint 2-ovoids are found
    attempts = 0
    while len(parts) < 4 and attempts < 4000:
        attempts += 1
        M, basis = random_symplectic(rng)
        # sanity: M must be symplectic
        cols = [(M[0][j], M[1][j], M[2][j], M[3][j]) for j in range(4)]
        Jm = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
        assert all(B(cols[i], cols[j]) % 7 == Jm[i][j] % 7
                   for i in range(4) for j in range(4)), "not symplectic"
        img = sorted(index[mat_apply(M, pts[q])] for q in A)
        if set(img).isdisjoint(used):
            parts.append(img)
            used |= set(img)
    rep["sampling_attempts"] = attempts
    rep["num_parts"] = len(parts)
    rep["parts_are_2ovoids"] = [hist(sum(1 << q for q in p), lines_iso) == {2: 400} for p in parts]
    rep["partition_is_exact"] = len(used) == 400 and len(parts) == 4
    rep["two_ovoids"] = [sorted(p) for p in parts]

    with open(os.path.join(HERE, "output", "partition_probe.json"), "w", encoding="utf-8") as fh:
        json.dump(rep, fh, indent=1, sort_keys=True)
    print(json.dumps({k: v for k, v in rep.items() if k != "two_ovoids"}, indent=1, sort_keys=True))
    return 0 if rep["partition_is_exact"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
