#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem HD-k1: the HD shape's k=1 line HD(a,1)(m) =
{-(a+1)} u {1} u [3,4m-1] u {4m+1}, m = a+2, is census-reachable for
EVERY a >= 0 -- the universal-a reachability CONJECTURE of K2310
part F, proved by a K2307-style symbolic grammar proof.

Method (symbolic, all a at once):
  * Every state along the published grammar
        (0,1)                 [a = 0]
        (0,0),(0,1)^(a-1),(0,2)   [a >= 1]
    from W(m) is AFFINE in (a,t): after the (0,0) step and after t
    middle (0,1) steps (1 <= t <= a),
        S(t) = ((-t,-t), (1, m-t-1), (m-t+1, 4m)),   m = a+2,
    and the final (0,2) step lands on st_HD1.  All of this is proved
    by running the PUBLISHED sym_apply algorithm verbatim on affine
    endpoints: every comparison the algorithm makes resolves to a
    definite truth value on the integer box
        B_mid = {(a,t): a >= 2, 1 <= t <= a-1}
    (middle steps) resp. {a >= 1} (first/last steps), proved by
    affine sign analysis (for fixed a the t-extremes are t=1 and
    t=a-1; an affine function of a is definite on a >= L iff its
    value at L and its leading coefficient agree).  If ANY
    comparison were indefinite the proof aborts (no silent gaps).
  * The collision conditions of sym_apply (x == y, x == y+2) are
    proved NEVER to hold on the boxes (affine never-zero analysis).
  * Step incs are affine: 2m per (0,0)/(0,1) step, 10m-2 for the
    final step; every step inc >= 4 (monotone grammar, all a >= 0).
  * Total inc = a(2m) + (10m-2) = 2m^2+6m-2 = m^2+8m+(a+1)^2-3 =
    inc_HD(a,1,m): the K2307 closed form extends verbatim to k=1,
    now for ALL a (identity checked in an exact polynomial ring,
    together with the norm/Faulhaber identity).
  * a = 0 is replayed concretely with the byte-exact published
    sym_apply (its grammar is the single step (0,1)).
  * Concrete cross-check: for a in [0,40] the published sym_apply
    replay visits EXACTLY the states S(t)|_(a,t) at every step
    (all intermediate states, not just the final one).
  * Corollaries: (i) by Theorem VIS (K2310) the k=1 line now has
    r = inc for all a >= 0, all caps -- an eleventh proved family
    line; (ii) at cap 20m the visible members are exactly a=0..5
    (6 states), now UNIVERSALLY (the quadratic 2m^2-14m-2 <= 0 is
    checked exactly: true for m=2..7, false for m=8, increasing
    beyond).

