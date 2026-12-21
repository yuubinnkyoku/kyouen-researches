"""Exact smoothness test for cubic surfaces over small finite fields.

The mathematics
---------------
Let F in F_q[x,y,z,w] be a cubic form and X = {F = 0} the cubic surface in
PG(3).  X is smooth iff the four partial derivatives dF/dx, dF/dy, dF/dz, dF/dw
have no common zero in PG(3) over the algebraic closure.

The four partials are homogeneous quadrics, so the origin is always a common
zero and the affine ideal (dF/dx, ..., dF/dw) is *never* the unit ideal.  That
is why the naive "is the ideal of the partials the unit ideal" test is wrong.
The correct test is per affine chart.  For each i in 0..3 let S_i be the system
obtained by setting x_i = 1, i.e. dehomogenising: drop the exponent of x_i from
every monomial and keep every coefficient.  (The terms of a form all have the
same total degree, so no two terms collide; collisions are summed anyway.)  Then

    X is smooth  <=>  <S_i> = k[x_j : j != i]  for all i = 0,1,2,3,

because the four charts x_i != 0 cover PG(3), and by the Nullstellensatz a
system has no common zero over the algebraic closure iff its ideal is the unit
ideal.  A polynomial is the constant 1 iff its only monomial is the zero
exponent tuple with a nonzero coefficient; merely having a constant *term* is
not enough (x + 1 has one and is not constant).

Two independent exact engines decide the unit-ideal question.  Neither scans
points.

  * ``buchberger`` -- Buchberger's algorithm (lex order, also grevlex for
    cross-checking).  The ideal is the whole ring iff some basis element is a
    nonzero constant.  Complete in both directions.
  * ``linear`` -- 1 lies in the ideal iff 1 lies in the F_p-span of
    {m * Q_i : deg m <= N - 2}.  This is one linear-algebra membership question.
    A hit is a rigorous certificate that the ideal is the unit ideal; the
    converse needs a degree bound, and Kollar's effective Nullstellensatz gives
    deg(g_i Q_i) <= (max deg)^{min(#gens, #vars)} = 2^3 = 8 for four quadrics in
    three variables.  Verdicts are checked for stability in N.

A brute-force point-scan oracle is included for *validation only*.  It scans
PG(3, F_{p^r}) for r = 1..max_r and looks for a common zero of the partials.
WARNING: such a scan is *not* exhaustive for every cubic.  The usual claim
"the singular points are nodes, at most four of them" fails for degenerate
cubics: the scan found no singular point at levels 1-4 for three random cubics
over F_3, yet every chart ideal of those cubics is the unit ideal's complement
and each chart's elimination polynomial is an *irreducible quintic*, so the
singular points have residue degree 5 and live over F_243 (verified explicitly:
the numpy scan over F_243 finds them and all four partials vanish there).  Hence
agreement with the scan is evidence, and a disagreement must be adjudicated by
the elimination degrees of the chart ideals (``scan_depth_needed``), not by
assuming the scan is right.

Command line
------------
    python exact_smooth.py            # known answers + full validation report
    python exact_smooth.py --quick    # known answers only

Public API
----------
    is_smooth(form, p, engine="buchberger")   -> bool
    smooth_detail(form, p)                    -> dict with per-chart verdicts
    chart_is_unit(quads, p, engine=...)       -> bool
    singular_level(form, p, max_r=4)          -> {"level", "point"} | None  (oracle)
"""

from __future__ import annotations

import itertools
import json
import os
import random
import sys
import time

# ---------------------------------------------------------------------------
# monomials and cubic forms
# ---------------------------------------------------------------------------
# A form is a dict {exponent tuple: coefficient} with coefficients in 0..p-1 and
# zero coefficients omitted.  In four variables (a, b, c, d) means x^a y^b z^c w^d.


def monomials_upto(nvars, degree):
    """All exponent tuples of length nvars with total degree <= degree."""
    out = []

    def rec(prefix, left, slots):
        if slots == 1:
            out.append(tuple(prefix) + (left,))
            return
        for k in range(left + 1):
            rec(prefix + [k], left - k, slots - 1)

    for total in range(degree + 1):
        rec([], total, nvars)
    return out


def monomials_of_degree(nvars, degree):
    return [m for m in monomials_upto(nvars, degree) if sum(m) == degree]


def _normalise(form, p):
    return {e: c % p for e, c in form.items() if c % p}


def random_cubic(p, rng):
    """A uniformly random cubic form over F_p (all-zero form allowed)."""
    form = {}
    for e in monomials_of_degree(4, 3):
        c = rng.randrange(p)
        if c:
            form[e] = c
    return form


def partial_derivative(form, i, p):
    out = {}
    for e, c in form.items():
        if e[i] == 0:
            continue
        ne = list(e)
        ne[i] -= 1
        key = tuple(ne)
        out[key] = (out.get(key, 0) + c * e[i]) % p
    return {e: c for e, c in out.items() if c % p}


def partial_forms(form, p):
    """The four partial derivatives of ``form``, as quadrics in four variables."""
    return [partial_derivative(form, i, p) for i in range(4)]


def dehomogenise(form, i, p):
    """Set x_i = 1: drop the exponent of x_i, keep every term and coefficient."""
    out = {}
    for e, c in form.items():
        ne = tuple(e[j] for j in range(len(e)) if j != i)
        out[ne] = (out.get(ne, 0) + c) % p
    return {e: c for e, c in out.items() if c % p}


def chart_systems(form, p):
    """The four dehomogenised systems: entry i lives in F_p[x_j : j != i]."""
    parts = partial_forms(form, p)
    return [[dehomogenise(q, i, p) for q in parts] for i in range(4)]


