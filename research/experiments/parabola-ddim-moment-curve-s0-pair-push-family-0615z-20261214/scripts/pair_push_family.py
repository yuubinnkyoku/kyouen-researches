#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""THEOREM PP: the pair-push family P(r,d) -- ONE two-parameter family
behind all eleven 0610z U/V survey lines, proved universally.

    P(r,d)(m) = [-d, r-d] u [r+1, m-1-(r+1)d] u [m-(r+1)d+1, 4m],
    r >= 1, d >= 1, m >= r+2+(r+1)d.

Element accounting: the r+1 elements 0..r each pushed DOWN by d
(total (r+1)d down-moves) and the (r+1)d top elements of W's first
block each pushed UP by 1 (the third block grows to [m-U+1,4m],
U = (r+1)d).  Grammar (r-first composition, valid on the FULL
natural domain, every intermediate a valid state):

    entry   (0,0),(1,1)      W(m) -> P(1,1) = T_1          (m >= 5)
    r-loop  (1,1)           P(r',1) -> P(r'+1,1)   (m >= 2r'+5)
    d-loop  (0,1),(1,2)^r   P(r,d') -> P(r,d'+1)   (m >= 2r+3+(r+1)d')

total (r+1)d steps.  inc(P(r,d)) = (r+1)d(2m - r(d+1)) (exact
trivariate Faulhaber identity).  Every step inc >= 4 (monotone), so
Theorem VIS (K2310) gives r = inc: the census-visible members at
cap c*m are EXACTLY {inc <= c*m}; at cap 20m the whole line is
visible iff 2(r+1)d <= 20, else the window is
    m <= r(r+1)d(d+1) / (2(r+1)d - 20)
(windowed super-cap-slope rungs, the 3-block counterparts of the
K2314 B_k/E_3 windowed families).

Correspondences (machine-verified here):
  P(r,1) = T_r, the published T_t family (K2298 Theorem T) -- the
  d=1 column; state forms and inc forms agree exactly.
  The eleven 0610z survey lines are slices:
    U1=P(1,2) U2=P(1,3) U3=P(2,2) U4=P(1,4) U5=P(3,2) U6=P(2,3)
    U7=P(1,5) U8=P(4,2) V1=P(5,2) V2=P(3,3) V3=P(2,4)
  (the survey's two fitted subfamilies are exactly the r=1 column
  [pair-anchor ladder] and the d=2 row; V2/V3 are interior points).
  NEW windowed census slices beyond the survey: (1,6), (4,3),
  (6,2), (7,2) -- see the coverage part.

Machine-checked here (exact arithmetic, Fractions):
  T1  entry / r-loop / d-loop lemmas: the published sym_apply
      mirrored verbatim on MULTIVARIATE polynomial endpoints
      (m, r, d, s); every comparison decided by CORNER
      SUBSTITUTION: each comparison polynomial is linear in m, so
      its extrema over m >= B(r,d[,s]) sit at m = B; substituting
      B and then a fixed variable-shift chain (r := s+k+X etc.)
      maps the remaining domain to the nonnegative orthant, where
      the coefficient expansion is checked exactly.  Any
      comparison not decided this way aborts (ProofFail).  Sound
      (sufficient-condition) and, for this family, complete.
  T2  Faulhaber: norm(P(r,d)) - norm(W) == (r+1)d(2m-r(d+1)) as an
      exact trivariate polynomial identity; per-step inc forms and
      their telescopes (bivariate/trivariate identities).
  T3  monotonicity: every step inc >= 4 on its domain.
  T4  concrete replay: the published byte-exact sym_apply reproduces
      every closed form on the grid {(r,d): domain <= 110} x
      m in [domain, domain+2] plus beyond-the-window spots; every
      intermediate valid; per-step incs match the symbolic forms.
  T5  census biconditional on [1,110]: P-member in census(20m)
      <=> inc <= 20m, every point, BFS inc == closed form.
  T6  R3 coverage: recomputed 3-block residual census (published
      any-solver-hit convention), K2313 3-block ladder points, the
      survey's 11 lines (windows + membership re-derived), NEW
      windowed slices, leftover survey.
  T7  leftover analysis for the next family-ization pass.

Output: prints PAIR_PUSH_OK checks=<n>; writes pair-push-log.json.
Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q20_extract import sym_apply, W_blocks, bfs, canon_of  # noqa: E402
import family_visibility as fv                              # noqa: E402
import anchor_ladders as al                                 # noqa: E402

MHI = 110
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
# Exact multivariate polynomials over variables (m, r, d, s).
# Exponent tuples (em, er, ed, es).
# ======================================================================

def _clean(c):
    return {e: v for e, v in c.items() if v != 0}


class MP:
    __slots__ = ("c",)

    def __init__(self, c=None):
        self.c = _clean(dict(c)) if c else {}

    @staticmethod
    def mono(exp, v=Fraction(1)):
        return MP({exp: Fraction(v)})

    @staticmethod
    def const(v):
        return MP({(0, 0, 0, 0): Fraction(v)})

    def __add__(self, o):
        r = dict(self.c)
        for e, v in o.c.items():
            r[e] = r.get(e, Fraction(0)) + v
        return MP(_clean(r))

    def __sub__(self, o):
        r = dict(self.c)
        for e, v in o.c.items():
            r[e] = r.get(e, Fraction(0)) - v
        return MP(_clean(r))

    def __mul__(self, o):
        r = {}
        for e1, v1 in self.c.items():
            for e2, v2 in o.c.items():
                e = (e1[0] + e2[0], e1[1] + e2[1],
                     e1[2] + e2[2], e1[3] + e2[3])
                r[e] = r.get(e, Fraction(0)) + v1 * v2
        return MP(_clean(r))

    def __neg__(self):
        return MP({e: -v for e, v in self.c.items()})

    def __eq__(self, o):
        return isinstance(o, MP) and self.c == o.c

    def __repr__(self):
        names = ("m", "r", "d", "s")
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
    return MP.mono((1, 0, 0, 0))


def Rv():
    return MP.mono((0, 1, 0, 0))


def Dv():
    return MP.mono((0, 0, 1, 0))


def Sv():
    return MP.mono((0, 0, 0, 1))


def C(v):
    return MP.const(v)


def mpow(p, k):
    r = C(1)
    for _ in range(k):
        r = r * p
    return r


def subst(g, idx, p):
    """Substitute variable idx := p (p may mention idx; the new
    occurrence of idx is a fresh dummy)."""
    r = MP()
    for e, v in g.c.items():
        k = e[idx]
        base = tuple(e[i] if i != idx else 0 for i in range(4))
        term = MP.mono(base, v) * mpow(p, k)
        r = r + term
    return r


def subst_state(st, idx, p):
    return tuple((subst(s, idx, p), subst(e, idx, p)) for s, e in st)


# ======================================================================
# Corner-substitution sign oracle.
# ======================================================================

class Dom:
    """Domain: m >= B(r,d[,s]) (an MP without m), plus integer lower
    bounds on r/d/s, plus optionally one link r >= s + k.  The plan
    maps (r,d,s) to the nonnegative orthant by valid shifts."""

    def __init__(self, m_bound, rlo=None, dlo=None, slo=None,
                 r_minus_s=None):
        self.m_bound = m_bound
        self.rlo = rlo
        self.dlo = dlo
        self.slo = slo
        self.r_minus_s = r_minus_s
        if r_minus_s is not None:
            assert slo is not None

    def plan(self):
        subs = []
        if self.r_minus_s is not None:
            subs.append((1, Sv() + C(self.r_minus_s) + Rv()))
            subs.append((3, C(self.slo) + Sv()))
            if self.dlo is not None:
                subs.append((2, C(self.dlo) + Dv()))
        else:
            if self.rlo is not None:
                subs.append((1, C(self.rlo) + Rv()))
            if self.dlo is not None:
                subs.append((2, C(self.dlo) + Dv()))
            if self.slo is not None:
                subs.append((3, C(self.slo) + Sv()))
        return subs

    def __repr__(self):
        s = "m >= (%s)" % self.m_bound
        if self.rlo is not None:
            s += ", r >= %d" % self.rlo
        if self.dlo is not None:
            s += ", d >= %d" % self.dlo
        if self.slo is not None:
            s += ", s >= %d" % self.slo
        if self.r_minus_s is not None:
            s += ", r >= s + %d" % self.r_minus_s
        return s


class Oracle:
    def __init__(self, dom):
        self.dom = dom

    def _nonneg(self, h):
        """h has no m; prove h >= 0 on the domain via the plan."""
        g = h
        for (idx, p) in self.dom.plan():
            g = subst(g, idx, p)
        return all(v >= 0 for v in g.c.values())

    def _cmp(self, f, g):
        h = (f - g)
        if not h.c:
            return "eq"
        a = Fraction(0)
        rest = MP()
        for e, v in h.c.items():
            if e[0] > 1:
                raise ProofFail("m-degree > 1 in %s" % h)
            if e[0] == 1:
                if any(e[1:]):
                    raise ProofFail("mixed m term in %s" % h)
                a += v
            else:
                rest = rest + MP.mono(e, v)
        if a > 0:
            # h increasing in m: minimum at m = B
            hmin = rest + self.dom.m_bound * C(a)
            if self._nonneg(hmin - C(1)):
                return "gt"
            if self._nonneg(hmin):
                return "ge"
            raise ProofFail("cannot decide %s vs %s (min corner) on %s"
                            % (f, g, self.dom))
        if a < 0:
            # h decreasing in m: maximum at m = B
            hmax = rest * C(-1) + self.dom.m_bound * C(-a)
            if self._nonneg(hmax - C(1)):
                return "lt"
            if self._nonneg(hmax):
                return "le"
            raise ProofFail("cannot decide %s vs %s (max corner) on %s"
                            % (f, g, self.dom))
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
        c = self._cmp(f, g)
        if c in ("lt", "le", "eq"):
            return True
        if c in ("gt", "ge"):
            return False
        raise ProofFail("le indefinite")

    def lt(self, f, g):
        c = self._cmp(f, g)
        if c == "lt":
            return True
        if c in ("gt", "ge", "eq"):
            return False
        raise ProofFail("lt indefinite")

    def ge(self, f, g):
        c = self._cmp(f, g)
        if c in ("gt", "ge", "eq"):
            return True
        if c in ("lt", "le"):
            return False
        raise ProofFail("ge indefinite")

    def gt(self, f, g):
        c = self._cmp(f, g)
        if c == "gt":
            return True
        if c in ("ge", "lt", "le", "eq"):
            return False
        raise ProofFail("gt indefinite")

    def ne(self, f, g):
        c = self._cmp(f, g)
        if c in ("gt", "lt"):
            return True
        if c == "eq":
            return False
        raise ProofFail("ne indefinite")


# ======================================================================
# The published sym_apply, mirrored verbatim on MP endpoints.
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
# The family forms.
# ======================================================================

def U_poly():
    return (Rv() + C(1)) * Dv()


def P_form():
    """P(r,d), 3 blocks, in (m, r, d)."""
    U = U_poly()
    return (
        (Dv() * C(-1), Rv() - Dv()),
        (Rv() + C(1), Mv() - C(1) - U),
        (Mv() - U + C(1), Mv() * C(4)),
    )


def I_form():
    """I_D(s), 4 blocks, in (m, r, d, s): the d-loop intermediate."""
    U = U_poly()
    return (
        (C(-1) - Dv(), Sv() - Dv() - C(2)),
        (Sv() - Dv(), Rv() - Dv()),
        (Rv() + C(1), Mv() - C(1) - U - Sv()),
        (Mv() + C(1) - U - Sv(), Mv() * C(4)),
    )


def inc_form():
    """inc(P(r,d)) = (r+1)d(2m - r(d+1)), expanded."""
    return (Rv() + C(1)) * Dv() * (Mv() * C(2) - Rv() * (Dv() + C(1)))


def dloop_bound():
    return C(2) * Rv() + C(3) + U_poly()


# ======================================================================
# Faulhaber for polynomial endpoints.
# ======================================================================

def G3(n):
    """sum_{k=1}^{n} k^2 = (2n^3+3n^2+n)/6."""
    return (mpow(n, 3) * C(2) + mpow(n, 2) * C(3) + n) * C(Fraction(1, 6))


def sqn(lo, hi):
    return G3(hi) - G3(lo - C(1))


def norm_state(st):
    t = MP()
    for s, e in st:
        t = t + sqn(s, e)
    return t


NORM_W = norm_state(((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4))))


# ======================================================================
# T1: the lemmas.
# ======================================================================

LEMMA_LOG = {}


def lemma_entry():
    """W -> (0,0) -> (1,1) -> P(1,1) = T_1; domain m >= 5."""
    dom = Dom(m_bound=C(5))
    orc = Oracle(dom)
    W = ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))
    check_valid(W, orc, "entry/W")
    inc1 = step_inc(W[0][0], W[0][1])
    ok(orc.ge(inc1, C(4)), "entry step1 inc < 4")
    st = sym_apply_poly(W, 0, 0, orc)
    check_valid(st, orc, "entry/step1")
    inc2 = step_inc(st[1][0], st[1][1])
    ok(orc.ge(inc2, C(4)), "entry step2 inc < 4")
    st2 = sym_apply_poly(st, 1, 1, orc)
    check_valid(st2, orc, "entry/step2")
    tgt = subst_state(P_form(), 1, C(1))
    tgt = subst_state(tgt, 2, C(1))
    ok(st2 == tgt, "entry: reached %s want %s" % (st2, tgt))
    # entry telescope
    tot = inc1 + inc2
    ok(tot == (Mv() * C(4) - C(4)), "entry inc telescope")
    LEMMA_LOG["entry"] = {
        "domain": "m >= 5",
        "grammar": "(0,0),(1,1)",
        "target": "P(1,1) = T_1",
        "inc_steps": ["2m", "2m-4"],
        "inc_total": "4m-4",
    }
    note("T1 entry: (0,0),(1,1): W -> P(1,1)=T_1 proved on m>=5 "
         "(inc 2m + 2m-4 = 4m-4)")


