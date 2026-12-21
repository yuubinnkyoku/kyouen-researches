"""W(3,q) model with on-disk cache, plus ker A machinery.

Points = 1-dim subspaces of F_q^4; lines = totally isotropic 2-dim subspaces for
the symplectic form <u,v> = u1v3 - u3v1 + u2v4 - u4v2.  A = point-line incidence.
"""
import itertools
import json
import os
import pickle

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")


def _build(q):
    B = lambda u, v: (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % q
    pts, idx = [], {}
    for v in itertools.product(range(q), repeat=4):
        if not any(v):
            continue
        f = next(i for i, c in enumerate(v) if c)
        inv = pow(v[f], -1, q)
        w = tuple((c * inv) % q for c in v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    n = len(pts)
    lines, seen = [], set()
    for i in range(n):
        for j in range(i + 1, n):
            if B(pts[i], pts[j]) != 0:
                continue
            L = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a * pts[i][k] + b * pts[j][k]) % q for k in range(4))
                    f = next(t for t, c in enumerate(v) if c)
                    inv = pow(v[f], -1, q)
                    L.add(idx[tuple((c * inv) % q for c in v)])
            fs = frozenset(L)
            if fs not in seen:
                seen.add(fs)
                lines.append(tuple(sorted(fs)))
    A = np.zeros((len(lines), n), dtype=np.int64)
    for li, L in enumerate(lines):
        A[li, list(L)] = 1
    return pts, lines, A


def build(q):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, f"w3q_{q}.pkl")
    if os.path.exists(f):
        with open(f, "rb") as fh:
            return pickle.load(fh)
    out = _build(q)
    with open(f, "wb") as fh:
        pickle.dump(out, fh)
    return out


def nullspace(A, tol=1e-9):
    """Orthonormal basis (n x d) of ker A, d = dim ker A."""
    u, s, vt = np.linalg.svd(A.astype(float))
    r = int((s > tol * max(1.0, s.max())).sum())
    K = vt[r:].T.copy()          # n x (n-r)
    return K, r


def save_json(name, obj):
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    for q in (3, 5, 7):
        pts, lines, A = build(q)
        K, r = nullspace(A)
        print(f"q={q} v={len(pts)} b={len(lines)} rank={r} dimker={K.shape[1]} "
              f"rowsum={A.sum(1).min()},{A.sum(1).max()} colsum={A.sum(0).min()},{A.sum(0).max()}")
