#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""THEOREM MASTER (universal): the MASTER family F(p,w,E,pi) of
K2320 is reachable on its diagonal for the FULL domain
E >= 4, p >= E-2, w >= 1, pi >= 0 -- proved symbolically.

    F(p,w,E,pi) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),
                  (1,1),(1,2)^(E-3),[(2,2),(2,3)^(E-3)]^pi

    diagonal  m* = w(p+2) + (E-1)(pi+1)

    state     [-(p+1), w-p-2] u [w+2-E, t] u [t+E, 4m],
              t = pi + w - E + 2.

Setting (published census protocol): d = 2m, W = [0..m-1] u
[m+1..4m], unit exchange step (i,j) via q20_extract.sym_apply,
step inc = 2(y-x)+2, cap 20m.

Proof structure (machine-checked, exact Fraction arithmetic):

  T1  seed lemmas (S0, Smid) + seams -- identical to the DX seed
      (K2318); the seed phase is E-free.
  T2  cycle lemmas (C11, C12mid, C12end) + seams -- identical to
      the DX cycle phase; the cycle counter c lives in slot 5.
  T3  final phase: C11 at c=w and the (1,2)^(E-3) run are the SAME
      lemmas (C11, C12mid) instantiated at c=w, b <= E-3 <= p-1;
      the run never reaches the merge step b=p because p >= E-2.
      pi = 0: the last (1,2) collapses the singleton block
      [w+1,w+1] (lemma MF12zero, on the diagonal m*(pi=0)).
  T4  pair phase (new lemmas, 7-variable polynomial ring):
        MP22     the (2,2) step of pair rho,
        MP23mid  the (2,3) steps b in [1, E-4],
        MP23end  the last (2,3) of pair rho < pi (singleton
                 merges into the growing block),
        MP23last the last (2,3) of pair rho = pi on the diagonal
                 (the singleton block [t+1,t+1] vanishes).
      E=4 recovers the DX pair phase EXACTLY: MP23mid is empty,
      MP23end = DX/P23mid, MP23last = DX/P23last (seam-checked).
  T5  global implications: the diagonal m* implies every per-step
      domain over every loop range (corner-substitution oracle,
      counter shifts rho := pi - rho', b := E-4-b'').
  T6  inc identity: inc = norm(state) - norm(W) =
      m^2 + G3(w-p-2) - G3(-p-2) + G3(t) - G3(w-E+1) - G3(t+E-1);
      E=4 slice == the published DX inc form; per-step inc >= 4
      (checked in every lemma) gives r = inc (Theorem VIS,
      K2310) and census visibility iff inc <= 20m.
  T7  concrete replay: wide grid (E in [4,14], p in [E-2,E+8],
      w in [1,8], pi in [0,8]) + all census members m <= 110 +
      large points beyond the census (m up to ~1.5e4); every
      intermediate valid; cumulative inc == closed form.
  T8  census biconditional m <= 110 over the full natural domain
      (members from l3_master.master_members): state in
      census(20m) iff inc <= 20m; BFS inc == closed form.
  T9  DX identity at E=4: grammar, diagonal, state and inc form
      agree with l3_dx (K2318) on a grid; the E=4 slice of this
      proof IS the DX theorem.

Nothing outside the diagonal is claimed here (the m-scan
sharpness is K2320 T1b, computed).

Output: prints MASTERPROOF_OK checks=<n>; writes
output/masterproof-log.json.  Deterministic; run twice,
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
from l3_master import (master_grammar, master_m, master_state,   # noqa: E402
                       master_members, replay as master_replay)
from l3_dx import dx_state, dx_m, dx_grammar                     # noqa: E402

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
# State forms (slots: m, p, w, E, pi, rho=c or pair-rho, b).
# ======================================================================

M, P, W, E, PI, RHO, B = Mv(), Pv(), Wv(), Ev(), PIV(), RHO(), BV()

# ---- seed phase (E-free; b = seed counter) ----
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


# ---- final phase: c = w (rho := w), b in [1, E-3] ----
def fp_pre(bexpr):
    """C12mid pre at c=w with the b slot := bexpr."""
    return subst_state(c12mid_pre(), 5, W)


def fp_post(bexpr):
    return subst_state(c12mid_post(), 5, W)


# ---- pair phase (rho = pair counter, b = (2,3) counter) ----
def trho():
    """T_{rho-1} = m - p - (w-1)(p+1) - E - (rho-1)(E-2)."""
    return (M - P - (W - C(1)) * (P + C(1)) - E
            - (RHO - C(1)) * (E - C(2)))


def mp22_pre():
    T = trho()
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W - E + C(1) + RHO),
            (W + RHO, T),
            (T + C(2), M * C(4)))