def lemma_R1():
    """P(r,1) -> (1,1) -> P(r+1,1); domain m >= 2r+5, r >= 1."""
    dom = Dom(m_bound=C(2) * Rv() + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(P_form(), 2, C(1))
    check_valid(src, orc, "R1/src")
    x, y = src[1][0], src[1][1]
    inc = step_inc(x, y)
    ok(orc.ge(inc, C(4)), "R1 inc < 4")
    ok(inc == (Mv() * C(2) - Rv() * C(4) - C(4)), "R1 inc form")
    st = sym_apply_poly(src, 1, 1, orc)
    tgt = subst_state(P_form(), 2, C(1))
    tgt = subst_state(tgt, 1, Rv() + C(1))
    ok(st == tgt, "R1: reached %s want %s" % (st, tgt))
    check_valid(tgt, orc, "R1/tgt")
    LEMMA_LOG["R1"] = {
        "domain": "m >= 2r+5, r >= 1",
        "grammar": "(1,1)",
        "maps": "P(r,1) -> P(r+1,1)",
        "inc_step": "2m-4r-4",
    }
    note("T1 R1: (1,1): P(r,1) -> P(r+1,1) proved on m>=2r+5 "
         "(inc 2m-4r-4 >= 4)")


def lemma_D_first():
    """P(r,d) -> (0,1) -> I_D(1); m >= 2r+3+(r+1)d, r,d >= 1."""
    dom = Dom(m_bound=dloop_bound(), rlo=1, dlo=1)
    orc = Oracle(dom)
    src = P_form()
    check_valid(src, orc, "D_first/src")
    x, y = src[0][0], src[1][1]
    inc = step_inc(x, y)
    ok(orc.ge(inc, C(4)), "D_first inc < 4")
    ok(inc == (Mv() * C(2) - Rv() * Dv() * C(2)), "D_first inc form")
    st = sym_apply_poly(src, 0, 1, orc)
    tgt = subst_state(I_form(), 3, C(1))
    ok(st == tgt, "D_first: reached %s want %s" % (st, tgt))
    check_valid(tgt, orc, "D_first/tgt")
    LEMMA_LOG["D_first"] = {
        "domain": "m >= 2r+3+(r+1)d, r,d >= 1",
        "grammar": "(0,1)",
        "maps": "P(r,d) -> I_D(1)",
        "inc_step": "2m-2rd",
    }
    note("T1 D_first: (0,1): P(r,d) -> I_D(1) proved on "
         "m>=2r+3+(r+1)d (inc 2m-2rd >= 4)")


def lemma_D_mid():
    """I_D(s) -> (1,2) -> I_D(s+1); m >= 2r+3+(r+1)d, r >= s+1 >= 2,
    d >= 1."""
    dom = Dom(m_bound=dloop_bound(), dlo=1, slo=1, r_minus_s=1)
    orc = Oracle(dom)
    src = I_form()
    check_valid(src, orc, "D_mid/src")
    x, y = src[1][0], src[2][1]
    inc = step_inc(x, y)
    ok(orc.ge(inc, C(4)), "D_mid inc < 4")
    ok(inc == (Mv() * C(2) - Rv() * Dv() * C(2) - Sv() * C(4)),
       "D_mid inc form")
    st = sym_apply_poly(src, 1, 2, orc)
    tgt = subst_state(I_form(), 3, Sv() + C(1))
    ok(st == tgt, "D_mid: reached %s want %s" % (st, tgt))
    check_valid(tgt, orc, "D_mid/tgt")
    LEMMA_LOG["D_mid"] = {
        "domain": "m >= 2r+3+(r+1)d, r >= s+1, s >= 1, d >= 1",
        "grammar": "(1,2)",
        "maps": "I_D(s) -> I_D(s+1)",
        "inc_step": "2m-2rd-4s",
    }
    note("T1 D_mid: (1,2): I_D(s) -> I_D(s+1) proved on "
         "m>=2r+3+(r+1)d, 1<=s<=r-1 (inc 2m-2rd-4s >= 4)")


def lemma_D_last():
    """I_D(r) -> (1,2) -> P(r,d+1); m >= 2r+3+(r+1)d, r,d >= 1.
    The remainder block [-d+r, r-d] empties and is dropped; the
    pushed singleton merges into the growing first block."""
    dom = Dom(m_bound=dloop_bound(), rlo=1, dlo=1)
    orc = Oracle(dom)
    src = subst_state(I_form(), 3, Rv())
    check_valid(src, orc, "D_last/src")
    x, y = src[1][0], src[2][1]
    inc = step_inc(x, y)
    ok(orc.ge(inc, C(4)), "D_last inc < 4")
    ok(inc == (Mv() * C(2) - Rv() * Dv() * C(2) - Rv() * C(4)),
       "D_last inc form")
    st = sym_apply_poly(src, 1, 2, orc)
    tgt = subst_state(P_form(), 2, Dv() + C(1))
    ok(st == tgt, "D_last: reached %s want %s" % (st, tgt))
    check_valid(tgt, orc, "D_last/tgt")
    LEMMA_LOG["D_last"] = {
        "domain": "m >= 2r+3+(r+1)d, r,d >= 1",
        "grammar": "(1,2)",
        "maps": "I_D(r) -> P(r,d+1)",
        "inc_step": "2m-2rd-4r",
    }
    note("T1 D_last: (1,2): I_D(r) -> P(r,d+1) proved on "
         "m>=2r+3+(r+1)d (inc 2m-2rd-4r >= 4; remainder drops, "
         "singleton merges)")


# ======================================================================
# T2: Faulhaber identity + telescopes.
# ======================================================================

def sum_shift(count, body_a, body_b, kvar_idx):
    """Sum over k = 0..count-1 of (body_a + body_b*k) where k is the
    variable kvar_idx: = body_a*count + body_b*count*(count-1)/2."""
    cnt = count
    return body_a * cnt + body_b * cnt * (cnt - C(1)) * C(Fraction(1, 2))


def part_T2():
    # norm identity
    ndiff = (norm_state(P_form()) - NORM_W)
    ok(ndiff == inc_form(),
       "T2: norm(P) - norm(W) != (r+1)d(2m-r(d+1))")
    CHECKS[0] += 1
    # entry + R-part telescope: 4m-4 + sum_{r'=1}^{r-1} (2m-4r'-4)
    # == 2(r+1)(m-r)   [k = r'-1 runs 0..r-2]
    rsum = sum_shift(Rv() - C(1), Mv() * C(2) - C(8), C(-4), 1)
    rpart = (Mv() * C(4) - C(4)) + rsum
    ok(rpart == (Mv() * C(2) - Rv() * C(2)) * (Rv() + C(1)),
       "T2: R-part telescope != 2(r+1)(m-r)")
    CHECKS[0] += 1
    # D-loop telescope: sum_{s=0}^{r} (2m-2rd-4s)
    # == 2(r+1)(m-r(d+1))
    base = Mv() * C(2) - Rv() * Dv() * C(2)
    dsum = sum_shift(Rv() + C(1), base, C(-4), 3)
    ok(dsum == (Mv() * C(2) - Rv() * (Dv() + C(1)) * C(2)) * (Rv() + C(1)),
       "T2: D-loop telescope != 2(r+1)(m-r(d+1))")
    CHECKS[0] += 1
    # full: 2(r+1)(m-r) + sum_{d'=1}^{d-1} 2(r+1)(m-r(d'+1))
    # == inc closed form   [k = d'-1 runs 0..d-2]
    dloop = (Mv() * C(2) - Rv() * (Dv() + C(1)) * C(2)) * (Rv() + C(1))
    fsum = sum_shift(Dv() - C(1), subst(dloop, 2, C(1)),
                     (Rv() + C(1)) * (Rv() * C(-2)), 2)
    full = (Mv() * C(2) - Rv() * C(2)) * (Rv() + C(1)) + fsum
    ok(full == inc_form(),
       "T2: full telescope != (r+1)d(2m-r(d+1))")
    CHECKS[0] += 1
    note("T2: Faulhaber norm identity + entry/R/D telescopes verified "
         "as exact polynomial identities in (m,r,d)")


# ======================================================================
# Concrete helpers.
# ======================================================================

def P_state(m, r, d):
    U = (r + 1) * d
    return ((-d, r - d), (r + 1, m - 1 - U), (m - U + 1, 4 * m))


def P_inc(m, r, d):
    return (r + 1) * d * (2 * m - r * (d + 1))


def P_dom(m, r, d):
    return m >= r + 2 + (r + 1) * d


def grammar_word(r, d):
    word = [(0, 0), (1, 1)]
    word += [(1, 1)] * (r - 1)
    for _ in range(d - 1):
        word.append((0, 1))
        word += [(1, 2)] * r
    return word


def valid_state(st):
    return (all(lo <= hi for lo, hi in st)
            and all(st[i][1] + 2 <= st[i + 1][0]
                    for i in range(len(st) - 1)))


CENSUS = {}
PARENTS = {}


def census(m):
    if m not in CENSUS:
        seen, par = bfs(m, 20 * m)
        CENSUS[m] = seen
        PARENTS[m] = par
    return CENSUS[m]


def parents(m):
    if m not in CENSUS:
        census(m)
    return PARENTS[m]


# ======================================================================
# T3b: the T-column correspondence (published T_t family).
# ======================================================================

def part_Tcol():
    for t in range(1, 13):
        for m in range(2 * t + 3, 2 * t + 9):
            st_mine = P_state(m, t, 1)
            st_T = ((-1, t - 1), (t + 1, m - 2 - t), (m - t, 4 * m))
            ok(st_mine == st_T,
               "Tcol: P(%d,1) != T_%d at m=%d" % (t, t, m))
            ok(P_inc(m, t, 1) == 2 * (t + 1) * (m - t),
               "Tcol: inc mismatch at t=%d m=%d" % (t, m))
    note("T3b: P(r,1) == T_r (published K2298 Theorem T template, "
         "states + inc forms 2(t+1)(m-t)) verified for t=1..12")
    # classify check on sample points
    classified = {}
    for t in (1, 3, 7, 12):
        for m in (2 * t + 3, 2 * t + 6):
            fam = al.classify(P_state(m, t, 1), m)
            ok(fam == "T_t", "Tcol classify: %s at t=%d m=%d"
               % (fam, t, m))
    note("T3b: classify(P(r,1)) == T_t at sample points (published "
         "any-solver-hit convention)")


# ======================================================================
# T4: concrete replay.
# ======================================================================

def part_T4():
    n_pts = 0
    for r in range(1, 60):
        for d in range(1, 60):
            lo = r + 2 + (r + 1) * d
            if lo > MHI:
                break
            for m in range(lo, min(MHI, lo + 2) + 1):
                n_pts += 1
                w = W_blocks(m)
                cum = 0
                # expected per-step incs
                exp = [2 * m, 2 * m - 4]
                exp += [2 * m - 4 * rp - 4 for rp in range(1, r)]
                for dd in range(1, d):
                    exp.append(2 * m - 2 * r * dd)
                    exp += [2 * m - 2 * r * dd - 4 * s
                            for s in range(1, r + 1)]
                ok(len(exp) == (r + 1) * d,
                   "T4 word/inc count at r=%d d=%d" % (r, d))
                word = grammar_word(r, d)
                ok(len(word) == len(exp), "T4 word length")
                for (i, j), ein in zip(word, exp):
                    x, y = w[i][0], w[j][1]
                    inc = 2 * (y - x) + 2
                    ok(inc == ein,
                       "T4 step inc %d != %d at r=%d d=%d m=%d"
                       % (inc, ein, r, d, m))
                    cum += inc
                    w = sym_apply(w, i, j)
                    ok(w is not None, "T4 sym_apply None")
                    ok(valid_state(w), "T4 intermediate invalid")
                ok(w == P_state(m, r, d),
                   "T4 final state mismatch at r=%d d=%d m=%d" % (r, d, m))
                ok(cum == P_inc(m, r, d),
                   "T4 total inc mismatch at r=%d d=%d m=%d" % (r, d, m))
    # beyond-the-window spots
    for (r, d) in ((1, 2), (2, 2), (3, 3), (5, 2), (2, 4), (1, 6),
                   (6, 2), (4, 3), (7, 2), (2, 3), (9, 1), (12, 1)):
        for m in (150, 300, 500):
            n_pts += 1
            w = W_blocks(m)
            cum = 0
            for (i, j) in grammar_word(r, d):
                x, y = w[i][0], w[j][1]
                cum += 2 * (y - x) + 2
                w = sym_apply(w, i, j)
                ok(w is not None, "T4 spot sym_apply None")
                ok(valid_state(w), "T4 spot intermediate invalid")
            ok(w == P_state(m, r, d),
               "T4 spot final mismatch r=%d d=%d m=%d" % (r, d, m))
            ok(cum == P_inc(m, r, d),
               "T4 spot inc mismatch r=%d d=%d m=%d" % (r, d, m))
    note("T4: concrete replay of the published sym_apply: %d points "
         "(all (r,d) with domain<=110 x m in [dom,dom+2], plus 36 "
         "beyond-the-window spots up to m=500); every intermediate "
         "valid, per-step incs match the symbolic forms, final "
         "states and totals match the closed forms" % n_pts)
    return n_pts


# ======================================================================
# T5: census biconditional.
# ======================================================================

def part_T5():
    n_pts = 0
    bad = 0
    for m in range(1, MHI + 1):
        census(m)
    for r in range(1, 60):
        for d in range(1, 60):
            lo = r + 2 + (r + 1) * d
            if lo > MHI:
                break
            for m in range(lo, MHI + 1):
                st = P_state(m, r, d)
                inc = P_inc(m, r, d)
                vis = inc <= 20 * m
                n_pts += 1
                if (st in census(m)) != vis:
                    bad += 1
                elif vis and census(m)[st] != inc:
                    bad += 1
    ok(bad == 0, "T5: %d biconditional/inc mismatches of %d points"
       % (bad, n_pts))
    note("T5: census biconditional on [1,110]: %d (r,d,m) points, "
         "membership <=> inc<=20m exact, BFS inc == closed form "
         "(0 mismatches)" % n_pts)
    return n_pts


# ======================================================================
# T6: R3 coverage, the survey's 11 lines, new slices.
# ======================================================================

SURVEY = {
    "U1": (1, 2), "U2": (1, 3), "U3": (2, 2), "U4": (1, 4),
    "U5": (3, 2), "U6": (2, 3), "U7": (1, 5), "U8": (4, 2),
    "V1": (5, 2), "V2": (3, 3), "V3": (2, 4),
}
SURVEY_INC = {
    "U1": (8, -12), "U2": (12, -24), "U3": (12, -36), "U4": (16, -40),
    "U5": (16, -72), "U6": (18, -72), "U7": (20, -60), "U8": (20, -120),
    "V1": (24, -180), "V2": (24, -144), "V3": (24, -120),
}
SURVEY_WINDOW = {
    "U1": (7, 110), "U2": (9, 110), "U3": (10, 110), "U4": (11, 110),
    "U5": (13, 110), "U6": (13, 110), "U7": (13, 110), "U8": (16, 110),
    "V1": (19, 45), "V2": (17, 36), "V3": (16, 30),
}


def ladder3_points():
    pts = set()
    for m in range(1, MHI + 1):
        for j in range(0, 16):
            if al.dom_TL(m, j):
                pts.add((m, al.st_TL(m, j)))
            if al.dom_BJ(m, j):
                pts.add((m, al.st_BJ(m, j)))
            if al.dom_BJp(m, j):
                pts.add((m, al.st_BJp(m, j)))
    return pts


def part_T6():
    # R3: recomputed 3-block residual census (any-solver-hit)
    R3 = set()
    for m in range(1, MHI + 1):
        for st in census(m):
            if len(st) == 3 and al.classify(st, m) is None:
                R3.add((m, st))
    ok(len(R3) == 2529, "T6: |R3| = %d, survey says 2529" % len(R3))
    lad3 = ladder3_points()
    covered3 = R3 & lad3
    ok(len(covered3) == 1473,
       "T6: |covered3| = %d, erratum says 1473" % len(covered3))
    uncovered = R3 - covered3
    ok(len(uncovered) == 1056,
       "T6: |uncovered| = %d, erratum says 1056" % len(uncovered))

    # P-visible points on [1,110]
    P_vis = set()
    for r in range(1, 60):
        for d in range(1, 60):
            lo = r + 2 + (r + 1) * d
            if lo > MHI:
                break
            for m in range(lo, MHI + 1):
                if P_inc(m, r, d) <= 20 * m:
                    P_vis.add((m, P_state(m, r, d), r, d))
    pvis_states = {(m, st) for (m, st, r, d) in P_vis}

    # survey's 11 lines: inc forms, windows, membership
    survey_report = {}
    survey_states = set()
    for name, (r, d) in sorted(SURVEY.items()):
        c, k = SURVEY_INC[name]
        ok(P_inc(10, r, d) == c * 10 + k and P_inc(61, r, d) == c * 61 + k,
           "T6: %s inc form mismatch" % name)
        win = []
        for m in range(1, MHI + 1):
            if P_dom(m, r, d) and P_inc(m, r, d) <= 20 * m:
                win.append(m)
        ok(win and win[0] == SURVEY_WINDOW[name][0]
           and win[-1] == SURVEY_WINDOW[name][1],
           "T6: %s window %s..%s != survey %s"
           % (name, win and win[0], win and win[-1],
              SURVEY_WINDOW[name]))
        sts = {(m, P_state(m, r, d)) for m in win}
        n_unc = len(sts & uncovered)
        ok(sts <= uncovered,
           "T6: %s has states outside the uncovered set" % name)
        survey_states |= sts
        survey_report[name] = {
            "slice": [r, d],
            "inc_form": "%dm%+d" % (c, k),
            "window": [win[0], win[-1]],
            "n_states": len(sts),
            "n_in_uncovered": n_unc,
        }
    ok(len(survey_states) == 858,
       "T6: 11 survey lines cover %d states, survey says 858"
       % len(survey_states))
    ok(survey_states <= pvis_states, "T6: survey states not in P_vis")

    # all P slices intersecting R3
    p_in_R3 = pvis_states & R3
    ok(p_in_R3 == pvis_states - {(m, st) for (m, st) in pvis_states
                                 if al.classify(st, m) is not None},
       "T6: R3 consistency")
    p_in_uncovered = pvis_states & uncovered
    new_slices = {}
    for (m, st, r, d) in sorted(P_vis):
        if (m, st) in p_in_uncovered and (r, d) not in \
                {v for v in SURVEY.values()}:
            new_slices.setdefault((r, d), set()).add((m, st))
    new_report = []
    for (r, d) in sorted(new_slices):
        sts = new_slices[(r, d)]
        ms = sorted(mm for (mm, _) in sts)
        slope = 2 * (r + 1) * d
        new_report.append({
            "slice": [r, d],
            "inc_form": "2(r+1)d*m - r(r+1)d(d+1) = %dm%+d at r=%d d=%d"
                        % (slope, -r * (r + 1) * d * (d + 1), r, d),
            "window": [ms[0], ms[-1]],
            "n_states": len(sts),
            "windowed": slope > 20,
        })
    # P overlap with K2313 3-block ladders
    ok(len(pvis_states & lad3) == 0,
       "T6: P slices overlap the K2313 3-block ladder points")

    # per-family classification of P_vis states outside R3
    cls_hist = {}
    for (m, st) in sorted(pvis_states):
        fam = al.classify(st, m)
        if fam is not None:
            cls_hist[fam] = cls_hist.get(fam, 0) + 1
    ok(sum(cls_hist.values()) == len(pvis_states) - len(p_in_R3),
       "T6: classification histogram inconsistent")

    leftover = uncovered - pvis_states
    report = {
        "R3": len(R3),
        "covered3": len(covered3),
        "uncovered": len(uncovered),
        "P_vis_states": len(pvis_states),
        "P_in_R3": len(p_in_R3),
        "P_classified": cls_hist,
        "P_in_uncovered": len(p_in_uncovered),
        "survey11_states": len(survey_states),
        "new_slices": new_report,
        "new_slice_states": sum(x["n_states"] for x in new_report),
        "leftover": len(leftover),
    }
    note("T6: R3=%d, K2313 3-block ladder covered=%d, uncovered=%d; "
         "P(r,d) census-visible states=%d, in uncovered=%d (survey 11 "
         "lines=%d, NEW slices=%s covering %d); leftover=%d"
         % (report["R3"], report["covered3"], report["uncovered"],
            report["P_vis_states"], report["P_in_uncovered"],
            report["survey11_states"],
            [x["slice"] for x in new_report],
            report["new_slice_states"], report["leftover"]))
    return R3, uncovered, pvis_states, leftover, survey_report, report


# ======================================================================
# T7: leftover analysis.
# ======================================================================

def part_T7(leftover):
    m_hist = {}
    depth_hist = {}
    prefix3 = {}
    for (m, st) in sorted(leftover):
        m_hist[m] = m_hist.get(m, 0) + 1
        path = canon_of(st, parents(m))
        depth_hist[len(path)] = depth_hist.get(len(path), 0) + 1
        key = tuple(path[:3])
        prefix3[key] = prefix3.get(key, 0) + 1
    small = sum(v for k, v in m_hist.items() if k < 12)
    big = sum(v for k, v in m_hist.items() if k >= 12)
    top_prefix = sorted(prefix3.items(), key=lambda kv: (-kv[1], kv[0]))[:12]
    note("T7: leftover %d states: %d at m<12, %d at m>=12; depth "
         "(canon path length) histogram %s; top canon 3-prefixes %s"
         % (len(leftover), small, big,
            dict(sorted(depth_hist.items())),
            [(list(k), v) for k, v in top_prefix]))
    return {
        "n": len(leftover),
        "m_lt_12": small,
        "m_ge_12": big,
        "depth_hist": {str(k): v for k, v in sorted(depth_hist.items())},
        "top_prefixes": [[list(k), v] for k, v in top_prefix],
    }


# ======================================================================
# main
# ======================================================================

def main():
    print("== T1: lemmas (symbolic, corner-substitution oracle)")
    lemma_entry()
    lemma_R1()
    lemma_D_first()
    lemma_D_mid()
    lemma_D_last()
    print("== T2: Faulhaber + telescopes")
    part_T2()
    print("== T3b: T-column correspondence")
    part_Tcol()
    print("== T4: concrete replay")
    n4 = part_T4()
    print("== T5: census biconditional")
    n5 = part_T5()
    print("== T6: R3 coverage")
    (R3, uncovered, pvis, leftover, survey_report, report) = part_T6()
    print("== T7: leftover analysis")
    left_rep = part_T7(leftover)

    out = {
        "checks": CHECKS[0],
        "log": LOG,
        "theorem": {
            "family": "P(r,d)(m) = [-d, r-d] u [r+1, m-1-(r+1)d] u "
                      "[m-(r+1)d+1, 4m]",
            "domain": "r >= 1, d >= 1, m >= r+2+(r+1)d",
            "grammar": "entry (0,0),(1,1) to P(1,1)=T_1; r-loop "
                       "(1,1) x (r-1); d-loop x (d-1): (0,1),(1,2)^r",
            "steps_total": "(r+1)d",
            "inc_closed_form": "(r+1)d(2m - r(d+1))",
            "visibility_cap_cm": "inc <= c*m; at c=20: whole line iff "
                                 "2(r+1)d <= 20, else m <= "
                                 "r(r+1)d(d+1)/(2(r+1)d-20)",
        },
        "lemmas": LEMMA_LOG,
        "replay_points": n4,
        "census_points": n5,
        "survey11": survey_report,
        "coverage": report,
        "leftover": left_rep,
    }
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "output",
                           "pair-push-log.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("PAIR_PUSH_OK checks=%d" % CHECKS[0])


if __name__ == "__main__":
    main()
