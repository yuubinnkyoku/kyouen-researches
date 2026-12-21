"""Concrete cubic surfaces, the lines on them, and the multiplicity census.

Two surfaces are built here, because the law under test has to be checked on a
surface whose Eckardt count is not the Fermat one:

  Fermat   x0^3 + x1^3 + x2^3 + x3^3 = 0
  Clebsch  the hyperplane section sum(x_i) = 0 of sum(x_i^3) = 0 in PG(4,q),
           written in the coordinates y0..y3 by putting x4 = -(y0+y1+y2+y3);
           that gives sum y_i^3 - (sum y_i)^3.

The second one matters because its Eckardt count is 10, not 18.
"""

import itertools
from collections import Counter

import pg3


def _mono(*exps):
    return tuple(exps)


def fermat(F):
    return {_mono(3, 0, 0, 0): F.one, _mono(0, 3, 0, 0): F.one,
            _mono(0, 0, 3, 0): F.one, _mono(0, 0, 0, 3): F.one}


def clebsch(F):
    """sum y_i^3 - (sum y_i)^3, with the diagonal terms cancelling exactly.

    The diagonal coefficient is 1 - 1 = 0, so the surface is the pure cross-term
    cubic -3 sum_{i!=j} y_i^2 y_j - 6 sum_{i<j<k} y_i y_j y_k.  In characteristic
    3 both coefficients vanish, which is the classical degeneration of the
    diagonal model outside its prime.
    """
    d = {}
    one = F.one
    three = F.add(F.add(one, one), one)
    six = F.add(three, three)
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            e = [0, 0, 0, 0]
            e[i] += 2
            e[j] += 1
            key = tuple(e)
            d[key] = F.sub(d.get(key, F.zero), three)
    for tri in itertools.combinations(range(4), 3):
        e = [0, 0, 0, 0]
        for i in tri:
            e[i] += 1
        key = tuple(e)
        d[key] = F.sub(d.get(key, F.zero), six)
    return {e: c for e, c in d.items() if c != F.zero}


def evaluate(F, coeffs, pt):
    tot = F.zero
    for e, c in coeffs.items():
        m = c
        for k, x in zip(e, pt):
            for _ in range(k):
                m = F.mul(m, x)
        tot = F.add(tot, m)
    return tot


def gradient(F, coeffs, pt):
    """The four partial derivatives at pt."""
    out = []
    for c in range(4):
        tot = F.zero
        for e, cf in coeffs.items():
            if e[c] == 0:
                continue
            m = F.mul(cf, e[c])
            for k, x in enumerate(pt):
                for _ in range(e[k] - (1 if k == c else 0)):
                    m = F.mul(m, x)
            tot = F.add(tot, m)
        out.append(tot)
    return out


def surface_points(F, coeffs, pts):
    return [pt for pt in pts if evaluate(F, coeffs, pt) == F.zero]


def singular_points(F, coeffs, pts):
    """Points of the surface where all four partials vanish."""
    out = []
    for pt in surface_points(F, coeffs, pts):
        if all(g == F.zero for g in gradient(F, coeffs, pt)):
            out.append(pt)
    return out


def cube_roots_of(F, target):
    """Every r in F with r^3 = target."""
    out = []
    for r in F.elements():
        x = F.mul(F.mul(r, r), r)
        if x == target:
            out.append(r)
    return out


def fermat_lines_closed(F):
    """The 27 lines of the Fermat cubic, from x^3 + y^3 = prod (x + w^k y).

    For each of the three pairings of the four coordinates and each choice of
    cube roots rho, sigma of -1, the two equations x_i = rho x_j and
    x_k = sigma x_l cut one line.  This needs no exhaustive search, so it also
    works for q = 64.
    """
    minus_one = F.neg(F.one)
    roots = cube_roots_of(F, minus_one)
    out = []
    for (i, j), (k, l) in (
            ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
        for rho in roots:
            for sigma in roots:
                u = [F.zero] * 4
                u[i] = rho
                u[j] = F.one
                v = [F.zero] * 4
                v[k] = sigma
                v[l] = F.one
                s = set()
                for t in F.elements():
                    s.add(pg3.normalise(F, [F.add(a, F.mul(t, b))
                                            for a, b in zip(u, v)]))
                s.add(pg3.normalise(F, v))
                out.append(frozenset(s))
    return out


def lines_on(F, coeffs, lines, on_surface):
    """The lines contained in the surface, given a per-point truth table."""
    return [ln for ln in lines if all(on_surface[p] for p in ln)]


def census(F, coeffs, pts, all_lines):
    """Multiplicity census of the lines of the surface on its own points.

    m_P is the number of lines of the surface through P.  A smooth cubic surface
    carries at most three lines through a point, and this is asserted: a fourth
    would mean either a singular hit or a line set that is too large.
    """
    q = F.q
    on = {pt: evaluate(F, coeffs, pt) == F.zero for pt in pts}
    X = [pt for pt in pts if on[pt]]
    L = lines_on(F, coeffs, all_lines, on)
    mult = Counter()
    for ln in L:
        for pt in ln:
            mult[pt] += 1
    hist = Counter(mult[pt] for pt in X)
    covered = sum(1 for pt in X if mult[pt] > 0)
    pairs = 0
    for a, b in itertools.combinations(range(len(L)), 2):
        if pg3.meet(F, L[a], L[b]) is not None:
            pairs += 1
    triples = sum(v for k, v in hist.items() if k >= 3)
    if any(k >= 4 for k in hist):
        raise AssertionError("a point carries four lines: %r"
                             % [pt for pt in X if mult[pt] >= 4])
    return dict(
        q=q,
        char=F.char,
        n_points_pg=len(pts),
        n_lines_pg=len(all_lines),
        n_X=len(X),
        n_lines_on_surface=len(L),
        covered=covered,
        uncovered=len(X) - covered,
        multiplicity=dict(sorted(hist.items())),
        meeting_pairs=pairs,
        e=hist[3],
        sum_mult=sum(k * v for k, v in hist.items()),
        union_by_inclusion_exclusion=len(L) * (q + 1) - pairs + triples,
    )


def census_of_lines(F, lin):
    """Multiplicity census of a line set, using only the lines themselves.

    This is the version that works above the range where PG(3,q) can be
    enumerated: the covered points come straight from the union of the line
    point sets, so the count is not derived from any formula.
    """
    mult = Counter()
    for ln in lin:
        for pt in ln:
            mult[pt] += 1
    hist = Counter(mult.values())
    if any(k >= 4 for k in hist):
        raise AssertionError("a point carries four lines")
    pairs = 0
    for a, b in itertools.combinations(range(len(lin)), 2):
        if pg3.meet(F, lin[a], lin[b]) is not None:
            pairs += 1
    return dict(q=F.q, char=F.char, n_lines_on_surface=len(lin), covered=len(mult),
                multiplicity=dict(sorted(hist.items())), meeting_pairs=pairs,
                e=hist[3], sum_mult=sum(k * v for k, v in hist.items()))
