"""Parabola board: points (t, t^2) for integer t in [-n, n].

Four points of y = x^2 are cocircular iff t1+t2+t3+t4 == 0.
Primary predicate: sum == 0 (in t coordinates).
Independent predicate: exact integer generalized-circle determinant
det[[t^2+t^4, t, t^2, 1]] == 0 (Laplace expansion).
(Copied verbatim from research/experiments/parabola-zerosum-20261212/geom.py,
 sha256 of the repo copy is pinned in the kit MANIFEST.)
"""

import itertools


def int_det(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    total = 0
    for j in range(n):
        v = mat[0][j]
        if v == 0:
            continue
        minor = [row[:j] + row[j + 1:] for row in mat[1:]]
        total += ((-1) ** j) * v * int_det(minor)
    return total


def primary_forbidden(ts4):
    return sum(ts4) == 0


def independent_forbidden(ts4):
    rows = [[t * t + t ** 4, t, t * t, 1] for t in ts4]
    return int_det(rows) == 0


def board_points(n):
    return list(range(-n, n + 1))


def forbidden_quads(n, predicate):
    pts = board_points(n)
    idx = {t: k for k, t in enumerate(pts)}
    out = []
    for quad in itertools.combinations(pts, 4):
        if predicate(quad):
            out.append(tuple(sorted(idx[t] for t in quad)))
    return out
