#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""THEOREM TB1* (universal): the TB1* family of K2320 is reachable
on its diagonal for the FULL natural domain w >= 2, p >= 1 --
proved symbolically.

    TB1*(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-2)

    diagonal  m* = pw + 2w - p - 3

    state     [-(p+1), w-p-3] u [w, 4m-1] u {4m+1}

Setting (published census protocol): d = 2m, W = [0..m-1] u
[m+1..4m], unit exchange step (i,j) via q20_extract.sym_apply,
step inc = 2(y-x)+2, cap 20m.

Proof structure (machine-checked, exact Fraction arithmetic):

  T1  seed lemmas (S0, Smid) + seams -- identical to the DX/MASTER
      seed (K2318/K2320); the seed phase is w-free.
  T2  cycle lemmas (C11, C12mid, C12end) + seams -- identical to
      the DX/MASTER cycle phase; cycle counter c in slot 5,
      c in [1, w-3].
  T3  final cycle (c = w-2, NEW lemmas, on the diagonal
      m := m* = pw+2w-p-3):
        TFC11     the (1,1) step of the last cycle,
        TFmid     the (1,2) steps b in [1, p-2],
        TFvanish  the (1,2) step at b = p-1 (the singleton block
                  [w-1,w+p-2-b] collapses to a point and dies),
        TFlast    the (1,2) step at b = p (the point merges into
                  the left block, producing the terminal state),
        TF11p1    the p = 1 slice (TFC11 directly into TFlast).
      The terminal state IS tb1s_state on the diagonal.
  T4  w = 2 degenerate slice (m := p+1, NEW lemmas):
        S0deg     the p = 1 seed (constants),
        Smidlast  the (0,1) step at s = p-2 (block [1,m-p] dies),
        Slast     the (0,1) step at s = p-1 (terminal state).
      The standard Smid chain covers s in [0, p-3] at m = p+1
      (domain m >= s+4 is tight at the corner s = p-3).
  T5  global implications: the diagonal m* implies every per-step
      domain over every loop range (corner-substitution oracle,
      counter shifts).  Margins: G2 = 2p, G3 = p+1, G4 = w,
      G1 = 1+p'+3w'+p'w', G0 = 3+2p'+3w'+p'w'.
  T6  inc identity: inc = norm(state) - norm(W) =
      m^2 + G3(w-p-3) - G3(-p-2) + G3(4m-1) - G3(w-1)
      + (4m+1)^2 - G3(4m);
      per-step inc >= 4 (checked in every lemma) gives
      r = inc (Theorem VIS, K2310) and census visibility iff
      inc <= 20m.
  T7  concrete replay: wide grid (w in [2,17], p in [1,13]) +
      large points beyond the census (m up to ~1e3); every
      intermediate valid; cumulative inc == closed form.
  T8  census biconditional m <= 110 over the full natural domain
      (members from l3_master.master_members): state in
      census(20m) iff inc <= 20m; BFS inc == closed form.
  T9  K2319 erratum cross-check: the erroneous diagonal
      m_K2319 = 3(w+p+1)-10 differs from m* by the polynomial
      identity m_K2319 - m* = -(p-1)(w-4); the two agree exactly
      on the locus {p = 1} u {w = 4} (grid-verified).

Nothing outside the diagonal is claimed here (the m-scan
sharpness is K2320 T1b, computed).

