#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem VIS: the census BFS is EXACTLY the inc sublevel set of the
reachable states -- universal census visibility for every proved family.

Setting (published census protocol, relative coords A=0): d = 2m,
W(m) = [0..m-1] u [m+1..4m]; unit exchange (sym_apply); the census
BFS (q20_extract.bfs) admits a neighbour iff its CUMULATIVE PATH inc
<= cap.  Addendum 10 of the 0110z session proved the visibility
ellipse for XR alone; this kit does the declared next step: the same
argument, stated once as a UNIVERSAL theorem and applied to every
proved family.

THEOREM VIS (proved; parts U/M machine-checked).
  Let census(m, C) be the published BFS state set (admission rule:
  cumulative PATH inc <= cap; the census semantics keep down-steps
  y < x as well, so path incs are NOT monotone in general).  Let
      r(X) = min over W(m)->X paths of (max prefix cumulative inc)
  (minimax path threshold; r = +inf if X unreachable).  Then:
  (i)  census(m, C) = { X : r(X) <= C }  for all m >= 1, C >= 0
       (definitional: the BFS explores every state and every
       admitted edge, so it discovers exactly the states reachable
       along a path whose every prefix stays <= C).
  (ii) r(X) >= inc(X) for every reachable X: the LAST prefix of any
       path is the path's total inc, which by path independence
       (L1 below) equals inc(X) = sum(X) - sum(W(m)).
  (iii) r(X) <= inc(X) for every FAMILY state X: the published
       family grammars (K2297..K2307) are MONOTONE (every step
       inc = 2(y-x)+2 >= 4 on the domain, proved symbolically in
       each kit and replayed concretely in part M), so along the
       grammar path every prefix has cumulative inc <= inc(X).
  Hence r(X) = inc(X) for every family state (ALL m, ALL caps --
       not window-limited), and therefore
  (iv) for every family F and every cap c*m, the census-visible
       members of F are EXACTLY {domain points: inc_F <= c*m} --
       the closed-form visibility regions of part R.  This is the
       universal form of the K2306 E2 ellipse argument, applied to
       all ten families (L/T/G/G~/W/V/RS/LD/XR/HD); the RS,
       LD and HD regions recite their kits, the unified
       census-level argument is the new content.
  (v)  On [1,110] the equality r = inc extends to EVERY census
       state (not just family states): re-derived here with an
       independent minimax Dijkstra (part U5, 0 exceptions),
       reproducing K2296 Theorem U4 on the same graphs.
  L1 (machine-checked coefficient-exact, part U1): one exchange
  step x -> x-1, y -> y+1 changes the norm by exactly
  (x-1)^2 - x^2 + (y+1)^2 - y^2 = 2(y-x)+2 -- the step inc IS the
  norm increment, for ALL x, y (up- and down-steps alike); hence
  cumulative inc telescopes to inc(final state) on every path
  (path independence).  Part U3 re-verifies L1/telescoping
  pointwise on EVERY census state and EVERY census edge of the
  full published range m in [1,110] at cap 20m, and counts the
  down-steps (the census admits them; monotonicity is a property
  of the family grammars, not of the census).

COROLLARY VIS-F (closed-form visibility regions, part R).
  For every proved family F with r = inc (K2297/K2298/K2299/
  K2301/K2302/K2304/K2305/K2306), the census-visible members of F at
  cap c*m are EXACTLY the domain points with inc_F <= c*m -- a
  closed-form polynomial inequality in the family parameters:
    L_k :  m^2 + (2k+2-2c)m + k^2+2k          <= 0   (recites R1)
    T_t :  (2t+2-c)m - 2t(t+1)                 <= 0   (T intervals)
    G_s :  m^2 - 2(c-2s+1)m                   <= 0   (split-ladder)
    G~_s:  m^2 + (4s-2c)m + 4s^2-8s+3          <= 0   (recites H1)
    W    :  m^2 + (2p+2a+2-2c)m + (p-a+1)^2-1  <= 0   (recites W2)
    V    :  m^2 + 2(pk+al+a+1-c)m + 2C_V       <= 0   (recites V4)
    RS   :  m^2 + (2+14f+2g+2gw-2c)m + 2C_RS   <= 0   (assembled
            here from the K2304 inc form; the K2304 kit proved
            r=inc and its cap-20 window accounting, the cap-c
            polynomial is assembled here)
    LD   :  inc_LD(a,c,s,t) <= c*m on the relation m(a,c,s,t)
            (assembled here from the K2305 inc form; explicit
            quadratic in (a,c,t) after substitution)
    XR   :  inc - 20m = 2(p^2+3pr+3r^2-p-9r-17) (ellipse, recites
            the K2306 E2 identity)
    HD   :  inc - 20m = 2(a^2+ak+k^2-4a-7k-5) (ellipse, recites
            the K2307 E2 identity)
  Each inc closed form is RE-DERIVED here from the block form by
  Faulhaber in a multivariate exact polynomial ring and compared
  with the published form coefficient-exact (part R), so the kit is
  independent of the earlier kits' derivations.

PART E (full-range biconditional, computed, m in [1,110], cap 20m).
  For every family: every domain point predicted visible
  (inc <= 20m) IS in the published census BFS and every predicted
  non-visible point is NOT; and every census state that solves the
  family template satisfies the family relation and domain (no
  shape-violating reachable state; violators would be logged as
  findings).  This extends the RS/LD/XR window biconditionals
  ([3,22]) to the FULL published range and recounts the per-family
  visible totals uniformly.

PART E2 (L_k degenerate extension, computed).
  The published K2297 parametric domain k=0..9, h>=1 allows two
  degenerations outside the proper 3-block template (k=0: B1/B2
  merge; h=1: B2 empty).  Both give 2-block states; the inc closed
  form extends (sqn(0,-1)=0, the k=0 merge preserves the set), and
  membership <==> inc <= 20m holds; the full-domain visible total
  is exactly the published 108 = 80 proper + 19 (k=0) + 9 (h=1).

PART F (FINDING: the HD shape's k=1 line, computed + finite
  grammar replay).  HD(a,1)(m) = {-(a+1)} u {1} u [3,4m-1] u
  {4m+1}, m=a+2: census-reachable (6 visible members a=0..5 --
  exactly the part-E HD-template findings), monotone grammar
  (0,1)[a=0] / (0,0),(0,1)^(a-1),(0,2)[a>=1], the K2307 inc closed
  form extends verbatim to k=1.  Universal-a reachability:
  CONJECTURE (grammar machine-checked a in [0,40]; affine pattern;
  K2307-style symbolic proof is the declared next step).

PART S (cap-sweep sharpness, computed).
  VIS predicts the per-state admission threshold is exactly inc(X):
  for sampled family states at caps far from 20m, X in census(m,C)
  iff C >= inc(X) -- verified pointwise at C = inc(X) and
  C = inc(X)-1.

Epistemic status: Theorem VIS proved (L1-L3 algebra + U3
mechanical); the family inc forms proved (Faulhaber identities,
part R); part E/S computed (finite complete enumeration of the
domain boxes on [1,110] / sampled caps).  Reachability of family
states is NOT reproved here (published kits); part E verifies the
BFS side.  11x11 empty board: UNKNOWN, untouched.  Verdicts: not
consumed.  check.py/build.py: not run (no repo checkout; fast-lane
convention, disclosed).

Output: FAMILY_VISIBILITY_OK on success; family-visibility-log.json
(byte-identical across runs).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

LOG = []
CHECKS = [0]


def ok(cond, msg, log=True):
    CHECKS[0] += 1
    if not cond:
        LOG.append("FAIL: " + msg)
        raise AssertionError(msg)
    if log:
        LOG.append(msg)


