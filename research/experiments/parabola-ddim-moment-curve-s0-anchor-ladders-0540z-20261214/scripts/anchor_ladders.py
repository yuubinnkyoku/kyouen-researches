#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem SW + Theorem T3: the anchor-push web of the residual census.

FINDING (extends K2312): the one-step residual line X(m) is the first
rung of a two-parameter family of 4-block states, the anchor-push web

    S(a,b)(m) = {-(a+1)} u [1, h-1] u [h+1, 4m-1] u {4m+b+1},
    h = m + b - a,   a,b >= 0,  m >= 2,  2 <= h <= 4m-2,

reached from W(m) by the explicit grammar (right pushes first, then
left pushes; every push is a single published unit exchange)

    G(a,b) = (0,1) on W, then (2,3) x b, then (0,1) x a,

with the exact closed form

    inc(S(a,b)) = (2a+6b+8)m + 2ab + 2a + 2b + 2.

S(0,0) = X(m) (K2312 verbatim); the diagonal S(k-1,k-1) = X_k (the
both-anchor ladder); S(j,0) = L_j (left ladder); S(0,j) = R_j (right
ladder).  Every step inc >= 2m+2 >= 4, so the grammar is MONOTONE and
Theorem VIS (K2310) gives r = inc: the census-visible members of the
web at cap c*m are EXACTLY {inc <= c*m} (closed-form region).

Theorem T3: five one-sided push ladders on the 3-block side and its
rim, each with an explicit grammar and closed-form inc:
    TL_j  = {-(j+2)} u [1,m-j-3] u [m-j-1,4m]        inc (2j+4)m
    TR_j  = [-1,0] u [2,m+j-2] u [m+j,4m-1] u {4m+j+1}  inc (6j+10)m+4j
    BJ_j  = [0,m+j] u [m+j+2,4m-1] u {4m+j+1}        inc 6m(j+1)
    BJp_j = [0,m+j] u [m+j+2,4m-1-j] u [4m-j+1,4m+1] inc 6m(j+1)-2j(j+1)
    BL_j  = {-(j+1)} u [1,m-j] u [m-j+2,4m-2] u [4m,4m+1]  inc (2j+14)m+4j
