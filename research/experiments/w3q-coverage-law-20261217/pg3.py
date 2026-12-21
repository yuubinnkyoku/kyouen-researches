"""Lines and points of PG(3,q) for any field, without enumerating pairs of points.

Lines are enumerated as the reduced row echelon forms of 2x4 matrices with
exactly two pivots.  For pivot columns i < j the first row is

    e_i + (free entries in columns > i, excluding j)

and the second is

    e_j + (free entries in columns > j),

so the number of lines is p^4 + p^3 + 2p^2 + p + 1 = (q^2+1)(q^2+q+1).  That
identity is asserted here rather than assumed: a wrong basis of enumeration
would silently lose lines and every later count would still be an integer.
"""

import itertools


def normalise(F, v):
    """The projective point represented by v, with the first nonzero entry 1."""
    for c in v:
        if c != F.zero:
            ci = F.inv(c)
            return tuple(F.mul(ci, x) for x in v)
    raise ValueError("the zero vector is not a point")


def points(F):
    """Every point of PG(3,q)."""
    q = F.q
    out = set()
    for v in itertools.product(range(q), repeat=4):
        if any(v):
            out.add(normalise(F, v))
    return sorted(out)


def _line_points(F, r1, r2):
    """The q+1 points of the line spanned by two RREF rows.

    The line is {r1 + t r2 : t in F} together with r2 itself, and r2 is not in
    that affine piece because the two rows are independent.
    """
    s = set()
    for t in F.elements():
        s.add(normalise(F, [F.add(x, F.mul(t, y)) for x, y in zip(r1, r2)]))
    s.add(normalise(F, r2))
    if len(s) != F.q + 1:
        raise AssertionError("a line of PG(3,q) has q+1 = %d points, got %d"
                             % (F.q + 1, len(s)))
    return frozenset(s)


def lines(F):
    """Every line of PG(3,q) as a frozenset of its q+1 points."""
    q = F.q
    out = []
    for i, j in itertools.combinations(range(4), 2):
        free1 = [c for c in range(i + 1, 4) if c != j]
        free2 = [c for c in range(j + 1, 4)]
        for vals1 in itertools.product(range(q), repeat=len(free1)):
            r1 = [F.zero] * 4
            r1[i] = F.one
            for c, v in zip(free1, vals1):
                r1[c] = v
            for vals2 in itertools.product(range(q), repeat=len(free2)):
                r2 = [F.zero] * 4
                r2[j] = F.one
                for c, v in zip(free2, vals2):
                    r2[c] = v
                out.append(_line_points(F, r1, r2))
    expect = (q * q + 1) * (q * q + q + 1)
    if len(out) != expect:
        raise AssertionError("PG(3,%d) has %d lines, enumerated %d"
                             % (q, expect, len(out)))
    return out


def dot(F, u, p):
    tot = F.zero
    for a, b in zip(u, p):
        tot = F.add(tot, F.mul(a, b))
    return tot


def meet(F, line_a, line_b):
    """The common point of two lines, or None.

    Lines of PG(3,q) either meet in exactly one point or are skew; this compares
    point sets, which is exact and needs no Pluecker coordinates.
    """
    a = line_a & line_b
    if not a:
        return None
    if len(a) > 1:
        raise AssertionError("two distinct lines share %d points" % len(a))
    return next(iter(a))