Output: prints HD_K1_OK checks=<n>; writes hd-k1-symbolic-log.json.
Deterministic; run twice, byte-identical.
"""

import json
import sys
from fractions import Fraction

# ======================================================================
# Exact univariate polynomials in `a` (Fraction coefficients).
# ======================================================================


class Poly:
    __slots__ = ("c",)  # dict deg -> Fraction

    def __init__(self, c=None):
        self.c = dict(c) if c else {}

    @staticmethod
    def const(v):
        return Poly({0: Fraction(v)})

    @staticmethod
    def var():
        return Poly({1: Fraction(1)})

    def clean(self):
        self.c = {d: v for d, v in self.c.items() if v != 0}
        return self

    def __add__(self, o):
        r = Poly(self.c)
        for d, v in o.c.items():
            r.c[d] = r.c.get(d, Fraction(0)) + v
        return r.clean()

    def __sub__(self, o):
        r = Poly(self.c)
        for d, v in o.c.items():
            r.c[d] = r.c.get(d, Fraction(0)) - v
        return r.clean()

    def __mul__(self, o):
        r = Poly()
        for d1, v1 in self.c.items():
            for d2, v2 in o.c.items():
                r.c[d1 + d2] = r.c.get(d1 + d2, Fraction(0)) + v1 * v2
        return r.clean()

    def __eq__(self, o):
        self.clean()
        o.clean() if isinstance(o, Poly) else None
        if not isinstance(o, Poly):
            return False
        o = o.clean()
        return self.c == o.c

    def __ne__(self, o):
        return not self.__eq__(o)

    def eval_int(self, x):
        s = Fraction(0)
        for d, v in self.c.items():
            s += v * (x ** d)
        return s

    def __repr__(self):
        return " + ".join(f"{v}*a^{d}" for d, v in sorted(self.c.items()))


def aff_poly(ca, c0):
    """Poly for ca*a + c0."""
    r = Poly()
    if c0:
        r.c[0] = Fraction(c0)
    if ca:
        r.c[1] = Fraction(ca)
    return r.clean()


def faulhaber(k):
    """Poly F(k) = k(k+1)(2k+1)/6 with k = ca*a + c0 affine in a."""
    def lin(ca, c0):
        p = Poly()
        if ca:
            p.c[1] = Fraction(ca)
        if c0:
            p.c[0] = Fraction(c0)
        return p.clean()
    k1 = lin(*k)
    return ((k1 * (k1 + Poly.const(1))) * (lin(2 * k[0], 2 * k[1]) + Poly.const(1)))
    # /6 applied by caller


def sqn_poly(lo, hi):
    """sum of squares over [lo, hi] (affine endpoints) as Poly; /6."""
    return (faulhaber(hi) - faulhaber((lo[0], lo[1] - 1)))


def sqn_poly_div6(lo, hi):
    p = sqn_poly(lo, hi)
    return Poly({d: v / 6 for d, v in p.c.items()}).clean()


# ======================================================================
# Affine forms in (a, t): (ca, ct, c0) meaning ca*a + ct*t + c0.
# ======================================================================


class Aff:
    __slots__ = ("ca", "ct", "c0")

    def __init__(self, ca=0, ct=0, c0=0):
        self.ca, self.ct, self.c0 = ca, ct, c0

    def __add__(self, o):
        return Aff(self.ca + o.ca, self.ct + o.ct, self.c0 + o.c0)

    def __sub__(self, o):
        return Aff(self.ca - o.ca, self.ct - o.ct, self.c0 - o.c0)

    def __eq__(self, o):
        return (self.ca, self.ct, self.c0) == (o.ca, o.ct, o.c0)

    def __hash__(self):
        return hash((self.ca, self.ct, self.c0))

    def eval(self, a, t):
        return self.ca * a + self.ct * t + self.c0

    def __repr__(self):
        parts = []
        if self.ca:
            parts.append(f"{self.ca}a")
        if self.ct:
            parts.append(f"{self.ct}t")
        if self.c0 or not parts:
            parts.append(f"{self.c0}")
        return "(" + "+".join(parts) + ")"


def A(ca=0, ct=0, c0=0):
    return Aff(ca, ct, c0)


# ======================================================================
# Boxes and definite affine sign analysis.
# ======================================================================


class Box:
    """Integer box for (a,t).
    kind "a":   a >= a_lo, t unused (every Aff must have ct == 0).
    kind "mid": a >= 2, 1 <= t <= a-1.
    """

    def __init__(self, kind, a_lo=None):
        self.kind = kind
        self.a_lo = a_lo


BOX_A1 = Box("a", 1)   # first (0,0) and final (0,2) steps: a >= 1
BOX_MID = Box("mid")    # middle (0,1) steps: a >= 2, 1 <= t <= a-1


class ProofFail(Exception):
    pass


def _sign_lin(ca, c0, a_lo):
    """Sign class of ca*a + c0 on all integers a >= a_lo.
    Returns one of "pos", "neg", "nonpos", "nonneg", "zero", "cross".
    """
    if ca == 0:
        if c0 > 0:
            return "pos"
        if c0 < 0:
            return "neg"
        return "zero"
    v_lo = ca * a_lo + c0
    if ca > 0:
        if v_lo > 0:
            return "pos"
        if v_lo == 0:
            return "nonneg"
        return "cross"
    else:
        if v_lo < 0:
            return "neg"
        if v_lo == 0:
            return "nonpos"
        return "cross"


def sign_on_box(d, box):
    """Definite sign of Aff d on the box, or "cross"/"indef"."""
    if box.kind == "a":
        if d.ct != 0:
            raise ProofFail(f"t-dependent form {d} on a-only box")
        return _sign_lin(d.ca, d.c0, box.a_lo)
    # box "mid": a >= 2, 1 <= t <= a-1.  For fixed a the t-extremes
    # are t=1 and t=a-1; reduce to the two univariate functions.
    d1 = _sign_lin(d.ca, d.ct + d.c0, 2)          # d(a, 1)
    d2 = _sign_lin(d.ca + d.ct, d.c0 - d.ct, 2)   # d(a, a-1)
    if d1 == "cross" or d2 == "cross":
        return "indef"
    # combine: strictest common class
    order = {"zero": 0, "nonpos": 1, "nonneg": 1, "neg": 2, "pos": 2}
    if d1 == "zero" and d2 == "zero":
        return "zero"
    # d == 0 on the whole box iff the form is identically zero
    if d.ca == 0 and d.ct == 0 and d.c0 == 0:
        return "zero"
    posish = {"pos", "nonneg"}
    negish = {"neg", "nonpos"}
    if d1 in posish and d2 in posish:
        return "pos" if (d1 == "pos" and d2 == "pos") else "nonneg"
    if d1 in negish and d2 in negish:
        return "neg" if (d1 == "neg" and d2 == "neg") else "nonpos"
    if d1 == "zero" and d2 in negish:
        return "nonpos"
    if d1 == "zero" and d2 in posish:
        return "nonneg"
    if d2 == "zero" and d1 in negish:
        return "nonpos"
    if d2 == "zero" and d1 in posish:
        return "nonneg"
    return "indef"


def le(f, g, box):
    """f <= g everywhere on box (definite)."""
    s = sign_on_box(f - g, box)
    if s in ("nonpos", "neg", "zero"):
        return True
    if s in ("pos", "nonneg"):
        return False
    raise ProofFail(f"indefinite comparison {f} <= {g} on {box.kind}: {s}")


def lt(f, g, box):
    s = sign_on_box(f - g, box)
    if s == "neg":
        return True
    if s in ("pos", "nonneg", "zero"):
        return False
    raise ProofFail(f"indefinite comparison {f} < {g} on {box.kind}: {s}")


def gt(f, g, box):
    s = sign_on_box(f - g, box)
    if s == "pos":
        return True
    if s in ("neg", "nonpos", "zero"):
        return False
    raise ProofFail(f"indefinite comparison {f} > {g} on {box.kind}: {s}")


def never_zero(f, box):
    """f != 0 at every integer point of the box (definite proof)."""
    if f.ca == 0 and f.ct == 0 and f.c0 == 0:
        return False  # identically zero: collision everywhere
    s = sign_on_box(f, box)
    if s in ("pos", "neg"):
        return True
    if s in ("nonneg", "nonpos", "zero", "indef"):
        # non-strict classes contain a zero somewhere only if the
        # zero is attained; for the a-only box resolve exactly via
        # the integer root test; for the mid box require strictness.
        if box.kind == "a" and f.ct == 0 and f.ca != 0:
            root = Fraction(-f.c0, f.ca)
            if root.denominator == 1 and root >= box.a_lo:
                return False
            return True
        if s in ("nonneg", "nonpos"):
            # zero attained at a box point? for affine forms a
            # non-strict sign with a zero means SOME point hits 0
            # unless the form is constant nonzero -- handled above.
            raise ProofFail(f"cannot prove {f} != 0 on {box.kind} ({s})")
        raise ProofFail(f"indefinite never-zero {f} on {box.kind}")
    raise ProofFail(f"unexpected sign class {s} for {f}")


# ======================================================================
# The published sym_apply, mirrored verbatim on Aff endpoints.
# (Semantics: exchange x=w[i][0] -> x-1, y=w[j][1] -> y+1; the
#  published code returns None on x==y or x==y+2 -- here those
#  conditions are PROVED never to occur on the box.)
# ======================================================================


def sym_apply_symbolic(w, i, j, box):
    x = w[i][0]
    y = w[j][1]
    if not never_zero(x - y, box):
        raise ProofFail(f"collision x==y at {x} vs {y}")
    if not never_zero(x - y - A(0, 0, 2), box):
        raise ProofFail(f"collision x==y+2 at {x} vs {y}")
    pts = []
    for h, (s, e) in enumerate(w):
        if h == i and h == j:
            if le(x + A(0, 0, 1), y - A(0, 0, 1), box):
                pts.append((x + A(0, 0, 1), y - A(0, 0, 1)))
        elif h == i:
            if le(x + A(0, 0, 1), e, box):
                pts.append((x + A(0, 0, 1), e))
        elif h == j:
            if le(s, y - A(0, 0, 1), box):
                pts.append((s, y - A(0, 0, 1)))
        else:
            pts.append((s, e))
    pts.append((x - A(0, 0, 1), x - A(0, 0, 1)))
    pts.append((y + A(0, 0, 1), y + A(0, 0, 1)))
    # sort by lo with definite comparisons (insertion sort, mirrors
    # the published pts.sort() which sorts tuples by lo first)
    for i2 in range(1, len(pts)):
        key = pts[i2]
        j2 = i2 - 1
        while j2 >= 0 and lt(key[0], pts[j2][0], box):
            pts[j2 + 1] = pts[j2]
            j2 -= 1
        pts[j2 + 1] = key
    merged = []
    for s, e in pts:
        if merged and le(s, merged[-1][1] + A(0, 0, 1), box):
            if gt(e, merged[-1][1], box):
                merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return tuple(merged)


def step_inc(w, i, j):
    """inc of the exchange step: 2(y-x)+2 (path-independent norm
    increment, L1 of Theorem VIS)."""
    x = w[i][0]
    y = w[j][1]
    return (y - x) + (y - x) + A(0, 0, 2)


def check_state_valid(st, box, tag, log):
    """Blocks sorted, non-empty, non-adjacent (definite on box)."""
    for idx, (s, e) in enumerate(st):
        if not le(s, e, box):
            raise ProofFail(f"{tag}: block {idx} empty ({s} > {e})")
    for idx in range(len(st) - 1):
        if not lt(st[idx][1], st[idx + 1][0], box):
            raise ProofFail(f"{tag}: blocks {idx}/{idx+1} not ordered")
        # gap nonempty: hi+1 <= next lo - 1
        if not le(st[idx][1] + A(0, 0, 1), st[idx + 1][0] - A(0, 0, 1), box):
            raise ProofFail(f"{tag}: blocks {idx}/{idx+1} adjacent/overlap")
    log.append(f"{tag}: valid block state on {box.kind} "
               f"({len(st)} blocks, all comparisons definite)")


# ======================================================================
# Verification bookkeeping.
# ======================================================================

CHECKS = [0]
LOG = []


def ok(cond, msg):
    if not cond:
        raise ProofFail(msg)
    CHECKS[0] += 1


def note(msg):
    LOG.append(msg)
    print("note:", msg)


def poly_str(p):
    return " + ".join(f"({v})*a^{d}" for d, v in sorted(p.c.items())) or "0"


# ======================================================================
# The symbolic proof.
# ======================================================================


def st_HD1_sym():
    """st_HD1(a, m=a+2) = (-(a+1),-(a+1)), (1,1), (3,4m-1), (4m+1,4m+1)
    as Aff forms in a."""
    return ((A(-1, 0, -1), A(-1, 0, -1)),
            (A(0, 0, 1), A(0, 0, 1)),
            (A(0, 0, 3), A(4, 0, 7)),
            (A(4, 0, 9), A(4, 0, 9)))


def S_t(t_val=None):
    """S(t) = ((-t,-t), (1, m-t-1), (m-t+1, 4m)), m = a+2.
    With t_val=None the t is symbolic; else substituted."""
    if t_val is None:
        return ((A(0, -1, 0), A(0, -1, 0)),
                (A(0, 0, 1), A(1, -1, 1)),
                (A(1, -1, 3), A(4, 0, 8)))
    t = A(0, 0, t_val)
    return ((A(0, 0, -t_val), A(0, 0, -t_val)),
            (A(0, 0, 1), A(1, 0, 1 - t_val)),
            (A(1, 0, 3 - t_val), A(4, 0, 8)))


def S_t_plus1():
    """S(t+1) with symbolic t."""
    return ((A(0, -1, -1), A(0, -1, -1)),
            (A(0, 0, 1), A(1, -1, 0)),
            (A(1, -1, 2), A(4, 0, 8)))


def W_sym():
    """W(m), m = a+2: ((0, m-1), (m+1, 4m))."""
    return ((A(0, 0, 0), A(1, 0, 1)),
            (A(1, 0, 3), A(4, 0, 8)))


def aff_to_poly(d):
    """Aff (no t) -> Poly in a."""
    if d.ct != 0:
        raise ProofFail(f"t-dependent {d} in polynomial identity")
    return aff_poly(d.ca, d.c0)


def norm_poly_of(st):
    """sum of squares over blocks (Aff endpoints, no t) as Poly."""
    total = Poly()
    for (lo, hi) in st:
        total = total + sqn_poly_div6((lo.ca, lo.c0), (hi.ca, hi.c0))
    return total


def inc_HD_k1_poly():
    """inc_HD(a,1,m=a+2) = m^2+8m+(a+1)^2-3 as Poly in a."""
    m = aff_poly(1, 2)
    a1 = aff_poly(1, 1)
    return (m * m) + (aff_poly(0, 8) * m) + (a1 * a1) - aff_poly(0, 3)


def run_symbolic():
    # ---------- P2: the (0,0) step on W, box a >= 1 ----------
    W = W_sym()
    check_state_valid(W, BOX_A1, "P2/W", LOG)
    S1 = sym_apply_symbolic(W, 0, 0, BOX_A1)
    want1 = S_t(1)
    ok(S1 == want1, f"P2: (0,0) step gave {S1}, want {want1}")
    inc_first = step_inc(W, 0, 0)
    ok(inc_first == A(2, 0, 4),
       f"P2: (0,0) step inc {inc_first} != 2m=2a+4")
    ok(le(A(0, 0, 4), inc_first, BOX_A1),
       "P2: monotonicity: 4 <= 2a+4 on a>=1")
    check_state_valid(S1, BOX_A1, "P2/S(1)", LOG)
    note("P2: the (0,0) step on W(m), m=a+2, is proved for every "
         "a>=1: no collision, blocks valid, output S(1) = "
         "((-1,-1),(1,m-2),(m,4m)), step inc 2m >= 4")

    # ---------- P3: the middle (0,1) step, box a>=2, 1<=t<=a-1 ----------
    St = S_t(None)
    check_state_valid(St, BOX_MID, "P3/S(t)", LOG)
    St1 = sym_apply_symbolic(St, 0, 1, BOX_MID)
    want = S_t_plus1()
    ok(St1 == want, f"P3: (0,1) step gave {St1}, want {want}")
    inc_mid = step_inc(St, 0, 1)
    ok(inc_mid == A(2, 0, 4),
       f"P3: middle step inc {inc_mid} != 2m=2a+4")
    ok(le(A(0, 0, 4), inc_mid, BOX_MID),
       "P3: monotonicity: 4 <= 2a+4 on B_mid")
    check_state_valid(St1, BOX_MID, "P3/S(t+1)", LOG)
    note("P3: the (0,1) middle step is proved for every (a,t) with "
         "a>=2, 1<=t<=a-1: no collision, blocks valid, "
         "S(t)->S(t+1) with S(t)=((-t,-t),(1,m-t-1),(m-t+1,4m)), "
         "step inc 2m >= 4 (independent of t).  By induction on t "
         "the grammar reaches S(a) = ((-a,-a),(1,1),(3,4m)) after "
         "the (0,0) step and a-1 middle steps, for every a>=1 "
         "(a=1: no middle steps, S(1) directly)")

    # ---------- P4: the final (0,2) step on S(a), box a >= 1 ----------
    Sa = S_t(None)
    # substitute t := a  (t is the loop variable, ends at t=a)
    def sub_t_a(st):
        out = []
        for (lo, hi) in st:
            out.append((A(lo.ca + lo.ct, 0, lo.c0),
                        A(hi.ca + hi.ct, 0, hi.c0)))
        return tuple(out)
    Sa_a = sub_t_a(Sa)
    ok(Sa_a == ((A(-1, 0, 0), A(-1, 0, 0)),
                (A(0, 0, 1), A(0, 0, 1)),
                (A(0, 0, 3), A(4, 0, 8))),
       "P4: S(a) substitution")
    check_state_valid(Sa_a, BOX_A1, "P4/S(a)", LOG)
    Fin = sym_apply_symbolic(Sa_a, 0, 2, BOX_A1)
    ok(Fin == st_HD1_sym(), f"P4: final step gave {Fin}")
    inc_fin = step_inc(Sa_a, 0, 2)
    ok(inc_fin == A(10, 0, 18),
       f"P4: final step inc {inc_fin} != 10m-2=10a+18")
    ok(le(A(0, 0, 4), inc_fin, BOX_A1),
       "P4: monotonicity: 4 <= 10a+18 on a>=1")
    check_state_valid(Fin, BOX_A1, "P4/st_HD1", LOG)
    note("P4: the final (0,2) step on S(a) is proved for every "
         "a>=1: no collision, output st_HD1(a,m) = "
         "(-(a+1),-(a+1)),(1,1),(3,4m-1),(4m+1,4m+1), step inc "
         "10m-2 >= 4.  The grammar is MONOTONE for all a>=1 "
         "(every step inc >= 4), so every prefix cumulative inc is "
         "<= the total and the whole path is admitted at any cap "
         ">= inc: HD(a,1)(a+2) is census-reachable for all a>=1")

    # ---------- P5: total inc identity (exact polynomial ring) ----------
    # total = inc_first + (a-1)*inc_mid + inc_fin, as Poly in a
    pa = Poly.var()
    total = (aff_to_poly(inc_first)
             + (pa - Poly.const(1)) * aff_to_poly(inc_mid)
             + aff_to_poly(inc_fin)).clean()
    closed = inc_HD_k1_poly().clean()
    ok(total == closed,
       f"P5: total inc {poly_str(total)} != inc_HD {poly_str(closed)}")
    # also == 2m^2+6m-2 with m=a+2
    m = aff_poly(1, 2)
    alt = ((Poly.const(2) * (m * m)) + (Poly.const(6) * m)
           - Poly.const(2)).clean()
    ok(total == alt,
       f"P5: total inc {poly_str(total)} != 2m^2+6m-2 {poly_str(alt)}")
    note("P5: total grammar inc = a*(2m) + (10m-2) = "
         f"{poly_str(total)} = inc_HD(a,1,m) = m^2+8m+(a+1)^2-3 "
         "= 2m^2+6m-2 (exact polynomial identities, m=a+2): the "
         "K2307 closed form extends VERBATIM to k=1 for all a")

    # ---------- P6: norm/Faulhaber identity ----------
    norm_fin = norm_poly_of(st_HD1_sym())
    norm_W = norm_poly_of(W_sym())
    diff = (norm_fin - norm_W).clean()
    ok(diff == total,
       f"P6: norm diff {poly_str(diff)} != total inc {poly_str(total)}")
    note("P6: Faulhaber identity: norm(st_HD1(a,a+2)) - norm(W(a+2))"
         f" = {poly_str(diff)} == the total grammar inc for all a "
         "(path independence / L1, now symbolically at inc level)")

    # ---------- P7: monotonicity for a=0 too (concrete below) ----------
    # (2a+4 >= 4 for a>=0; 10a+18 >= 4; a=0 case inc 18 >= 4 -- P8)
    ok(le(A(0, 0, 0), A(2, 0, 4), Box("a", 0)),
       "P7: 0 <= 2a+4 on a>=0")
    note("P7: every step inc of the k=1 grammar is >= 4 for all "
         "a>=0 (2m >= 4 for m>=2; 10m-2 >= 18; a=0 single step 18)")

    # ---------- P10: visibility corollary at cap 20m ----------
    # 2m^2+6m-2 <= 20m  <=>  q(m) = 2m^2-14m-2 <= 0, m = a+2 >= 2
    def q(mv):
        return 2 * mv * mv - 14 * mv - 2
    vis_ms = [mv for mv in range(2, 8) if q(mv) <= 0]
    ok(vis_ms == [2, 3, 4, 5, 6, 7],
       f"P10: visible m list {vis_ms} != [2..7]")
    ok(q(8) > 0, "P10: q(8) > 0")
    # q increasing for m >= 8: q(m+1)-q(m) = 4m-12 > 0
    ok(all(4 * mv - 12 > 0 for mv in range(8, 20)),
       "P10: q increasing beyond m=8")
    # so q(m) > 0 for all m >= 8 (increasing from q(8) > 0)
    ok(all(q(mv) > 0 for mv in range(8, 60)),
       "P10: q positive for m in [8,60) (sanity)")
    note("P10: at cap 20m the visible members of the k=1 line are "
         "exactly m in [2,7] i.e. a in [0,5] (6 states): "
         "2m^2-14m-2 <= 0 holds for m=2..7, fails at m=8, and is "
         "strictly increasing for m >= 8 (q(m+1)-q(m)=4m-12>0) -- "
         "now UNIVERSAL, not window-limited.  General cap c*m: "
         "visible <=> 2m^2+(6-c)m-2 <= 0 on m >= 2")

    # ---------- P11: Theorem VIS corollary ----------
    note("P11: with the grammar now PROVED valid and monotone for "
         "all a>=0, Theorem VIS (K2310) applies to the k=1 line: "
         "r = inc on HD(a,1)(a+2) for every a>=0 and every cap "
         "(r >= inc by the last-prefix argument, r <= inc by this "
         "monotone grammar), so the census-visible members at cap "
         "c*m are EXACTLY {a >= 0: 2m^2+6m-2 <= c*m, m=a+2} -- the "
         "k=1 line is an eleventh proved family line with a "
         "closed-form visibility region")

    return {"P2_first_step": aff_strs(S1),
            "P3_middle_step": aff_strs(St1),
            "P4_final_state": aff_strs(Fin),
            "P5_total_inc": poly_str(total),
            "P6_norm_diff": poly_str(diff)}


def aff_strs(st):
    return [[f"{lo}", f"{hi}"] for (lo, hi) in st]


# ======================================================================
# P8/P9: concrete replays with the byte-exact published sym_apply.
# ======================================================================


def run_concrete():
    from q20_extract import W_blocks, sym_apply
    results = {}

    # ---- P8: the a=0 case (grammar [(0,1)], m=2) ----
    m = 2
    st = W_blocks(m)
    inc_total = 0
    for (i, j) in [(0, 1)]:
        x, y = st[i][0], st[j][1]
        inc_total += 2 * (y - x) + 2
        ok(2 * (y - x) + 2 >= 4, "P8: a=0 step inc >= 4")
        st = sym_apply(st, i, j)
        ok(st is not None, "P8: a=0 sym_apply None")
    want = ((-1, -1), (1, 1), (3, 7), (9, 9))
    ok(tuple(st) == want, f"P8: a=0 final {tuple(st)} != {want}")
    ok(inc_total == 18, f"P8: a=0 total inc {inc_total} != 18")
    ok(inc_total == 2 * 0 * 0 + 14 * 0 + 18, "P8: a=0 closed form")
    note("P8: the a=0 case replayed concretely with the published "
         "sym_apply: grammar [(0,1)] on W(2) reaches st_HD1(0,2) "
         "with total inc 18 = 2a^2+14a+18 at a=0, step inc 18 >= 4")

    # ---- P9: a in [1,40], EVERY intermediate state == S(t)|_(a,t) ----
    n_states = 0
    for a in range(1, 41):
        m = a + 2
        grammar = [(0, 0)] + [(0, 1)] * (a - 1) + [(0, 2)]
        st = W_blocks(m)
        cum = 0
        step_idx = 0
        for (i, j) in grammar:
            x, y = st[i][0], st[j][1]
            step = 2 * (y - x) + 2
            ok(step >= 4, f"P9: a={a} step {step_idx} inc {step} < 4")
            cum += step
            st = sym_apply(st, i, j)
            ok(st is not None, f"P9: a={a} step {step_idx} None")
            step_idx += 1
            n_states += 1
            # expected state after this step
            if step_idx == 1:
                exp = S_t(1)
            elif step_idx <= a:
                exp = S_t(step_idx)
            else:
                exp = None
            if exp is not None:
                # S_t(t_val) has no symbolic t; evaluate at (a, .)
                expc = tuple(((lo.ca * a + lo.c0), (hi.ca * a + hi.c0))
                             for (lo, hi) in exp)
                ok(tuple(st) == expc,
                   f"P9: a={a} step {step_idx} state {tuple(st)} != "
                   f"{expc}")
            else:
                wantf = ((-(a + 1), -(a + 1)), (1, 1),
                         (3, 4 * m - 1), (4 * m + 1, 4 * m + 1))
                ok(tuple(st) == wantf,
                   f"P9: a={a} final {tuple(st)} != {wantf}")
        ok(cum == 2 * a * a + 14 * a + 18,
           f"P9: a={a} cum {cum} != 2a^2+14a+18")
        ok(cum == (m * m + 8 * m + (a + 1) ** 2 - 3),
           f"P9: a={a} cum {cum} != inc_HD(a,1,m)")
    note(f"P9: concrete cross-check, a in [1,40] with the published "
         f"byte-exact sym_apply: EVERY intermediate state equals "
         f"the symbolic S(t) evaluated at (a,t) ({n_states} states "
         f"checked stepwise), every step inc >= 4, cumulative == "
         f"2a^2+14a+18 == inc_HD(a,1,m) == norm at every a")
    results["P9_states"] = n_states

    # ---- P12: beyond-the-window threshold sharpness (a = 6,7,8:
    #      beyond the cap-20m visible range; r == inc concretely) ----
    from q20_extract import bfs
    n_thr = 0
    for a in (6, 7, 8):
        m = a + 2
        inc = 2 * m * m + 6 * m - 2
        ok(inc > 20 * m, f"P12: a={a} inc {inc} not > 20m")
        st = ((-(a + 1), -(a + 1)), (1, 1),
              (3, 4 * m - 1), (4 * m + 1, 4 * m + 1))
        seen_hi = bfs(m, inc)[0]
        ok(st in seen_hi,
           f"P12: a={a} m={m} HD(a,1) NOT in census at cap == inc "
           f"== {inc} (reachability failure beyond the window)")
        seen_lo = bfs(m, inc - 1)[0]
        ok(st not in seen_lo,
           f"P12: a={a} m={m} HD(a,1) in census at cap inc-1 == "
           f"{inc - 1} (threshold not sharp)")
        n_thr += 1
    note("P12: beyond-the-window sharpness: for a=6,7,8 (m=8,9,10, "
         "inc = 174/214/258, all > 20m) the published BFS contains "
         "HD(a,1)(m) at cap == inc and NOT at cap == inc-1 -- the "
         "per-state admission threshold is exactly inc(X) beyond "
         "the cap-20m window too (r == inc concretely, matching "
         "the symbolic proof)")
    results["P12_thresholds"] = n_thr
    return results


# ======================================================================
# Main
# ======================================================================


def main():
    print("HD_K1 preamble: Theorem HD-k1 -- universal-a "
          "census-reachability of the HD k=1 line, symbolic proof")
    sym = run_symbolic()
    conc = run_concrete()
    log = {
        "theorem": "HD-k1 universal-a reachability",
        "status": "proved",
        "checks": CHECKS[0],
        "symbolic": sym,
        "concrete": conc,
        "notes": LOG,
    }
    with open("output/hd-k1-symbolic-log.json", "w") as f:
        json.dump(log, f, separators=(",", ":"))
    print(f"HD_K1_OK checks={CHECKS[0]}")


if __name__ == "__main__":
    main()