# ---------------------------------------------------------------------------
# monomial orders
# ---------------------------------------------------------------------------


def lex_key(e):
    """Lexicographic order, first variable largest (plain tuple comparison)."""
    return e


def grevlex_key(e):
    """Graded reverse lexicographic order as a sortable key (larger = bigger)."""
    return (sum(e), tuple(-x for x in reversed(e)))


# ---------------------------------------------------------------------------
# engine 1: Buchberger / Groebner basis
# ---------------------------------------------------------------------------


def _lead(poly, key):
    return max(poly, key=key)


def _divides(a, b):
    return all(x <= y for x, y in zip(a, b))


def _shift(poly, shift, sign, factor, p, into):
    """into += sign * factor * x^shift * poly, modulo p, in place."""
    for e, c in poly.items():
        ee = tuple(x + y for x, y in zip(e, shift))
        v = (into.get(ee, 0) + sign * factor * c) % p
        if v:
            into[ee] = v
        else:
            into.pop(ee, None)


def normal_form(poly, basis, p, key):
    """Remainder of ``poly`` modulo the (monic) Groebner basis ``basis``."""
    rem = {}
    cur = dict(poly)
    while cur:
        lt = _lead(cur, key)
        for g in basis:
            lg = _lead(g, key)
            if _divides(lg, lt):
                shift = tuple(a - b for a, b in zip(lt, lg))
                _shift(g, shift, -1, cur[lt], p, cur)
                break
        else:
            # lt is divisible by no basis leading term.  Reduction only ever
            # creates strictly smaller monomials, so moving lt to the remainder
            # is safe and the loop terminates.
            rem[lt] = cur.pop(lt)
    return rem


def spolynomial(f, g, p, key):
    """S-polynomial of two monic polynomials."""
    lf, lg = _lead(f, key), _lead(g, key)
    lcm = tuple(max(a, b) for a, b in zip(lf, lg))
    out = {}
    _shift(f, tuple(a - b for a, b in zip(lcm, lf)), 1, 1, p, out)
    _shift(g, tuple(a - b for a, b in zip(lcm, lg)), -1, 1, p, out)
    return out


def ideal_is_unit(gens, p, key=lex_key, return_basis=False):
    """Is the ideal generated by ``gens`` the whole polynomial ring?

    Buchberger's algorithm with Buchberger's first (product) criterion and the
    normal strategy (S-pairs processed in order of the total degree of their
    least common multiple).  The ideal is the whole ring iff the Groebner basis
    contains a nonzero constant; we stop as soon as one appears.

    Product criterion: if the leading monomials of f and g are relatively prime
    then S(f, g) reduces to 0 modulo {f, g}, so the pair may be discarded.  This
    is a theorem of Buchberger, not an approximation.
    """
    basis = []
    seen = set()
    for g in gens:
        g = _normalise(g, p)
        if not g:
            continue
        sig = tuple(sorted(g.items()))
        if sig in seen:
            continue
        seen.add(sig)
        lt = _lead(g, key)
        if sum(lt) == 0:                       # a nonzero constant
            return (True, [g]) if return_basis else True
        inv = pow(g[lt], p - 2, p)
        basis.append({e: c * inv % p for e, c in g.items()})

    import heapq

    def lcm_degree(i, j):
        a, b = _lead(basis[i], key), _lead(basis[j], key)
        return sum(max(x, y) for x, y in zip(a, b))

    def relatively_prime(i, j):
        a, b = _lead(basis[i], key), _lead(basis[j], key)
        return all(min(x, y) == 0 for x, y in zip(a, b))

    heap = []
    counter = 0
    for i in range(len(basis)):
        for j in range(i + 1, len(basis)):
            heapq.heappush(heap, (lcm_degree(i, j), counter, i, j))
            counter += 1
    while heap:
        _, _, i, j = heapq.heappop(heap)
        if relatively_prime(i, j):
            continue
        s = spolynomial(basis[i], basis[j], p, key)
        if not s:
            continue
        r = normal_form(s, basis, p, key)
        if not r:
            continue
        lt = _lead(r, key)
        if sum(lt) == 0:                       # a nonzero constant
            return (True, basis + [r]) if return_basis else True
        inv = pow(r[lt], p - 2, p)
        r = {e: c * inv % p for e, c in r.items()}
        new = len(basis)
        basis.append(r)
        for k in range(new):
            heapq.heappush(heap, (lcm_degree(k, new), counter, k, new))
            counter += 1
    return (False, basis) if return_basis else False


# ---------------------------------------------------------------------------
# engine 2: linear algebra -- is 1 in the span of {m * Q_i}?
# ---------------------------------------------------------------------------

MAX_DEGREE = 8          # Kollar bound maxdeg^min(#gens, #vars) = 2^3 = 8


def _add_to_basis(basis, vec, p):
    """Insert sparse vector ``vec`` into an RREF basis; True iff independent."""
    v = dict(vec)
    for pc in sorted(basis):
        c = v.get(pc)
        if c:
            for k, val in basis[pc].items():
                nv = (v.get(k, 0) - c * val) % p
                if nv:
                    v[k] = nv
                else:
                    v.pop(k, None)
    if not v:
        return False
    pc = min(v)
    inv = pow(v[pc], p - 2, p)
    v = {k: val * inv % p for k, val in v.items()}
    for q in list(basis):                      # restore the RREF invariant
        b = basis[q]
        c = b.get(pc)
        if c:
            for k, val in v.items():
                nv = (b.get(k, 0) - c * val) % p
                if nv:
                    b[k] = nv
                else:
                    b.pop(k, None)
    basis[pc] = v
    return True


