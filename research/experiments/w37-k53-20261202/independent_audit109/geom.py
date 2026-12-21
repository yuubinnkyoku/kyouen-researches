"""Fresh W(3,q) geometry for audit109 (written from scratch, no imports from siblings).

Points   : 1-dimensional subspaces of F_q^4 (canonical rep: first nonzero coord = 1).
Form     : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (nondegenerate alternating).
Lines    : totally isotropic 2-spaces = spans of orthogonal point pairs.
Incidence: A[line, point] = 1  (shape (#lines, #points)).
"""
import itertools
import numpy as np


def _canon(v, q):
    for c in v:
        if c % q:
            inv = pow(int(c), -1, q)
            return tuple((inv * x) % q for x in v)
    return None


def build(q):
    reps = set()
    for v in itertools.product(range(q), repeat=4):
        c = _canon(v, q)
        if c is not None:
            reps.add(c)
    pts = sorted(reps)
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    V = np.array(pts, dtype=np.int64)
    # Gram matrix: B(u,v) = u^T M v  (mod q)
    M = np.zeros((4, 4), dtype=np.int64)
    M[0, 1], M[1, 0] = 1, q - 1
    M[2, 3], M[3, 2] = 1, q - 1
    # bilinear values for all pairs
    G = (V @ M) @ V.T % q
    lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            if G[i, j] != 0:
                continue
            span = set()
            vi, vj = V[i], V[j]
            for a in range(1, q):
                for w in ((a * vi) % q, (vi + a * vj) % q):
                    span.add(idx[_canon(w, q)])
            span.add(idx[tuple(vj)])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    A = np.zeros((len(lines), n), dtype=np.int64)
    for li, L in enumerate(lines):
        A[li, list(L)] = 1
    return {"q": q, "pts": pts, "V": V, "M": M, "idx": idx, "n": n,
            "lines": lines, "A": A, "nL": len(lines), "G": G}


def orth_points(g, p):
    """point indices r with B(p,r)=0 (a hyperplane of PG(3,q), includes p)."""
    return np.flatnonzero(g["G"][p] == 0).tolist()


def stats(g):
    q = g["q"]
    ok_size = all(len(L) == q + 1 for L in g["lines"])
    # two points on at most one common line
    pair_count = {}
    for L in g["lines"]:
        for a, b in itertools.combinations(L, 2):
            pair_count[(a, b)] = pair_count.get((a, b), 0) + 1
    ok_pair = all(v == 1 for v in pair_count.values())
    # every point on q+1 lines
    deg = np.zeros(g["n"], dtype=np.int64)
    for L in g["lines"]:
        deg[list(L)] += 1
    return {"n": g["n"], "nL": g["nL"], "line_size_ok": ok_size,
            "unique_line_per_pair": ok_pair,
            "point_degrees": sorted(set(deg.tolist())),
            "q^3+q^2+q+1": q ** 3 + q ** 2 + q + 1,
            "(q+1)(q^2+1)": (q + 1) * (q * q + 1)}