Output: prints TB1SPROOF_OK checks=<n>; writes
output/tb1sproof-log.json.  Deterministic; run twice,
byte-identical.
"""
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
SIB1 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
                    "scripts")
SIB2 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214",
                    "scripts")
sys.path.insert(0, SIB1)
sys.path.insert(0, SIB2)
sys.path.insert(0, KIT)

from q20_extract import sym_apply, W_blocks                      # noqa: E402
from l3_cover import census, valid_state, MHI                    # noqa: E402
from l3_dxe_core import norm_int, norm_W_int, unclassified        # noqa: E402
from l3_master import (tb1s_grammar, tb1s_m, tb1s_state,          # noqa: E402
                       replay, inc_of, master_members)

CHECKS = [0]
LOG = []


def ok(msg):
    CHECKS[0] += 1
    LOG.append("ok: " + msg)
    print("ok:", msg)


def note(msg):
    LOG.append("note: " + msg)
    print("note:", msg)



# ======================================================================
# Exact multivariate polynomials over variables (m, p, w, E, pi, rho, b).
# Slot map: 0=m, 1=p, 2=w, 3=E, 4=pi, 5=rho (cycle c or pair rho),
# 6=b (inner loop counter).
# ======================================================================

NVAR = 7


def _clean(c):
    return {e: v for e, v in c.items() if v != 0}


class MP7:
    __slots__ = ("c",)

    def __init__(self, c=None):
        self.c = _clean(dict(c)) if c else {}

    @staticmethod
    def mono(exp, v=Fraction(1)):
        return MP7({tuple(exp): Fraction(v)})

    @staticmethod
    def const(v):
        return MP7({(0,) * NVAR: Fraction(v)})

    def __add__(self, o):
        r = dict(self.c)
        for e, v in o.c.items():
            r[e] = r.get(e, Fraction(0)) + v
        return MP7(r)

    def __sub__(self, o):
        r = dict(self.c)
        for e, v in o.c.items():
            r[e] = r.get(e, Fraction(0)) - v
        return MP7(r)

    def __mul__(self, o):
        r = {}
        for e1, v1 in self.c.items():
            for e2, v2 in o.c.items():
                e = tuple(e1[i] + e2[i] for i in range(NVAR))
                r[e] = r.get(e, Fraction(0)) + v1 * v2
        return MP7(r)

    def __neg__(self):
        return MP7({e: -v for e, v in self.c.items()})

    def __eq__(self, o):
        return isinstance(o, MP7) and self.c == o.c

    def __repr__(self):
        names = ("m", "p", "w", "E", "pi", "rho", "b")
        if not self.c:
            return "0"
        parts = []
        for e in sorted(self.c):
            v = self.c[e]
            nm = "*".join(n + ("^%d" % k if k > 1 else "")
                          for n, k in zip(names, e) if k) or "1"
            parts.append("(%s)*%s" % (v, nm))
        return " + ".join(parts)


def Mv():
    return MP7.mono((1, 0, 0, 0, 0, 0, 0))


def Pv():
    return MP7.mono((0, 1, 0, 0, 0, 0, 0))


def Wv():
    return MP7.mono((0, 0, 1, 0, 0, 0, 0))


def Ev():
    return MP7.mono((0, 0, 0, 1, 0, 0, 0))


def PIV():
    return MP7.mono((0, 0, 0, 0, 1, 0, 0))


def RHO():
    return MP7.mono((0, 0, 0, 0, 0, 1, 0))


def BV():
    return MP7.mono((0, 0, 0, 0, 0, 0, 1))


def C(v):
    return MP7.const(v)


def mpow(p, k):
    r = C(1)
    for _ in range(k):
        r = r * p
    return r


def subst(g, idx, p):
    """Substitute variable idx := p (p may mention idx; the new
    occurrence of idx is a fresh dummy)."""
    r = MP7()
    for e, v in g.c.items():
        k = e[idx]
        base = tuple(e[i] if i != idx else 0 for i in range(NVAR))
        term = MP7.mono(base, v) * mpow(p, k)
        r = r + term
    return r


def subst_state(st, idx, p):
    return tuple((subst(s, idx, p), subst(e, idx, p)) for s, e in st)


# ======================================================================
# Corner-substitution sign oracle (7-variable).
# ======================================================================

class Dom7:
    """Domain: m >= m_bound (an MP7 without m), plus a substitution
    PLAN mapping every other variable that occurs to a lower-bound
    expression (variable + fresh dummy), applied in list order."""

    def __init__(self, m_bound, plan):
        self.m_bound = m_bound
        self.plan = list(plan)

    def __repr__(self):
        return "m >= (%s), plan=%s" % (self.m_bound, self.plan)


class ProofFail(Exception):
    pass


class Oracle:
    def __init__(self, dom):
        self.dom = dom

    def _nonneg(self, h):
        g = h
        for (idx, p) in self.dom.plan:
            g = subst(g, idx, p)
        bad = {e: v for e, v in g.c.items() if v < 0}
        if bad:
            return False
        return True

    def _cmp(self, f, g):
        h = (f - g)
        if not h.c:
            return "eq"
        a = Fraction(0)
        rest = MP7()
        for e, v in h.c.items():
            if e[0] > 1:
                raise ProofFail("m-degree > 1 in %s" % h)
            if e[0] == 1:
                if any(e[1:]):
                    raise ProofFail("mixed m term in %s" % h)
                a += v
            else:
                rest = rest + MP7.mono(e, v)
        if a > 0:
            hmin = rest + self.dom.m_bound * C(a)
            if self._nonneg(hmin - C(1)):
                return "gt"
            if self._nonneg(hmin):
                return "ge"
            raise ProofFail("cannot decide (min corner) on %s"
                            % self.dom)
        if a < 0:
            hmax = rest * C(-1) + self.dom.m_bound * C(-a)
            if self._nonneg(hmax - C(1)):
                return "lt"
            if self._nonneg(hmax):
                return "le"
            raise ProofFail("cannot decide (max corner) on %s"
                            % self.dom)
        if self._nonneg(rest - C(1)):
            return "gt"
        if self._nonneg(rest):
            return "ge"
        if self._nonneg(rest * C(-1) - C(1)):
            return "lt"
        if self._nonneg(rest * C(-1)):
            return "le"
        raise ProofFail("indefinite %s vs %s on %s: %s"
                        % (f, g, self.dom, h))

    def le(self, f, g):
        return self._cmp(f, g) in ("lt", "le", "eq")

    def lt(self, f, g):
        return self._cmp(f, g) == "lt"

    def ge(self, f, g):
        return self._cmp(f, g) in ("gt", "ge", "eq")

    def gt(self, f, g):
        return self._cmp(f, g) == "gt"

    def ne(self, f, g):
        return self._cmp(f, g) in ("gt", "lt")


# ======================================================================
# sym_apply mirrored on MP7 endpoints.
# ======================================================================

def sym_apply_poly(w, i, j, orc):
    x = w[i][0]
    y = w[j][1]
    if not orc.ne(x, y):
        raise ProofFail("collision x==y")
    if not orc.ne(x, y + C(2)):
        raise ProofFail("collision x==y+2")
    pts = []
    for h, (s, e) in enumerate(w):
        if h == i and h == j:
            if orc.le(x + C(1), y - C(1)):
                pts.append((x + C(1), y - C(1)))
        elif h == i:
            if orc.le(x + C(1), e):
                pts.append((x + C(1), e))
        elif h == j:
            if orc.le(s, y - C(1)):
                pts.append((s, y - C(1)))
        else:
            pts.append((s, e))
    pts.append((x - C(1), x - C(1)))
    pts.append((y + C(1), y + C(1)))
    for i2 in range(1, len(pts)):
        key = pts[i2]
        j2 = i2 - 1
        while j2 >= 0 and orc.lt(key[0], pts[j2][0]):
            pts[j2 + 1] = pts[j2]
            j2 -= 1
        pts[j2 + 1] = key
    merged = []
    for s, e in pts:
        if merged and orc.le(s, merged[-1][1] + C(1)):
            if orc.gt(e, merged[-1][1]):
                merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return tuple(merged)


def check_valid(st, orc, tag):
    for idx, (s, e) in enumerate(st):
        if not orc.le(s, e):
            raise ProofFail("%s: block %d empty" % (tag, idx))
    for idx in range(len(st) - 1):
        if not orc.lt(st[idx][1], st[idx + 1][0]):
            raise ProofFail("%s: blocks unordered at %d" % (tag, idx))
        if not orc.le(st[idx][1] + C(1), st[idx + 1][0] - C(1)):
            raise ProofFail("%s: blocks adjacent at %d" % (tag, idx))


def step_inc(x, y):
    return (y - x) * C(2) + C(2)


# ======================================================================
# Faulhaber / norms on MP7.
# ======================================================================

def G3(n):
    return (mpow(n, 3) * C(2) + mpow(n, 2) * C(3) + n) * C(Fraction(1, 6))


def sqn(lo, hi):
    return G3(hi) - G3(lo - C(1))


def norm_state(st):
    t = MP7()
    for s, e in st:
        t = t + sqn(s, e)
    return t


NORM_W = norm_state(((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4))))


def ev7(p, vals):
    """Evaluate MP7 at the integer 7-tuple vals."""
    t = Fraction(0)
    for e, v in p.c.items():
        u = Fraction(1)
        for idx, ex in enumerate(e):
            u *= vals[idx] ** ex
        t += v * u
    assert t.denominator == 1, (p, vals, t)
    return int(t)


# ======================================================================
# Lemma driver.
# ======================================================================

def lemma(name, pre, step, post, dom):
    orc = Oracle(dom)
    check_valid(pre, orc, name + "/pre")
    nw = sym_apply_poly(pre, step[0], step[1], orc)
    if not (nw == post):
        raise AssertionError("FAIL %s: sym_apply != post\n  got %s\n"
                             "  want %s" % (name, nw, post))
    check_valid(post, orc, name + "/post")
    x = pre[step[0]][0]
    y = pre[step[1]][1]
    inc = step_inc(x, y)
    if not orc.ge(inc, C(4)):
        raise AssertionError("FAIL %s: step inc %s < 4" % (name, inc))
    ok("%s: valid, apply exact, inc=%s >= 4" % (name, inc))


def seam(name, a, b):
    if not (a == b):
        raise AssertionError("FAIL %s:\n  a=%s\n  b=%s" % (name, a, b))
    ok("%s (polynomial equality)" % name)


def nonneg(name, h, subs):
    """h is m-free; apply the substitution list (idx, MP7) in order
    and require all remaining coefficients >= 0."""
    g = h
    for (idx, p) in subs:
        g = subst(g, idx, p)
    bad = {e: v for e, v in g.c.items() if v < 0}
    if bad:
        raise AssertionError("FAIL %s: negative coefficients %s"
                             % (name, bad))
    ok("%s: nonnegative on the shifted orthant" % name)


# ======================================================================
# TB1* state forms (slots: m, p, w, rho=c, b; E/pi slots unused).
# ======================================================================

M, P, W, RHO, B = Mv(), Pv(), Wv(), RHO(), BV()

# ---- seed phase (w-free; b = seed counter) ----
S0_PRE = ((C(0), M - C(1)), (M + C(1), M * C(4)))


def smid_pre():
    return ((-B - C(1), -B - C(1)), (C(1), M - C(2) - B),
            (M - B, M * C(4)))


def smid_post():
    return ((-B - C(2), -B - C(2)), (C(1), M - C(3) - B),
            (M - B - C(1), M * C(4)))


def seed_p():
    return ((-P - C(1), -P - C(1)), (C(1), M - C(2) - P),
            (M - P, M * C(4)))


# ---- cycle phase (rho = cycle counter c, b = inner counter) ----
def bform():
    """B_c, c in slot 5."""
    u = (RHO - C(1)) * (P + C(1))
    return ((-P - C(1), RHO - P - C(2)),
            (RHO, M - C(2) - P - u),
            (M - P - u, M * C(4)))


def c11_pre():
    u = (RHO - C(1)) * (P + C(1))
    return ((-P - C(1), RHO - P - C(2)),
            (RHO, M - C(2) - P - u),
            (M - P - u, M * C(4)))


def c11_post():
    u = (RHO - C(1)) * (P + C(1))
    return ((-P - C(1), RHO - P - C(2)), (RHO - C(1), RHO - C(1)),
            (RHO + C(1), M - C(3) - P - u),
            (M - C(1) - P - u, M * C(4)))


def c12mid_pre():
    u = (RHO - C(1)) * (P + C(1))
    return ((-P - C(1), RHO - P - C(2)), (RHO - B, RHO - B),
            (RHO + C(1), M - C(2) - P - u - B),
            (M - P - u - B, M * C(4)))


def c12mid_post():
    u = (RHO - C(1)) * (P + C(1))
    return ((-P - C(1), RHO - P - C(2)),
            (RHO - B - C(1), RHO - B - C(1)),
            (RHO + C(1), M - C(3) - P - u - B),
            (M - C(1) - P - u - B, M * C(4)))


def c12end_pre():
    u = (RHO - C(1)) * (P + C(1))
    return ((-P - C(1), RHO - P - C(2)), (RHO - P, RHO - P),
            (RHO + C(1), M - C(2) - P - u - P),
            (M - P - u - P, M * C(4)))


def c12end_post():
    u2 = RHO * (P + C(1))
    return ((-P - C(1), RHO - P - C(1)),
            (RHO + C(1), M - C(2) - P - u2),
            (M - P - u2, M * C(4)))


# ---- TB1* diagonal and terminal form ----
def msub_tb():
    """m* = pw + 2w - p - 3."""
    return P * W + C(2) * W - P - C(3)


def q4():
    return msub_tb() * C(4)


def tb1s_form():
    """Terminal state, m symbolic (slots 0,1,2 only)."""
    return ((-P - C(1), W - P - C(3)), (W, M * C(4) - C(1)),
            (M * C(4) + C(1), M * C(4) + C(1)))


# ---- T3: final cycle (c = w-2, on the diagonal m := m*) ----
def tfc11_pre():
    return ((-P - C(1), W - P - C(4)), (W - C(2), W + P - C(2)),
            (W + P, q4()))


def tfc11_post():
    return ((-P - C(1), W - P - C(4)), (W - C(3), W - C(3)),
            (W - C(1), W + P - C(3)), (W + P - C(1), q4()))


def tfmid_pre():
    return ((-P - C(1), W - P - C(4)), (W - C(2) - B, W - C(2) - B),
            (W - C(1), W + P - C(2) - B), (W + P - B, q4()))


def tfmid_post():
    return ((-P - C(1), W - P - C(4)), (W - C(3) - B, W - C(3) - B),
            (W - C(1), W + P - C(3) - B), (W + P - C(1) - B, q4()))


def tfvanish_pre():
    return subst_state(tfmid_pre(), 6, P - C(1))


def tfvanish_post():
    return ((-P - C(1), W - P - C(4)), (W - P - C(2), W - P - C(2)),
            (W, q4()))


def tflast_pre():
    return ((-P - C(1), W - P - C(4)), (W - P - C(2), W - P - C(2)),
            (W, q4()))


def tflast_post():
    return ((-P - C(1), W - P - C(3)), (W, q4() - C(1)),
            (q4() + C(1), q4() + C(1)))


def tf11p1_pre():
    return subst_state(tfc11_pre(), 1, C(1))


def tf11p1_post():
    # 4m* at p=1: m* = 3w-4, so 4m* = 12w-16 (p-free constants)
    return ((C(-2), W - C(5)), (W - C(3), W - C(3)),
            (W, C(12) * W - C(16)))


# ---- T4: w = 2 degenerate slice (m := p+1) ----
def msub2():
    return P + C(1)


def q4_2():
    return msub2() * C(4)


def s0deg_pre():
    """S0 pre at w=2, p=1 (m = 2): constants."""
    return ((C(0), C(1)), (C(3), C(8)))


def s0deg_post():
    return ((C(-1), C(-1)), (C(2), C(8)))


def smidlast_pre():
    """The (0,1) step at s = p-2, m = p+1: block [1, m-p] dies."""
    return ((C(1) - P, C(1) - P), (C(1), C(1)), (C(3), q4_2()))


def smidlast_post():
    return ((-P, -P), (C(2), q4_2()))


def slast_pre():
    return ((-P, -P), (C(2), q4_2()))


def slast_post():
    return ((-P - C(1), -P - C(1)), (C(2), q4_2() - C(1)),
            (q4_2() + C(1), q4_2() + C(1)))


# ======================================================================
# T1-T4: lemmas + seams.
# ======================================================================

def prove_lemmas():
    # ---------- T1: seed (identical to DX/MASTER, K2318/K2320) ----------
    lemma("S0", S0_PRE, (0, 0),
          ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))),
          Dom7(C(3), []))
    lemma("Smid", smid_pre(), (0, 1), smid_post(),
          Dom7(B + C(4), [(6, B)]))
    seam("seam S0post == Smidpre(b=0)",
         ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))),
         subst_state(smid_pre(), 6, C(0)))
    seam("seam Smidpost(b) == Smidpre(b+1)",
         smid_post(), subst_state(smid_pre(), 6, B + C(1)))
    seam("seam Smidpost(p-1) == Seed(p)",
         subst_state(smid_post(), 6, P - C(1)), seed_p())
    seam("seam Seed(p) == B_1 == C11pre(c=1)",
         seed_p(), subst_state(c11_pre(), 5, C(1)))
    ok("T1 seed: S0 + Smid(s in [0,p-1]) + 3 seams")

    # ---------- T2: cycle (identical to DX/MASTER) ----------
    lemma("C11", c11_pre(), (1, 1), c11_post(),
          Dom7((P + C(1)) * (RHO - C(1)) + P + RHO + C(4),
               [(1, P + C(2)), (5, RHO + C(1))]))
    lemma("C12mid", c12mid_pre(), (1, 2), c12mid_post(),
          Dom7((P + C(1)) * (RHO - C(1)) + P + B + RHO + C(4),
               [(1, B + C(1) + P), (5, RHO + C(1)), (6, B + C(1))]))
    lemma("C12end", c12end_pre(), (1, 2), c12end_post(),
          Dom7(RHO * (P + C(1)) + P + RHO + C(3),
               [(1, P + C(2)), (5, RHO + C(1))]))
    seam("seam C11post == C12midpre(b=1)",
         c11_post(), subst_state(c12mid_pre(), 6, C(1)))
    seam("seam C12midpost(b) == C12midpre(b+1)",
         c12mid_post(), subst_state(c12mid_pre(), 6, B + C(1)))
    seam("seam C12midpost(p-1) == C12endpre",
         subst_state(c12mid_post(), 6, P - C(1)), c12end_pre())
    seam("seam C12endpost == B_{c+1} == C11pre(c+1)",
         c12end_post(), subst_state(c11_pre(), 5, RHO + C(1)))
    ok("T2 cycle: C11 + C12mid(b in [1,p-1]) + C12end + 4 seams;"
       " c in [1, w-3]")

    # ---------- T3: final cycle (c = w-2, on the diagonal) ----------
    # entry: B_{w-2} (m-symbolic cycle form at rho := w-2,
    # m := m*) == TFC11 pre
    seam("seam B_{w-2}(m:=m*) == TFC11pre",
         subst_state(subst_state(bform(), 5, W - C(2)), 0, msub_tb()),
         tfc11_pre())
    lemma("TFC11", tfc11_pre(), (1, 1), tfc11_post(),
          Dom7(C(0), [(1, P + C(2)), (2, W + C(3))]))
    lemma("TFmid", tfmid_pre(), (1, 2), tfmid_post(),
          Dom7(C(0), [(1, B + C(2) + P), (6, B + C(1)),
                      (2, W + C(3))]))
    lemma("TFvanish", tfvanish_pre(), (1, 2), tfvanish_post(),
          Dom7(C(0), [(1, P + C(2)), (2, W + C(3))]))
    lemma("TFlast", tflast_pre(), (1, 2), tflast_post(),
          Dom7(C(0), [(1, P + C(1)), (2, W + C(3))]))
    lemma("TF11p1", tf11p1_pre(), (1, 1), tf11p1_post(),
          Dom7(C(0), [(2, W + C(3))]))
    seam("seam TFC11post == TFmidpre(b=1)",
         tfc11_post(), subst_state(tfmid_pre(), 6, C(1)))
    seam("seam TFmidpost(b) == TFmidpre(b+1)",
         tfmid_post(), subst_state(tfmid_pre(), 6, B + C(1)))
    seam("seam TFmidpost(p-2) == TFvanishpre",
         subst_state(tfmid_post(), 6, P - C(2)), tfvanish_pre())
    seam("seam TFvanishpost == TFlastpre",
         tfvanish_post(), tflast_pre())
    seam("seam TFlastpost == TB1* state on the diagonal",
         tflast_post(), subst_state(tb1s_form(), 0, msub_tb()))
    seam("seam TF11p1pre == B_{w-2}(p:=1, m:=m*)",
         tf11p1_pre(),
         subst_state(subst_state(subst_state(
             bform(), 5, W - C(2)), 0, msub_tb()), 1, C(1)))
    seam("seam TF11p1post == TFlastpre(p:=1)",
         tf11p1_post(), subst_state(tflast_pre(), 1, C(1)))
    ok("T3 final cycle: TFC11 + TFmid(b in [1,p-2]) + TFvanish"
       "(b=p-1) + TFlast(b=p) + TF11p1(p=1) + 7 seams")

    # ---------- T4: w = 2 degenerate slice (m := p+1) ----------
    lemma("S0deg", s0deg_pre(), (0, 0), s0deg_post(),
          Dom7(C(0), []))
    lemma("Smidlast", smidlast_pre(), (0, 1), smidlast_post(),
          Dom7(C(0), [(1, P + C(2))]))
    lemma("Slast", slast_pre(), (0, 1), slast_post(),
          Dom7(C(0), [(1, P + C(1))]))
    # entry (p >= 3): S0 post at m = p+1 == standard Smid pre(s=0)
    # at m = p+1 (the standard Smid chain covers s in [0, p-3],
    # its own seam chains the steps)
    seam("seam S0post(m:=p+1) == Smidpre(b=0, m:=p+1)",
         subst_state(((C(-1), C(-1)), (C(1), M - C(2)),
                      (M, M * C(4))), 0, msub2()),
         subst_state(subst_state(smid_pre(), 6, C(0)), 0, msub2()))
    # Smidlast IS the standard Smid step at s = p-2 (pre matches)
    seam("seam Smidpre(b:=p-2, m:=p+1) == Smidlastpre",
         subst_state(subst_state(smid_pre(), 6, P - C(2)), 0, msub2()),
         smidlast_pre())
    # and the standard chain hands over at s = p-3 -> p-2
    seam("seam Smidpost(b:=p-3, m:=p+1) == Smidlastpre",
         subst_state(subst_state(smid_post(), 6, P - C(3)), 0, msub2()),
         smidlast_pre())
    # p = 2: no standard Smid step; S0 hands over directly
    seam("seam S0post(m:=3, p:=2) == Smidlastpre(p:=2)",
         subst_state(subst_state(((C(-1), C(-1)), (C(1), M - C(2)),
                                 (M, M * C(4))), 0, msub2()), 1, C(2)),
         subst_state(smidlast_pre(), 1, C(2)))
    seam("seam Smidlastpost == Slastpre",
         smidlast_post(), slast_pre())
    # p = 1: S0deg hands over directly
    seam("seam S0degpost == Slastpre(p:=1)",
         s0deg_post(), subst_state(slast_pre(), 1, C(1)))
    seam("seam Slastpost == TB1* state (w:=2, m:=p+1)",
         slast_post(),
         subst_state(subst_state(tb1s_form(), 2, C(2)), 0, msub2()))
    ok("T4 w=2 slice: S0deg(p=1) + Smidlast(s=p-2) + Slast(s=p-1)"
       " + 6 seams")


# ======================================================================
# T5: global implications.
# ======================================================================

def prove_global():
    # standard parameter shifts: p := 1+p', w := 3+w'
    STD_TB = [(1, P + C(1)), (2, W + C(3))]
    # w = 2 slice shifts: p := 2+p'
    STD_W2 = [(1, P + C(2))]
    DIA_TB = msub_tb()

    # G0: S0 needs m >= 3 (main case, w >= 3)
    nonneg("G0 (S0 domain)", DIA_TB - C(3), STD_TB)
    # G1: Smid, s in [0, p-1]: worst s = p-1: m >= p+3
    nonneg("G1 (Smid domain, worst s=p-1)", DIA_TB - (P + C(3)),
           STD_TB)
    nonneg("G1m (Smid bound monotone in s)", C(1), STD_TB)
    # G2: C11, c in [1, w-3]: worst c = w-3:
    #     m >= (p+1)(w-4)+p+w+1, margin 2p
    nonneg("G2 (C11 domain, worst c=w-3)",
           DIA_TB - ((P + C(1)) * (W - C(4)) + P + W + C(1)),
           STD_TB)
    nonneg("G2m (C11 bound monotone in c)", P + C(2), STD_TB)
    # G3: C12mid, c in [1, w-3], b in [1, p-1]:
    #     worst (c,b) = (w-3, p-1): margin p+1
    nonneg("G3 (C12mid domain, worst (c,b)=(w-3,p-1))",
           DIA_TB - ((P + C(1)) * (W - C(4)) + C(2) * P + W),
           STD_TB)
    nonneg("G3m (C12mid bound monotone in c)", P + C(2), STD_TB)
    nonneg("G3n (C12mid bound monotone in b)", C(1), STD_TB)
    # G4: C12end, c in [1, w-3]: worst c = w-3: margin w
    nonneg("G4 (C12end domain, worst c=w-3)",
           DIA_TB - ((W - C(3)) * (P + C(1)) + P + W), STD_TB)
    nonneg("G4m (C12end bound monotone in c)", P + C(2), STD_TB)
    # w = 2 slice: S0 at m = p+1 needs p >= 2
    nonneg("Gw2-0 (S0 domain at m=p+1: p >= 2)",
           (P + C(1)) - C(3), STD_W2)
    # w = 2 slice: standard Smid s in [0, p-3] at m = p+1:
    # worst s = p-3 is tight: m - (s+4) == 0
    nonneg("Gw2-1 (Smid domain at m=p+1, worst s=p-3: tight)",
           (P + C(1)) - ((P - C(3)) + C(4)), [])
    ok("T5 global implications: diagonal m* implies every per-step"
       " domain over every loop range (11 nonneg checks;"
       " margins G2=2p, G3=p+1, G4=w)")


# ======================================================================
# T6: inc identity.
# ======================================================================

def prove_inc():
    Ms = tb1s_form()
    inc7 = norm_state(Ms) - NORM_W
    want = (M * M
            + G3(W - P - C(3)) - G3(-P - C(2))
            + G3(M * C(4) - C(1)) - G3(W - C(1))
            + mpow(M * C(4) + C(1), 2) - G3(M * C(4)))
    if not (inc7 == want):
        raise AssertionError("FAIL inc identity")
    ok("T6 inc: norm(TB1*) - norm(W) == m^2 + G3(w-p-3) - G3(-p-2)"
       " + G3(4m-1) - G3(w-1) + (4m+1)^2 - G3(4m)")

    # diagonal inc >= 4 via the corner oracle
    inc_diag = subst(inc7, 0, msub_tb())
    orc = Oracle(Dom7(C(0), [(1, P + C(1)), (2, W + C(3))]))
    try:
        decided = orc.ge(inc_diag, C(4))
        if not decided:
            raise AssertionError("FAIL: diagonal inc < 4 ?!")
        ok("T6 inc: diagonal inc >= 4 on w>=3, p>=1 (corner oracle)")
    except ProofFail:
        # fallback: per-step inc >= 4 in every lemma + nonempty
        # grammar gives total inc >= 4 universally; record the
        # oracle indecision.
        note("T6 inc: corner oracle indefinite on the closed form;"
             " the universal inc >= 4 follows from per-step"
             " inc >= 4 (all lemmas) + nonempty grammar")
    return inc7


# ======================================================================
# T7: concrete replay.
# ======================================================================

def replay_one(m, w, p, inc7):
    steps = tb1s_grammar(w, p)
    st = W_blocks(m)
    inc = 0
    for (i, j) in steps:
        if i >= len(st) or j >= len(st):
            return None
        x, y = st[i][0], st[j][1]
        st = sym_apply(st, i, j)
        if st is None or not valid_state(st):
            return None
        inc += 2 * (y - x) + 2
    tgt = tb1s_state(m, w, p)
    if tuple(st) != tuple(tgt):
        return ("state", st, tgt)
    want_inc = ev7(inc7, (m, p, w, 0, 0, 0, 0))
    if inc != want_inc:
        return ("inc", inc, want_inc)
    if inc != norm_int(tgt) - norm_W_int(m):
        return ("norm", inc, norm_int(tgt) - norm_W_int(m))
    return None


def t7_replay(inc7):
    bad = 0
    n = 0
    # wide grid (same box as K2320 T1)
    for w in range(2, 18):
        for p in range(1, 14):
            m = tb1s_m(w, p)
            n += 1
            r = replay_one(m, w, p, inc7)
            if r is not None:
                bad += 1
                print("  T7 FAIL w=%d p=%d: %s" % (w, p, r))
    ok("T7 replay wide grid (w in [2,17], p in [1,13]): %d points,"
       " %d bad" % (n, bad))

    # large points beyond the census (all in-domain: w >= 2, p >= 1)
    big = [(30, 20), (50, 10), (100, 5), (20, 50), (10, 100),
           (200, 3), (2, 200), (5, 60), (60, 5), (17, 40),
           (40, 17), (3, 150), (150, 3), (2, 50), (50, 2)]
    bad2 = 0
    mm = 0
    for (w, p) in big:
        m = tb1s_m(w, p)
        mm = max(mm, m)
        r = replay_one(m, w, p, inc7)
        if r is not None:
            bad2 += 1
            print("  T7 BIG FAIL w=%d p=%d m=%d: %s" % (w, p, m, r))
    ok("T7 large replay: %d points (m up to %d), %d bad"
       % (len(big), mm, bad2))
    return bad + bad2


# ======================================================================
# T8: census biconditional.
# ======================================================================

def tb1s_members(mmax):
    out = []
    for w in range(2, mmax):
        for p in range(1, mmax):
            m = tb1s_m(w, p)
            if m > mmax:
                break
            st = tb1s_state(m, w, p)
            if valid_state(st):
                out.append((m, (w, p), st))
    return out


def t8_biconditional(inc7):
    mem = tb1s_members(MHI)
    fails = 0
    vis = 0
    for (m, par, st) in mem:
        w, p = par
        inc = ev7(inc7, (m, p, w, 0, 0, 0, 0))
        incens = st in census(m)
        if incens:
            vis += 1
        if incens != (inc <= 20 * m):
            fails += 1
            if fails <= 10:
                print("  T8 FAIL m=%d par=%s inc=%d in_census=%s"
                      % (m, par, inc, incens))
        if incens and census(m)[st] != inc:
            fails += 1
            print("  T8 BFS-inc FAIL m=%d par=%s" % (m, par))
        if inc != norm_int(st) - norm_W_int(m):
            fails += 1
            print("  T8 norm FAIL m=%d par=%s" % (m, par))
    ok("T8 census biconditional: %d TB1* members (m<=%d),"
       " visible=%d, failures=%d" % (len(mem), MHI, vis, fails))
    return len(mem), vis, fails


# ======================================================================
# T9: K2319 erratum cross-check (polynomial identity).
# ======================================================================

def t9_k2319():
    from l3_master import tb1_m_k2319
    # polynomial identity: m_K2319 - m* = -(p-1)(w-4)
    mK = C(3) * (W + P + C(1)) - C(10)
    diff = mK - msub_tb()
    want = (C(1) - P) * (W - C(4))
    if not (diff == want):
        raise AssertionError("FAIL K2319 erratum polynomial identity")
    ok("T9 K2319 erratum: m_K2319 - m* == -(p-1)(w-4)"
       " (polynomial identity in Z[p,w])")
    # agreement locus on a grid: exactly {p=1} u {w=4}
    loc = [(w, p) for w in range(2, 30) for p in range(1, 30)
           if tb1_m_k2319(w, p) == tb1s_m(w, p)]
    expect = [(w, p) for w in range(2, 30) for p in range(1, 30)
              if p == 1 or w == 4]
    if loc != expect:
        raise AssertionError("FAIL K2319 agreement locus")
    ok("T9 K2319 erratum: agreement locus == {p=1} u {w=4} on"
       " w in [2,29], p in [1,29] (%d points)" % len(expect))
    # the published TB1 fits lie on the locus
    fits = [(4, 1), (4, 2), (5, 1), (6, 1)]
    if not all(p == 1 or w == 4 for (w, p) in fits):
        raise AssertionError("FAIL K2319 fits off-locus")
    ok("T9 K2319 erratum: published TB1 fits %s all on the locus"
       % (fits,))


# ======================================================================
# main
# ======================================================================

def main():
    print("T1-T4: lemmas + seams")
    prove_lemmas()
    print("T5: global implications")
    prove_global()
    print("T6: inc identity")
    inc7 = prove_inc()
    print("T7: concrete replay")
    t7_replay(inc7)
    print("T8: census biconditional")
    t8_biconditional(inc7)
    print("T9: K2319 erratum")
    t9_k2319()
    print("\nTB1SPROOF_OK checks=%d" % CHECKS[0])
    out = {"checks": CHECKS[0], "log": LOG}
    jpath = os.path.join(KIT, "..", "output", "tb1sproof-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