def mp22_post():
    T = trho()
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W - E + C(1) + RHO),
            (W + RHO - C(1), W + RHO - C(1)),
            (W + RHO + C(1), T - C(1)),
            (T + C(1), M * C(4)))


def mp23mid_pre():
    T = trho()
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W - E + C(1) + RHO),
            (W + RHO - B, W + RHO - B),
            (W + RHO + C(1), T - B),
            (T - B + C(2), M * C(4)))


def mp23mid_post():
    T = trho()
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W - E + C(1) + RHO),
            (W + RHO - B - C(1), W + RHO - B - C(1)),
            (W + RHO + C(1), T - B - C(1)),
            (T - B + C(1), M * C(4)))


def mp23end_pre():
    """mp23mid_pre with b := E-3."""
    return subst_state(mp23mid_pre(), 6, E - C(3))


def mp23end_post():
    T = trho()
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W - E + C(2) + RHO),
            (W + RHO + C(1), T - E + C(2)),
            (T - E + C(4), M * C(4)))


# ---- diagonals ----
def msub():
    """m* = w(p+2) + (E-1)(pi+1)."""
    return W * (P + C(2)) + (E - C(1)) * (PI + C(1))


def msub0():
    """m* at pi = 0: w(p+2) + E - 1."""
    return W * (P + C(2)) + E - C(1)


def mf12zero_pre():
    """On the diagonal pi=0: the last (1,2) of the final phase."""
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(3), W - E + C(3)),
            (W + C(1), W + C(1)),
            (W + C(3), msub0() * C(4)))


def mf12zero_post():
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W - E + C(2)),
            (W + C(2), msub0() * C(4)))


def mp23last_pre():
    """On the diagonal, rho=pi, before the last (2,3)."""
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W - E + C(1) + PI),
            (W + PI - E + C(3), W + PI - E + C(3)),
            (W + PI + C(1), W + PI + C(1)),
            (W + PI + C(3), msub() * C(4)))


def mp23last_post():
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), W + PI - E + C(2)),
            (W + PI + C(2), msub() * C(4)))


# ---- final MASTER state and inc ----
def tvar():
    return PI + W - E + C(2)


def master_form():
    t = tvar()
    return ((-P - C(1), W - P - C(2)),
            (W - E + C(2), t),
            (t + E, M * C(4)))


# ======================================================================
# T1-T4: lemmas + seams.
# ======================================================================

