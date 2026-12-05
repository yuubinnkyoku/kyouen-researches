"""W(3,q) with the point-plane (symplectic polarity) system, built from scratch.

Only what this experiment needs is built, so that a run costs seconds rather
than a minute:

  points   projective points of PG(3,q) = all points of the polar space
           W(3,q) (every point is isotropic for an alternating form)
  perp[p]  the 57 points of the plane p^perp, p itself included
  lines    the isotropic lines (spans of orthogonal pairs), q+1 per point

The symplectic form is  <x,y> = x0 y2 - x2 y0 + x1 y3 - x3 y1  (mod q).

The plane system used by the solver is, for every point p,

    sum_{x in p^perp} x_x + q * x_p = (q+1) * m .

Why this is a new lever.  For an m-ovoid S the number of S-points in the plane
p^perp is (q+1)m - q*x_p (count the q+1 isotropic lines through p; p is counted
q+1 times and every other point of the plane once).  So the equation above is
*true* for every m-ovoid; it is implied by the line system.  But as a row it
involves 57 variables with a weight q on one of them, and that aggregate is
much stronger for constraint propagation than the 8-variable line rows.  The
row is built from the symplectic polarity, which is exactly the information
K1663 proves a decision procedure must use.
"""

import itertools


def canon(v, q):
    v = [int(c) % q for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def dot(x, y, q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def points_lex(q):
    return sorted({canon(v, q) for v in itertools.product(range(q), repeat=4)} - {None})


def span_line(x, y, q):
    pts = set()
    for s in range(q):
        for t in range(q):
            if s or t:
                pts.add(canon([(s * a + t * b) % q for a, b in zip(x, y)], q))
    return frozenset(pts)


def build(q):
    pts = points_lex(q)
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    assert n == (q + 1) * (q * q + 1), (n, q, "point count")

    perp = [[j for j in range(n) if dot(pts[i], pts[j], q) == 0] for i in range(n)]

    iso = set()
    for i in range(n):
        for j in perp[i]:
            if j > i:
                iso.add(span_line(pts[i], pts[j], q))
    iso_idx = sorted((frozenset(idx[p] for p in L) for L in iso), key=sorted)

    # structural assertions (the facts the theory rests on)
    assert len(iso_idx) == (q + 1) * (q * q + 1), ("iso line count", len(iso_idx))
    for L in iso_idx:
        assert len(L) == q + 1
    through = [[] for _ in range(n)]
    for li, L in enumerate(iso_idx):
        for p in L:
            through[p].append(li)
    for p in range(n):
        assert len(perp[p]) == q * q + q + 1, ("plane size", p, len(perp[p]))
        assert len(through[p]) == q + 1, ("lines through", p)
        covered = set()
        for li in through[p]:
            s = set(iso_idx[li]) - {p}
            assert not (covered & s)
            covered |= s
        # the q+1 isotropic lines through p partition p^perp - {p}
        assert covered == set(perp[p]) - {p}, ("lines through p do not cover plane", p)

    return {
        "q": q,
        "n": n,
        "pts": pts,
        "perp": perp,
        "iso_lines": [tuple(sorted(L)) for L in iso_idx],
        "lines_through": through,
    }