def note(msg):
    LOG.append(msg)


# ======================================================================
# Exact multivariate polynomial ring (monomial dicts, Fraction coeffs).
# ======================================================================

class Poly:
    """Multivariate polynomial; monomial key: tuple of (var, exp)."""

    def __init__(self, d=None):
        self.d = {}
        for k, v in (d or {}).items():
            v = Fraction(v)
            if v:
                self.d[k] = v

    @staticmethod
    def var(name):
        return Poly({((name, 1),): Fraction(1)})

    @staticmethod
    def const(k):
        k = Fraction(k)
        return Poly({(): k}) if k else Poly()

    def key(self, m):
        return tuple(sorted(m.items()))

    def __add__(self, o):
        o = poly(o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, Fraction(0)) + v
        return Poly(d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-poly(o))

    def __rsub__(self, o):
        return poly(o) + (-self)

    def __mul__(self, o):
        o = poly(o)
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                m2 = dict(k1)
                for var, e in k2:
                    m2[var] = m2.get(var, 0) + e
                m2 = {v: e for v, e in m2.items() if e}
                k = tuple(sorted(m2.items()))
                d[k] = d.get(k, Fraction(0)) + v1 * v2
        return Poly(d)

    def __rmul__(self, o):
        return self * o

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        r = Poly.const(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return self.d == poly(o).d

    def __repr__(self):
        return "Poly(" + repr(self.d) + ")"


def poly(x):
    return x if isinstance(x, Poly) else Poly.const(x)


def F2(n):
    """Faulhaber: sum_{i=1}^{n} i^2 = n^3/3 + n^2/2 + n/6 (exact)."""
    n = poly(n)
    return n ** 3 * Fraction(1, 3) + n ** 2 * Fraction(1, 2) \
        + n * Fraction(1, 6)


def sqn(lo, hi):
    """sum_{i=lo}^{hi} i^2 as a Poly (lo <= hi on the domain)."""
    return F2(poly(hi)) - F2(poly(lo) - 1)


def norm_poly(blocks):
    return sum((sqn(lo, hi) for lo, hi in blocks), Poly())


# ======================================================================
# Numeric helpers (published q20_extract for BFS/sym_apply).
# ======================================================================

def ssum(st):
    return sum(b * b for (lo, hi) in st for b in range(lo, hi + 1))


def norm_num(st, m):
    return ssum(st) - ssum(((0, m - 1), (m + 1, 4 * m)))


# ======================================================================
# Family inc forms: published closed forms (numeric, exact Fractions).
# ======================================================================

def inc_L(k, m):
    return Fraction((m + k) * (m + k + 2), 2)


def inc_T(t, m):
    return 2 * (t + 1) * (m - t)


def inc_G(s, m):
    return Fraction(m * m, 2) + (2 * s - 1) * m


def inc_Gt(s, m):
    return (Fraction(m * m, 2) + 2 * s * m + 2 * s * s - 4 * s
            + Fraction(3, 2))


def inc_W(p, a, m):
    return (Fraction(m * m, 2) + (p + a + 1) * m
            + Fraction((p - a + 1) ** 2 - 1, 2))


def m0_of(p, k, a, l):
    return p + 5 + (k - 1) * (p + 1) + a + k + l * (a + 2)


def inc_V(p, k, a, l, m):
    B = p * k + a * l + a + 1
    C = ((p + 2) * k * (p - a - Fraction(p * k, 2) - a * l)
         + Fraction(a * (a + 2), 2) * (1 - l * l))
    return Fraction(m * m, 2) + B * m + C


def inc_RS(g, w, f, m):
    B = 1 + 7 * f + g + g * w
    C0 = (3 * f + g - Fraction(3 * f * f, 2) + f * g
          + Fraction(g * g, 2))
    C = C0 if w == 0 else (C0 + f * g * w - g * w * w
                           - Fraction(g * g * w * w, 2))
    return Fraction(m * m, 2) + B * m + C


def inc_LD(s, a, c, t, m):
    if s == 0:
        return (m * m + (a + 1) ** 2 + c * c - 3 * t * t - 12 * t
                - 14)
    return (m * m + (a + 1) ** 2 + c * c + (c - 1) ** 2 - 3 * t * t
            - 18 * t - 29)


def inc_XR(p, r, m):
    return m * m + 8 * m + (p + 1) ** 2 - 3 * r * r - 6 * r - 3


def inc_HD(a, k, m):
    return m * m + 8 * m + (a + 1) ** 2 + (k - 2) ** 2 - 4


# ======================================================================
# Family state generators (numeric; block tuples, sorted).
# ======================================================================

def st_L(k, m):
    h = (m - k) // 2
    return ((-k - 1, -k - 1), (0, h - 2), (h + 1, 4 * m))


def st_T(t, m):
    return ((-1, t - 1), (t + 1, m - 2 - t), (m - t, 4 * m))


def st_G(s, m):
    h = m // 2
    return ((-s, -s + 1), (1, h - s - 1), (h - s + 2, 4 * m))


def st_Gt(s, m):
    h = (m - 2 * s + 1) // 2
    return ((-2 * s + 1, -2 * s + 1), (-1, -1), (1, h - 2),
            (h + 1, 4 * m))


def st_W(p, a, m):
    d = (m - p - a) // 2
    return ((-1 - p, -1 - p), (-a, -a), (1, d - 2), (d + 1, 4 * m))


def st_V(p, k, a, l, h):
    m = 2 * h + m0_of(p, k, a, l)
    S = (k - 1) * (p + 1) + a
    return ((-1 - p, -p + k - 2), (k - 1 - a, k + l - 1 - a),
            (k + l, k + l + h),
            (m - 2 - p - S - l * (a + 1) - h, 4 * m)), m


def st_RS(g, w, f, m):
    e = (m - 2 - g - w * (g + 2) - f) // 2
    b1 = (-(g + 1), -(g + 1)) if w == 0 \
        else (-(g + 1), -g + w - 1)
    return (b1, (w, w + e + f - 1), (w + e + f + 2, 4 * m - f),
            (4 * m - f + 2, 4 * m + 1))


def st_LD(s, a, c, t, m):
    if s == 0:
        return ((-(a + 1), -(a + 1)), (-c, -c), (0, t),
                 (4 + t, 4 * m))
    return ((-(a + 1), -(a + 1)), (-c, -c + 1), (1, 1 + t),
             (5 + t, 4 * m))


def st_XR(p, r, m):
    return ((-(p + 1), -(p + 1)), (-1, r - 1), (r + 3, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def st_HD(a, k, m):
    return ((-(a + 1), -(a + 1)), (2 - k, 2 - k), (3, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


# ======================================================================
# Part R: inc closed forms re-derived by Faulhaber (coefficient-exact)
# + visibility regions (symbolic cap c), recitations included.
# ======================================================================

def _W_blocks_poly(m):
    return [(poly(0), m - 1), (m + 1, 4 * m)]


def _inc_poly(blocks, m):
    return norm_poly(blocks) - norm_poly(_W_blocks_poly(m))


def run_regions():
    c = Poly.var("c")

    def chk(name, got, want):
        ok(got == want, f"R: {name} inc identity FAILED", log=False)
        note(f"R: {name} inc closed form re-derived by Faulhaber, "
             f"coefficient-exact ({len(got.d)} monomials)")

    def chk_region(name, got, want, src_note):
        ok(got == want, f"R: {name} region identity FAILED",
           log=False)
        note(f"R: {name} visibility region identity coefficient-"
             f"exact ({src_note})")
    # ---- L_k: m = k + 2h --------------------------------------------
    k, h = Poly.var("k"), Poly.var("h")
    m = k + 2 * h
    got = _inc_poly([(-k - 1, -k - 1), (0, h - 2), (h + 1, 4 * m)], m)
    want = Fraction(1, 2) * (m + k) * (m + k + 2)
    chk("L_k", got, want)
    # region (recites Corollary R1)
    chk_region("L_k/R1", 2 * (got - c * m),
               m ** 2 + (2 * k + 2 - 2 * c) * m + k ** 2 + 2 * k,
               "recites published Corollary R1")

    # ---- T_t: free m -------------------------------------------------
    t, m = Poly.var("t"), Poly.var("m")
    got = _inc_poly([(-1, t - 1), (t + 1, m - 2 - t), (m - t, 4 * m)],
                    m)
    chk("T_t", got, 2 * (t + 1) * (m - t))
    chk_region("T_t", got - c * m,
               (2 * t + 2 - c) * m - 2 * t * (t + 1),
               "recites the published T intervals")

    # ---- G_s (even split ladder): m = 2u -----------------------------
    s, u = Poly.var("s"), Poly.var("u")
    m = 2 * u
    got = _inc_poly([(-s, -s + 1), (1, u - s - 1), (u - s + 2, 4 * m)],
                    m)
    want = Fraction(1, 2) * m ** 2 + (2 * s - 1) * m
    chk("G_s", got, want)
    chk_region("G_s", 2 * (got - c * m),
               m ** 2 - 2 * (c - 2 * s + 1) * m,
               "recites published Corollary H1 (even)")

    # ---- G~_s (odd split ladder): m = 2h + 2s - 1 --------------------
    s, h = Poly.var("s"), Poly.var("h")
    m = 2 * h + 2 * s - 1
    got = _inc_poly([(-2 * s + 1, -2 * s + 1), (-1, -1),
                     (1, h - 2), (h + 1, 4 * m)], m)
    want = (Fraction(1, 2) * m ** 2 + 2 * s * m + 2 * s ** 2 - 4 * s
            + Fraction(3, 2))
    chk("G~_s", got, want)
    chk_region("G~_s/H1", 2 * (got - c * m),
               m ** 2 + (4 * s - 2 * c) * m + 4 * s ** 2 - 8 * s + 3,
               "recites published Corollary H1 (odd)")

    # ---- W(p,a): m = p + a + 2d --------------------------------------
    p, a, d = Poly.var("p"), Poly.var("a"), Poly.var("d")
    m = p + a + 2 * d
    got = _inc_poly([(-1 - p, -1 - p), (-a, -a), (1, d - 2),
                     (d + 1, 4 * m)], m)
    want = (Fraction(1, 2) * m ** 2 + (p + a + 1) * m
            + Fraction(1, 2) * ((p - a + 1) ** 2 - 1))
    chk("W", got, want)
    chk_region("W/W2", 2 * (got - c * m),
               m ** 2 + (2 * p + 2 * a + 2 - 2 * c) * m
               + (p - a + 1) ** 2 - 1,
               "recites published Corollary W2")

    # ---- V(p,k,a,l): m = 2h + M0 -------------------------------------
    p, k, a, l, h = (Poly.var("p"), Poly.var("k"), Poly.var("a"),
                     Poly.var("l"), Poly.var("h"))
    M0 = (p + 5 + (k - 1) * (p + 1) + a + k + l * (a + 2))
    m = 2 * h + M0
    S = (k - 1) * (p + 1) + a
    got = _inc_poly([(-1 - p, -p + k - 2), (k - 1 - a, k + l - 1 - a),
                     (k + l, k + l + h),
                     (m - 2 - p - S - l * (a + 1) - h, 4 * m)], m)
    B = p * k + a * l + a + 1
    Cv = ((p + 2) * k * (p - a - Fraction(1, 2) * p * k - a * l)
          + Fraction(1, 2) * a * (a + 2) * (1 - l ** 2))
    want = Fraction(1, 2) * m ** 2 + B * m + Cv
    chk("V", got, want)
    chk_region("V/V4", 2 * (got - c * m),
               m ** 2 + 2 * (B - c) * m + 2 * Cv,
               "recites published Corollary V4")

    # ---- RS: w = 0 ----------------------------------------------------
    m, g, f = Poly.var("m"), Poly.var("g"), Poly.var("f")
    e = Fraction(1, 2) * (m - 2 - g - f)
    got = _inc_poly([(-(g + 1), -(g + 1)), (0, e + f - 1),
                     (e + f + 2, 4 * m - f),
                     (4 * m - f + 2, 4 * m + 1)], m)
    C0 = (3 * f + g - Fraction(3, 2) * f ** 2 + f * g
          + Fraction(1, 2) * g ** 2)
    want = Fraction(1, 2) * m ** 2 + (1 + 7 * f + g) * m + C0
    chk("RS(w=0)", got, want)
    reg0 = 2 * (got - c * m)
    chk_region("RS(w=0)", reg0,
               m ** 2 + (2 + 14 * f + 2 * g - 2 * c) * m + 2 * C0,
               "assembled here from the K2304 inc form")

    # ---- RS: w >= 1 ---------------------------------------------------
    m, g, w, f = (Poly.var("m"), Poly.var("g"), Poly.var("w"),
                  Poly.var("f"))
    e = Fraction(1, 2) * (m - 2 - g - w * (g + 2) - f)
    got = _inc_poly([(-(g + 1), -g + w - 1), (w, w + e + f - 1),
                     (w + e + f + 2, 4 * m - f),
                     (4 * m - f + 2, 4 * m + 1)], m)
    C1 = C0 + f * g * w - g * w ** 2 - Fraction(1, 2) * g ** 2 * w ** 2
    want = (Fraction(1, 2) * m ** 2 + (1 + 7 * f + g + g * w) * m
            + C1)
    chk("RS(w>=1)", got, want)
    reg1 = 2 * (got - c * m)
    chk_region("RS(w>=1)", reg1,
               m ** 2 + (2 + 14 * f + 2 * g + 2 * g * w - 2 * c) * m
               + 2 * C1,
               "assembled here from the K2304 inc form")
    # NEW regions at c=20, explicit monomial expansion for the record
    for (nm, reg) in (("RS(w=0)", reg0), ("RS(w>=1)", reg1)):
        r20 = reg
        for var, val in (("c", 20),):
            r20 = subst_const(r20, var, val)
        note(f"R: {nm} region at c=20: "
             + poly_str(r20) + " <= 0")

    # ---- LD: s = 0, m = a + c + 7 + 3t --------------------------------
    a, cc, t = Poly.var("a"), Poly.var("cc"), Poly.var("t")
    m = a + cc + 7 + 3 * t
    got = _inc_poly([(-(a + 1), -(a + 1)), (-cc, -cc), (0, t),
                     (4 + t, 4 * m)], m)
    want = (m ** 2 + (a + 1) ** 2 + cc ** 2 - 3 * t ** 2 - 12 * t
            - 14)
    chk("LD(s=0)", got, want)
    reg = got - c * m
    r20 = subst_const(reg, "c", 20)
    note("R: LD(s=0) region at c=20 (in a,c,t): "
         + poly_str(r20) + " <= 0")

    # ---- LD: s = 1, m = a + 2c + 9 + 3t -------------------------------
    m = a + 2 * cc + 9 + 3 * t
    got = _inc_poly([(-(a + 1), -(a + 1)), (-cc, -cc + 1),
                     (1, 1 + t), (5 + t, 4 * m)], m)
    want = (m ** 2 + (a + 1) ** 2 + cc ** 2 + (cc - 1) ** 2
            - 3 * t ** 2 - 18 * t - 29)
    chk("LD(s=1)", got, want)
    reg = got - c * m
    r20 = subst_const(reg, "c", 20)
    note("R: LD(s=1) region at c=20 (in a,c,t): "
         + poly_str(r20) + " <= 0")

    # ---- XR: m = p + 3r + 4 -------------------------------------------
    p, r = Poly.var("p"), Poly.var("r")
    m = p + 3 * r + 4
    got = _inc_poly([(-(p + 1), -(p + 1)), (-1, r - 1),
                     (r + 3, 4 * m - 1), (4 * m + 1, 4 * m + 1)], m)
    want = m ** 2 + 8 * m + (p + 1) ** 2 - 3 * r ** 2 - 6 * r - 3
    chk("XR", got, want)
    chk_region("XR/E2", got - 20 * m,
               2 * (p ** 2 + 3 * p * r + 3 * r ** 2 - p - 9 * r - 17),
               "recites the K2306 E2 ellipse identity")

    # ---- HD: m = a + k + 1 (K2307) ------------------------------------
    a, k = Poly.var("a"), Poly.var("k")
    m = a + k + 1
    got = _inc_poly([(-(a + 1), -(a + 1)), (2 - k, 2 - k),
                     (3, 4 * m - 1), (4 * m + 1, 4 * m + 1)], m)
    want = m ** 2 + 8 * m + (a + 1) ** 2 + (k - 2) ** 2 - 4
    chk("HD", got, want)
    chk_region("HD/E2", got - 20 * m,
               2 * (a ** 2 + a * k + k ** 2 - 4 * a - 7 * k - 5),
               "recites the K2307 E2 ellipse identity")
    print("REGIONS OK (12 identities + 9 recitations)")


def subst_const(f, var, val):
    """Replace monomial variable `var` by the constant val."""
    out = Poly()
    for mono, co in f.d.items():
        d = dict(mono)
        e = d.pop(var, 0)
        g = Poly({tuple(sorted(d.items())): co}) * (val ** e)
        out = out + g
    return out


def poly_str(f):
    terms = []
    for mono in sorted(f.d):
        co = f.d[mono]
        if not mono:
            terms.append(str(co))
            continue
        parts = [] if co == 1 else [str(co)]
        for var, e in mono:
            parts.append(var if e == 1 else f"{var}^{e}")
        terms.append("*".join(parts))
    return " + ".join(terms) if terms else "0"


# ======================================================================
# Part U: Theorem VIS -- the universal census identity.
# ======================================================================

def run_universal(census):
    from q20_extract import W_blocks, sym_apply
    # U1: the step inc IS the norm increment (polynomial identity,
    # valid for ALL x, y -- up- and down-steps alike)
    x, y = Poly.var("x"), Poly.var("y")
    lhs = (x - 1) ** 2 - x ** 2 + (y + 1) ** 2 - y ** 2
    ok(lhs == 2 * (y - x) + 2,
       "U1: step inc == norm increment identity FAILED", log=False)
    note("U1: (x-1)^2 - x^2 + (y+1)^2 - y^2 == 2(y-x)+2 "
         "(coefficient-exact, all x,y): the step inc IS the norm "
         "increment (L1); cumulative inc telescopes to inc(X) on "
         "every path (path independence, L2)")
    # U3: pointwise re-verification on the FULL published range
    n_states = n_edges = n_down = n_sub4 = 0
    for m in range(1, MHI + 1):
        seen = census[m]
        cap = 20 * m
        Wn = ssum(W_blocks(m))
        for st, rec in seen.items():
            ok(rec == ssum(st) - Wn,
               f"U3: m={m} {st} recorded inc {rec} != norm inc",
               log=False)
            n_states += 1
        for st, base in seen.items():
            nb = len(st)
            for i in range(nb):
                for j in range(nb):
                    x0 = st[i][0]
                    y0 = st[j][1]
                    if x0 == y0 or x0 == y0 + 2:
                        continue
                    step = 2 * (y0 - x0) + 2
                    if step < 0:
                        n_down += 1
                    elif step < 4:
                        n_sub4 += 1
                    if base + step > cap:
                        continue
                    nw = sym_apply(st, i, j)
                    ok(nw is not None,
                       f"U3: m={m} {st} step ({i},{j}) sym_apply "
                       "None", log=False)
                    ok(nw in seen,
                       f"U3: m={m} {st} step ({i},{j}) admitted "
                       f"neighbour {nw} missing from census",
                       log=False)
                    ok(seen[nw] == base + step,
                       f"U3: m={m} {st} step ({i},{j}) -> {nw}: "
                       f"discovery inc {seen[nw]} != {base}+{step} "
                       "(path independence)", log=False)
                    n_edges += 1
    note(f"U3: full-range pointwise verification m in [1,{MHI}] cap "
         f"20m: {n_states} census states (recorded inc == norm inc), "
         f"{n_edges} census edges (admission closure + cross-path "
         f"inc equality).  Down-steps (step inc < 0): {n_down}; "
         f"0 <= step < 4: {n_sub4} -- the census is NOT monotone "
         f"along arbitrary paths; monotonicity is a property of the "
         f"family grammars (part M)")
    # U5: minimax Dijkstra (independent re-derivation of K2296 U4)
    import heapq
    n_r = 0
    for m in range(1, MHI + 1):
        seen = census[m]
        cap = 20 * m
        r = {st: None for st in seen}
        W = W_blocks(m)
        r[W] = 0
        pq = [(0, W)]
        while pq:
            ru, u = heapq.heappop(pq)
            if r[u] is not None and ru > r[u]:
                continue
            nb = len(u)
            base = seen[u]
            for i in range(nb):
                for j in range(nb):
                    x0 = u[i][0]
                    y0 = u[j][1]
                    if x0 == y0 or x0 == y0 + 2:
                        continue
                    step = 2 * (y0 - x0) + 2
                    if base + step > cap:
                        continue
                    nw = sym_apply(u, i, j)
                    if nw is None or nw not in seen:
                        continue
                    cand = max(r[u], seen[nw])
                    if r[nw] is None or cand < r[nw]:
                        r[nw] = cand
                        heapq.heappush(pq, (cand, nw))
        for st in seen:
            ok(r[st] is not None and r[st] == seen[st],
               f"U5: m={m} {st} minimax r={r[st]} != inc "
               f"{seen[st]}", log=False)
            n_r += 1
    note(f"U5: minimax Dijkstra (r[v] = min over paths of max "
         f"prefix inc; relax max(r[u], inc[v]) with the "
         f"path-independent inc values) on every census graph "
         f"m in [1,{MHI}]: r(X) == inc(X) for all {n_r} census "
         f"states, 0 exceptions -- independent re-derivation of "
         f"K2296 Theorem U4 on the same graphs")
    note("U4: Theorem VIS: census(m,C) == {X: r(X) <= C} "
         "(definitional); r(X) >= inc(X) always (last prefix); "
         "r(X) <= inc(X) on every family state by the monotone "
         "grammars (part M) -- hence r == inc on all family "
         "states, all m, all caps, and the part-R regions are the "
         "exact census-visible slices for every cap c*m; on "
         "[1,110] r == inc holds for EVERY census state (U5)")
    print(f"UNIVERSAL OK ({n_states} states, {n_edges} edges, "
          f"{n_r} minimax checks)")


# ======================================================================
# Part M: monotone grammar replays (the r <= inc witnesses).
# ======================================================================

def _replay(m, grammar, want_state, want_inc, tag):
    from q20_extract import W_blocks, sym_apply
    st = W_blocks(m)
    cum = 0
    for (i, j) in grammar:
        x, y = st[i][0], st[j][1]
        step = 2 * (y - x) + 2
        ok(step >= 4,
           f"M[{tag}]: m={m} step ({i},{j}) inc {step} < 4 "
           "(grammar not monotone)", log=False)
        cum += step
        st = sym_apply(st, i, j)
        ok(st is not None,
           f"M[{tag}]: m={m} step ({i},{j}) sym_apply None",
           log=False)
    ok(tuple(st) == want_state,
       f"M[{tag}]: m={m} replay final {tuple(st)} != {want_state}",
       log=False)
    ok(cum == want_inc,
       f"M[{tag}]: m={m} path inc {cum} != closed form {want_inc}",
       log=False)
    ok(cum == norm_num(want_state, m),
       f"M[{tag}]: m={m} path inc {cum} != norm", log=False)


def run_grammars():
    n = [0]

    def rep(m, grammar, st, inc, tag):
        _replay(m, grammar, st, inc, tag)
        n[0] += 1

    # L_k (k >= 1; L_0 degenerates: B1={-1} adjacent to B2's 0,
    # not a 3-block state): (0,0),(0,1)xk,(1,1),(2,2)x(h-2)
    for k in (1, 2, 5, 9):
        for h in (2, 5, 10):
            m = k + 2 * h
            g = [(0, 0)] + [(0, 1)] * k + [(1, 1)] \
                + [(2, 2)] * (h - 2)
            rep(m, g, st_L(k, m), inc_L(k, m), "L_k")
    # T_t: (0,0),(1,1)xt
    for t in (0, 1, 5, 10, 17):
        for m in (2 * t + 3, 2 * t + 11, 41):
            rep(m, [(0, 0)] + [(1, 1)] * t, st_T(t, m),
                inc_T(t, m), "T_t")
    # G_s: (0,0),(0,1)x(s-1),(1,1),(1,2)x(s-1),(1,1),(2,2)x(h-s-2)
    for s in (2, 3, 5):
        for m in (2 * s + 4, 2 * s + 12, 40):
            h = m // 2
            g = ([(0, 0)] + [(0, 1)] * (s - 1) + [(1, 1)]
                 + [(1, 2)] * (s - 1) + [(1, 1)]
                 + [(2, 2)] * (h - s - 2))
            rep(m, g, st_G(s, m), inc_G(s, m), "G_s")
    # G~_s: (0,0),(0,1)x(2s-2),(1,1),(1,2),(2,2),(3,3)x(h-3)
    for s in (2, 3, 5):
        for m in (2 * s + 5, 2 * s + 13, 41):
            h = (m - 2 * s + 1) // 2
            g = ([(0, 0)] + [(0, 1)] * (2 * s - 2) + [(1, 1),
                 (1, 2), (2, 2)] + [(3, 3)] * (h - 3))
            rep(m, g, st_Gt(s, m), inc_Gt(s, m), "G~_s")
    # W: (0,0),(0,1)xp,(1,1),(1,2)xa,(2,2),(3,3)xh
    for (p, a) in ((2, 1), (5, 2), (5, 4), (8, 1), (7, 3)):
        for m in (p + a + 6, p + a + 14, 30):
            if (m - p - a) % 2:
                continue
            h = (m - 6 - p - a) // 2
            g = ([(0, 0)] + [(0, 1)] * p + [(1, 1)]
                 + [(1, 2)] * a + [(2, 2)] + [(3, 3)] * h)
            rep(m, g, st_W(p, a, m), inc_W(p, a, m), "W")
    # V: (0,0),(0,1)xp,(1,1),[(1,2)xp,(1,1)]x(k-1),(1,2)xa,(2,2),
    #     [(2,3)xa,(2,2)]xl,(3,3)xh
    for (p, k, a, l) in ((2, 1, 1, 0), (5, 1, 2, 0), (3, 2, 1, 0),
                        (4, 1, 1, 2), (5, 3, 2, 1)):
        for h in (0, 1, 3):
            st, m = st_V(p, k, a, l, h)
            g = ([(0, 0)] + [(0, 1)] * p + [(1, 1)])
            for _ in range(k - 1):
                g += [(1, 2)] * p + [(1, 1)]
            g += [(1, 2)] * a + [(2, 2)]
            for _ in range(l):
                g += [(2, 3)] * a + [(2, 2)]
            g += [(3, 3)] * h
            rep(m, g, st, inc_V(p, k, a, l, m), "V")
    # RS: four grammar cases (rs_family.py)
    for (g_, w_, f_, m_) in ((1, 0, 1, 6), (2, 1, 1, 11),
                             (3, 0, 2, 9), (1, 0, 2, 5),
                             (2, 2, 1, 13), (3, 0, 3, 6)):
        g, w, f, m = g_, w_, f_, m_
        if (m - 2 - g - w * (g + 2) - f) % 2:
            continue
        e = (m - 2 - g - w * (g + 2) - f) // 2
        if e >= 1:
            gr = ([(0, 0)] + [(0, 1)] * g + [(1, 1)])
            for _ in range(w):
                gr += [(1, 2)] * g + [(1, 1)]
            gr += [(2, 2)] * (e - 1) + [(2, 3)] * f
        elif e == 0 and w == 0:
            gr = [(0, 0)] + [(0, 1)] * g + [(1, 2)] \
                + [(2, 3)] * (f - 1)
        elif e == 0 and w >= 1:
            gr = ([(0, 0)] + [(0, 1)] * g + [(1, 1)])
            for _ in range(w - 1):
                gr += [(1, 2)] * g + [(1, 1)]
            gr += [(1, 2)] * g + [(1, 2)] + [(2, 3)] * (f - 1)
        else:
            gr = ([(0, 0)] + [(0, 1)] * (g - 1) + [(0, 2),
                 (1, 2)] + [(2, 3)] * (f - 2))
        rep(m, gr, st_RS(g, w, f, m), inc_RS(g, w, f, m), "RS")
    # LD: s=0/s=1 grammars (ld_symbolic.py)
    for (s, a, c, t) in ((0, 3, 2, 0), (0, 6, 2, 3), (1, 3, 2, 0),
                         (1, 5, 2, 2), (1, 4, 3, 1)):
        m = a + c + 7 + 3 * t if s == 0 else a + 2 * c + 9 + 3 * t
        gr = ([(0, 0)] + [(0, 1)] * a + [(1, 1)]
              + [(1, 2)] * c + [(2, 2), (2, 3)])
        if s == 1:
            gr += [(2, 3)] * (c - 1) + [(2, 2), (2, 3)]
        gr += [(3, 3), (3, 4)] * t
        rep(m, gr, st_LD(s, a, c, t, m), inc_LD(s, a, c, t, m),
            "LD")
    # XR: (0,0),(0,1)^p,(1,1),(1,2),[(2,2),(2,3)]^r
    for (p, r) in ((2, 0), (3, 1), (5, 2), (2, 3)):
        m = p + 3 * r + 4
        gr = ([(0, 0)] + [(0, 1)] * p + [(1, 1), (1, 2)]
              + [(2, 2), (2, 3)] * r)
        rep(m, gr, st_XR(p, r, m), inc_XR(p, r, m), "XR")
    # HD (K2307): (0,0),(0,1)^a,[(1,1) iff k>=3],(1,2)^(k-2 if
    # k>=3 else 1) -- at k=2 the single (1,2) both creates the
    # walker {0} and splits B3's max 4m -> {4m+1}
    for (a_, k_) in ((1, 2), (3, 2), (5, 2), (2, 3), (4, 3),
                     (3, 4), (4, 4), (5, 6)):
        a, k = a_, k_
        m = a + k + 1
        gr = [(0, 0)] + [(0, 1)] * a
        if k >= 3:
            gr += [(1, 1)]
        gr += [(1, 2)] * (k - 2 if k >= 3 else 1)
        rep(m, gr, st_HD(a, k, m), inc_HD(a, k, m), "HD")
    note(f"M: {n[0]} monotone grammar replays with the published "
         f"byte-exact sym_apply: every step inc >= 4, cumulative "
         f"== closed form == norm difference, final state == the "
         f"family form -- the r(X) <= inc(X) witnesses for all "
         f"ten families")
    print(f"GRAMMARS OK ({n[0]} replays)")


# ======================================================================
# Part E: full-range biconditional + template solver scan.
# ======================================================================

MHI = 110


def iter_L():
    # domain: k >= 1 (L_0 degenerates: B1={-1} adjacent to B2's 0),
    # h = (m-k)/2 >= 2 (B2 = [0, h-2] nonempty) -> m >= k+4
    for k in range(1, MHI - 3):
        for m in range(k + 4, MHI + 1):
            if (m - k) % 2:
                continue
            yield m, (k,), st_L(k, m), inc_L(k, m)


def iter_T():
    for t in range(0, (MHI - 3) // 2 + 1):
        for m in range(2 * t + 3, MHI + 1):
            yield m, (t,), st_T(t, m), inc_T(t, m)


def iter_G():
    for s in range(2, (MHI - 4) // 2 + 1):
        for m in range(2 * s + 4, MHI + 1, 2):
            yield m, (s,), st_G(s, m), inc_G(s, m)


def iter_Gt():
    for s in range(2, (MHI - 5) // 2 + 1):
        for m in range(2 * s + 5, MHI + 1, 2):
            yield m, (s,), st_Gt(s, m), inc_Gt(s, m)


def iter_W():
    for a in range(1, (MHI - 6) // 2 + 1):
        for p in range(a + 1, MHI - 6 - a + 1):
            for m in range(p + a + 6, MHI + 1, 2):
                yield m, (p, a), st_W(p, a, m), inc_W(p, a, m)


def iter_V():
    for a in range(1, 53):
        for k in range(1, 37):
            for l in range(0, 37):
                pl = (106 - 2 * k - a - l * (a + 2)) // k
                for p in range(a + 1, pl + 1):
                    M0 = m0_of(p, k, a, l)
                    if M0 > MHI:
                        break
                    for h in range(0, (MHI - M0) // 2 + 1):
                        st, m = st_V(p, k, a, l, h)
                        yield m, (p, k, a, l, h), st, \
                            inc_V(p, k, a, l, m)


def iter_RS():
    # domain (rs_family.py): g >= 1, w >= 0, f >= 1,
    # e >= e_min = max(1-f, -1) (e = -1 only with w = 0); PLUS the
    # B3-nonemptiness consequence w+e+f+2 <= 4m-f, i.e.
    # f <= (7m + g(1+w) - 2)/3 (algebraic, keeps all four blocks
    # proper; automatic in the published census window [3,22],
    # binding only at tiny m for large f)
    for g in range(1, MHI - 1):
        for w in range(0, (MHI - 4) // (g + 2) + 1):
            for f in range(1, MHI - 1):
                if f == 1:
                    emin = 0
                elif w == 0:
                    emin = -1
                else:
                    emin = 1 - f
                m_par = 2 + g + w * (g + 2) + f + 2 * emin
                mb3 = -(-(3 * f + 2 - g - w * g) // 7)
                m0 = max(m_par, mb3)
                if (m0 - m_par) % 2:
                    m0 += 1
                if m0 > MHI:
                    break
                for m in range(m0, MHI + 1, 2):
                    yield m, (g, w, f), st_RS(g, w, f, m), \
                        inc_RS(g, w, f, m)


def iter_LD():
    for s in (0, 1):
        for c in range(2, 55):
            for t in range(0, 35):
                for a in range(c + 1, MHI + 1):
                    if s == 0:
                        m = a + c + 7 + 3 * t
                    else:
                        m = a + 2 * c + 9 + 3 * t
                    if m > MHI:
                        break
                    yield m, (s, a, c, t), st_LD(s, a, c, t, m), \
                        inc_LD(s, a, c, t, m)


def iter_XR():
    for p in range(2, MHI - 3):
        for r in range(0, (MHI - 4) // 3 + 1):
            m = p + 3 * r + 4
            if m > MHI:
                break
            yield m, (p, r), st_XR(p, r, m), inc_XR(p, r, m)


def iter_HD():
    # domain (K2307): k >= 2, a >= k-1, m = a+k+1
    for k in range(2, MHI):
        for a in range(k - 1, MHI - k):
            m = a + k + 1
            if m > MHI:
                break
            yield m, (a, k), st_HD(a, k, m), inc_HD(a, k, m)


# ---- template solvers: census state -> (params, relation_ok, domain_ok)
# (relation/domain violations are logged as FINDINGS, not failures:
#  they would be new facts about reachable states, not VIS errors)

def solve_L(st, m):
    if len(st) != 3:
        return None
    b1, b2, b3 = st
    if b3[1] != 4 * m or b2[0] != 0 or b1[0] != b1[1]:
        return None
    k = m - 2 * b3[0] + 2
    if b1[0] != -k - 1 or b2[1] != b3[0] - 3:
        return None
    return (k,), True, (k >= 0 and b2[1] >= 0)


def solve_T(st, m):
    if len(st) != 3:
        return None
    b1, b2, b3 = st
    if b1[0] != -1 or b3[1] != 4 * m:
        return None
    t = b1[1] + 1
    if b2 != (t + 1, m - 2 - t) or b3[0] != m - t:
        return None
    return (t,), True, (t >= 0 and m >= 2 * t + 3)


def solve_G(st, m):
    if len(st) != 3:
        return None
    b1, b2, b3 = st
    if b1[1] != b1[0] + 1 or b2[0] != 1 or b3[1] != 4 * m:
        return None
    s = -b1[0]
    if b3[0] != b2[1] + 3:
        return None
    rel = (2 * (b3[0] + s - 2) == m)
    return (s,), rel, (s >= 2 and b2[1] >= 1)


def solve_Gt(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b2 != (-1, -1) or b1[0] != b1[1] or b3[0] != 1 \
            or b4[1] != 4 * m:
        return None
    if (1 - b1[0]) % 2:
        return None
    s = (1 - b1[0]) // 2
    h = b4[0] - 1
    if b3[1] != h - 2:
        return None
    rel = (2 * h == m - 2 * s + 1)
    return (s,), rel, (s >= 2 and h >= 3)


def solve_W(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1] or b2[0] != b2[1] or b3[0] != 1 \
            or b4[1] != 4 * m:
        return None
    if b3[1] != b4[0] - 3:
        return None
    # two singleton assignments; at most one satisfies the domain
    for (s1, s2) in ((b1, b2), (b2, b1)):
        p = -s1[0] - 1
        a = -s2[0]
        if 1 <= a <= p - 1 and p + a == m + 2 - 2 * b4[0] \
                and b4[0] >= 4:
            return (p, a), True, True
    return None


def solve_V(st, m):
    if len(st) != 4:
        return None
    (b1lo, b1hi), (b2lo, b2hi), (b3lo, b3hi), (c1, c2) = st
    if c2 != 4 * m:
        return None
    p = -b1lo - 1
    k = b1hi + p + 2
    a = k - 1 - b2lo
    l = b2hi - k + 1 + a
    if b3lo != k + l:
        return None
    h = b3hi - k - l
    S = (k - 1) * (p + 1) + a
    if c1 != m - 2 - p - S - l * (a + 1) - h:
        return None
    rel = (m == 2 * h + m0_of(p, k, a, l))
    dom = (p >= 2 and k >= 1 and 1 <= a <= p - 1 and l >= 0
           and h >= 0)
    return (p, k, a, l, h), rel, dom


def solve_RS(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b4[1] != 4 * m + 1:
        return None
    f = 4 * m + 2 - b4[0]
    if b3[1] != 4 * m - f:
        return None
    w = b2[0]
    e = b2[1] - w - f + 1
    if b3[0] != w + e + f + 2:
        return None
    if b1[0] != b1[1]:
        if w < 1:
            return None
        g = -b1[0] - 1
        if b1[1] != -g + w - 1:
            return None
    else:
        if w != 0:
            return None
        g = -b1[0] - 1
    rel = (2 * e == m - 2 - g - w * (g + 2) - f)
    emin = 0 if f == 1 else (-1 if w == 0 else 1 - f)
    dom = (g >= 1 and f >= 1 and e >= emin
           and not (e == -1 and (w != 0 or f < 2)))
    return (g, w, f), rel, dom


def solve_LD(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1] or b4[1] != 4 * m:
        return None
    a = -b1[0] - 1
    # s = 0: b2 singleton {−c}, b3 = [0, t], b4 = [4+t, 4m]
    if b2[0] == b2[1] and b3[0] == 0:
        c = -b2[0]
        t = b3[1]
        if b4[0] != 4 + t:
            return None
        rel = (m == a + c + 7 + 3 * t)
        dom = (a > c >= 2 and t >= 0)
        return (0, a, c, t), rel, dom
    # s = 1: b2 = [−c, −c+1], b3 = [1, 1+t], b4 = [5+t, 4m]
    if b2[1] == b2[0] + 1 and b3[0] == 1:
        c = -b2[0]
        if b2[1] != -c + 1:
            return None
        t = b3[1] - 1
        if b4[0] != 5 + t:
            return None
        rel = (m == a + 2 * c + 9 + 3 * t)
        dom = (a > c >= 2 and t >= 0)
        return (1, a, c, t), rel, dom
    return None


def solve_XR(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b4 != (4 * m + 1, 4 * m + 1) or b3[1] != 4 * m - 1 \
            or b2[0] != -1 or b1[0] != b1[1]:
        return None
    p = -b1[0] - 1
    r = b2[1] + 1
    if b3[0] != r + 3:
        return None
    rel = (m == p + 3 * r + 4)
    dom = (p >= 2 and r >= 0)
    return (p, r), rel, dom


def solve_HD(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if (b1[0] != b1[1] or b2[0] != b2[1] or b3 != (3, 4 * m - 1)
            or b4 != (4 * m + 1, 4 * m + 1)):
        return None
    a = -b1[0] - 1
    k = 2 - b2[0]
    rel = (m == a + k + 1)
    dom = (k >= 2 and a >= k - 1)
    return (a, k), rel, dom


FAMILIES = {
    "L_k": (iter_L, solve_L),
    "T_t": (iter_T, solve_T),
    "G_s": (iter_G, solve_G),
    "G~_s": (iter_Gt, solve_Gt),
    "W": (iter_W, solve_W),
    "V": (iter_V, solve_V),
    "RS": (iter_RS, solve_RS),
    "LD": (iter_LD, solve_LD),
    "XR": (iter_XR, solve_XR),
    "HD": (iter_HD, solve_HD),
}


def run_biconditional(census):
    visible = {}
    samples = {}
    for fam, (it, _sol) in FAMILIES.items():
        n_pred = n_vis = 0
        vis22 = []
        beyond22 = []
        for (m, params, st, inc) in it():
            n_pred += 1
            vis = inc <= 20 * m
            ok((st in census[m]) == vis,
               f"E[{fam}]: m={m} {params} state {st}: census "
               f"membership {st in census[m]} != inc<=20m ({vis})",
               log=False)
            if vis:
                n_vis += 1
            if m <= 22:
                if vis:
                    vis22.append((m, params, st, inc))
                elif inc <= 900:
                    beyond22.append((m, params, st, inc))
            if m <= 30:
                ok(inc == norm_num(st, m),
                   f"E[{fam}]: m={m} {params} inc formula {inc} != "
                   f"norm", log=False)
        visible[fam] = n_vis
        samples[fam] = (vis22, beyond22)
        note(f"E[{fam}]: {n_pred} domain points on [1,{MHI}], "
             f"{n_vis} cap-20m visible; membership <==> inc <= 20m "
             f"at every point; inc formula == norm at every point "
             f"with m <= 30")
    # solver scan: every census state against every template
    structured = {fam: 0 for fam in FAMILIES}
    findings = []
    residual = {}
    res_states = []
    multi = 0
    for m in range(1, MHI + 1):
        for st in census[m]:
            hits = []
            for fam, (_it, sol) in FAMILIES.items():
                r = sol(st, m)
                if r is None:
                    continue
                params, rel, dom = r
                if rel and dom:
                    hits.append((fam, params))
                else:
                    findings.append((fam, m, st, list(params), rel,
                                     dom))
            for (fam, params) in hits:
                structured[fam] += 1
            if len(hits) >= 2:
                multi += 1
            if not hits:
                residual[len(st)] = residual.get(len(st), 0) + 1
                if len(st) == 4:
                    res_states.append((m, st))
    for fam in FAMILIES:
        ok(structured[fam] == visible[fam],
           f"E[{fam}]: solver-structured census states "
           f"{structured[fam]} != visible predictions "
           f"{visible[fam]}", log=False)
        note(f"E[{fam}]: {structured[fam]} census states solve the "
             f"template with domain+relation (== visible count)")
    note(f"E: template overlap: {multi} census states solve >= 2 "
         f"templates (expected: G~_s subset W subset V; HD k=2 "
         f"line = RS(a,0,1), HD k=3 line = XR(a,0) -- the K2307 "
         f"overlap lines)")
    note(f"E: findings (census states solving a template with "
         f"violated relation/domain): {len(findings)}"
         + ("" if not findings else " -- " + repr(findings[:10])))
    note(f"E: residual census states solving NO template, by block "
         f"count: {dict(sorted(residual.items()))}")
    note(f"E: residual 4-block census states (family-ization "
         f"targets): {len(res_states)}")
    return samples, findings, res_states, residual, structured


# ======================================================================
# Part E2: L_k degenerate extension (K2297 domain reconciliation).
# The published K2297 parametric domain is k = 0..9, h >= 1
# (m = k+2h), which allows TWO degenerations outside the proper
# 3-block template of part E: k = 0 (B1 = {-1} adjacent to B2's 0,
# merged into one block) and h = 1 (B2 = [0,-1] empty).  Both give
# 2-block states.  This scan closes them: inc formula still holds
# (the Faulhaber closed form extends: sqn(0,-1) = 0, and the k=0
# merge preserves the set), membership <==> inc <= 20m holds, and
# the total visible count over the FULL published domain is
# exactly the published 108 = 80 proper + 19 (k=0) + 9 (h=1,k>=1).
# ======================================================================

def st_L_merged(k, m):
    h = (m - k) // 2
    if h == 1:
        return ((-k - 1, -k - 1), (2, 4 * m))
    return ((-1, h - 2), (h + 1, 4 * m))


def run_l_degenerate(census):
    n_pts = n_vis = 0
    for k in range(0, 10):
        for m in range(k + 2, MHI + 1):
            if (m - k) % 2:
                continue
            h = (m - k) // 2
            if k >= 1 and h >= 2:
                continue  # proper 3-block, covered by part E
            st = st_L_merged(k, m)
            inc = inc_L(k, m)
            ok(inc == norm_num(st, m),
               f"E2: m={m} k={k} degenerate inc formula {inc} != "
               "norm", log=False)
            vis = inc <= 20 * m
            ok((st in census[m]) == vis,
               f"E2: m={m} k={k} state {st}: census membership "
               f"{st in census[m]} != inc<=20m ({vis})", log=False)
            n_pts += 1
            if vis:
                n_vis += 1
    proper_vis = sum(1 for (m, params, st, inc) in iter_L()
                     if inc <= 20 * m)
    total = proper_vis + n_vis
    if MHI >= 38:
        ok(total == 108,
           f"E2: full-domain visible count {total} != published "
           "K2297 count 108", log=False)
    note(f"E2: L_k degenerate extension (published K2297 domain "
         f"k=0..9, h>=1, merged 2-block states): {n_pts} parametric "
         f"points outside the proper template, {n_vis} visible; "
         f"inc formula == norm and membership <==> inc <= 20m at "
         f"every point; full-domain visible total = {total} = "
         f"{proper_vis} proper + 19 (k=0) + 9 (h=1, k>=1) at "
         f"MHI >= 38, reconciling the published K2297 count 108 "
         f"exactly")
    print(f"L-DEGENERATE OK ({n_pts} points, {n_vis} visible)")


# ======================================================================
# Part F: FINDING -- the HD shape extends below its published domain.
# The k = 1 line of the HD parametric shape,
#     HD(a,1)(m) = {-(a+1)} u {1} u [3,4m-1] u {4m+1},  m = a+2,
# is census-reachable: the 6 part-E "findings" (HD-template shape
# hits with the domain k >= 2 violated) are exactly this line's
# cap-20m-visible members a = 0..5.  Machine-checked here:
# (1) the monotone grammar (0,1) [a=0] / (0,0),(0,1)^(a-1),(0,2)
#     [a>=1] replays to the state with cumulative inc == the K2307
#     closed form, which extends VERBATIM to k=1 (finite check
#     a in [0,40]; the states along the grammar are affine in
#     (a,t), so a K2307-style symbolic proof is the declared next
#     step -- until then the universal-a claim is a CONJECTURE);
# (2) on the full range m in [1,110]: inc formula == norm and
#     census membership <==> inc <= 20m at every a, visible exactly
#     at a = 0..5 (6 states, inc = 2m^2+6m-2 > 20m from m=8);
# (3) r == inc on the visible members (part U5).
# ======================================================================

def st_HD1(a, m):
    return ((-(a + 1), -(a + 1)), (1, 1), (3, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def grammar_HD1(a):
    if a == 0:
        return [(0, 1)]
    return [(0, 0)] + [(0, 1)] * (a - 1) + [(0, 2)]


def run_hd_k1(census):
    for a in range(0, 41):
        m = a + 2
        _replay(m, grammar_HD1(a), st_HD1(a, m),
                inc_HD(a, 1, m), "HD1")
    n_pts = n_vis = 0
    for a in range(0, MHI - 1):
        m = a + 2
        if m > MHI:
            break
        st = st_HD1(a, m)
        inc = inc_HD(a, 1, m)
        ok(inc == norm_num(st, m),
           f"F: m={m} a={a} HD1 inc {inc} != norm", log=False)
        vis = inc <= 20 * m
        ok((st in census[m]) == vis,
           f"F: m={m} a={a} HD1 census membership "
           f"{st in census[m]} != inc<=20m ({vis})", log=False)
        n_pts += 1
        if vis:
            n_vis += 1
    ok(n_vis == 6,
       f"F: HD1 visible count {n_vis} != 6", log=False)
    note(f"F: FINDING -- the HD shape extends below its published "
         f"domain: the k=1 line HD(a,1)(m) = {{-(a+1)}}u{{1}}u"
         f"[3,4m-1]u{{4m+1}}, m=a+2, is census-reachable (the 6 "
         f"part-E HD findings are exactly its visible members).  "
         f"Monotone grammar (0,1)[a=0]/(0,0),(0,1)^(a-1),(0,2)"
         f"[a>=1] replayed a in [0,40]: every step inc >= 4, "
         f"cumulative == the K2307 closed form, which extends "
         f"VERBATIM to k=1 (inc = m^2+8m+(a+1)^2-3); full-range "
         f"[1,110] biconditional: {n_pts} parametric points, "
         f"visible exactly at a=0..5 ({n_vis} states, inc = "
         f"2m^2+6m-2 > 20m from m=8); r == inc on the visible "
         f"members (U5).  Epistemic status: grammar + biconditional "
         f"machine-checked (finite, a <= 40 for the grammar); the "
         f"universal-a reachability claim is a CONJECTURE pending "
         f"the K2307-style symbolic proof (states along the "
         f"grammar are affine in (a,t))")
    print(f"HD-K1 OK ({n_pts} points, {n_vis} visible)")


# ======================================================================
# Part S: cap-sweep sharpness (per-state threshold == inc).
# ======================================================================

def run_capsweep(samples):
    from q20_extract import bfs
    cache = {}

    def cens(m, cap):
        if (m, cap) not in cache:
            cache[(m, cap)] = bfs(m, cap)[0]
        return cache[(m, cap)]

    def evenly(lst, nmax):
        if len(lst) <= nmax:
            return lst
        return [lst[(i * (len(lst) - 1)) // (nmax - 1)]
                for i in range(nmax)]

    n_checked = 0
    for fam, (vis22, beyond22) in samples.items():
        for (m, params, st, inc) in evenly(vis22, 10) \
                + evenly(beyond22, 5):
            ok(inc.denominator == 1,
               f"S[{fam}]: {params} inc {inc} not an integer",
               log=False)
            cap = int(inc)
            ok(st in cens(m, cap),
               f"S[{fam}]: m={m} {params} not in census at cap "
               f"== inc == {cap}", log=False)
            ok(st not in cens(m, cap - 1),
               f"S[{fam}]: m={m} {params} in census at cap "
               f"inc-1 == {cap - 1}", log=False)
            n_checked += 1
        note(f"S[{fam}]: per-state threshold == inc verified at "
             f"caps inc and inc-1 "
             f"({len(evenly(vis22, 10))} visible + "
             f"{len(evenly(beyond22, 5))} beyond-cap samples, "
             f"m <= 22)")
    note(f"S: {n_checked} states swept at caps far from 20m; the "
         f"per-state admission threshold is exactly inc(X) in "
         f"every case (VIS biconditional at state level)")
    print(f"CAPSWEEP OK ({n_checked} states)")


# ======================================================================
# Main
# ======================================================================

def main():
    from q20_extract import bfs
    print("FAMILY_VISIBILITY preamble: Theorem VIS -- census(m,C) == "
          "{X reachable: inc(X) <= C}; regions for L/T/G/G~/W/V/RS/"
          "LD/XR/HD; full-range biconditional [1,110]")
    census = {}
    for m in range(1, MHI + 1):
        census[m] = bfs(m, 20 * m)[0]
    n_census = sum(len(census[m]) for m in census)
    note(f"census: BFS at cap 20m for every m in [1,{MHI}]: "
         f"{n_census} states total")
    run_universal(census)
    run_grammars()
    run_regions()
    samples, findings, res_states, residual, structured = \
        run_biconditional(census)
    run_l_degenerate(census)
    run_hd_k1(census)
    run_capsweep(samples)
    print(f"FAMILY_VISIBILITY_OK checks={CHECKS[0]}")
    out = {
        "checks": CHECKS[0],
        "census_states": n_census,
        "structured": structured,
        "residual_by_blocks": dict(sorted(residual.items())),
        "residual_4block_states": [
            [m, [list(b) for b in st]] for (m, st) in res_states],
        "findings": [
            [fam, m, [list(b) for b in st], params, rel, dom]
            for (fam, m, st, params, rel, dom) in findings],
        "log": LOG,
    }
    with open("family-visibility-log.json", "w") as f:
        # compact separators: the 12,980-state residual list makes
        # indented JSON ~3x larger; a previous large-log push on
        # main was truncated, so keep the payload compact
        json.dump(out, f, separators=(",", ":"))
        f.write("\n")


if __name__ == "__main__":
    main()