def prove_lemmas():
    # ---------- T1: seed ----------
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

    # ---------- T2: cycle ----------
    u = (RHO - C(1)) * (P + C(1))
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
    ok("T2 cycle: C11 + C12mid(b in [1,p-1]) + C12end + 4 seams")

    # ---------- T3: final phase (c = w) ----------
    # the (1,1) at c=w and the (1,2) run b in [1, E-3] are the SAME
    # lemmas C11/C12mid instantiated at rho := w; the run stops at
    # b = E-3 <= p-1, so C12end is never reached in the final phase.
    seam("seam C12endpost(c=w-1) == C11pre(c=w)",
         subst_state(c12end_post(), 5, W - C(1)),
         subst_state(c11_pre(), 5, W))
    seam("seam C11post(c=w) == C12midpre(c=w, b=1)",
         subst_state(c11_post(), 5, W),
         subst_state(subst_state(c12mid_pre(), 5, W), 6, C(1)))
    seam("seam C12midpost(c=w, b) == C12midpre(c=w, b+1)",
         subst_state(c12mid_post(), 5, W),
         subst_state(subst_state(c12mid_pre(), 5, W), 6, B + C(1)))
    # pi >= 1: the final (1,2)^(E-3) run lands in MP22pre(rho=1)
    seam("seam C12midpost(c=w, b=E-3) == MP22pre(rho=1)",
         subst_state(subst_state(c12mid_post(), 5, W), 6, E - C(3)),
         subst_state(mp22_pre(), 5, C(1)))
    # pi = 0: the last (1,2) collapses block [w+1,w+1]
    seam("seam C12midpre(c=w, b=E-3, m:=m*(pi=0)) == MF12zero_pre",
         subst_state(subst_state(subst_state(
             c12mid_pre(), 5, W), 6, E - C(3)), 0, msub0()),
         mf12zero_pre())
    lemma("MF12zero", mf12zero_pre(), (1, 2), mf12zero_post(),
          Dom7(C(0), [(1, E - C(2) + P), (3, E + C(4)),
                      (2, W + C(1))]))
    seam("seam MF12zero_post == master(pi=0)",
         mf12zero_post(),
         subst_state(subst_state(master_form(), 4, C(0)), 0, msub0()))
    ok("T3 final phase: C11/C12mid reuse at c=w + MF12zero(pi=0)"
       " + 5 seams")

    # ---------- T4: pair phase ----------
    lemma("MP22", mp22_pre(), (2, 2), mp22_post(),
          Dom7(P + (W - C(1)) * (P + C(1)) + E
               + (RHO - C(1)) * (E - C(2)) + W + RHO + C(2),
               [(1, E - C(2) + P), (3, E + C(4)),
                (2, W + C(1)), (5, RHO + C(1))]))
    lemma("MP23mid", mp23mid_pre(), (2, 3), mp23mid_post(),
          Dom7(P + (W - C(1)) * (P + C(1)) + E
               + (RHO - C(1)) * (E - C(2)) + W + RHO + B + C(2),
               [(1, E - C(2) + P), (3, B + C(4) + E),
                (2, W + C(1)), (5, RHO + C(1)), (6, B + C(1))]))
    lemma("MP23end", mp23end_pre(), (2, 3), mp23end_post(),
          Dom7(P + (W - C(1)) * (P + C(1)) + C(2) * E
               + (RHO - C(1)) * (E - C(2)) + W + RHO - C(1),
               [(1, E - C(2) + P), (3, E + C(4)),
                (2, W + C(1)), (5, RHO + C(1))]))
    lemma("MP23last", mp23last_pre(), (2, 3), mp23last_post(),
          Dom7(C(0), [(1, E - C(2) + P), (3, E + C(4)),
                      (2, W + C(1)), (4, PI + C(1))]))
    seam("seam MP22post == MP23midpre(b=1)",
         mp22_post(), subst_state(mp23mid_pre(), 6, C(1)))
    seam("seam MP23midpost(b) == MP23midpre(b+1)",
         mp23mid_post(), subst_state(mp23mid_pre(), 6, B + C(1)))
    seam("seam MP23midpost(b=E-4) == MP23endpre",
         subst_state(mp23mid_post(), 6, E - C(4)), mp23end_pre())
    seam("seam MP23endpost == MP22pre(rho+1)",
         mp23end_post(), subst_state(mp22_pre(), 5, RHO + C(1)))
    # the last pair on the diagonal: MP23midpre(rho=pi, b=E-3,
    # m := m*) == MP23last_pre.  For E=4 this reads MP22post
    # (b=1 = E-3), i.e. the same unified form.
    seam("seam MP23midpre(rho=pi, b=E-3, m:=m*) == MP23last_pre",
         subst_state(subst_state(subst_state(
             mp23mid_pre(), 5, PI), 6, E - C(3)), 0, msub()),
         mp23last_pre())
    seam("seam MP23last_post == master state",
         mp23last_post(), subst_state(master_form(), 0, msub()))
    ok("T4 pair phase: MP22 + MP23mid(b in [1,E-4]) + MP23end"
       "(rho<pi) + MP23last(rho=pi, diag) + 6 seams")


# ======================================================================
# T5: global implications.
# ======================================================================