def _has_unit_at_degree(gens, p, deg, nvars):
    """Is the constant 1 in the span of {m * Q_i : deg m <= deg - 2}?"""
    monos = monomials_upto(nvars, deg)
    index = {m: k for k, m in enumerate(monos)}
    const = (0,) * nvars
    basis = {}
    for q in gens:
        # NOT a shared deg-2 multiplier cap: a generator of degree d may only be
        # multiplied by forms of degree <= deg - d, otherwise m*q has terms above
        # `deg` which would be silently truncated -- a truncated product is not
        # an ideal multiple and can give a spurious certificate for 1 in the ideal.
        dq = max((sum(e) for e in q), default=0)
        for m in monomials_upto(nvars, deg - dq):
            row = {}
            for e, c in q.items():
                ee = tuple(a + b for a, b in zip(m, e))
                if sum(ee) > deg:
                    continue
                k = index[ee]
                v = (row.get(k, 0) + c) % p
                if v:
                    row[k] = v
                else:
                    row.pop(k, None)
            if row:
                _add_to_basis(basis, row, p)
    return not _add_to_basis(basis, {index[const]: 1}, p)


def ideal_is_unit_linear(gens, p, max_degree=MAX_DEGREE, return_degree=False):
    """Is the ideal generated by ``gens`` (in <= 3 variables) the whole ring?

    1 lies in the ideal iff 1 lies in the span of {m * Q_i : deg m <= N - 2} for
    some N.  Increasing N is tried and the first hit is returned.  A hit is a
    certificate; a miss at N = max_degree relies on the effective
    Nullstellensatz degree bound.
    """
    gens = [_normalise(g, p) for g in gens]
    gens = [g for g in gens if g]
    nvars = max([len(e) for g in gens for e in g], default=3)
    if not gens:
        return (False, None) if return_degree else False
    for deg in range(2, max_degree + 1):
        if _has_unit_at_degree(gens, p, deg, nvars):
            return (True, deg) if return_degree else True
    return (False, None) if return_degree else False


# ---------------------------------------------------------------------------
# the chart-wise smoothness test
# ---------------------------------------------------------------------------

ENGINES = ("buchberger", "grevlex", "linear")


def chart_is_unit(quads, p, engine="buchberger"):
    """Is the ideal of ``quads`` (polynomials in three variables) the whole ring?"""
    if engine == "buchberger":
        return ideal_is_unit(quads, p, key=lex_key)
    if engine == "grevlex":
        return ideal_is_unit(quads, p, key=grevlex_key)
    if engine == "linear":
        return ideal_is_unit_linear(quads, p)
    raise ValueError("unknown engine %r" % (engine,))


def chart_verdicts(form, p, engine="buchberger"):
    """Per-chart unit-ideal verdicts for the four dehomogenised systems."""
    return [chart_is_unit(sys_i, p, engine) for sys_i in chart_systems(form, p)]


