"""Coordinate model of the symplectic polar space W(3,7).

Points  : 1-dimensional F_7-subspaces of V = F_7^4               (400 of them)
Lines   : totally isotropic 2-dimensional subspaces of V           (400 of them)
Form    : <x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1   (mod 7), alternating.

Point representatives: first non-zero coordinate equal to 1.
A 2-space span(p,r) is totally isotropic  <=>  <p,r> = 0.
Each line carries q+1 = 8 points; each point lies on 8 lines.
"""

import itertools

Q = 7
N = 4  # dimension of V over F_7


def norm(v):
    """Canonical representative (first non-zero entry = 1) of the 1-space of v."""
    for x in v:
        x %= Q
        if x:
            inv = pow(x, Q - 2, Q)
            return tuple((y * inv) % Q for y in v)
    raise ValueError("zero vector")


def build_points():
    pts = []
    for v in itertools.product(range(Q), repeat=N):
        if any(v):
            w = norm(v)
            if w not in pts:
                pts.append(w)
    # pts has 400 elements, ordered canonically by construction
    return pts


def form(x, y):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % Q


def build_space():
    pts = build_points()
    idx = {p: i for i, p in enumerate(pts)}
    assert len(pts) == 400, len(pts)
    lines = {}          # frozenset of 8 point indices -> line id
    line_pts = []       # line id -> sorted tuple of 8 point indices
    # all pairs (i,j) with <pi,pj> = 0; group them into 2-spaces
    for i in range(400):
        pi = pts[i]
        for j in range(i + 1, 400):
            if form(pi, pts[j]) != 0:
                continue
            # the 8 points of the line span(pi,pj)
            members = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a * pi[t] + b * pts[j][t]) % Q for t in range(N))
                    members.add(idx[norm(v)])
            key = frozenset(members)
            assert len(key) == 8
            if key not in lines:
                lines[key] = len(line_pts)
                line_pts.append(tuple(sorted(key)))
    assert len(line_pts) == 400, len(line_pts)
    point_lines = [[] for _ in range(400)]
    for lid, ps in enumerate(line_pts):
        for p in ps:
            point_lines[p].append(lid)
    for p in range(400):
        point_lines[p].sort()
    assert all(len(x) == 8 for x in point_lines)
    return {
        "q": Q,
        "points": pts,                       # list of 4-tuples
        "lines": line_pts,                    # list of 8-tuples of point indices
        "point_lines": point_lines,           # point -> list of 8 line ids
    }
