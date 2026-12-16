"""Lines of PG(3,q) and rational lines on a cubic surface.

The test this supports: the number of F_q-rational lines on a smooth cubic surface must
equal the number of fixed points of the permutation that Frobenius induces on the 27
lines.  For a surface whose Frobenius trace is t = -2 the class table (K2535) forces the
cycle type 3^9, i.e. no fixed line at all, so such a surface must carry no rational line.

Enumeration is by point pairs, which is cheap at q = 4, 5 and keeps the routine free of
any assumption about the surface.  Each line must come out with exactly q+1 points; the
assertion matters because a parameterisation that misses the point at infinity silently
counts each line several times (it inflated the Fermat's 27 lines to 135 while this was
being written, which is what caught the bug).
"""

import itertools


def pg3_points(F):
    """The projective points of PG(3,q), each normalised so its first nonzero entry is 1."""
    out = set()
    for v in itertools.product(range(F.q), repeat=4):
        for x in v:
            if x:
                inv = F.inv(x)
                out.add(tuple(F.mul(y, inv) for y in v))
                break
    return sorted(out)


def _norm(F, v):
    for x in v:
        if x:
            inv = F.inv(x)
            return tuple(F.mul(y, inv) for y in v)
    raise ValueError("zero vector")


def pg3_lines(F, points=None):
    """All lines of PG(3,q), as frozensets of q+1 points."""
    pts = pg3_points(F) if points is None else points
    lines = set()
    for a, b in itertools.combinations(pts, 2):
        line = {_norm(F, tuple(F.add(a[k], F.mul(lam, b[k])) for k in range(4)))
                for lam in F.elements()}
        line.add(_norm(F, b))
        lines.add(frozenset(line))
    if not all(len(L) == F.q + 1 for L in lines):
        raise ValueError("line enumeration produced a wrong point count per line")
    return lines


def expected_line_count(q):
    """(q^2+1)(q^2+q+1): the number of lines of PG(3,q)."""
    return (q * q + 1) * (q * q + q + 1)


def rational_lines_on_cubic(F, coeffs, eval_cubic):
    """Number of F_q-rational lines contained in the cubic, plus the PG(3,q) line count."""
    pts = pg3_points(F)
    lines = pg3_lines(F, pts)
    hits = 0
    for line in lines:
        if all(eval_cubic(F, coeffs, p) == F.zero for p in line):
            hits += 1
    return hits, len(lines)