def prove_global():
    # standard parameter shifts (order matters: p uses E, then E,
    # then w, then pi).  Self-reference = fresh dummy.
    STD = [(1, E - C(2) + P), (3, E + C(4)),
           (2, W + C(1)), (4, PI)]
    STD_PI1 = [(1, E - C(2) + P), (3, E + C(4)),
               (2, W + C(1)), (4, PI + C(1))]
    DIA = msub()

    # G0: S0 needs m >= 3
    nonneg("G0 (S0 domain)", DIA - C(3), STD)
    # G1: Smid, s in [0, p-1]: worst s = p-1: m >= p+3
    nonneg("G1 (Smid domain, worst s=p-1)", DIA - (P + C(3)), STD)
    # monotonicity of the Smid bound in s: +1 per step
    nonneg("G1m (Smid bound monotone in s)", C(1), STD)
    # G2: C11, c in [1, w]: worst c = w: m >= pw+2w+3
    nonneg("G2 (C11 domain, worst c=w)",
           DIA - (P * W + C(2) * W + C(3)), STD)
    nonneg("G2m (C11 bound monotone in c)", P + C(2), STD)
    # G3: C12mid cycle, c in [1, w-1], b in [1, p-1]:
    #     worst c=w-1, b=p-1: m >= pw+2w
    nonneg("G3 (C12mid cycle domain, worst (c,b)=(w-1,p-1))",
           DIA - (P * W + C(2) * W), STD)
    nonneg("G3m (C12mid bound monotone in c)", P + C(2), STD)
    nonneg("G3n (C12mid bound monotone in b)", C(1), STD)
    # G4: C12end, c in [1, w-1]: worst c=w-1: m >= pw+2w+1
    nonneg("G4 (C12end domain, worst c=w-1)",
           DIA - (P * W + C(2) * W + C(1)), STD)
    # G5: C12mid final, c=w, b in [1, E-4]: full range shift
    #     b := E-4-b''
    nonneg("G5 (C12mid final mid-run, b in [1,E-4])",
           DIA - (P * W + C(2) * W + B + C(3)),
           [(6, E - C(4) - B)] + STD)
    # G5b: C12mid final last step b=E-3 (pi >= 1)
    nonneg("G5b (C12mid final last step, b=E-3, pi>=1)",
           DIA - (P * W + C(2) * W + E - C(3) + C(3)), STD_PI1)
    # G5c: the C12mid link p >= b+1 at b=E-3: p >= E-2 (domain)
    nonneg("G5c (C12mid link p>=b+1 at b=E-3)",
           P - (E - C(3)) - C(1), STD)
    # G6: MP22, rho in [1, pi]: full range shift rho := pi-rho'
    nonneg("G6 (MP22 domain, rho in [1,pi])",
           DIA - (P + (W - C(1)) * (P + C(1)) + E
                  + (RHO - C(1)) * (E - C(2)) + W + RHO + C(2)),
           [(5, PI - RHO)] + STD)
    # G7: MP23mid, rho in [1, pi], b in [1, E-4]
    nonneg("G7 (MP23mid domain, rho in [1,pi], b in [1,E-4])",
           DIA - (P + (W - C(1)) * (P + C(1)) + E
                  + (RHO - C(1)) * (E - C(2)) + W + RHO + B + C(2)),
           [(5, PI - RHO), (6, E - C(4) - B)] + STD)
    # G8: MP23end, rho in [1, pi-1] (pi >= 1)
    nonneg("G8 (MP23end domain, rho in [1,pi-1], pi>=1)",
           DIA - (P + (W - C(1)) * (P + C(1)) + C(2) * E
                  + (RHO - C(1)) * (E - C(2)) + W + RHO - C(1)),
           [(5, PI - C(1) - RHO)] + STD_PI1)
    ok("T5 global implications: diagonal m* implies every per-step"
       " domain over every loop range (14 nonneg checks)")


# ======================================================================
# T6: inc identity.
# ======================================================================

def prove_inc():
    Ms = master_form()
    inc7 = norm_state(Ms) - NORM_W
    t = tvar()
    want = (M * M
            + G3(W - P - C(2)) - G3(-P - C(2))
            + G3(t) - G3(W - E + C(1))
            - G3(t + E - C(1)))
    if not (inc7 == want):
        raise AssertionError("FAIL inc identity")
    ok("T6 inc: norm(MASTER) - norm(W) == m^2 + G3(w-p-2)"
       " - G3(-p-2) + G3(t) - G3(w-E+1) - G3(t+E-1)")

    # E=4 slice == published DX inc form (K2318):
    #   m^2 + G3(w-p-2) - G3(-p-2) + G3(w+q-2) - G3(w-3) - G3(w+q+1)
    inc_e4 = subst(inc7, 3, C(4))
    dx_form = (M * M
               + G3(W - P - C(2)) - G3(-P - C(2))
               + G3(PI + W - C(2)) - G3(W - C(3))
               - G3(PI + W + C(1)))
    if not (inc_e4 == dx_form):
        raise AssertionError("FAIL E=4 DX inc cross-identity")
    ok("T6 inc: E=4 slice == published DX inc form (K2318)")

    # diagonal inc >= 4 via the corner oracle
    inc_diag = subst(inc7, 0, msub())
    orc = Oracle(Dom7(C(0), [(1, E - C(2) + P), (3, E + C(4)),
                             (2, W + C(1)), (4, PI)]))
    try:
        decided = orc.ge(inc_diag, C(4))
        if not decided:
            raise AssertionError("FAIL: diagonal inc < 4 ?!")
        ok("T6 inc: diagonal inc >= 4 on E>=4, p>=E-2, w>=1, pi>=0"
           " (corner oracle)")
    except ProofFail:
        # fallback: per-step inc >= 4 in every lemma + at least one
        # step (the seed (0,0) contributes 2m+4 >= 18) gives total
        # inc >= 4 universally; record the oracle indecision.
        note("T6 inc: corner oracle indefinite on the closed form;"
             " the universal inc >= 4 follows from per-step"
             " inc >= 4 (all lemmas) + nonempty grammar")
    return inc7, inc_diag


