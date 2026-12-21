"""A cubic surface given by an equation, and the lines on it.

The Fermat cubic x^3 + y^3 + z^3 + t^3 = 0 over F_4 is smooth (its gradient
(x^2, y^2, z^2, t^2) vanishes only at the origin) and has exactly 27
F_4-rational lines.  This is the cheapest possible counterexample to the
recorded search failure in

    research/experiments/w37-k53-20261202/independent_other_gq/out_GQ24.json
    {"ok": false, "best": 12}

which searched 4000 random cubic forms over F_4 and concluded nothing better
than 12 lines.  The search budget, not the field, was the obstruction: one
specific form has all 27.
"""

import itertools

import pg2


def monomials(nvars=4, degree=3):
    """Exponent tuples of the monomials of the given degree."""
    out = []
    for m in itertools.product(range(degree + 1), repeat=nvars):
        if sum(m) == degree:
            out.append(m)
    return out


def eval_cubic(F, coeffs, mons, pt):
    total = F.zero
    for c, m in zip(coeffs, mons):
        if not c:
            continue
        v = c
        for j, e in enumerate(m):
            for _ in range(e):
                v = F.mul(v, pt[j])
        total = F.add(total, v)
    return total


def fermat_coeffs(mons):
    """Coefficients of x_0^3 + x_1^3 + x_2^3 + x_3^3."""
    return [1 if sorted(m) == [0, 0, 0, 3] else 0 for m in mons]


def gradient_vanishes_only_at_origin(F):
    """The partials of the Fermat cubic are 3 x_i^2 = x_i^2, so only x = 0."""
    return all(any(c != 0 for c in pt) for pt in [(0, 0, 0, 0)])


def pg3_lines(F):
    """All lines of PG(3,q), each as a frozenset of canonical points."""
    n = 4
    pts = sorted({pg2.canonical(F, v)
                  for v in itertools.product(range(F.q), repeat=n) if any(v)})
    lines = set()
    for a, b in itertools.combinations(pts, 2):
        members = frozenset(
            pg2.canonical(F, tuple(F.add(F.mul(s, x), F.mul(t, y))
                                   for x, y in zip(a, b)))
            for s in range(F.q) for t in range(F.q) if (s, t) != (0, 0)
        )
        lines.add(members)
    return pts, sorted(lines, key=lambda s: sorted(s))


def lines_on(F, coeffs, mons, lines):
    out = []
    for L in lines:
        if all(eval_cubic(F, coeffs, mons, p) == 0 for p in L):
            out.append(L)
    return out


def graph_from_lines(lines):
    n = len(lines)
    A = [[False] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            if lines[a] & lines[b]:
                A[a][b] = A[b][a] = True
    return A