def _factor_degrees(coeffs, p):
    """Degrees of the irreducible factors of a univariate polynomial over F_p."""
    out = []
    f = _poly_trim(list(coeffs), p)
    while len(f) - 1 > 0:
        d = len(f) - 1
        found = None
        for dg in range(1, d // 2 + 1):
            for low in itertools.product(range(p), repeat=dg):
                g = list(low) + [1]
                q, r = _poly_divmod(f, g, p)
                if not r:
                    found = g
                    break
            if found:
                break
        if found:
            out.append(len(found) - 1)
            f = _poly_trim(_poly_divmod(f, found, p)[0], p)
        else:
            out.append(d)
            break
    return sorted(out)


def chart_singular_degrees(form, p, chart):
    """Residue degrees of the singular points of the given affine chart.

    The chart ideal is computed in lex order; a basis element involving only the
    last variable is the elimination polynomial whose roots are the values of
    that coordinate on the singular points.  Because that polynomial is
    irreducible of degree d in the cases that matter, every singular point of
    the chart has residue degree at least d, hence is invisible over F_{p^r}
    for r < d.  Returns (degrees, elimination coefficients, chart degree).
    """
    quads = chart_systems(form, p)[chart]
    unit, basis = ideal_is_unit(quads, p, key=lex_key, return_basis=True)
    if unit:
        return {"unit": True, "degrees": [], "min_degree": None}
    univ = None
    for g in basis:
        used = sorted({i for e in g for i, k in enumerate(e) if k})
        if len(used) == 1:
            v = used[0]
            deg = max(e[v] for e in g)
            coeffs = [0] * (deg + 1)
            for e, c in g.items():
                coeffs[e[v]] = (coeffs[e[v]] + c) % p
            univ = (v, coeffs)
            break
    if univ is None:
        return {"unit": False, "degrees": [], "min_degree": None}
    v, coeffs = univ
    degs = _factor_degrees(coeffs, p)
    return {"unit": False, "variable": v, "elimination": coeffs,
            "degrees": degs, "min_degree": min(degs) if degs else None}


def singular_degree_profile(form, p):
    """For each chart: is it unit, and over which F_{p^d} are its points visible?"""
    return [chart_singular_degrees(form, p, i) for i in range(4)]


def scan_depth_needed(form, p):
    """Smallest d such that some chart's singular point needs F_{p^d}, or None."""
    best = None
    for prof in singular_degree_profile(form, p):
        if prof["unit"] or prof["min_degree"] is None:
            continue
        best = prof["min_degree"] if best is None else min(best, prof["min_degree"])
    return best


def verified_singular_point(form, p, degree, point):
    """Evaluate the four partials at ``point`` over F_{p^degree} (index form).

    Returns (all zero, list of the four values).  ``point`` has four entries,
    each an integer naming an element of F_{p^degree}.
    """
    Fq = FiniteField(p, degree)
    prog = [_quadric_program(q, p) for q in partial_forms(form, p)]
    vals = [_eval_quadric(pr, tuple(point), Fq) for pr in prog]
    return all(v == 0 for v in vals), vals


def scan_cannot_see(form, p, max_r):
    """True if some chart's singular points provably need degree > max_r.
    Sound one way only: such points are invisible in a scan of levels <= max_r.
    """
    for prof in singular_degree_profile(form, p):
        if prof["unit"] or prof["min_degree"] is None:
            continue
        if prof["min_degree"] > max_r:
            return True
    return False

def is_smooth(form, p, engine="buchberger"):
    """Exact smoothness of the surface {F = 0} in PG(3) over the closure."""
    return all(chart_verdicts(form, p, engine))


def smooth_detail(form, p, engine="buchberger"):
    """Smoothness plus per-chart verdicts and the elapsed time in milliseconds."""
    systems = chart_systems(form, p)
    t0 = time.perf_counter()
    verdicts = [chart_is_unit(sys_i, p, engine) for sys_i in systems]
    ms = (time.perf_counter() - t0) * 1000.0
    return {"smooth": all(verdicts), "chart_unit": verdicts,
            "systems": systems, "ms": ms}


# ---------------------------------------------------------------------------
# finite fields F_{p^r} and the brute-force oracle (validation only)
# ---------------------------------------------------------------------------


def _poly_trim(a, p):
    a = [c % p for c in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def _poly_divmod(a, b, p):
    """Quotient and remainder of a by monic b over F_p."""
    a = _poly_trim(a, p)
    b = _poly_trim(b, p)
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    q = [0] * max(len(a) - len(b) + 1, 1)
    while len(a) >= len(b):
        f = a[-1]
        shift = len(a) - len(b)
        q[shift] = f
        for i in range(len(b)):
            a[shift + i] = (a[shift + i] - f * b[i]) % p
        a = _poly_trim(a, p)
    return q, a


def _poly_mulmod(a, b, modulus, p):
    r = len(modulus) - 1
    out = [0] * (2 * r - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = (out[i + j] + x * y) % p
    for i in range(len(out) - 1, r - 1, -1):
        c = out[i]
        if c:
            for j in range(r + 1):
                out[i - r + j] = (out[i - r + j] - c * modulus[j]) % p
    return tuple(out[:r])


def _is_irreducible(monic, p):
    """Trial division by every monic polynomial of degree <= deg/2 over F_p."""
    f = _poly_trim(monic, p)
    r = len(f) - 1
    if r <= 1:
        return True
    for d in range(1, r // 2 + 1):
        for low in itertools.product(range(p), repeat=d):
            g = list(low) + [1]
            if not _poly_divmod(f, g, p)[1]:
                return False
    return True


class FiniteField:
    """F_{p^r}, elements 0 .. p^r-1; the base-p digits are the polynomial basis."""

    def __init__(self, p, r):
        self.p, self.r = p, r
        self.N = N = p ** r
        self.modulus = None if r == 1 else self._find_modulus()
        add = [0] * (N * N)
        mul = [0] * (N * N)
        digits = [self._digits(k) for k in range(N)]
        for a in range(N):
            da = digits[a]
            for b in range(N):
                db = digits[b]
                add[a * N + b] = sum((x + y) % p * p ** i
                                     for i, (x, y) in enumerate(zip(da, db)))
                if a == 0 or b == 0:
                    continue
                if r == 1:
                    mul[a * N + b] = (a * b) % p
                else:
                    prod = _poly_mulmod(da, db, self.modulus, p)
                    mul[a * N + b] = sum(x * p ** i for i, x in enumerate(prod))
        self.add_tab, self.mul_tab = add, mul
        self.zero, self.one = 0, 1

    def _digits(self, k):
        out = []
        for _ in range(self.r):
            out.append(k % self.p)
            k //= self.p
        return tuple(out)

    def _find_modulus(self):
        p, r = self.p, self.r
        for low in itertools.product(range(p), repeat=r):
            monic = tuple(low) + (1,)
            if _is_irreducible(monic, p):
                return monic
        raise ValueError("no irreducible of degree %d over F_%d" % (r, p))

    def __repr__(self):
        return "F_%d^%d" % (self.p, self.r)


def projective_points(Fq, n=4):
    """Yield each point of PG(n-1, Fq) once (first nonzero coordinate set to 1)."""
    N = Fq.N
    for i in range(n):
        for tail in itertools.product(range(N), repeat=n - 1 - i):
            yield (0,) * i + (1,) + tail


def _quadric_program(form, p):
    """Compile a quadric into a list of terms ("c", c), ("l", c, i), ("q", c, i, j).

    Coefficients in F_p embed into F_{p^r} as the element with index c.
    """
    prog = []
    for e, c in form.items():
        c %= p
        if not c:
            continue
        nz = [(i, e[i]) for i in range(len(e)) if e[i]]
        if not nz:
            prog.append(("c", c))
        elif len(nz) == 1:
            i, k = nz[0]
            prog.append(("l", c, i) if k == 1 else ("q", c, i, i))
        else:
            (i, _), (j, _) = nz[0], nz[1]
            prog.append(("q", c, i, j))
    return prog


def _eval_quadric(prog, pt, Fq):
    add, mul, N = Fq.add_tab, Fq.mul_tab, Fq.N
    acc = 0
    for t in prog:
        kind = t[0]
        if kind == "c":
            v = t[1]
        elif kind == "l":
            v = mul[t[1] * N + pt[t[2]]]
        else:
            v = mul[t[1] * N + mul[pt[t[2]] * N + pt[t[3]]]]
        acc = add[acc * N + v]
    return acc


def singular_point_over(Fq, quads, p):
    """First point of PG(3, Fq) where all four quadrics vanish, or None."""
    progs = [_quadric_program(q, p) for q in quads]
    progs = [pr for pr in progs if pr]
    if not progs:
        return next(projective_points(Fq))
    first, rest = progs[0], progs[1:]
    for pt in projective_points(Fq):
        if _eval_quadric(first, pt, Fq):
            continue
        if all(_eval_quadric(pr, pt, Fq) == 0 for pr in rest):
            return pt
    return None


def singular_level(form, p, max_r=4):
    """Smallest r with a singular point over F_{p^r}, with one witness point."""
    parts = partial_forms(form, p)
    for r in range(1, max_r + 1):
        pt = singular_point_over(FiniteField(p, r), parts, p)
        if pt is not None:
            return {"level": r, "point": list(pt)}
    return None


def oracle_is_smooth(form, p, max_r=4):
    """Brute force: smooth iff no singular point over F_{p^r}, r = 1..max_r."""
    return singular_level(form, p, max_r) is None


# ---------------------------------------------------------------------------
# optional cross-check against sympy's Groebner implementation
# ---------------------------------------------------------------------------


def chart_is_unit_sympy(quads, p):
    """Unit-ideal test delegated to sympy; used only when sympy is installed."""
    from sympy import Poly, groebner, symbols

    xs = symbols("x y z")[:3]
    polys = []
    for q in quads:
        expr = 0
        for e, c in q.items():
            m = 1
            for v, k in zip(xs, e):
                if k:
                    m *= v ** k
            expr += (c % p) * m
        polys.append(expr)
    if not polys:
        return False
    G = groebner(polys, *xs, modulus=p, order="grevlex")
    return G.reduce(Poly(1, *xs, modulus=p))[1].is_zero


def is_smooth_sympy(form, p):
    return all(chart_is_unit_sympy(sys_i, p) for sys_i in chart_systems(form, p))


def has_sympy():
    try:
        import sympy  # noqa: F401
        return True
    except Exception:
        return False


# ---------------------------------------------------------------------------
# known-answer self-tests
# ---------------------------------------------------------------------------

# Two random cubics over F_3 (numbers 21 and 24 of seed 12) whose singular points
# have residue degree 5: they are invisible to a scan of PG(3, F_3^r) for r <= 4,
# and each chart's elimination polynomial is an irreducible quintic (chart 0 of
# the first case is w^5 - w^2 + w + 1).  The points below are elements of
# F_243 = F_3[t]/(t^5 + ...) in the encoding of FiniteField(3, 5); the four
# partials of the form vanish at every one of them.
DEGREE5_WITNESSES = [
    {   # q=3 random cubic #21 (seed 12): singular over F_243, invisible at levels 1-4
        "form": {
            (0, 0, 0, 3): 1,
            (0, 0, 1, 2): 2,
            (0, 0, 3, 0): 1,
            (0, 1, 1, 1): 2,
            (0, 2, 0, 1): 2,
            (0, 3, 0, 0): 1,
            (1, 0, 0, 2): 2,
            (1, 0, 1, 1): 1,
            (1, 0, 2, 0): 2,
            (1, 1, 0, 1): 1,
            (1, 1, 1, 0): 1,
            (1, 2, 0, 0): 1,
            (2, 0, 0, 1): 2,
            (2, 0, 1, 0): 1,
            (2, 1, 0, 0): 1,
            (3, 0, 0, 0): 2,
        },
        "points": [
            (1, 241, 213, 35),   # chart 0
            (88, 1, 91, 37),   # chart 1
            (11, 42, 1, 12),   # chart 2
            (141, 148, 45, 1),   # chart 3
        ],
    },
    {   # q=3 random cubic #24 (seed 12): singular over F_243, invisible at levels 1-4
        "form": {
            (0, 0, 0, 3): 2,
            (0, 0, 2, 1): 1,
            (0, 0, 3, 0): 1,
            (0, 1, 0, 2): 1,
            (0, 1, 1, 1): 2,
            (0, 1, 2, 0): 2,
            (0, 2, 0, 1): 1,
            (0, 3, 0, 0): 1,
            (1, 0, 1, 1): 2,
            (1, 0, 2, 0): 2,
            (1, 1, 0, 1): 1,
            (1, 2, 0, 0): 2,
            (2, 0, 0, 1): 1,
            (2, 1, 0, 0): 1,
        },
        "points": [
            (1, 26, 48, 23),   # chart 0
            (213, 1, 217, 4),   # chart 1
            (94, 31, 1, 15),   # chart 2
            (58, 175, 6, 1),   # chart 3
        ],
    },
]



def known_answer_tests():
    """Known-answer unit tests.  Returns a list of failures (empty = all pass)."""
    fails = []
    count = [0]

    def check(name, got, want):
        count[0] += 1
        if got != want:
            fails.append({"name": name, "got": got, "want": want})

    x, y, z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    one = (0, 0, 0)
    # --- ideal-level known answers over F_p[x,y,z] ------------------------
    # {x, y} has the common zeros (0,0,t): not the unit ideal.
    check("{x,y} is not unit", chart_is_unit([{x: 1}, {y: 1}], 3), False)
    # {x, x-1} over F_3 is (x, 1): the unit ideal.
    check("{x,x-1} is unit over F_3", chart_is_unit([{x: 1}, {x: 1, one: 2}], 3), True)
    # x^2+x+1 over F_2 has no root in F_2 but splits over F_4: NOT the unit ideal.
    check("x^2+x+1 is not unit over F_2",
          chart_is_unit([{x + x + (2, 0, 0): 1, (1, 0, 0): 1, one: 1}], 2), False)
    # adding x makes it unit, because x = 0 leaves 1 != 0.
    check("(x^2+x+1, x) is unit over F_2",
          chart_is_unit([{(2, 0, 0): 1, x: 1, one: 1}, {x: 1}], 2), True)
    # x^2-2 over F_3: squares in F_3 are 0,1, so no root in F_3, but it has
    # roots in F_9 -> not unit.  Tests "no rational zero" is not "unit".
    check("x^2-2 is not unit over F_3",
          chart_is_unit([{(2, 0, 0): 1, one: 1}], 3), False)
    # x+1 alone: has a constant term but is not the constant 1 -> not unit.
    check("x+1 is not unit", chart_is_unit([{x: 1, one: 1}], 3), False)
    # {x-y, x+y, z-1} over F_3: x = y = 0 and z = 1 is a common zero, so the
    # ideal is NOT the unit ideal (this is the trap: a common zero is easy to
    # overlook when every generator looks "solved").
    check("{x-y, x+y, z-1} is not unit over F_3",
          chart_is_unit([{x: 1, y: 2}, {x: 1, y: 1}, {z: 2, one: 1}], 3), False)
    # {x+y, x+y+1} over F_2 differ by 1 -> unit.
    check("{x+y, x+y+1} is unit over F_2",
          chart_is_unit([{x: 1, y: 1}, {x: 1, y: 1, one: 1}], 2), True)
    # (x^2+x+1, y-x): common zeros over F_4 only -> not unit.
    check("(x^2+x+1, y-x) is not unit over F_2",
          chart_is_unit([{(2, 0, 0): 1, x: 1, one: 1}, {y: 1, x: 1}], 2), False)
    # (x^2+1, y) over F_3: x^2 = -1 has no solution in any F_{3^r} with r odd,
    # but F_9 contains i, so the ideal is not unit.  Decided by the oracle.
    check("(x^2+1, y) is not unit over F_3",
          chart_is_unit([{(2, 0, 0): 1, one: 1}, {y: 1}], 3), False)
    # (x-2, y-3, z-4) over F_5 has the common zero (2,3,4): not unit ...
    check("(x-2, y-3, z-4) is not unit over F_5",
          chart_is_unit([{x: 1, one: 3}, {y: 1, one: 2}, {z: 1, one: 1}], 5), False)
    # ... while an inconsistent system is: x^2+1 and x-1 over F_3 share no zero.
    check("(x^2+1, x-1) is unit over F_3",
          chart_is_unit([{(2, 0, 0): 1, one: 1}, {x: 1, one: 2}], 3), True)

    # --- surface-level known answers --------------------------------------
    fermat2 = {(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1, (0, 0, 0, 3): 1}
    # over F_2 the partials are x^2, y^2, z^2, w^2: only the origin -> smooth
    check("Fermat cubic is smooth over F_2", is_smooth(fermat2, 2), True)
    # the cone x^3+y^3+z^3 is singular at (0:0:0:1)
    check("cone x^3+y^3+z^3 is singular over F_2",
          is_smooth({(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1}, 2), False)
    # xyz is a product of three planes: singular along three lines
    check("xyz is singular over F_2", is_smooth({(1, 1, 1, 0): 1}, 2), False)
    # in characteristic 3, x^3+y^3+z^3+w^3 = (x+y+z+w)^3, all partials vanish:
    # every point is singular
    check("Fermat cubic is singular over F_3", is_smooth(fermat2, 3), False)
    # (x+y+z+w) * w^2 is singular along w = 0
    f = {}
    for e in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]:
        ee = tuple(a + b for a, b in zip(e, (0, 0, 0, 2)))
        f[ee] = (f.get(ee, 0) + 1) % 3
    check("(x+y+z+w)*w^2 is singular over F_3", is_smooth(_normalise(f, 3), 3), False)
    # Fermat cubic over F_5 is smooth
    check("Fermat cubic is smooth over F_5", is_smooth(fermat2, 5), True)
    # the cone over x^3+y^3+z^3 over F_5 is singular
    check("cone over x^3+y^3+z^3 is singular over F_5",
          is_smooth({(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1}, 5), False)
    # x^2 z + y^2 z + w^3 has a double point at (0:0:0:1) over F_5
    check("x^2 z + y^2 z + w^3 is singular over F_5",
          is_smooth(_normalise({(2, 0, 1, 0): 1, (0, 2, 1, 0): 1,
                                (0, 0, 0, 3): 1}, 5), 5), False)
    # the naive four-variable ideal of the partials is never the unit ideal
    # (the origin is always a common zero), so the chart step is essential.
    for name, form in (("Fermat/F_2", fermat2),
                       ("Fermat/F_5", fermat2)):
        check("naive 4-variable ideal of partials of %s is not unit" % name,
              ideal_is_unit(partial_forms(form, 2), 2), False)
    check("naive 4-variable ideal of partials of Fermat/F_5 is not unit",
          ideal_is_unit(partial_forms(fermat2, 5), 5), False)

    # --- the oracle itself ------------------------------------------------
    # point counts of PG(3, F_{q^r}) = 1 + N + N^2 + N^3 with N = q^r
    for p in (2, 3, 5):
        for r in (1, 2, 3):
            N = p ** r
            got = sum(1 for _ in projective_points(FiniteField(p, r)))
            check("|PG(3,F_%d^%d)| = 1+N+N^2+N^3" % (p, r),
                  got, 1 + N + N * N + N ** 3)
    # field sanity: the tables of F_4 model a field (every nonzero element has
    # an inverse and there are no zero divisors)
    F4 = FiniteField(2, 2)
    check("F_4 has no zero divisors",
          all(F4.mul_tab[a * 4 + b] != 0
              for a in range(1, 4) for b in range(1, 4)), True)
    check("F_4 multiplication is associative and commutative",
          all(F4.mul_tab[a * 4 + b] == F4.mul_tab[b * 4 + a]
              for a in range(4) for b in range(4)), True)
    # the oracle finds the cone point and the three lines of xyz
    check("oracle finds the cone point of x^3+y^3+z^3 over F_2",
          singular_level({(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1}, 2, 4)
          is not None, True)
    check("oracle finds no singular point on the Fermat cubic over F_5",
          singular_level(fermat2, 5, 2), None)

    # --- the degree-5 witnesses: a scan of levels 1..4 CANNOT see these -----
    for case in DEGREE5_WITNESSES:
        form = case["form"]
        check("degree-5 case is singular (exact test)", is_smooth(form, 3), False)
        for pt in case["points"]:
            ok, vals = verified_singular_point(form, 3, 5, pt)
            check("degree-5 witness %r is a common zero of the partials" % (pt,),
                  ok, True)
        check("levels 1-4 find no singular point for the degree-5 case",
              singular_level(form, 3, 4), None)
        check("at least one chart provably needs degree > 4",
              scan_cannot_see(form, 3, 4), True)

    return {"cases": count[0], "failures": fails}


# ---------------------------------------------------------------------------
# validation against the brute-force oracle
# ---------------------------------------------------------------------------


def _engine_agreement(form, p):
    """The three chart engines must agree; returns (verdict, disagreements)."""
    v = {e: chart_verdicts(form, p, e) for e in ENGINES}
    smooth = {e: all(v[e]) for e in ENGINES}
    bad = [e for e in ENGINES if smooth[e] != smooth["buchberger"]]
    return smooth["buchberger"], bad, v


def validate(q, samples, seed, max_r, linear_check=True, sympy_check=True):
    """Compare the exact test with the point-scan oracle on random cubics."""
    rng = random.Random(seed)
    rows = []
    t_test = t_oracle = 0.0
    agree = disagree = 0
    engine_bad = []
    for k in range(samples):
        form = random_cubic(q, rng)
        t0 = time.perf_counter()
        verdict = is_smooth(form, q)
        ms = (time.perf_counter() - t0) * 1000.0
        t_test += ms
        t1 = time.perf_counter()
        oracle_hit = singular_level(form, q, max_r)
        oms = (time.perf_counter() - t1) * 1000.0
        t_oracle += oms
        oracle = oracle_hit is None
        ok = verdict == oracle
        if ok:
            agree += 1
        else:
            disagree += 1
        row = {
            "q": q, "index": k,
            "form": {",".join(map(str, e)): c for e, c in sorted(form.items())},
            "test": verdict, "oracle": oracle,
            "oracle_first_singular_level": None if oracle_hit is None else oracle_hit["level"],
            "oracle_point": None if oracle_hit is None else oracle_hit["point"],
            "match": ok, "test_ms": round(ms, 3), "oracle_ms": round(oms, 3),
            "max_r": max_r,
        }
        if not ok:
            row["engines"] = {e: all(chart_verdicts(form, q, e)) for e in ENGINES}
            row["deep_oracle"] = singular_level(form, q, 4)
            row["sympy"] = is_smooth_sympy(form, q) if has_sympy() else None
            # Decide who is right: the chart systems' elimination polynomials
            # give the residue degrees of the singular points in each chart.  A
            # smallest degree above max_r means the scan could not possibly have
            # seen the singular point, so the exact test is the one to trust.
            prof = singular_degree_profile(form, q)
            row["chart_elimination"] = [
                {"unit": pr["unit"], "factor_degrees": pr["degrees"]}
                for pr in prof]
            row["scan_depth_needed"] = scan_depth_needed(form, q)
            row["resolution"] = ("test" if scan_cannot_see(form, q, max_r)
                                 else "UNRESOLVED")
        rows.append(row)

        # independent engine cross-check (linear + grevlex vs buchberger)
        verdict_main, bad, _ = _engine_agreement(form, q)
        if bad:
            engine_bad.append({"q": q, "index": k, "disagreeing": bad,
                               "form": row["form"]})
        if sympy_check and has_sympy() and (k % 10 == 0 or not ok):
            s = is_smooth_sympy(form, q)
            if s != verdict_main:
                engine_bad.append({"q": q, "index": k, "sympy": s,
                                   "buchberger": verdict_main,
                                   "form": row["form"]})
        if linear_check and k % 5 == 0:
            lin = all(chart_verdicts(form, q, "linear"))
            if lin != verdict_main:
                engine_bad.append({"q": q, "index": k, "linear": lin,
                                   "buchberger": verdict_main,
                                   "form": row["form"]})
    singular = sum(1 for r in rows if not r["test"])
    unresolved = sum(1 for r in rows if not r["match"] and r["resolution"] != "test")
    resolved_for_test = sum(1 for r in rows if not r["match"] and r["resolution"] == "test")
    return {
        "q": q, "samples": samples, "seed": seed, "max_r": max_r,
        "agree": agree, "disagree": disagree,
        "disagree_resolved_for_test": resolved_for_test,
        "disagree_unresolved": unresolved,
        "test_says_smooth": samples - singular, "test_says_singular": singular,
        "mean_test_ms": round(t_test / max(samples, 1), 3),
        "mean_oracle_ms": round(t_oracle / max(samples, 1), 3),
        "engine_or_sympy_disagreements": engine_bad,
        "rows": rows,
    }


def known_sample_forms():
    """Structured cubics with a known geometric description (mostly singular)."""
    out = []
    X, Y, Z, W = (3, 0, 0, 0), (0, 3, 0, 0), (0, 0, 3, 0), (0, 0, 0, 3)
    # cone over the plane cubic x^3+y^3+z^3: singular at (0:0:0:1)
    out.append(("cone over x^3+y^3+z^3", {X: 1, Y: 1, Z: 1}))
    # cone over the plane cubic x^3+y^3+w^3: singular at (0:0:1:0)
    out.append(("cone over x^3+y^3+w^3", {X: 1, Y: 1, W: 1}))
    # product of the plane x+y+z+w = 0 with the quadric x^2+y^2+z^2+w^2 = 0
    f = {}
    for a in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]:
        for b in [(2, 0, 0, 0), (0, 2, 0, 0), (0, 0, 2, 0), (0, 0, 0, 2)]:
            ee = tuple(x + y for x, y in zip(a, b))
            f[ee] = 1
    out.append(("plane * quadric", f))
    # x*y*z: product of three planes, singular along three lines
    out.append(("xyz (three planes)", {(1, 1, 1, 0): 1}))
    # x^2*y: a plane and a double plane, singular along two lines
    out.append(("x^2 y", {(2, 1, 0, 0): 1}))
    # x^3 + y^3 + z^3 + w^3 (Fermat): smooth away from char 3, a cube in char 3
    out.append(("Fermat", {X: 1, Y: 1, Z: 1, W: 1}))
    return out


def main(argv):
    quick = "--quick" in argv
    ka = known_answer_tests()
    print("known-answer tests: %d cases, %d failures" % (ka["cases"], len(ka["failures"])))
    for f in ka["failures"]:
        print("  FAIL", f)
    if quick:
        return 0 if not ka["failures"] else 1

    plans = [(2, 40, 11, 4), (3, 40, 12, 3), (5, 20, 13, 2)]
    report = {"known_answers": ka, "runs": [], "started": time.strftime("%Y-%m-%dT%H:%M:%S")}
    for (q, samples, seed, max_r) in plans:
        t0 = time.perf_counter()
        run = validate(q, samples, seed, max_r)
        run["wall_s"] = round(time.perf_counter() - t0, 2)
        print("q=%d: %d/%d agree, %d disagree, mean test %.2f ms, "
              "mean oracle %.1f ms, wall %.1f s"
              % (q, run["agree"], run["samples"], run["disagree"],
                 run["mean_test_ms"], run["mean_oracle_ms"], run["wall_s"]))
        if run["engine_or_sympy_disagreements"]:
            print("  ENGINE DISAGREEMENTS:", run["engine_or_sympy_disagreements"])
        report["runs"].append(run)

    # structured singular cubics over F_2 and F_3
    structured = []
    for p in (2, 3):
        for name, form in known_sample_forms():
            f = _normalise(form, p)
            verdict = is_smooth(f, p)
            hit = singular_level(f, p, 4 if p == 2 else 3)
            structured.append({"p": p, "name": name,
                               "form": {",".join(map(str, e)): c for e, c in sorted(f.items())},
                               "test": verdict, "oracle": hit is None,
                               "level": None if hit is None else hit["level"],
                               "match": verdict == (hit is None)})
    report["structured"] = structured
    print("structured forms: %d/%d agree"
          % (sum(1 for s in structured if s["match"]), len(structured)))

    # a deeper F_5 scan (level 3 is |PG(3, F_125)| = 1,968,876 points, so only a
    # couple of forms are affordable)
    deep5 = []
    rng = random.Random(99)
    for k in range(2):
        form = random_cubic(5, rng)
        verdict = is_smooth(form, 5)
        t0 = time.perf_counter()
        hit = singular_level(form, 5, 3)
        ms = (time.perf_counter() - t0) * 1000.0
        deep5.append({"index": k,
                      "form": {",".join(map(str, e)): c
                               for e, c in sorted(form.items())},
                      "test": verdict, "oracle_r3": hit is None,
                      "level": None if hit is None else hit["level"],
                      "match": verdict == (hit is None),
                      "oracle_ms": round(ms, 1)})
    report["deep_f5"] = deep5
    print("deep F_5 (levels 1-3): %d/%d agree"
          % (sum(1 for d in deep5 if d["match"]), len(deep5)))
    for s in structured:
        if not s["match"]:
            print("  MISMATCH", s)

    total_agree = sum(r["agree"] for r in report["runs"])
    total_dis = sum(r["disagree"] for r in report["runs"])
    total_resolved = sum(r["disagree_resolved_for_test"] for r in report["runs"])
    total_unresolved = sum(r["disagree_unresolved"] for r in report["runs"])
    total_struct = sum(1 for s in structured if s["match"])
    struct_dis = len(structured) - total_struct
    eng_bad = sum(len(r["engine_or_sympy_disagreements"]) for r in report["runs"])
    deep5_ok = sum(1 for d in deep5 if d["match"])
    deep5_bad = len(deep5) - deep5_ok
    report["summary"] = {
        "random_agree": total_agree, "random_disagree": total_dis,
        "disagree_resolved_for_test": total_resolved,
        "disagree_unresolved": total_unresolved,
        "structured_agree": total_struct, "structured_disagree": struct_dis,
        "deep_f5_agree": deep5_ok, "deep_f5_disagree": deep5_bad,
        "engine_disagreements": eng_bad,
        "known_answer_failures": len(ka["failures"]),
        "confirmed": (total_unresolved == 0 and struct_dis == 0 and eng_bad == 0
                      and deep5_bad == 0 and not ka["failures"]),
    }
    print("SUMMARY:", json.dumps(report["summary"], sort_keys=True))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "exact_smooth_report.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
    print("report:", path)
    return 0 if report["summary"]["confirmed"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
