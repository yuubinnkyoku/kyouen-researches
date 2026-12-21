"""The two cospectral srg(40,12,2,4) boards, built from their forms."""

import itertools

import pg2


def w33(F):
    """W(3,3): points of PG(3,3), adjacent iff orthogonal for the symplectic form."""
    assert F.q == 3
    pts = _points(F, 4)
    n = len(pts)

    def beta(x, y):
        return (
            x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]
        ) % F.q

    A = [[False] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            if beta(pts[a], pts[b]) == 0:
                A[a][b] = A[b][a] = True
    return pts, A


def q43(F):
    """Q(4,3): points of the parabolic quadric in PG(4,3), adjacent iff orthogonal."""
    assert F.q == 3
    pts = _points(F, 5)
    quad = [p for p in pts if sum(c * c for c in p) % F.q == 0]
    n = len(quad)

    def beta(x, y):
        return sum(a * b for a, b in zip(x, y)) % F.q

    A = [[False] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            if beta(quad[a], quad[b]) == 0:
                A[a][b] = A[b][a] = True
    return quad, A


def _points(F, n):
    out = set()
    for vec in itertools.product(range(F.q), repeat=n):
        if all(c == 0 for c in vec):
            continue
        out.add(pg2.canonical(F, vec))
    return sorted(out)