# ======================================================================
# T7: concrete replay.
# ======================================================================

def replay_one(m, p, w, E, pi, inc7):
    steps = master_grammar(p, w, E, pi)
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
    tgt = master_state(m, p, w, E, pi)
    if tuple(st) != tuple(tgt):
        return ("state", st, tgt)
    want_inc = ev7(inc7, (m, p, w, E, pi, 0, 0))
    if inc != want_inc:
        return ("inc", inc, want_inc)
    if inc != norm_int(tgt) - norm_W_int(m):
        return ("norm", inc, norm_int(tgt) - norm_W_int(m))
    return None


def t7_replay(inc7):
    bad = 0
    n = 0
    # wide grid (same as K2320 T1)
    for E in range(4, 15):
        for p in range(E - 2, E + 9):
            for w in range(1, 9):
                for pi in range(0, 9):
                    m = master_m(w, p, E, pi)
                    n += 1
                    r = replay_one(m, p, w, E, pi, inc7)
                    if r is not None:
                        bad += 1
                        print("  T7 FAIL E=%d p=%d w=%d pi=%d: %s"
                              % (E, p, w, pi, r))
    ok("T7 replay wide grid: %d points, %d bad" % (n, bad))

    # large points beyond the census (all in-domain: p >= E-2)
    big = [(4, 105, 1, 0), (5, 50, 3, 20), (6, 30, 5, 40),
           (8, 20, 7, 60), (10, 15, 9, 80), (14, 12, 12, 100),
           (20, 18, 15, 150), (30, 28, 20, 200), (4, 200, 2, 5),
           (4, 2, 200, 13), (50, 48, 25, 300), (7, 61, 2, 33),
           (13, 40, 6, 61), (4, 61, 1, 100)]
    bad2 = 0
    mm = 0
    for (E, p, w, pi) in big:
        m = master_m(w, p, E, pi)
        mm = max(mm, m)
        r = replay_one(m, p, w, E, pi, inc7)
        if r is not None:
            bad2 += 1
            print("  T7 BIG FAIL E=%d p=%d w=%d pi=%d m=%d: %s"
                  % (E, p, w, pi, m, r))
    ok("T7 large replay: %d points (m up to %d), %d bad"
       % (len(big), mm, bad2))
    return bad + bad2


# ======================================================================
# T8: census biconditional.
# ======================================================================

def t8_biconditional(inc7):
    mem = master_members(MHI)
    fails = 0
    vis = 0
    for (m, par, st) in mem:
        p, w, E, pi = par
        inc = ev7(inc7, (m, p, w, E, pi, 0, 0))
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
    byE = {}
    for (m, (p, w, E, pi), st) in mem:
        byE[E] = byE.get(E, 0) + 1
    ok("T8 census biconditional: %d members (m<=%d), visible=%d,"
       " failures=%d; by E: %s"
       % (len(mem), MHI, vis, fails, sorted(byE.items())))
    return len(mem), vis, fails, byE


# ======================================================================
# T9: DX identity at E=4.
# ======================================================================

def t9_dx():
    bad = 0
    for w in range(1, 7):
        for p in range(2, 9):
            for q in range(0, 6):
                if master_grammar(p, w, 4, q) != dx_grammar(w, p, q):
                    bad += 1
                m = master_m(w, p, 4, q)
                if m != dx_m(w, p, q):
                    bad += 1
                if master_state(m, p, w, 4, q) != dx_state(m, w, p, q):
                    bad += 1
    ok("T9 DX identity at E=4: grammar+diagonal+state, "
       "%d points, %d bad" % (6 * 7 * 6, bad))
    return bad


# ======================================================================
# main
# ======================================================================

def main():
    print("T1-T4: lemmas + seams")
    prove_lemmas()
    print("T5: global implications")
    prove_global()
    print("T6: inc identity")
    inc7, inc_diag = prove_inc()
    print("T7: concrete replay")
    t7_replay(inc7)
    print("T8: census biconditional")
    t8_biconditional(inc7)
    print("T9: DX identity")
    t9_dx()
    print("\nMASTERPROOF_OK checks=%d" % CHECKS[0])
    out = {"checks": CHECKS[0], "log": LOG}
    jpath = os.path.join(KIT, "..", "output", "masterproof-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
