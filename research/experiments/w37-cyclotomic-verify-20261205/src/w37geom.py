"""Independent from-scratch construction of W(3,7) = symplectic polar space of PG(3,7).

Written for the verification experiment w37-cyclotomic-verify-20261205.
No code is imported from research/experiments/w37-cyclotomic-incidence-20261205.

Coordinates: vectors of GF(7)^4, 0-based, x = (x0,x1,x2,x3).
Alternating form (0-based version of x1*y2-x2*y1+x3*y4-x4*y3):
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 7)
Points of PG(3,7): non-zero vectors modulo GF(7)^*, normalised so that the
first non-zero coordinate is 1.
Lines: the totally isotropic 2-dimensional subspaces (projective lines) of PG(3,7).
"""

from itertools import product

Q = 7
NVEC = Q ** 4 - 1          # 2400 non-zero vectors


def bform(x, y):
    """Symplectic form B(x,y) mod 7."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def polar_matrix():
    """4x4 matrix J with B(x,y) = x^T J y."""
    J = [[0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            e_i = tuple(1 if k == i else 0 for k in range(4))
            e_j = tuple(1 if k == j else 0 for k in range(4))
            J[i][j] = bform(e_i, e_j)
    return J


def normalise(v):
    """Return the normalised representative (first non-zero entry 1) or None."""
    for c in v:
        if c % Q:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def all_points():
    pts = []
    for v in product(range(Q), repeat=4):
        if not any(v):
            continue
        pts.append(normalise(v))
    pts = sorted(set(pts))
    return pts


def span2(p, q):
    """All normalised non-zero vectors in <p,q>."""
    out = set()
    for a in range(Q):
        for b in range(Q):
            if a == 0 and b == 0:
                continue
            w = tuple((a * p[i] + b * q[i]) % Q for i in range(4))
            out.add(normalise(w))
    return out


def build_geometry():
    """Return (points, point_index, lines, incidence) for W(3,7).

    lines: list of frozensets of point indices (each of size 8)
    incidence: list of 8-tuples of point indices, sorted
    """
    points = all_points()
    idx = {p: i for i, p in enumerate(points)}
    n = len(points)

    # perpendicular pairs
    perp_pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            if bform(points[i], points[j]) == 0:
                perp_pairs += 1

    # totally isotropic lines, obtained as spans of perpendicular pairs
    span_map = {}
    for i in range(n):
        for j in range(i + 1, n):
            if bform(points[i], points[j]) != 0:
                continue
            sp = span2(points[i], points[j])
            key = frozenset(idx[x] for x in sp)
            if key not in span_map:
                span_map[key] = (i, j)
    keys = sorted(span_map, key=lambda s: tuple(sorted(s)))
    lines = []
    incidence = []
    for k in keys:
        ordered = tuple(sorted(k))
        assert len(ordered) == Q + 1
        lines.append(k)
        incidence.append(ordered)
    return {
        "points": points,
        "index": idx,
        "lines": lines,
        "incidence": incidence,
        "perp_pairs": perp_pairs,
        "span_rep": span_map,
    }


def enumerate_all_2spaces(points):
    """All projective lines of PG(3,7) = all 2-dimensional subspaces (for cross-checks)."""
    idx = {p: i for i, p in enumerate(points)}
    spaces = set()
    n = len(points)
    for i in range(n):
        pi = points[i]
        for j in range(i + 1, n):
            pj = points[j]
            spaces.add(frozenset(idx[x] for x in span2(pi, pj)))
    return spaces