TL/TR grow from the T_0 rung of the published T_t family, BJ/BJp/BL
from the one-step 3-block line B(m) = [0,m] u [m+2,4m-1] u {4m+1}
(the 3-block sibling of K2312's X: ONE step (1,1) from W, inc 6m).

Machine-checked here:
  P1  symbolic (exact linear polytope sign analysis): every comparison
      of the published sym_apply mirrored on affine endpoints is
      DEFINITE on the domain polytope for each push lemma and each
      base lemma; any indefinite comparison aborts (ProofFail).
  P2  Faulhaber: norm(family(m)) - norm(W(m)) == the closed-form inc
      as an exact multivariate polynomial identity.
  P3  monotonicity: every step inc >= 4 on the domain (linear).
  P4  concrete replay: the published byte-exact sym_apply reproduces
      every closed form on the full grid (m in [2,110] x params) and
      at beyond-the-window spots.
  P5  census biconditional on [2,110]: state in census(20m) <==>
      inc <= 20m, every ladder point.
  P6  visible rungs at cap 20m: the closed-form regions enumerate
      exactly the machine-visible rungs.
  P7  residual cross-check: every visible 4-block ladder point is in
      the published K2310 four-block residual dump; every visible
      3-block ladder point is in the recomputed 3-block residual
      census (any-solver-hit convention).
  H1  the complete <=2-step shell: every 2-step grammar, per-grammar
      stabilization (23 grammars with >= 40 states), 16 distinct
      state lines: 2 published T_t members, W itself (zero-inc
      return grammars), 12 ladder-rung lines (13 rung names, the
      BJ_0 = BJp_0 line carries two), and one NEW residual line,
      the rim line Y(m) = [-1,0] u [2,m-1] u [m+1,4m-2] u
      [4m,4m+1] (grammar (0,1) then (1,2)).
  Y   the rim line: inc(Y(m)) = 16m (Faulhaber identity, symbolic)
      <= 20m for every m >= 1, so the WHOLE line is cap-20m
      visible; census membership on [2,110] is H2's depth<=2
      equality (Y is one of the nine 4-block residual lines).
  H2  depth census of the published 12,978-state dump; the depth<=2
      4-block census states (m >= 2) are EXACTLY the nine 4-block
      shell lines' states with inc <= 20m (computed, [2,110]).
  H3  consistency remarks: the 6 HD-k1 line states inside the
      published dump; the m=1 dump states; the degenerate grammar.

Output: prints ANCHOR_LADDERS_OK checks=<n>; writes
anchor-ladders-log.json.  Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CHECKS = [0]
LOG = []


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    CHECKS[0] += 1


def note(msg):
    LOG.append(msg)
    print("note:", msg)


class ProofFail(Exception):
    pass


# ======================================================================
# Exact linear algebra: forms in variables x = (x0, x1, x2, ...).
# A Lin is coeffs (tuple of Fractions) + constant.
# ======================================================================

class Lin:
    __slots__ = ("c", "k")

    def __init__(self, c, k=Fraction(0)):
        self.c = tuple(Fraction(v) for v in c)
        self.k = Fraction(k)

    @property
    def n(self):
        return len(self.c)

    def __add__(self, o):
        return Lin(tuple(a + b for a, b in zip(self.c, o.c)), self.k + o.k)

    def __sub__(self, o):
        return Lin(tuple(a - b for a, b in zip(self.c, o.c)), self.k - o.k)

    def __neg__(self):
        return Lin(tuple(-a for a in self.c), -self.k)

    def __eq__(self, o):
        return isinstance(o, Lin) and self.c == o.c and self.k == o.k

    def __hash__(self):
        return hash((self.c, self.k))

    def __repr__(self):
        return "Lin" + str(self.c) + "+" + str(self.k)

    def scale(self, v):
        return Lin(tuple(a * v for a in self.c), self.k * v)


def const(n, v):
    return Lin(tuple(Fraction(0) for _ in range(n)), Fraction(v))


def var(n, i):
    c = [Fraction(0)] * n
    c[i] = Fraction(1)
    return Lin(tuple(c))


def solve_square(A, b):
    """Exact solve of n x n system; None if singular."""
    n = len(A)
    M = [list(row) + [bv] for row, bv in zip(A, b)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [a - fac * bb for a, bb in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]


def _polytope_sign(form, cons):
    """Decide the sign of `form` (Lin) on the polyhedron P = {x :
    co.x + k >= 0 for every (co, k) in cons}.  Returns 'pos'/'neg' if
    the form is > 0 / < 0 EVERYWHERE on P, 'zero' if == 0 everywhere,
    'nonneg'/'nonpos' if >= 0 / <= 0 everywhere (zeros possible), else
    None (indefinite).

    Method (exact, all arithmetic in Fractions; n <= 3, few facets):
    the constraint normals must have full column rank (pointed
    recession cone; every driver includes nonnegativity of all
    variables).  inf/sup of a linear form over a pointed polyhedron
    are either attained at a vertex (intersection of n facets) or
    unbounded along an extreme ray (null direction of n-1 facet
    normals, inside the recession cone)."""
    n = form.n
    A = [co.c for (co, _k) in cons]
    rank_ok = False
    for rows in combinations(range(len(A)), n):
        sub = [A[r] for r in rows]
        if solve_square(sub, [Fraction(0)] * n) is not None:
            rank_ok = True
            break
    if not rank_ok:
        raise ProofFail("constraint normals not full rank (lineality)")
    inf_neg = False
    sup_pos = False
    for idx in combinations(range(len(cons)), n - 1):
        rows = [cons[i][0].c for i in idx]
        for drop in range(n):
            cols = [i for i in range(n) if i != drop]
            sub = [[r[c] for c in cols] for r in rows]
            sol = solve_square(sub, [Fraction(0)] * (n - 1))
            if sol is None:
                continue
            d = [Fraction(0)] * n
            for ci, c in enumerate(cols):
                d[c] = sol[ci]
            if all(v == 0 for v in d):
                continue
            fnz = next(v for v in d if v != 0)
            d = [v / fnz for v in d]
            if fnz < 0:
                d = [-v for v in d]
            if all(sum(a * b for a, b in zip(co.c, d)) >= 0
                   for (co, _k) in cons):
                fd = sum(a * b for a, b in zip(form.c, d))
                if fd < 0:
                    inf_neg = True
                if fd > 0:
                    sup_pos = True
    vmin = vmax = None
    verts = []
    for idx in combinations(range(len(cons)), n):
        AA = [cons[i][0].c for i in idx]
        bb = [-cons[i][1] for i in idx]
        sol = solve_square(AA, bb)
        if sol is None:
            continue
        if all(sum(a * s for a, s in zip(co.c, sol)) + k >= 0
               for (co, k) in cons):
            verts.append(sol)
    if verts:
        vals = [sum(a * s for a, s in zip(form.c, v)) + form.k
                for v in verts]
        vmin, vmax = min(vals), max(vals)
    if vmin is None and vmax is None:
        return None
    vinf = None if inf_neg else vmin      # inf of form over P
    vsup = None if sup_pos else vmax      # sup of form over P
    if vinf is not None and vinf > 0:
        return "pos"
    if vsup is not None and vsup < 0:
        return "neg"
    if vinf == 0 and vsup == 0:
        return "zero"
    if vinf is not None and vinf >= 0:
        return "nonneg"
    if vsup is not None and vsup <= 0:
        return "nonpos"
    return None


def lin_le(f, g, cons):
    s = _polytope_sign(g - f, cons)
    if s in ("pos", "zero", "nonneg"):
        return True
    if s in ("neg",):
        return False
    raise ProofFail("indefinite <=: %s vs %s" % (f, g))


def lin_lt(f, g, cons):
    s = _polytope_sign(g - f, cons)
    if s == "pos":
        return True
    if s in ("neg", "zero", "nonpos"):
        return False
    raise ProofFail("indefinite <: %s vs %s" % (f, g))


def lin_never_zero(f, cons):
    s = _polytope_sign(f, cons)
    if s in ("pos", "neg"):
        return True
    if s == "zero":
        return False
    # equality-to-zero check: f == 0 everywhere is impossible for our
    # forms (they involve m with nonzero coefficient); treat 'None' as
    # failure
    raise ProofFail("indefinite !=0: %s" % (f,))


# ======================================================================
# The published sym_apply mirrored verbatim on Lin endpoints.
# ======================================================================

def sym_apply_symbolic(w, i, j, cons):
    x = w[i][0]
    y = w[j][1]
    if not lin_never_zero(x - y, cons):
        raise ProofFail("collision x==y: %s vs %s" % (x, y))
    if not lin_never_zero(x - y - const(x.n, 2), cons):
        raise ProofFail("collision x==y+2: %s vs %s" % (x, y))
    pts = []
    for h, (s, e) in enumerate(w):
        if h == i and h == j:
            if lin_le(s + const(x.n, 1), e - const(x.n, 1), cons):
                pts.append((s + const(x.n, 1), e - const(x.n, 1)))
        elif h == i:
            if lin_le(x + const(x.n, 1), e, cons):
                pts.append((x + const(x.n, 1), e))
        elif h == j:
            if lin_le(s, y - const(x.n, 1), cons):
                pts.append((s, y - const(x.n, 1)))
        else:
            pts.append((s, e))
    pts.append((x - const(x.n, 1), x - const(x.n, 1)))
    pts.append((y + const(x.n, 1), y + const(x.n, 1)))
    for i2 in range(1, len(pts)):
        key = pts[i2]
        j2 = i2 - 1
        while j2 >= 0 and lin_lt(key[0], pts[j2][0], cons):
            pts[j2 + 1] = pts[j2]
            j2 -= 1
        pts[j2 + 1] = key
    merged = []
    for s, e in pts:
        if merged and lin_le(s, merged[-1][1] + const(s.n, 1), cons):
            if lin_lt(merged[-1][1], e, cons):
                merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return tuple(merged)


def check_state_valid(st, cons, tag):
    for idx, (s, e) in enumerate(st):
        if not lin_le(s, e, cons):
            raise ProofFail("%s: block %d empty" % (tag, idx))
    for idx in range(len(st) - 1):
        if not lin_lt(st[idx][1], st[idx + 1][0], cons):
            raise ProofFail("%s: blocks unordered" % tag)
        if not lin_le(st[idx][1] + const(st[0][0].n, 1),
                      st[idx + 1][0] - const(st[0][0].n, 1), cons):
            raise ProofFail("%s: blocks adjacent" % tag)
    CHECKS[0] += 1


# ======================================================================
# Multivariate exact polynomials (Faulhaber identities).
# ======================================================================

class Poly:
    def __init__(self, terms=None):
        self.t = dict(terms) if terms else {}

    @staticmethod
    def mono(nvars, i, coeff):
        key = tuple(1 if k == i else 0 for k in range(nvars))
        return Poly({key: Fraction(coeff)})

    @staticmethod
    def konst(nvars, v):
        key = tuple(0 for _ in range(nvars))
        return Poly({key: Fraction(v)})

    def clean(self):
        self.t = {k: v for k, v in self.t.items() if v != 0}
        return self

    def __add__(self, o):
        r = Poly(dict(self.t))
        for k, v in o.t.items():
            r.t[k] = r.t.get(k, Fraction(0)) + v
        return r.clean()

    def __sub__(self, o):
        r = Poly(dict(self.t))
        for k, v in o.t.items():
            r.t[k] = r.t.get(k, Fraction(0)) - v
        return r.clean()

    def scale(self, v):
        return Poly({k: val * Fraction(v) for k, val in self.t.items()})

    def __mul__(self, o):
        if isinstance(o, (int, Fraction)):
            return self.scale(Fraction(o))
        r = Poly()
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                key = tuple(a + b for a, b in zip(k1, k2))
                r.t[key] = r.t.get(key, Fraction(0)) + v1 * v2
        return r.clean()

    def __eq__(self, o):
        return self.clean().t == o.clean().t

    def __repr__(self):
        return "Poly" + str(sorted(self.t.items()))


def lin_to_poly(f, nvars, order):
    """Convert a Lin in the variables listed in `order` (indices into
    the poly variables) to a Poly."""
    p = Poly.konst(nvars, f.k)
    for c, v in zip(f.c, order):
        if v is None:
            assert c == 0, "constant var used"
            continue
        if c != 0:
            p = p + Poly.mono(nvars, v, c)
    return p


def sqn_poly(nvars, lo_p, hi_p):
    """sum of squares over [lo_p, hi_p] (inclusive), exact Faulhaber:
    F(k) = k(k+1)(2k+1)/6, sum = F(hi) - F(lo-1)."""
    def F(k):
        return ((k * (k + Poly.konst(nvars, 1))
                 * (k + k + Poly.konst(nvars, 1)))
                * Poly.konst(nvars, Fraction(1, 6)))
    return F(hi_p) - F(lo_p - Poly.konst(nvars, 1))


def norm_of_blocks(nvars, blocks):
    total = Poly.konst(nvars, 0)
    for lo, hi in blocks:
        total = total + sqn_poly(nvars, lo, hi)
    return total


# ======================================================================
# Theorem SW: the anchor-push web S(a,b).  Variables (m, a, b).
# h = m + b - a.  Domain: m >= 2, a,b >= 0, 2 <= h <= 4m-2.
# ======================================================================

MV, AV, BV = var(3, 0), var(3, 1), var(3, 2)
HV = MV + BV - AV


def S_blocks(a_l, b_l):
    """S(a,b) endpoints as Lin in (m, a, b) with a,b given as Lin."""
    h = MV + b_l - a_l
    na1 = a_l.scale(Fraction(-1)) - const(3, 1)      # -(a+1)
    one = const(3, 1)
    return (
        (na1, na1),
        (one, h - const(3, 1)),
        (h + const(3, 1), MV.scale(Fraction(4)) - const(3, 1)),
        (MV.scale(Fraction(4)) + b_l + const(3, 1),
         MV.scale(Fraction(4)) + b_l + const(3, 1)),
    )


def cons_S(hmin, hmax):
    """[m>=2, a>=0, b>=0, h>=hmin, h<=hmax]  (hmax given as 4m-s)."""
    return [
        (MV, Fraction(-2)),
        (AV, Fraction(0)),
        (BV, Fraction(0)),
        (HV, Fraction(-hmin)),
        (MV.scale(Fraction(4)) - HV, Fraction(-hmax)),
    ]


def W_blocks3():
    return (
        (const(3, 0), MV - const(3, 1)),
        (MV + const(3, 1), MV.scale(Fraction(4))),
    )


def lemma_base_S():
    """(0,1) on W(m) == S(0,0)(m) for m >= 2."""
    cons = [(MV, Fraction(-2)), (AV, Fraction(0)), (BV, Fraction(0))]
    got = sym_apply_symbolic(W_blocks3(), 0, 1, cons)
    tgt = S_blocks(const(3, 0), const(3, 0))
    ok(got == tgt, "base S: %s vs %s" % (got, tgt))
    check_state_valid(tgt, cons, "S(0,0)")
    # monotone step
    inc = (MV.scale(Fraction(4)) - const(3, 0)).scale(Fraction(2)) + const(3, 2)
    s = _polytope_sign(inc - const(3, 4), cons)
    ok(s in ("pos", "nonneg"), "base S monotone: %s" % s)
    CHECKS[0] += 1
    return inc  # 8m+2


def lemma_push_S_left():
    """(0,1) on S(a,b) == S(a+1,b) whenever the source is valid and
    h >= 3 (so the target h-1 >= 2)."""
    cons = cons_S(3, 2)   # h >= 3, h <= 4m-2
    src = S_blocks(AV, BV)
    check_state_valid(src, cons, "S(a,b) src L")
    got = sym_apply_symbolic(src, 0, 1, cons)
    tgt = S_blocks(AV + const(3, 1), BV)
    ok(got == tgt, "push L: %s vs %s" % (got, tgt))
    check_state_valid(tgt, cons, "S(a+1,b) tgt L")
    # step inc = 2(y-x)+2, x = -(a+1), y = h-1
    inc = (HV + AV).scale(Fraction(2)) + const(3, 2)  # 2(m+b)+2
    s = _polytope_sign(inc - const(3, 4), cons)
    ok(s in ("pos", "nonneg"), "push L monotone: %s" % s)
    CHECKS[0] += 1
    return inc


def lemma_push_S_right():
    """(2,3) on S(a,b) == S(a,b+1) whenever the source is valid and
    h <= 4m-3 (so the target h+1 <= 4m-2)."""
    cons = cons_S(2, 3)   # h >= 2, h <= 4m-3
    src = S_blocks(AV, BV)
    check_state_valid(src, cons, "S(a,b) src R")
    got = sym_apply_symbolic(src, 2, 3, cons)
    tgt = S_blocks(AV, BV + const(3, 1))
    ok(got == tgt, "push R: %s vs %s" % (got, tgt))
    check_state_valid(tgt, cons, "S(a,b+1) tgt R")
    # step inc: x = h+1, y = 4m+b+1
    inc = (MV.scale(Fraction(3)) + AV).scale(Fraction(2)) + const(3, 2)
    s = _polytope_sign(inc - const(3, 4), cons)
    ok(s in ("pos", "nonneg"), "push R monotone: %s" % s)
    CHECKS[0] += 1
    return inc


def faulhaber_S():
    """norm(S(a,b)) - norm(W) == (2a+6b+8)m + 2ab+2a+2b+2 (Poly in
    (m,a,b))."""
    nv = 3
    # S blocks as Polys via Lin->Poly (order = identity)
    def L2P(f):
        return lin_to_poly(f, nv, (0, 1, 2))
    hP = Poly.mono(nv, 0, 1) + Poly.mono(nv, 2, 1) - Poly.mono(nv, 1, 1)
    aP = Poly.mono(nv, 1, 1)
    bP = Poly.mono(nv, 2, 1)
    mP = Poly.mono(nv, 0, 1)
    one = Poly.konst(nv, 1)
    blk = [
        ((aP + one).scale(Fraction(-1)), (aP + one).scale(Fraction(-1))),
        (one, hP - one),
        (hP + one, mP * 4 - one),
        (mP * 4 + bP + one, mP * 4 + bP + one),
    ]
    nS = norm_of_blocks(nv, blk)
    # W = [0,m-1] u [m+1,4m]
    nW = (sqn_poly(nv, Poly.konst(nv, 0), mP - one)
          + sqn_poly(nv, mP + one, mP * 4))
    diff = nS - nW
    tgt = ((aP * 2 + bP * 6 + Poly.konst(nv, 8)) * mP
           + aP * bP * 2 + aP * 2 + bP * 2 + Poly.konst(nv, 2))
    ok(diff == tgt, "faulhaber S: %s vs %s" % (diff, tgt))
    return diff


# ======================================================================
# Theorem T3: the five 3-block-side ladders.  Variables (m, j).
# ======================================================================

MV2, JV = var(2, 0), var(2, 1)


def L2(cm, cj=0, k=0):
    """Lin in (m, j): cm*m + cj*j + k."""
    return Lin((Fraction(cm), Fraction(cj)), Fraction(k))


def W_blocks2():
    return ((L2(0), L2(1, 0, -1)), (L2(1, 0, 1), L2(4)))


def T0_blocks():
    return ((L2(0, 0, -1), L2(0, 0, -1)), (L2(0, 0, 1), L2(1, 0, -2)),
            (L2(1), L2(4)))


def B_blocks():
    return ((L2(0), L2(1)), (L2(1, 0, 2), L2(4, 0, -1)),
            (L2(4, 0, 1), L2(4, 0, 1)))


def TL_blocks(jv):
    return ((jv.scale(Fraction(-1)) - L2(0, 0, 2),
             jv.scale(Fraction(-1)) - L2(0, 0, 2)),
            (L2(0, 0, 1), MV2 - jv - L2(0, 0, 3)),
            (MV2 - jv - L2(0, 0, 1), MV2.scale(Fraction(4))))


def TR_blocks(jv):
    return ((L2(0, 0, -1), L2(0)), (L2(0, 0, 2), MV2 + jv - L2(0, 0, 2)),
            (MV2 + jv, MV2.scale(Fraction(4)) - L2(0, 0, 1)),
            (MV2.scale(Fraction(4)) + jv + L2(0, 0, 1),
             MV2.scale(Fraction(4)) + jv + L2(0, 0, 1)))


def BJ_blocks(jv):
    return ((L2(0), MV2 + jv),
            (MV2 + jv + L2(0, 0, 2), MV2.scale(Fraction(4)) - L2(0, 0, 1)),
            (MV2.scale(Fraction(4)) + jv + L2(0, 0, 1),
             MV2.scale(Fraction(4)) + jv + L2(0, 0, 1)))


def BJp_blocks(jv):
    return ((L2(0), MV2 + jv),
            (MV2 + jv + L2(0, 0, 2),
             MV2.scale(Fraction(4)) - L2(0, 0, 1) - jv),
            (MV2.scale(Fraction(4)) - jv + L2(0, 0, 1),
             MV2.scale(Fraction(4)) + L2(0, 0, 1)))


def BL_blocks(jv):
    return ((jv.scale(Fraction(-1)) - L2(0, 0, 1),
             jv.scale(Fraction(-1)) - L2(0, 0, 1)),
            (L2(0, 0, 1), MV2 - jv),
            (MV2 - jv + L2(0, 0, 2), MV2.scale(Fraction(4)) - L2(0, 0, 2)),
            (MV2.scale(Fraction(4)), MV2.scale(Fraction(4)) + L2(0, 0, 1)))


def drive_lemma(name, src, ij, tgt, cons, inc):
    got = sym_apply_symbolic(src, ij[0], ij[1], cons)
    ok(got == tgt, "%s: %s vs %s" % (name, got, tgt))
    check_state_valid(tgt, cons, name + " tgt")
    s = _polytope_sign(inc - L2(0, 0, 4), cons)
    ok(s in ("pos", "nonneg"), "%s monotone: %s" % (name, s))
    CHECKS[0] += 1


def symbolic_T3():
    J1 = JV
    Jp = JV + L2(0, 0, 1)
    # TL base: (0,0) on W, m >= 3
    cons = [(MV2, Fraction(-3)), (JV, Fraction(0))]
    drive_lemma("TL base", W_blocks2(), (0, 0), T0_blocks(), cons,
                MV2.scale(Fraction(2)))
    # TL push: (0,1) on TL_j -> TL_{j+1}, m >= j+5
    cons = [(MV2, Fraction(-2)), (JV, Fraction(0)),
            (MV2 - JV, Fraction(-5))]
    drive_lemma("TL push", TL_blocks(J1), (0, 1), TL_blocks(Jp), cons,
                (MV2 - L2(0, 0, 1)).scale(Fraction(2)))
    # TR base: (1,2) on T_0, m >= 4
    cons = [(MV2, Fraction(-4)), (JV, Fraction(0))]
    drive_lemma("TR base", T0_blocks(), (1, 2), TR_blocks(L2(0)), cons,
                (MV2.scale(Fraction(4)) - L2(0, 0, 1)).scale(Fraction(2)))
    # TR push: (2,3) on TR_j -> TR_{j+1}, j <= 3m-3, m+j >= 4
    cons = [(MV2, Fraction(-2)), (JV, Fraction(0)),
            (MV2.scale(Fraction(3)) - JV, Fraction(-3)),
            (MV2 + JV, Fraction(-4))]
    drive_lemma("TR push", TR_blocks(J1), (2, 3), TR_blocks(Jp), cons,
                (MV2.scale(Fraction(3)) + L2(0, 0, 1)).scale(Fraction(2)))
    # BJ base: (1,1) on W, m >= 2
    cons = [(MV2, Fraction(-2)), (JV, Fraction(0))]
    drive_lemma("BJ base", W_blocks2(), (1, 1), B_blocks(), cons,
                (MV2.scale(Fraction(3)) - L2(0, 0, 1)).scale(Fraction(2)))
    # BJ push: (1,2) on BJ_j -> BJ_{j+1}, j <= 3m-4
    cons = [(MV2, Fraction(-2)), (JV, Fraction(0)),
            (MV2.scale(Fraction(3)) - JV, Fraction(-4))]
    drive_lemma("BJ push", BJ_blocks(J1), (1, 2), BJ_blocks(Jp), cons,
                (MV2.scale(Fraction(3)) - L2(0, 0, 1)).scale(Fraction(2)))
    # BJp push: (1,1) on BJp_j -> BJp_{j+1}, 2j <= 3m-5
    cons = [(MV2, Fraction(-2)), (JV, Fraction(0)),
            (MV2.scale(Fraction(3)) - JV.scale(Fraction(2)),
             Fraction(-5))]
    drive_lemma("BJp push", BJp_blocks(J1), (1, 1), BJp_blocks(Jp), cons,
                (MV2.scale(Fraction(3)) - JV.scale(Fraction(2))
                 - L2(0, 0, 3)).scale(Fraction(2)))
    # BL base: (0,1) on B, m >= 2
    cons = [(MV2, Fraction(-2)), (JV, Fraction(0))]
    drive_lemma("BL base", B_blocks(), (0, 1), BL_blocks(L2(0)), cons,
                (MV2 + L2(0, 0, 1)).scale(Fraction(2)))
    # BL push: (0,1) on BL_j -> BL_{j+1}, m >= j+2
    cons = [(MV2, Fraction(-2)), (JV, Fraction(0)),
            (MV2 - JV, Fraction(-2))]
    drive_lemma("BL push", BL_blocks(J1), (0, 1), BL_blocks(Jp), cons,
                (MV2 + L2(0, 0, 1)).scale(Fraction(2)))


def faulhaber_T3():
    nv = 2
    mP = Poly.mono(nv, 0, 1)
    jP = Poly.mono(nv, 1, 1)
    one = Poly.konst(nv, 1)

    def linP(f):
        return lin_to_poly(f, nv, (0, 1))

    def norm_L(blocks):
        return norm_of_blocks(nv, [(linP(lo), linP(hi))
                                   for (lo, hi) in blocks])

    nW = (sqn_poly(nv, Poly.konst(nv, 0), mP - one)
          + sqn_poly(nv, mP + one, mP * 4))
    fams = {}
    fams["TL"] = (TL_blocks(JV), (jP * 2 + Poly.konst(nv, 4)) * mP)
    fams["TR"] = (TR_blocks(JV),
                  (jP * 6 + Poly.konst(nv, 10)) * mP + jP * 4)
    fams["BJ"] = (BJ_blocks(JV), mP * 6 * (jP + one))
    fams["BJp"] = (BJp_blocks(JV),
                   mP * 6 * (jP + one) - jP * 2 * (jP + one))
    fams["BL"] = (BL_blocks(JV),
                  (jP * 2 + Poly.konst(nv, 14)) * mP + jP * 4)
    for name, (blocks, tgt) in fams.items():
        diff = norm_L(blocks) - nW
        ok(diff == tgt, "faulhaber %s: %s vs %s" % (name, diff, tgt))
    CHECKS[0] += 1


def faulhaber_rim():
    """The rim line Y(m) = [-1,0] u [2,m-1] u [m+1,4m-2] u
    [4m,4m+1] (grammar (0,1) then (1,2) on W, the one <=2-step
    shell line that is neither a ladder rung nor W nor a published
    family): inc(Y(m)) = 16m as an exact Faulhaber identity, and
    16m <= 20m for every m >= 1 (universal cap-20m visibility)."""
    nv = 1
    mP = Poly.mono(nv, 0, 1)
    one = Poly.konst(nv, 1)
    nY = (sqn_poly(nv, one.scale(Fraction(-1)), Poly.konst(nv, 0))
          + sqn_poly(nv, Poly.konst(nv, 2), mP - one)
          + sqn_poly(nv, mP + one, mP * 4 - Poly.konst(nv, 2))
          + sqn_poly(nv, mP * 4, mP * 4 + one))
    nW = (sqn_poly(nv, Poly.konst(nv, 0), mP - one)
          + sqn_poly(nv, mP + one, mP * 4))
    diff = nY - nW
    tgt = mP * 16
    ok(diff == tgt, "faulhaber rim: %s vs %s" % (diff, tgt))
    # visibility: 16m <= 20m on m >= 1 (definite, linear)
    ok(lin_le(Lin((Fraction(16),)), Lin((Fraction(20),)),
              [(var(1, 0), Fraction(-1))]),
       "rim visibility 16m <= 20m failed")
    LOG.append("Y: rim line inc = 16m (symbolic); "
               "16m <= 20m for every m >= 1 -- whole line visible")
    CHECKS[0] += 2


# ======================================================================
# Concrete parts.  Uses the published q20_extract.sym_apply verbatim
# (byte-identical to the K2310 kit pin) and the published BFS.
# ======================================================================

from q20_extract import sym_apply, W_blocks, bfs          # noqa: E402
import family_visibility as fv                            # noqa: E402

MHI = 110


def st_S(m, a, b):
    h = m + b - a
    return ((-a - 1, -a - 1), (1, h - 1), (h + 1, 4 * m - 1),
            (4 * m + b + 1, 4 * m + b + 1))


def st_TL(m, j):
    return ((-j - 2, -j - 2), (1, m - j - 3), (m - j - 1, 4 * m))


def st_TR(m, j):
    return ((-1, 0), (2, m + j - 2), (m + j, 4 * m - 1),
            (4 * m + j + 1, 4 * m + j + 1))


def st_BJ(m, j):
    return ((0, m + j), (m + j + 2, 4 * m - 1),
            (4 * m + j + 1, 4 * m + j + 1))


def st_BJp(m, j):
    return ((0, m + j), (m + j + 2, 4 * m - 1 - j),
            (4 * m - j + 1, 4 * m + 1))


def st_BL(m, j):
    return ((-j - 1, -j - 1), (1, m - j), (m - j + 2, 4 * m - 2),
            (4 * m, 4 * m + 1))


def inc_S(m, a, b):
    return (2 * a + 6 * b + 8) * m + 2 * a * b + 2 * a + 2 * b + 2


def inc_TL(m, j):
    return (2 * j + 4) * m


def inc_TR(m, j):
    return (6 * j + 10) * m + 4 * j


def inc_BJ(m, j):
    return 6 * m * (j + 1)


def inc_BJp(m, j):
    return 6 * m * (j + 1) - 2 * j * (j + 1)


def inc_BL(m, j):
    return (2 * j + 14) * m + 4 * j


def dom_S(m, a, b):
    return m >= 2 and 2 <= m + b - a <= 4 * m - 2


def dom_TL(m, j):
    return m >= j + 4


def dom_TR(m, j):
    return m >= 4 and j <= 3 * m - 3


def dom_BJ(m, j):
    return m >= 2 and j <= 3 * m - 4


def dom_BJp(m, j):
    return m >= 2 and 2 * j <= 3 * m - 5


def dom_BL(m, j):
    return m >= j + 2


def greedy_word_S(m, a, b):
    """Band-respecting word: base (0,1), then R while h < 4m-2 and
    rights remain, else L.  Every intermediate is a valid S(i,j)."""
    word = [(0, 1)]
    h = m
    rr, ll = b, a
    while rr > 0 or ll > 0:
        if rr > 0 and h < 4 * m - 2:
            word.append((2, 3))
            h += 1
            rr -= 1
        else:
            assert ll > 0, (m, a, b, h, rr, ll)
            word.append((0, 1))
            h -= 1
            ll -= 1
    return word


def replay(m, grammar):
    w = W_blocks(m)
    for (i, j) in grammar:
        w2 = sym_apply(w, i, j)
        assert w2 is not None, (m, grammar, w)
        w = w2
    return w


def valid_state(st):
    return (all(lo <= hi for lo, hi in st)
            and all(st[i][1] + 2 <= st[i + 1][0]
                    for i in range(len(st) - 1)))


def part_P4():
    """Concrete replay: greedy word for S stays ON the web at every
    prefix and lands on the closed form; fixed grammars for T3."""
    n = bad = 0
    for m in range(2, MHI + 1):
        for a in range(0, 13):
            for b in range(0, 13):
                if not dom_S(m, a, b):
                    continue
                n += 1
                word = greedy_word_S(m, a, b)
                w = W_blocks(m)
                ai = bi = 0
                for t, (i, j) in enumerate(word):
                    w = sym_apply(w, i, j)
                    assert w is not None
                    if t > 0:
                        if (i, j) == (0, 1):
                            ai += 1
                        else:
                            bi += 1
                    if w != st_S(m, ai, bi):
                        bad += 1
                        break
                else:
                    if w != st_S(m, a, b):
                        bad += 1
    ok(bad == 0, "P4 S replay on-web: %d bad of %d" % (bad, n))
    # beyond the census window
    nb = 0
    for m in range(111, 301, 7):
        for a in range(0, 21):
            for b in range(0, 21):
                if not dom_S(m, a, b):
                    continue
                nb += 1
                if replay(m, greedy_word_S(m, a, b)) != st_S(m, a, b):
                    bad += 1
    ok(bad == 0, "P4 S replay beyond: bad=%d of %d" % (bad, nb))
    # T3 grammars
    t3 = [
        ("TL", st_TL, inc_TL, lambda m, j: [(0, 0)] + [(0, 1)] * (j + 1),
         dom_TL),
        ("TR", st_TR, inc_TR,
         lambda m, j: [(0, 0), (1, 2)] + [(2, 3)] * j, dom_TR),
        ("BJ", st_BJ, inc_BJ, lambda m, j: [(1, 1)] + [(1, 2)] * j, dom_BJ),
        ("BJp", st_BJp, inc_BJp, lambda m, j: [(1, 1)] * (j + 1), dom_BJp),
        ("BL", st_BL, inc_BL,
         lambda m, j: [(1, 1), (0, 1)] + [(0, 1)] * j, dom_BL),
    ]
    tot = 0
    for name, stf, incf, gf, domf in t3:
        bad2 = 0
        nn = 0
        for j in range(0, 13):
            for m in range(2, MHI + 1):
                if not domf(m, j):
                    continue
                nn += 1
                if replay(m, gf(m, j)) != stf(m, j):
                    bad2 += 1
        for j in range(0, 13):
            for m in range(111, 301, 7):
                if not domf(m, j):
                    continue
                nn += 1
                if replay(m, gf(m, j)) != stf(m, j):
                    bad2 += 1
        ok(bad2 == 0, "P4 %s replay: %d bad of %d" % (name, bad2, nn))
        tot += nn
    LOG.append("P4: S grid=%d beyond=%d; T3 total=%d; all replay exact"
               % (n, nb, tot))
    CHECKS[0] += 1


CENSUS = {}


def census(m):
    if m not in CENSUS:
        CENSUS[m] = bfs(m, 20 * m)[0]
    return CENSUS[m]


def classify(st, m):
    for fam, (_it, sol) in fv.FAMILIES.items():
        if sol(st, m) is not None:
            return fam
    return None


def all_ladder_points():
    """(name, params, m, st, inc, dom) over the grids."""
    pts = []
    for m in range(2, MHI + 1):
        for a in range(0, 13):
            for b in range(0, 13):
                if dom_S(m, a, b):
                    pts.append(("S", (a, b), m, st_S(m, a, b),
                                inc_S(m, a, b)))
        for j in range(0, 13):
            if dom_TL(m, j):
                pts.append(("TL", (j,), m, st_TL(m, j), inc_TL(m, j)))
            if dom_TR(m, j):
                pts.append(("TR", (j,), m, st_TR(m, j), inc_TR(m, j)))
            if dom_BJ(m, j):
                pts.append(("BJ", (j,), m, st_BJ(m, j), inc_BJ(m, j)))
            if dom_BJp(m, j):
                pts.append(("BJp", (j,), m, st_BJp(m, j), inc_BJp(m, j)))
            if dom_BL(m, j):
                pts.append(("BL", (j,), m, st_BL(m, j), inc_BL(m, j)))
    return pts


def load_dump():
    """Published K2310 four-block residual dump: in-kit copy first,
    then the sibling family-visibility kit (K2312 Q5 convention:
    dependent parts skip with a note when absent)."""
    import glob
    here = os.path.dirname(os.path.abspath(__file__))
    kit_dir = os.path.dirname(here)
    cands = [os.path.join(here, "family-visibility-log.json"),
             os.path.join(kit_dir, "family-visibility-log.json")]
    for sib in sorted(glob.glob(os.path.join(
            os.path.dirname(kit_dir),
            "parabola-ddim-moment-curve-s0-family-visibility-*"))):
        for sub in ("output", "scripts", ""):
            cands.append(os.path.join(sib, sub,
                                      "family-visibility-log.json"))
    for c in cands:
        if os.path.exists(c):
            return json.load(open(c)), c
    return None, None


def part_P5_P6_P7(dump):
    """Census biconditional, visible rungs, residual membership."""
    for m in range(1, MHI + 1):
        census(m)
    # R3: recomputed 3-block residuals (any-solver-hit convention)
    R3 = set()
    resid_blocks = {}
    for m in range(1, MHI + 1):
        for st in census(m):
            if classify(st, m) is None:
                key = len(st)
                resid_blocks[key] = resid_blocks.get(key, 0) + 1
                if key == 3:
                    R3.add((m, st))
    LOG.append("residual-by-blockcount(recomputed): %s"
               % dict(sorted(resid_blocks.items())))
    Rset = None
    if dump is not None:
        Rset = set((m, tuple((lo, hi) for lo, hi in b))
                   for m, b in dump["residual_4block_states"])
        ok(len(Rset) == 12978, "dump size %d" % len(Rset))
    else:
        LOG.append("P7: published dump not found -- 4-block dump "
                   "cross-checks skipped (K2312 Q5 convention)")

    pts = all_ladder_points()
    bad_bic = n_vis = n_in_res = n_chk = 0
    vis_by_ladder = {}
    for (name, prm, m, st, incv) in pts:
        vis = incv <= 20 * m
        if (st in census(m)) != vis:
            bad_bic += 1
        if vis:
            n_vis += 1
            key = (name, prm)
            vis_by_ladder[key] = vis_by_ladder.get(key, 0) + 1
            if len(st) == 4:
                if Rset is not None:
                    n_chk += 1
                    if (m, st) in Rset:
                        n_in_res += 1
            else:
                n_chk += 1
                if (m, st) in R3:
                    n_in_res += 1
    ok(bad_bic == 0, "P5 biconditional: %d bad of %d pts"
       % (bad_bic, len(pts)))
    LOG.append("P5: %d ladder points, %d visible, biconditional exact"
               % (len(pts), n_vis))
    # P6: closed-form regions reproduce the visible rungs
    rungs = {}
    for (name, prm) in vis_by_ladder:
        rungs.setdefault(name, set()).add(tuple(prm))
    LOG.append("P6 visible rungs @cap20m: %s"
               % {k: sorted(v) for k, v in rungs.items()})
    ok(n_in_res == n_chk,
       "P7 residual membership: %d of %d" % (n_in_res, n_chk))
    # coverage of the published dump by the 4-block ladders
    covered = set()
    for (name, prm, m, st, incv) in pts:
        if len(st) == 4 and incv <= 20 * m:
            covered.add((m, st))
    n3 = sum(1 for (n, p, m, s, i) in pts
             if len(s) == 3 and i <= 20 * m and (m, s) in R3)
    if Rset is not None:
        LOG.append("P7: 4-block ladder covers %d of %d dump states; "
                   "3-block ladder states in R3: %d of %d R3"
                   % (len(covered & Rset), len(Rset), n3, len(R3)))
    else:
        LOG.append("P7: 3-block ladder states in R3: %d of %d R3 "
                   "(4-block coverage skipped, no dump)" % (n3, len(R3)))
    CHECKS[0] += 3
    return Rset, R3, covered


def part_H1():
    """Complete <=2-step shell: all grammars, affine stabilization,
    16 distinct lines, classification, ladder mapping."""
    lines = {}
    grams = 0
    for (i, j) in ((0, 0), (0, 1), (1, 1)):
        w1s = {}
        for mm in range(2, 61):
            a1 = sym_apply(W_blocks(mm), i, j)
            if a1 is not None:
                w1s[mm] = a1
        if not w1s:
            continue
        for i2 in range(4):
            for j2 in range(4):
                sts = {}
                for mm, w1 in w1s.items():
                    if i2 < len(w1) and j2 < len(w1):
                        a2 = sym_apply(w1, i2, j2)
                        if a2 is not None:
                            sts[mm] = a2
                if len(sts) < 40:
                    continue
                grams += 1
                # affine fit per endpoint from mm=40,41
                if 40 not in sts or 41 not in sts:
                    continue
                w40, w41 = sts[40], sts[41]
                if len(w40) != len(w41):
                    continue
                forms = []
                for (lo0, hi0), (lo1, hi1) in zip(w40, w41):
                    forms.append(((lo1 - lo0, lo0 - 40 * (lo1 - lo0)),
                                  (hi1 - hi0, hi0 - 40 * (hi1 - hi0))))
                # stable tail: smallest m0 s.t. every mm >= m0 is
                # present and equals the affine form (no gaps)
                last_bad = 1
                for mm in range(2, 61):
                    st = sts.get(mm)
                    if (st is None or len(st) != len(forms)
                            or st != tuple((a * mm + b, c * mm + d)
                                           for ((a, b), (c, d)) in forms)):
                        last_bad = mm
                m0 = last_bad + 1
                if m0 > 40:
                    continue
                # verify the affine form extends to [61,110]
                okext = True
                for mm in range(61, 111):
                    w1 = sym_apply(W_blocks(mm), i, j)
                    if w1 is None or i2 >= len(w1) or j2 >= len(w1):
                        okext = False
                        break
                    a2 = sym_apply(w1, i2, j2)
                    exp = tuple((a * mm + b, c * mm + d)
                                for ((a, b), (c, d)) in forms)
                    if a2 != exp:
                        okext = False
                        break
                if not okext:
                    continue
                key = tuple(forms)
                lines.setdefault(key, {"m0": m0, "grammars": [],
                                         "nb": len(forms)})
                if ((i, j), (i2, j2)) not in lines[key]["grammars"]:
                    lines[key]["grammars"].append(((i, j), (i2, j2)))
    LOG.append("H1: %d grammars with >=40 states, %d stabilizing lines"
               % (grams, len(lines)))
    # classify: solver hits + ladder mapping
    n_pub = n_res = 0
    ladder_map = {}
    for key, info in lines.items():
        st = tuple((a * 50 + b, c * 50 + d) for ((a, b), (c, d)) in key)
        fam = classify(st, 50)
        info["solver"] = fam
        info["state_at_50"] = st
        if fam:
            n_pub += 1
        else:
            n_res += 1
        ms = []
        for a in range(4):
            for b in range(4):
                if st_S(50, a, b) == st:
                    ms.append(("S", a, b))
        for j in range(4):
            if st_TL(50, j) == st:
                ms.append(("TL", j))
            if st_TR(50, j) == st:
                ms.append(("TR", j))
            if st_BJ(50, j) == st:
                ms.append(("BJ", j))
            if st_BJp(50, j) == st:
                ms.append(("BJp", j))
            if st_BL(50, j) == st:
                ms.append(("BL", j))
        if ms:
            ladder_map[str(key)] = ms
    LOG.append("H1: lines classified: %d published-family, %d residual"
               % (n_pub, n_res))
    LOG.append("H1: ladder mapping: %s" % sorted(
        [m for v in ladder_map.values() for m in v]))
    ok(len(lines) == 16, "H1: expected 16 distinct lines, got %d"
       % len(lines))
    CHECKS[0] += 1
    return lines


def depth_map(m):
    """state -> BFS depth (0 = W), same semantics as bfs()."""
    W = W_blocks(m)
    seen = {W: 0}
    dep = {W: 0}
    frontier = [W]
    d = 0
    while frontier:
        d += 1
        nxt = []
        for w in frontier:
            nb = len(w)
            base = seen[w]
            for i in range(nb):
                for j in range(nb):
                    x = w[i][0]
                    y = w[j][1]
                    if x == y or x == y + 2:
                        continue
                    inc = base + 2 * (y - x) + 2
                    if inc > 20 * m:
                        continue
                    nw = sym_apply(w, i, j)
                    if nw is None or nw in seen:
                        continue
                    seen[nw] = inc
                    dep[nw] = d
                    nxt.append(nw)
        frontier = nxt
    return dep


def part_H2(dump, lines):
    """Depth census of the published dump; depth<=2 4-block census
    residuals are EXACTLY the nine 4-block shell lines' visible
    states; same for the 3-block side (4 residual lines)."""
    dep = {}
    for m in range(1, MHI + 1):
        dep[m] = depth_map(m)
    if dump is not None:
        Rset = set((m, tuple((lo, hi) for lo, hi in b))
                   for m, b in dump["residual_4block_states"])
        dist = {}
        for (m, st) in Rset:
            dist[dep[m][st]] = dist.get(dep[m][st], 0) + 1
        LOG.append("H2: depth distribution of the 12,978 dump "
                   "states: %s" % dict(sorted(dist.items())))
    else:
        LOG.append("H2: dump depth distribution skipped (no dump)")
    # depth<=2 census residuals per block count, m >= 2 (m = 1 is the
    # degenerate board, counted separately), classify-consistent
    shallow = {3: set(), 4: set()}
    m1_shallow = 0
    for m in range(1, MHI + 1):
        for st in census(m):
            if dep[m][st] <= 2 and classify(st, m) is None \
                    and len(st) in (3, 4):
                if m == 1:
                    m1_shallow += 1
                else:
                    shallow[len(st)].add((m, st))
    LOG.append("H2: m=1 degenerate-board depth<=2 residuals (3/4 "
                "blocks): %d (excluded from the line equality)" % m1_shallow)
    # shell lines' visible states (same classify convention).
    # 4-block: equality over all m >= 2.  3-block: equality over
    # m >= 4; at m in {2,3} a few degenerate merge states (a block
    # of the line formula collapses) exist below the lines' m0.
    mlo = {4: 2, 3: 4}
    for nblk, expect_n in ((4, 9), (3, 4)):
        want = set()
        nres = 0
        for key, info in lines.items():
            if info["nb"] != nblk or info["solver"]:
                continue
            nres += 1
            for m in range(max(info["m0"], mlo[nblk]), MHI + 1):
                st = tuple((a * m + b, c * m + d)
                           for ((a, b), (c, d)) in key)
                if (valid_state(st) and st in census(m)
                        and classify(st, m) is None):
                    want.add((m, st))
        shallow_m = set((m, st) for (m, st) in shallow[nblk]
                        if m >= mlo[nblk])
        extra = sorted(set((m, st) for (m, st) in shallow[nblk]
                           if m < mlo[nblk]))
        if extra:
            LOG.append("H2: %d-block degenerate merge states at "
                       "m < %d (below line m0): %s"
                       % (nblk, mlo[nblk], extra))
        ok(nres == expect_n,
           "H2: %d-block residual lines = %d (expected %d)"
           % (nblk, nres, expect_n))
        ok(want == shallow_m,
           "H2 %d-block: shell-visible %d vs depth<=2 residuals %d "
           "(missing %d, extra %d)"
           % (nblk, len(want), len(shallow_m),
              len(want - shallow_m), len(shallow_m - want)))
    CHECKS[0] += 2


def part_H3(dump):
    """Consistency remarks: HD-k1 dump states, m=1 dump states,
    zero-inc return grammars at W, the always-skipped (1,0) step."""
    if dump is not None:
        Rset = set((m, tuple((lo, hi) for lo, hi in b))
                   for m, b in dump["residual_4block_states"])
        hd_states = sorted((m, st) for (m, st) in Rset
                           if classify(st, m) == "HD")
        m1 = sum(1 for (m, _st) in Rset if m == 1)
        LOG.append("H3: %d dump states classify as HD under the "
                   "any-domain convention: %s"
                   % (len(hd_states), hd_states))
        LOG.append("H3: dump states at m=1: %d" % m1)
    else:
        Rset = None
        LOG.append("H3: dump HD/m=1 remarks skipped (no dump)")
    for g, mlo in ([((0, 1), (3, 0)), 2], [((1, 1), (2, 0)), 2],
                   [((0, 0), (2, 0)), 3]):
        bad = sum(1 for m in range(mlo, MHI + 1)
                  if replay(m, g) != W_blocks(m))
        ok(bad == 0, "H3 return grammar %s (m>=%d): %d bad"
           % (g, mlo, bad))
    bad10 = sum(1 for m in range(2, MHI + 1)
                if sym_apply(W_blocks(m), 1, 0) is not None)
    ok(bad10 == 0, "H3: (1,0) applied somewhere: %d" % bad10)
    LOG.append("H3: zero-inc return grammars verified; (1,0) is "
               "always skipped (x = m+1 = y+2 identity)")
    # Structural resolution of the 6-state convention note: the HD-k
    # line {(-k,-k)} u [1,1] u [3,4m-1] u {4m+1} meets the L ladder
    # exactly at L_{k-1}(k+1) (block forms coincide iff m = j+2), and
    # that state is census-visible iff j <= 5 (inc 2j^2+12j+18 <= 20j+40).
    badh = 0
    for j in range(0, 21):
        m = j + 2
        st = st_S(m, j, 0)
        if classify(st, m) != "HD":
            badh += 1
        vis = inc_S(m, j, 0) <= 20 * m
        if vis != (j <= 5):
            badh += 1
        if vis != (st in census(m)):
            badh += 1
        if Rset is not None and vis != ((m, st) in Rset):
            badh += 1
    ok(badh == 0, "H3 HD/L intersection: %d bad" % badh)
    LOG.append("H3: HD-k n L = {L_{k-1}(k+1)} exactly; visible iff "
               "k <= 6; the 6 dump states are j=0..5 (X(2),L_1(3)..L_5(7))")
    CHECKS[0] += 1


def main():
    dump, dump_path = load_dump()
    if dump_path:
        LOG.append("dump: %s" % os.path.basename(dump_path))
    # P1: symbolic push lemmas (Theorem SW + Theorem T3)
    lemma_base_S()
    lemma_push_S_left()
    lemma_push_S_right()
    print("P1 SW lemmas ok")
    symbolic_T3()
    print("P1 T3 lemmas ok")
    # P2: Faulhaber identities
    faulhaber_S()
    faulhaber_T3()
    faulhaber_rim()
    print("P2 faulhaber ok")
    # P3: monotonicity is asserted inside every lemma driver
    # P4: concrete replay
    part_P4()
    print("P4 replay ok")
    # H1: shell
    lines = part_H1()
    print("H1 shell ok")
    # P5/P6/P7
    part_P5_P6_P7(dump)
    print("P5-P7 census ok")
    # H2/H3
    part_H2(dump, lines)
    print("H2 depth ok")
    part_H3(dump)
    print("H3 remarks ok")
    out = {"checks": CHECKS[0], "log": LOG}
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "output",
                           "anchor-ladders-log.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("ANCHOR_LADDERS_OK checks=%d" % CHECKS[0])


if __name__ == "__main__":
    main()
