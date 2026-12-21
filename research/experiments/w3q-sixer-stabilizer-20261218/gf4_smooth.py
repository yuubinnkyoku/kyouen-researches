"""Smoothness of cubic surfaces over F_4 — a field-aware linear-algebra unit-ideal test.

exact_smooth.py works over prime fields only: it does integer arithmetic mod p and the
inverse via pow(a, p-2, p).  For F_4 = F_2[w]/(w^2+w+1) the elements 0,1,2,3 form the
polynomial basis 0, 1, w, w+1 with XOR addition and the multiplication table

        0  1  2  3
    0   0  0  0  0
    1   0  1  2  3
    2   0  2  3  1
    3   0  3  1  2

which is exactly the encoding used by fields.gf(4) (checked: 2*2=3, 2*3=1, 3*3=2).

The test is the same idea as exact_smooth's "linear" engine: the chart system (the four
dehomogenised partials AND the surface equation F; in characteristic 2 Euler's identity is
sum x_i d_i F = 3F = F, so F is not redundant the way one might think but its effect is
already forced - we still add it) is the whole ring iff 1 lies in the span of
{ m * Q_i : deg m <= deg - 2 } for some deg.  Here the Gaussian elimination is over F_4.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for path in (HERE,):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import exact_smooth  # noqa: E402  (only for monomials_upto)

MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
INV = [0, 1, 3, 2]          # multiplicative inverses: 1->1, w->w+1, w+1->w
MAX_DEGREE = 8


def _normalise(form):
    return {e: c for e, c in form.items() if c % 4}


def partial_forms(form):
    """The four partial derivatives over F_4 (characteristic 2: e_i even kills the term)."""
    out = []
    for i in range(4):
        d = {}
        for e, c in form.items():
            if e[i] % 2 == 0:
                continue
            ne = list(e)
            ne[i] -= 1
            k = tuple(ne)
            v = d.get(k, 0) ^ c
            if v:
                d[k] = v
            else:
                d.pop(k, None)
        out.append(d)
    return out


def dehomogenise(form, i):
    """Set x_i = 1: drop the exponent of x_i, add coefficients over F_4 (XOR)."""
    out = {}
    for e, c in form.items():
        ne = tuple(e[j] for j in range(len(e)) if j != i)
        v = out.get(ne, 0) ^ c
        if v:
            out[ne] = v
        else:
            out.pop(ne, None)
    return out


def chart_systems(form):
    """For each chart: the four dehomogenised partials plus the dehomogenised surface."""
    parts = partial_forms(form)
    out = []
    for i in range(4):
        quads = [dehomogenise(q, i) for q in parts]
        out.append(quads + [dehomogenise(form, i)])
    return out


def _add_to_basis(basis, vec):
    """Insert a sparse vector into a GF(4) RREF basis; True iff independent."""
    v = dict(vec)
    for pc in sorted(basis):
        c = v.get(pc)
        if c:
            for k, val in basis[pc].items():
                nv = v.get(k, 0) ^ MUL[c][val]
                if nv:
                    v[k] = nv
                else:
                    v.pop(k, None)
    if not v:
        return False
    pc = min(v)
    inv = INV[v[pc]]
    v = {k: MUL[val][inv] for k, val in v.items()}
    for q in list(basis):
        b = basis[q]
        c = b.get(pc)
        if c:
            for k, val in v.items():
                nv = b.get(k, 0) ^ MUL[c][val]
                if nv:
                    b[k] = nv
                else:
                    b.pop(k, None)
    basis[pc] = v
    return True


def _has_unit_at_degree(gens, deg, nvars=3):
    """Is 1 in the span of {m * Q_i : deg m <= deg - 2} over F_4?"""
    monos = exact_smooth.monomials_upto(nvars, deg)
    index = {m: k for k, m in enumerate(monos)}
    const = (0,) * nvars
    basis = {}
    for q in gens:
        dq = max((sum(e) for e in q), default=0)
        for m in exact_smooth.monomials_upto(nvars, deg - dq):
            row = {}
            for e, c in q.items():
                ee = tuple(a + b for a, b in zip(m, e))
                if sum(ee) > deg:
                    continue
                k = index[ee]
                v = row.get(k, 0) ^ c
                if v:
                    row[k] = v
                else:
                    row.pop(k, None)
            if row:
                _add_to_basis(basis, row)
    return not _add_to_basis(basis, {index[const]: 1})


def chart_is_unit(gens, max_degree=MAX_DEGREE):
    gens = [g for g in (_normalise(g) for g in gens) if g]
    if not gens:
        return False
    nvars = max([len(e) for g in gens for e in g], default=3)
    for deg in range(2, max_degree + 1):
        if _has_unit_at_degree(gens, deg, nvars):
            return True
    return False


def is_smooth(form, max_degree=MAX_DEGREE):
    """True iff no chart system has a common zero: the surface is smooth over F_4."""
    form = _normalise(form)
    for quads in chart_systems(form):
        if not chart_is_unit(quads, max_degree=max_degree):
            return False
    return True


if __name__ == "__main__":
    import random

    import census
    import smooth_on_surface

    # Fermat x^3+y^3+z^3+w^3 over F_4 is smooth (all 27 lines are rational there)
    mono = {tuple(e): 1 for e in census.MONO if sorted(e) == [0, 0, 0, 3]}
    print("Fermat smooth over F_4:", is_smooth(mono))

    # cross-check against the F_2 judge on forms with F_2 coefficients (smoothness is
    # preserved by base change F_2 -> F_4)
    rng = random.Random(11)
    agree = 0
    n = 0
    for _ in range(20):
        cs = [rng.randrange(2) for _ in census.MONO]
        if not any(cs):
            continue
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        a = smooth_on_surface.is_smooth_on_surface(f, 2)
        b = is_smooth(f)
        n += 1
        if a == b:
            agree += 1
        else:
            print("  DISAGREE", a, b, cs)
    print("F_2 base-change agreement: %d/%d" % (agree, n))
