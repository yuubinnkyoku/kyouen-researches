"""W(3,q) geometry for q = 7 (and odd q via the same code).

Points  : 1-dimensional subspaces of F_q^4 that are isotropic for the symplectic form
          (for an alternating form every point is isotropic, so the point set is PG(3,q),
          #points = (q+1)(q^2+1)).
Lines   : 2-dimensional subspaces U.  U is *totally isotropic* (w|U = 0) -> line of W(3,q);
          otherwise U is "polar" (non-isotropic), and then U^perp is polar too.

Everything is exact integer arithmetic over F_q.
"""

from itertools import product


def _inv(a, q):
    for b in range(1, q):
        if (a * b) % q == 1:
            return b
    raise ZeroDivisionError(a)


def omega(x, y, q):
    """Symplectic form  x0*y1 - x1*y0 + x2*y3 - x3*y2  over F_q."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def canon(v, q):
    """Normalise a nonzero vector so its first nonzero coordinate is 1."""
    for c in v:
        if c % q:
            inv = _inv(c % q, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def build(q):
    """Return (points, point_index, iso_lines, polar_lines).

    points      : list of canonical 4-tuples
    iso_lines   : list of frozensets of point indices (totally isotropic 2-spaces)
    polar_lines : list of frozensets of point indices (non-isotropic 2-spaces)
    """
    # point id = index in the *sorted* list of canonical vectors (same convention as
    # research/experiments/w37-k53-20261202/independent_audit101/geom.py, so witnesses
    # stored there can be replayed here).
    points = sorted({canon(v, q) for v in product(range(q), repeat=4) if any(v)})
    seen = {c: i for i, c in enumerate(points)}

    def line_of(p, r):
        """Point set of the line spanned by points p and r."""
        out = set()
        for a, b in product(range(q), repeat=2):
            if a == 0 and b == 0:
                continue
            v = tuple((a * p[k] + b * r[k]) % q for k in range(4))
            out.add(seen[canon(v, q)])
        return frozenset(out)

    lines = {}
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            L = line_of(points[i], points[j])
            if L not in lines:
                lines[L] = omega(points[i], points[j], q) == 0

    iso = [L for L, flag in lines.items() if flag]
    pol = [L for L, flag in lines.items() if not flag]
    return points, iso, pol


def line_through_tables(n_pts, iso_lines, pol_lines):
    """For each point: list of isotropic-line ids, list of polar-line ids."""
    iso_at = [[] for _ in range(n_pts)]
    pol_at = [[] for _ in range(n_pts)]
    for li, L in enumerate(iso_lines):
        for p in L:
            iso_at[p].append(li)
    for li, L in enumerate(pol_lines):
        for p in L:
            pol_at[p].append(li)
    return iso_at, pol_at
