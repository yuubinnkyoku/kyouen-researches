"""W(3,q) board from coordinates: points, lines, collinearity graph, local graph H.

Point set: canonical representatives of the 1-dimensional subspaces of F_q^4 that
are totally isotropic for B(x,y) = x0y1 - x1y0 + x2y3 - x3y2.
Two distinct isotropic points are collinear iff B = 0 (then they span a totally
isotropic line).  W(3,q) is GQ(q,q): (q+1)(q^2+1) points, as many lines, q+1
points per line, q+1 lines per point; collinearity graph
srg((q+1)(q^2+1), q(q+1), q-1, q+1).

Used for q=7 (main target) and q=5 (sanity control, known K(1)=18).
"""
from __future__ import annotations

import itertools
import time

import numpy as np

J = np.zeros((4, 4), dtype=np.int64)
J[0, 1] = 1
J[1, 0] = -1
J[2, 3] = 1
J[3, 2] = -1


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bform(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build(q):
    t0 = time.time()
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}

    lines = set()
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            if bform(pi, pts[j], q) != 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * pi[k] + b * pts[j][k]) % q for k in range(4))
                    span.add(idx[canon(w, q)])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    LINES = sorted(lines)

    adj = [0] * n
    inc = [0] * n  # number of lines through each point
    for L in LINES:
        m = 0
        for p in L:
            m |= 1 << p
            inc[p] += 1
        for p in L:
            adj[p] |= m ^ (1 << p)

    info = {
        "q": q,
        "points": n,
        "lines": len(LINES),
        "seconds_build": round(time.time() - t0, 2),
        "points_per_line": sorted({len(L) for L in LINES}),
        "lines_per_point": sorted(set(inc)),
        "degrees": sorted({adj[p].bit_count() for p in range(n)}),
        "incidences": sum(len(L) for L in LINES),
    }
    lam, mu = set(), set()
    for i in range(n):
        for j in range(i + 1, n):
            c = (adj[i] & adj[j]).bit_count()
            (lam if adj[i] >> j & 1 else mu).add(c)
    info["lambda"] = sorted(lam)
    info["mu"] = sorted(mu)
    return pts, idx, LINES, adj, info


def check_srg(info, q):
    v = (q + 1) * (q * q + 1)
    k = q * (q + 1)
    assert info["points"] == v, (info["points"], v)
    assert info["lines"] == v, (info["lines"], v)
    assert info["points_per_line"] == [q + 1]
    assert info["lines_per_point"] == [q + 1]
    assert info["degrees"] == [k]
    assert info["lambda"] == [q - 1], info["lambda"]
    assert info["mu"] == [q + 1], info["mu"]
    return True


def local_graph(adj, n, p0):
    """H = induced graph on the points neither equal nor collinear to p0."""
    perp = [p0] + [j for j in range(n) if adj[p0] >> j & 1]
    non = [j for j in range(n) if j != p0 and not (adj[p0] >> j & 1)]
    nv = len(non)
    hadj = [0] * nv
    for a in range(nv):
        for b in range(a + 1, nv):
            if adj[non[a]] >> non[b] & 1:
                hadj[a] |= 1 << b
                hadj[b] |= 1 << a
    edges = [(a, b) for a in range(nv) for b in range(a + 1, nv) if hadj[a] >> b & 1]
    return non, perp, hadj, edges


def transvection(v, x, q):
    """tau_v(x) = x + B(x,v) v."""
    b = bform(x, v, q)
    return canon(tuple((x[k] + b * v[k]) % q for k in range(4)), q)


def transvection_matrix(v, q):
    M = np.eye(4, dtype=np.int64)
    Jv = (J @ np.array(v, dtype=np.int64)) % q
    return (M + np.outer(np.array(v, dtype=np.int64), Jv)) % q


def verify_transvections(pts, q):
    """Every tau_v is a symplectic (hence collineation) map, for all isotropic v."""
    for v in pts:
        M = transvection_matrix(v, q)
        assert ((M.T @ J @ M - J) % q == 0).all(), ("not symplectic", v)
    # also check the same for all vectors of F_q^4 (tau_v symplectic for any v)
    for v in itertools.product(range(q), repeat=4):
        if not any(v):
            continue
        M = transvection_matrix(v, q)
        assert ((M.T @ J @ M - J) % q == 0).all()
    return True


def orbit_of_point(pts, idx, q, p0, max_passes=8):
    """Closure of p0 under all transvections tau_v, v isotropic, by BFS passes."""
    seen = {p0}
    passes = 0
    while passes < max_passes:
        passes += 1
        new = set(seen)
        for v in pts:
            for x in seen:
                new.add(idx[transvection(v, pts[x], q)])
        if len(new) == len(seen):
            break
        seen = new
    return seen, passes
