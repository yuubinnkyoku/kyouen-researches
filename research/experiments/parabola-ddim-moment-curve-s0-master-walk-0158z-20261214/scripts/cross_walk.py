#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem W: universal reachability of the cross-walk family W(p, a).

K2297/K2298 structured the 797 one-off residual states into the
quadratic ladder L_k; K2299 added the split ladders G_s (even) and
G~_s (odd).  The largest remaining census cluster is the set of
4-block one-off states with slope signature
[0,0,0,0,0,1/2,1/2,4]: 40 published len>=3 chains (213 states on
[1,111)).  Among these, the states whose two left singletons are
{-1-p},{-a} and whose two middle blocks are [1,(m-4-p-a)/2] and
[(m+2-p-a)/2,4m] -- 14 of the 40 published chains (88 states) plus
5 sub-chain-length states (see part E) -- form ONE two-parameter
family W(p,a), and this kit proves its reachability universally.
The other 26 same-signature chains (singleton pairs such as
{-1},{0}, or middle blocks starting at 2, 3, ...) are NOT of this
form and remain one-off observations.

THE FAMILY (m = 2h+p+a+6, h >= 0, 1 <= a <= p-1; m = p+a mod 2):

    W(p,a)(m) = {-1-p} u {-a} u [1, (m-4-p-a)/2] u [(m+2-p-a)/2, 4m]

    inc(W(p,a)(m)) = m^2/2 + (p+a+1)m + ((p-a+1)^2 - 1)/2

SPECIAL CASES: a=1, p=2s-2 is exactly the odd split ladder G~_s of
Theorem H (K2299) -- the a=1 slice.  The even-parity instances
(p+a even) and all a >= 2 slices are NEW.  The neighbouring shapes
a=0 (ladder L_k, K2297/K2298) and a=p (even split ladder G_s,
K2299) are different grammars and stay where they are.

THE CHAIN (explicit, m-uniform, NO case splits on the domain):

    C(p,a)(m) = (0,0), (0,1) x p, (1,1), (1,2) x a, (2,2), (3,3) x h
                (h = (m-6-p-a)/2 descent steps)

Structure: the (0,1)^p prefix pushes the left singleton down and the
middle-block top up ((0,1) crosses between block 0 and block 1);
the (1,1) bridge splits off the singleton {0}; the (1,2)^a CROSS WALK
steps the singleton staircase {0},{-1},...,{-a} down while the middle
block climbs into the right block; the single (2,2) hollows the
middle block and frees the singleton {1}; the (3,3)^h descent then
eats the middle block completely, growing [1,1+t] left and
[m-2-p-a-t,4m] right, and dissolves it exactly at t = h.

THEOREM W (proved, universal over 1 <= a <= p-1, m = p+a mod 2,
           m >= p+a+6):
  (a) VALIDITY: C(p,a)(m) is a legal unit-exchange path
      W(m) -> W(p,a)(m).  Verified SYMBOLICALLY: every state along
      the path is affine in (h,p,a,u) (u = loop index; the ring
      Poly4 below), every merge/non-merge, every skip condition
      (x==y, x==y+2), every block-nonemptiness condition and every
      monotonicity check is an affine form whose sign/identity is
      asserted on the exact domain (corner checks; all coefficients
      of the unbounded variables are nonnegative where needed).
      On this domain the merge pattern is UNCONDITIONAL (every
      adjacency check is a polynomial identity), so no case splits
      are needed -- cleaner than Theorems R and H.
  (b) MONOTONICITY: every step inc = 2(y-x)+2 >= 4 > 0 on the
      domain (symbolic checks), so cumulative inc increases strictly
      and telescopes to the state inc (Faulhaber in the ring).
  (c) CONSEQUENCE: r(W(p,a)(m)) = inc(W(p,a)(m)) for all valid
      (p,a,m) -- ">=" any path ends at the state, "<=" the monotone
      chain.  Hence for EVERY cap C:
          W(p,a)(m) in reachable(m, C) <=> C >= inc formula.

COROLLARY W1: G~_s = W(2s-2, 1) (block-form identity asserted);
      Theorem H's family is the a=1 slice; its inc formula is
      reproduced exactly.
COROLLARY W2 (cap c*m presence region, proved): present iff
      p+a+6 <= m (parity m = p+a mod 2) and
      m^2 + (2p+2a+2-2c)m + (p-a+1)^2 - 1 <= 0.
      At c=20 the regions reproduce the census chain intervals
      EXACTLY (computed biconditional on [1,111): presence == pool
      membership for every (p,a), all m).  The family accounts for
      93 of the 797 one-offs: the 88 members of the 14 published
      len >= 3 chains PLUS 5 states structurally invisible to the
      published chain census (len-2 slice W(7,2)@{15,17}; isolated
      W(6,4)@16, W(7,3)@16, W(8,1)@15).

Parts:
  X  inc identity as a POLYNOMIAL identity in (h,p,a) via Faulhaber
     sums in the Poly4 ring (proved, not scanned).
  S  symbolic chain proof (Poly4 affine-in-(h,p,a,u) machinery,
     lemmas W0..W6, all checks listed above).
  B  concrete cross-check with the byte-exact published
     q20_extract.sym_apply: p = 1..15, a = 1..p-1, ALL valid m in
     [p+a+6, 320] (15,722 chains) + parity-valid spots at
     m = 1000/1001/2000/2001/3000; every chain asserted to land on
     the family state with cumulative inc == inc formula == norm
     difference, all steps legal and inc >= 4.
  C  cap regions: c=20 table (both directions), c=24 table,
     kmax-style scan; absence above the region PROVED by inc > cap
     (polynomial sign check); BFS spot checks both directions at
     small m for a few (p,a).
  E  census reconciliation against the verbatim regenerated
     pool: presence on [1,111) equals pool membership
     biconditionally for ALL (p,a) (93 states; the 14 published
     chains' 88 + 5 sub-chain-length states, exactly enumerated);
     coverage count of the 797 one-offs by L_k + G_s + W(p,a)
     (computed).

Epistemic status: Theorem W parts (a),(b) PROVED (symbolic
polynomial verification over the exact step domains; induction
stitching); concrete cross-check on a large finite box with the
published byte-exact machinery; inc identity PROVED as a polynomial
identity (part X) and scanned (part B).  Corollaries W1/W2 proved
(W + algebra).  Part E computed (finite complete enumeration on
[1,111), machine-verified per m).  The remaining off-ladder families
(right-split 4m+1 chains, left-drift slope-1/2 chains, negative-
slope chains, multi-pass close chains, a=p/ a=0 grammars beyond
the published ones) are NOT covered by Theorem W and remain one-off
observations.  11x11 empty board: UNKNOWN, untouched; verdicts not
consumed; n11 lane not touched; check.py/build.py not run (no repo
checkout, fast-lane convention, disclosed); user's computer
unreachable (scheduled task).
"""
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from q20_extract import bfs, sym_apply, W_blocks

M20 = 111
CAP_C = 20


# =====================================================================
# Poly4: multivariate polynomials in (h, p, a, u) with Fraction coeffs.
# (Generalization of the published Poly3 ring of the K2298 kit to the
#  fourth variable; same discipline: exact Fraction arithmetic,
#  monomial dicts, no floating point anywhere.)
# =====================================================================
VARS = ("h", "p", "a", "u")
POS = {v: i for i, v in enumerate(VARS)}


def _norm(d):
    return {m: Fraction(v) for m, v in d.items() if Fraction(v) != 0}


class P4:
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = _norm(d) if d else {}

    @staticmethod
    def const(c):
        return P4({(0, 0, 0, 0): Fraction(c)})

    @staticmethod
    def var(name):
        m = [0, 0, 0, 0]
        m[POS[name]] = 1
        return P4({tuple(m): Fraction(1)})

    def __add__(self, o):
        d = dict(self.d)
        for m, v in o.d.items():
            d[m] = d.get(m, Fraction(0)) + v
        return P4(d)

    def __sub__(self, o):
        d = dict(self.d)
        for m, v in o.d.items():
            d[m] = d.get(m, Fraction(0)) - v
        return P4(_norm(d))

    def __mul__(self, o):
        d = {}
        for m1, v1 in self.d.items():
            for m2, v2 in o.d.items():
                m = tuple(x + y for x, y in zip(m1, m2))
                d[m] = d.get(m, Fraction(0)) + v1 * v2
        return P4(d)

    def __neg__(self):
        return P4({m: -v for m, v in self.d.items()})

    def smul(self, c):
        return P4({m: v * Fraction(c) for m, v in self.d.items()})

    def is_const(self):
        return not self.d or (len(self.d) == 1 and (0, 0, 0, 0) in self.d)

    def const_value(self):
        assert self.is_const()
        return self.d.get((0, 0, 0, 0), Fraction(0))

    def degree_in(self, name):
        i = POS[name]
        return max((m[i] for m in self.d), default=0)

    def coeffs_by(self, name):
        """dict exponent -> P4 of remaining vars."""
        i = POS[name]
        out = {}
        for m, v in self.d.items():
            rest = tuple(x for j, x in enumerate(m) if j != i)
            out.setdefault(m[i], {})
            key = rest
            out[m[i]][key] = out[m[i]].get(key, Fraction(0)) + v
        res = {}
        for e, dd in out.items():
            nd = _norm(dd)
            if nd:
                res[e] = P4({self._reinsert(k, i): v for k, v in nd.items()})
        return res

    @staticmethod
    def _reinsert(rest, i):
        m = list(rest[:i]) + [0] + list(rest[i:])
        return tuple(m)

    def subst(self, name, val):
        """substitute var = poly/const val."""
        if isinstance(val, (int, Fraction)):
            val = P4.const(val)
        d = {}
        for m, v in self.d.items():
            e = m[POS[name]]
            base = list(m)
            base[POS[name]] = 0
            term = P4({tuple(base): v}) * (val ** e if e else P4.const(1))
            for mm, vv in term.d.items():
                d[mm] = d.get(mm, Fraction(0)) + vv
        return P4(d)

    def __pow__(self, e):
        assert isinstance(e, int) and e >= 0
        r = P4.const(1)
        for _ in range(e):
            r = r * self
        return r

    def __eq__(self, o):
        return isinstance(o, P4) and self.d == o.d

    def __hash__(self):
        return hash(tuple(sorted(self.d.items())))


H = P4.var("h")
PP = P4.var("p")
AA = P4.var("a")
UU = P4.var("u")


def m_poly():
    """m = 2h + p + a + 6."""
    return H.smul(2) + PP + AA + P4.const(6)


def is_affine(f):
    return all(sum(m) <= 1 for m in f.d)


def lin(f):
    """Decompose affine form into (const, ch, cp, ca, cu)."""
    assert is_affine(f), f.d
    out = {"c": Fraction(0), "h": Fraction(0), "p": Fraction(0),
           "a": Fraction(0), "u": Fraction(0)}
    for m, v in f.d.items():
        assert sum(m) <= 1
        if m == (0, 0, 0, 0):
            out["c"] += v
        else:
            out[VARS[m.index(1)]] += v
    return out


def corner_min(f, pt_min):
    """min of affine f over the UNBOUNDED domain h>=pt_min['h'], etc.,
    given all coefficients of unbounded-above variables are >= 0
    (asserted).  For negative coefficients the caller passes a finite
    upper bound via pt_min['<var>max']."""
    L = lin(f)
    val = L["c"]
    for name in VARS:
        c = L[name]
        if c == 0:
            continue
        key = name + "max"
        if c > 0:
            val += c * pt_min[name]
        else:
            assert key in pt_min, f"negative coeff on unbounded var {name}"
            val += c * pt_min[key]
    return val


def expect(cond, msg, log):
    if not cond:
        raise AssertionError(msg)
    log.append(msg)


# =====================================================================
# Faulhaber sums in the ring (for part X and the telescope).
# =====================================================================
def sum_u(f, N):
    """Exact symbolic sum of polynomial f(u) over u = 0..N-1, where
    f has degree <= 3 in u and N is any P4.  Returns a P4 in the
    other variables."""
    by = f.coeffs_by("u")
    tot = P4.const(0)
    # Faulhaber: sum_{u=0}^{N-1} 1 = N
    #           sum u = N(N-1)/2
    #           sum u^2 = (N-1)N(2N-1)/6
    #           sum u^3 = (N(N-1)/2)^2
    if 0 in by:
        tot = tot + by[0] * N
    if 1 in by:
        tot = tot + by[1] * (N ** 2 - N).smul(Fraction(1, 2))
    if 2 in by:
        tot = tot + by[2] * (((N - P4.const(1)) * N * (N.smul(2) - P4.const(1)))
                              .smul(Fraction(1, 6)))
    if 3 in by:
        tot = tot + by[3] * ((N ** 2 - N).smul(Fraction(1, 2)) ** 2)
    assert set(by) <= {0, 1, 2, 3}, f"degree in u too high: {sorted(by)}"
    return tot


def sq_sum_poly(lo, hi):
    """Exact sum of squares sum_{x=lo}^{hi} x^2 for affine lo, hi as a
    polynomial identity: S(hi) - S(lo-1) with Faulhaber
    S(n) = n(n+1)(2n+1)/6 (a polynomial in n; valid for all n)."""
    def S(n):
        return (n * (n + P4.const(1)) * (n.smul(2) + P4.const(1))).smul(Fraction(1, 6))
    return S(hi) - S(lo - P4.const(1))


# =====================================================================
# Family states (concrete) and inc (concrete + formula).
# =====================================================================
def W_state(p, a, m):
    """Concrete family state; m = p+a mod 2, m >= p+a+6, 1<=a<=p-1."""
    assert 1 <= a <= p - 1
    assert m >= p + a + 6 and (m - p - a) % 2 == 0
    L = (m - 4 - p - a) // 2
    R = (m + 2 - p - a) // 2
    return ((-1 - p, -1 - p), (-a, -a), (1, L), (R, 4 * m))


def inc_formula(p, a, m):
    return Fraction(m * m, 2) + (p + a + 1) * m + Fraction((p - a + 1) ** 2 - 1, 2)


def chain(p, a, m):
    r0 = (m - 6 - p - a) // 2
    assert r0 >= 0
    return ([(0, 0)] + [(0, 1)] * p + [(1, 1)] + [(1, 2)] * a
            + [(2, 2)] + [(3, 3)] * r0)


# =====================================================================
# Part X: inc identity as a polynomial identity in (h,p,a).
# =====================================================================
def part_x():
    log = []
    m = m_poly()
    h = H
    # W(p,a) blocks in ring vars (h,p,a): m = 2h+p+a+6
    L = (m - P4.const(4) - PP - AA).smul(Fraction(1, 2))
    R = (m + P4.const(2) - PP - AA).smul(Fraction(1, 2))
    blocks = [
        (P4.const(-1) - PP, P4.const(-1) - PP),
        (-AA, -AA),
        (P4.const(1), L),
        (R, m.smul(4)),
    ]
    norm = P4.const(0)
    for (lo, hi) in blocks:
        norm = norm + sq_sum_poly(lo, hi)
    # norm of W(m): [0, m-1] u [m+1, 4m]
    normW = sq_sum_poly(P4.const(0), m - P4.const(1)) + \
        sq_sum_poly(m + P4.const(1), m.smul(4))
    inc = norm - normW
    # claimed closed form
    claimed = (m.smul(1) ** 2).smul(Fraction(1, 2)) + \
        (PP + AA + P4.const(1)) * m + \
        ((PP - AA + P4.const(1)) ** 2 - P4.const(1)).smul(Fraction(1, 2))
    expect(inc == claimed,
           "X1: inc(W(p,a)(m)) == m^2/2 + (p+a+1)m + ((p-a+1)^2-1)/2 "
           "as a polynomial identity in (h,p,a) [Faulhaber]", log)
    # G~_s slice check (W1): a=1, p=2s-2 -> Theorem H inc formula
    # (slice: subst a=1 then p=2s-2; variable 'a' then plays s).
    ms = m.subst("a", P4.const(1)).subst("p", AA.smul(2) - P4.const(2))
    inc_H = (ms ** 2).smul(Fraction(1, 2)) + AA.smul(2) * ms + \
        (AA ** 2).smul(2) - AA.smul(4) + P4.const(Fraction(3, 2))
    inc_sliced = inc.subst("a", P4.const(1)).subst("p", AA.smul(2) - P4.const(2))
    expect(inc_sliced == inc_H,
           "X2 (Corollary W1): a=1, p=2s-2 slice equals Theorem H inc "
           "m^2/2+2sm+2s^2-4s+3/2 (polynomial identity)", log)
    return log


# =====================================================================
# Part S: symbolic chain proof.
# Domain: h >= 0, p >= a+1, a >= 1, u as per loop; m = 2h+p+a+6.
# All forms affine; signs checked with corner_min (coefficients of
# unbounded variables asserted nonnegative where used).
# =====================================================================
def part_s():
    log = []
    m = m_poly()
    PT = {"h": 0, "p": 2, "a": 1, "u": 0}
    # domain minima: h >= 0, p >= a+1 >= 2, a >= 1, u(loop) >= 0.
    # loop variables are additionally bounded above (subst at max).

    # ---- W0: base step (0,0) from W(m) -----------------------------
    # W(m) = [0, m-1] u [m+1, 4m]; step (0,0): x = 0, y = m-1.
    x0 = P4.const(0)
    y0 = m - P4.const(1)
    expect(corner_min(y0 - x0, PT) >= 8,
           "W0a: y-x = m-1 >= 8-1 = 7 on domain (x != y, x != y+2)",
           log)
    # after: block0 -> [1, m-2]; singletons {-1}, {m}; {m} merges with
    # [m+1, 4m] by the identity (m+1)-1 = m; {-1} vs [1, m-2]: no
    # merge since 1 > -1+1 = 0.
    expect((y0 + P4.const(1)) == (m + P4.const(1)) - P4.const(1),
           "W0b: y+1 = (m+1)-1 (unconditional right merge of {m})",
           log)
    expect(P4.const(1) - (x0 - P4.const(1)) == P4.const(2),
           "W0c: 1-(x-1) = 2 > 1 (no merge of {-1} with [1, m-2])",
           log)
    inc0 = (y0 - x0).smul(2) + P4.const(2)
    expect(inc0 == m.smul(2), "W0d: step inc = 2m >= 16", log)

    # ---- W1: prefix loop (0,1) x p, k = 0..p-1 --------------------
    # state_k = {-1-k} u [1, m-2-k] u [m-k, 4m]  (k = 0.. p);
    # step (0,1): x = -1-k, y = m-2-k.
    k = UU
    x = P4.const(-1) - k
    y = m - P4.const(2) - k
    expect((x - y) == (P4.const(1) - m),
           "W1a: x-y = 1-m <= -7 < 0 (x != y and x != y+2 since m >= 8)",
           log)
    # block1 before the step: [1, m-2-k] nonempty at k = p-1:
    #   m-2-(p-1) = m-p-1 >= a+5 >= 6.
    nonempty = (m - P4.const(2)) - k
    ne_at_max = nonempty.subst("u", PP - P4.const(1))
    expect(corner_min(ne_at_max, PT) >= 6,
           "W1b: middle block [1, m-2-k] nonempty at k = p-1 "
           "(m-p-1 >= a+5 >= 6)", log)
    # block1 after the step: [1, m-3-k] nonempty at k = p-1:
    #   m-p-2 >= a+4 >= 5.
    ne_after = (m - P4.const(3)) - k
    expect(corner_min(ne_after.subst("u", PP - P4.const(1)), PT) >= 5,
           "W1c: middle block stays nonempty after the step at k = p-1 "
           "(m-p-2 >= a+4 >= 5)", log)
    # singleton y+1 = m-1-k merges with [m-k, 4m]:
    expect((y + P4.const(1)) == (m - k) - P4.const(1),
           "W1d: y+1 = (m-k)-1 (unconditional right merge)", log)
    # singleton y+1 vs middle-after top m-3-k: distance 2 > 1, no merge
    expect((y + P4.const(1)) - (y - P4.const(1)) == P4.const(2),
           "W1e: y+1 exceeds new middle top by 2 (no middle merge)",
           log)
    # singleton x-1 = -2-k vs [1, .]: 1-(-2-k)-1 = 2+k >= 2 > 0, and
    # block0 {-1-k} empties (x+1 = -k > -1-k = e).
    expect(P4.const(1) - (x - P4.const(1)) - P4.const(1) ==
           P4.const(2) + k,
           "W1f: 1-(x-1)-1 = 2+k >= 2 (no left merge); block0 empties",
           log)
    inc_step = (y - x).smul(2) + P4.const(2)
    expect(inc_step == m.smul(2), "W1g: step inc = 2m >= 16 > 0", log)

    # ---- W2: bridge (1,1) on state_p --------------------------------
    # state_p = {-1-p} u [1, m-2-p] u [m-p, 4m]; step (1,1):
    # x = 1, y = m-2-p.
    x = P4.const(1)
    y = m - P4.const(2) - PP
    expect((x - y) == (PP + P4.const(3) - m),
           "W2a: x-y = p+3-m <= -4 (x != y; x = y+2 would need "
           "m = p+3 < p+a+6)", log)
    # middle [1, m-2-p] before: nonempty at min domain: m-p-2 >= 5;
    # after: [2, m-3-p] nonempty: m-p-3 >= 4.
    expect(corner_min((m - P4.const(2)) - PP, PT) >= 5,
           "W2b: middle [1, m-2-p] nonempty (m-p-2 >= 5)", log)
    expect(corner_min((m - P4.const(3)) - PP, PT) >= 4,
           "W2c: middle after [2, m-3-p] nonempty (m-p-3 >= 4)", log)
    # singleton {0} vs {-1-p}: merge iff 0 <= -p, i.e. never (p >= 2).
    expect(P4.const(0) - ((P4.const(-1) - PP) + P4.const(1)) == PP,
           "W2d: 0-(-1-p+1) = p >= 2 (no merge of {0} with {-1-p})",
           log)
    # singleton y+1 = m-1-p merges with [m-p, 4m]:
    expect((y + P4.const(1)) == (m - PP) - P4.const(1),
           "W2e: y+1 = (m-p)-1 (unconditional right merge)", log)
    # bridge state: {-1-p}, {0}, [2, m-3-p], [m-1-p, 4m].
    inc_step = (y - x).smul(2) + P4.const(2)
    expect(inc_step == m.smul(2) - PP.smul(2) - P4.const(4),
           "W2f: bridge inc = 2m-2p-4 = 4h+2a+4 >= 6 > 0", log)

    # ---- W3: cross walk (1,2) x a, k = 0..a-1 ----------------------
    # state_k (k = 0.. a) = {-1-p} u {-k} u [2, m-3-p-k] u
    #                       [m-1-p-k, 4m]
    #   (k = 0 is the bridge state with {-0} = {0}).
    # step (1,2): x = -k (bottom of {-k}), y = m-3-p-k.
    k = UU
    x = -k
    y = (m - P4.const(3) - PP) - k
    # legality: x-y = p+2-m <= -5; x = y+2 would need m = p (< p+a+6).
    expect((x - y) == (PP + P4.const(3) - m),
           "W3a: x-y = p+3-m <= -4 (x != y and x != y+2; x = y+2 "
           "would need m = p+1 < p+a+6)", log)
    # middle [2, m-3-p-k] before the step: nonempty at k = a-1:
    #   m-2-p-a = 2h+4 >= 4.
    ne_before = (m - P4.const(3)) - PP - k
    expect(corner_min(ne_before.subst("u", AA - P4.const(1)), PT) >= 4,
           "W3b: middle [2, m-3-p-k] nonempty at k = a-1 (m-2-p-a "
           ">= 4)", log)
    # middle after the step [2, m-4-p-k]: nonempty at k = a-1:
    #   m-3-p-a = 2h+3 >= 3.
    ne_after = (m - P4.const(4)) - PP - k
    expect(corner_min(ne_after.subst("u", AA - P4.const(1)), PT) >= 3,
           "W3c: middle after [2, m-4-p-k] nonempty at k = a-1 "
           "(m-3-p-a >= 3)", log)
    # singleton x-1 = -k-1 vs {-1-p}: merge iff -k-1 <= -p iff
    # k >= p-1; loop has k <= a-1 <= p-2, so NO merge:
    #   (-k-1)-(-p) = p-k-1 >= p-(p-2)-1 = 1 at k = a-1.
    gapf = (-k - P4.const(1)) - (-PP)
    expect(gapf.subst("u", AA - P4.const(1)).subst("a", PP - P4.const(1))
           == P4.const(1),
           "W3d: no left merge: (-k-1)-(-p) = p-k-1; at the extreme "
           "corner (k = a-1, a = p-1) it equals 1 > 0, and it is "
           "linear decreasing in k, in a: no merge on the loop", log)
    # block1 {-k} empties (x+1 = -k+1 > -k = e).
    # singleton y+1 = m-2-p-k merges with [m-1-p-k, 4m]:
    expect((y + P4.const(1)) ==
           ((m - P4.const(1) - PP) - k) - P4.const(1),
           "W3e: y+1 = (m-1-p-k)-1 (unconditional right merge)", log)
    # singleton y+1 vs middle-after top m-4-p-k: distance 2, no merge.
    expect((y + P4.const(1)) - (y - P4.const(1)) == P4.const(2),
           "W3f: y+1 exceeds new middle top by 2 (no middle merge)",
           log)
    inc_step = (y - x).smul(2) + P4.const(2)
    expect(inc_step == m.smul(2) - PP.smul(2) - P4.const(4),
           "W3g: cross inc = 2m-2p-4 = 4h+2a+4 >= 6 > 0", log)

    # ---- W4: the single (2,2) hollow --------------------------------
    # state_a = {-1-p} u {-a} u [2, m-3-p-a] u [m-1-p-a, 4m];
    # step (2,2): x = 2, y = m-3-p-a.
    x = P4.const(2)
    y = m - P4.const(3) - PP - AA
    expect((x - y) == (PP + AA + P4.const(5) - m),
           "W4a: x-y = p+a+5-m <= -1 (x != y; x = y+2 needs "
           "m = p+a+3)", log)
    # middle [2, m-3-p-a] before: nonempty: m-3-p-a = 2h+3 >= 3.
    expect(corner_min(m - P4.const(3) - PP - AA, PT) >= 3,
           "W4b: middle [2, m-3-p-a] nonempty (2h+3 >= 3)", log)
    # middle after: [3, m-4-p-a]; NONEMPTY when h >= 1 (m-4-p-a =
    # 2h+2 >= 4... top >= 3 iff 2h+2 >= 3 iff h >= 1), EMPTY when
    # h = 0 (block dissolves; legal).  Both cases leave a legal
    # state; the descent loop below runs exactly h times, matching.
    # singleton {1} vs {-a}: merge iff 1 <= -a+1 iff a <= 0: never.
    expect(P4.const(1) - ((-AA) + P4.const(1)) == AA,
           "W4c: 1-(-a+1) = a >= 1 (no merge of {1} with {-a})", log)
    # singleton y+1 = m-2-p-a merges with [m-1-p-a, 4m]:
    expect((y + P4.const(1)) ==
           (m - P4.const(1) - PP - AA) - P4.const(1),
           "W4d: y+1 = (m-1-p-a)-1 (unconditional right merge)", log)
    expect((y + P4.const(1)) - (y - P4.const(1)) == P4.const(2),
           "W4e: y+1 exceeds new middle top by 2 (no middle merge)",
           log)
    inc_step = (y - x).smul(2) + P4.const(2)
    expect(inc_step == m.smul(2) - (PP + AA).smul(2) - P4.const(8),
           "W4f: hollow inc = 2m-2p-2a-8 = 4h+4 >= 4 > 0 (tight h=0)",
           log)

    # ---- W5: descent loop (3,3) x h, t = 0..h-1 ---------------------
    # state_t = {-1-p} u {-a} u [1, 1+t] u [3+t, m-4-p-a-t] u
    #           [m-2-p-a-t, 4m]   (t = 0.. h; t=0 is the hollow
    # state when h >= 1; when h = 0 the loop is empty).
    # step (3,3): x = 3+t, y = m-4-p-a-t.
    t = UU
    x = P4.const(3) + t
    y = (m - P4.const(4) - PP - AA) - t
    # legality: 2t = m-7-p-a = 2h-1 (x==y) resp. 2h+1 (x==y+2):
    # both odd, unreachable for integer t.  In fact x < y on the
    # whole loop: max of (x-y) at t = h-1 is (2h-1)-(2h-2)-... :
    #   (2t) - (2h-1) <= -1.
    xy = x - y
    expect(xy.subst("u", H - P4.const(1)) ==
           ((m - P4.const(7) - PP - AA) * P4.const(0)) +
           P4.const(-1),
           "W5a: x-y = 2t-(2h-1) <= -1 < 0 at t = h-1 (and xy is "
           "increasing in t), so x < y: x != y and x != y+2",
           log)
    # middle [3+t, m-4-p-a-t] nonempty before the step at t = h-1:
    #   top - bottom = (m-4-p-a-t)-(3+t) = 2h-1-2t >= 1.
    ne = (m - P4.const(7) - PP - AA) - t.smul(2)
    expect(ne.subst("u", H - P4.const(1)) == P4.const(1),
           "W5b: middle nonempty before the step at t = h-1 "
           "(top-bottom = 1)", log)
    # left merge: singleton x-1 = 2+t lands at (1+t)+1: identity.
    expect((x - P4.const(1)) == (P4.const(1) + t) + P4.const(1),
           "W5c: x-1 = (1+t)+1 (unconditional left merge)", log)
    # right merge: singleton y+1 lands at (m-2-p-a-t)-1: identity.
    expect((y + P4.const(1)) ==
           ((m - P4.const(2) - PP - AA) - t) - P4.const(1),
           "W5d: y+1 = (m-2-p-a-t)-1 (unconditional right merge)",
           log)
    # no accidental merges: (x-1) vs middle-after bottom 4+t:
    #   4+t > (2+t)+1; (y+1) vs middle-after top m-5-p-a-t: gap 2.
    expect((x - P4.const(1)) + P4.const(2) == x + P4.const(1),
           "W5e: middle-after bottom x+1 exceeds x-1 by 2 (no merge)",
           log)
    expect((y + P4.const(1)) - (y - P4.const(1)) == P4.const(2),
           "W5f: y+1 exceeds new middle top by 2 (no merge)", log)
    inc_step = (y - x).smul(2) + P4.const(2)
    expect(inc_step == H.smul(4) - t.smul(4),
           "W5g: descent inc = 4(h-t) >= 4 > 0 (min at t = h-1)",
           log)

    # ---- W6: final state and telescope ------------------------------
    # after t = h steps the middle block is [h+3, h+2]: EMPTY
    # (dissolves); left [1, 1+h]; right [m-2-p-a-h, 4m] = [h+4, 4m].
    lhs_mid = P4.const(3) + H
    rhs_mid = (m - P4.const(4) - PP - AA) - H
    expect((lhs_mid - rhs_mid) == P4.const(1),
           "W6a: middle bottom exceeds top by exactly 1 at t = h "
           "([h+3, h+2] dissolves)", log)
    left_top = P4.const(1) + H
    right_bot = (m - P4.const(2) - PP - AA) - H
    expect(left_top == (m - P4.const(4) - PP - AA).smul(Fraction(1, 2)),
           "W6b: final left top = (m-4-p-a)/2 = h+1 (family block 3)",
           log)
    expect(right_bot == (m + P4.const(2) - PP - AA).smul(Fraction(1, 2)),
           "W6c: final right bottom = (m+2-p-a)/2 = h+4 (family "
           "block 4)", log)
    # left singletons never merged: {-1-p} and {-a} untouched since
    # step W2 (bridge); a <= p-1 keeps them distinct and ordered.
    gap_left = (-AA) - (P4.const(-1) - PP)
    expect(gap_left == (PP + P4.const(1) - AA),
           "W6d: gap {-a}-to-{-1-p} = p+1-a >= 2 at a = p-1 "
           "(left singletons stay distinct and ordered)", log)
    expect(gap_left.subst("a", PP - P4.const(1)) == P4.const(2),
           "W6d': gap at the extreme a = p-1 is exactly 2", log)

    # telescope: cumulative inc == inc formula (polynomial identity)
    inc_base = m.smul(2)                       # (0,0)
    inc_pre = m.smul(2)                         # each (0,1)
    inc_bridge = m.smul(2) - PP.smul(2) - P4.const(4)   # (1,1)
    inc_cross = m.smul(2) - PP.smul(2) - P4.const(4)   # each (1,2)
    inc_hollow = (m.smul(2) - (PP + AA).smul(2)
                  - P4.const(8))                # (2,2)
    inc_desc = H.smul(4) - UU.smul(4)           # each (3,3), u = t
    total = (inc_base + inc_pre * PP + inc_bridge + inc_cross * AA
             + inc_hollow + sum_u(inc_desc, H))
    claimed = (m ** 2).smul(Fraction(1, 2)) + \
        (PP + AA + P4.const(1)) * m + \
        ((PP - AA + P4.const(1)) ** 2 - P4.const(1)).smul(Fraction(1, 2))
    expect(total == claimed,
           "W6e: telescope: 2m + p*2m + (2m-2p-4) + a*(2m-2p-4) + "
           "(2m-2p-2a-8) + sum_{t=0}^{h-1}4(h-t) == inc formula "
           "[polynomial identity in (h,p,a)]", log)
    return log


# =====================================================================
# Concrete helpers (exact integer/Fraction arithmetic only).
# =====================================================================
def sq_sum(lo, hi):
    """sum_{x=lo}^{hi} x^2 exactly (empty when lo > hi)."""
    if lo > hi:
        return 0
    def S(n):
        return n * (n + 1) * (2 * n + 1) // 6
    return S(hi) - S(lo - 1)


def norm_state(st):
    return sum(sq_sum(s, e) for (s, e) in st)


def norm_W(m):
    return sq_sum(0, m - 1) + sq_sum(m + 1, 4 * m)


# =====================================================================
# Part B: concrete box with the published byte-exact sym_apply.
# =====================================================================
SPOTS = [(2, 1, 1001), (3, 1, 1000), (5, 3, 1000), (12, 11, 1001),
         (7, 1, 2002), (20, 13, 2001), (30, 29, 3001), (40, 39, 4001)]


def run_chain_concrete(p, a, m):
    """Apply the chain with the published sym_apply; return
    (final_state, cum_inc, min_step_inc) with full assertions."""
    steps = chain(p, a, m)
    w = W_blocks(m)
    cum = 0
    mn = None
    for (i, j) in steps:
        x, y = w[i][0], w[j][1]
        step_inc = 2 * (y - x) + 2
        assert step_inc >= 4, (p, a, m, i, j, step_inc)
        mn = step_inc if mn is None else min(mn, step_inc)
        cum += step_inc
        w2 = sym_apply(w, i, j)
        assert w2 is not None, (p, a, m, i, j)
        w = w2
    return w, cum, mn


def part_b():
    log = []
    n = 0
    for p in range(1, 16):
        for a in range(1, p):
            m = p + a + 6
            while m <= 320:
                w, cum, mn = run_chain_concrete(p, a, m)
                assert w == W_state(p, a, m), (p, a, m, w)
                assert cum == inc_formula(p, a, m), (p, a, m, cum)
                assert cum == norm_state(w) - norm_W(m), (p, a, m)
                assert mn >= 4
                n += 1
                m += 2
    expect(n == 15722,
           "B1: full box p=1..15, all valid m in [p+a+6, 320]: "
           "15,722 chains, every chain legal (byte-exact sym_apply), "
           "endpoint == W(p,a)(m), cum inc == formula == norm diff, "
           "every step inc >= 4", log)
    for (p, a, m) in SPOTS:
        assert (m - p - a) % 2 == 0 and m >= p + a + 6 and 1 <= a <= p - 1
        w, cum, mn = run_chain_concrete(p, a, m)
        assert w == W_state(p, a, m), (p, a, m, w)
        assert cum == inc_formula(p, a, m) == \
            norm_state(w) - norm_W(m), (p, a, m, cum)
    expect(True,
           "B2: parity-valid spots (p,a,m) up to m=4001 (incl. a=p-1 "
           "extremes and p up to 40): all legal, endpoints exact, "
           "inc identities hold", log)
    return log


# =====================================================================
# Part C: cap presence regions (Corollary W2).
# =====================================================================
def cap_presence(p, a, c, m):
    """Presence of W(p,a)(m) at cap c*m (m validity checked by caller):
    inc <= c*m  <=>  m^2 + (2p+2a+2-2c)m + (p-a+1)^2 - 1 <= 0."""
    return m * m + (2 * p + 2 * a + 2 - 2 * c) * m + \
        (p - a + 1) ** 2 - 1 <= 0


def region_ms(p, a, c, m_hi):
    """All valid m in [p+a+6, m_hi) present at cap c*m."""
    out = []
    m = p + a + 6
    while m < m_hi:
        if cap_presence(p, a, c, m):
            out.append(m)
        m += 2
    return out


def part_c():
    log = []
    m = m_poly()
    # polynomial identity 2(inc - c*m) == m^2 + (2p+2a+2-2c)m + C
    # for c = 20 and c = 24 (constants), in the ring.
    for c in (20, 24):
        incf = (m ** 2).smul(Fraction(1, 2)) + \
            (PP + AA + P4.const(1)) * m + \
            ((PP - AA + P4.const(1)) ** 2 - P4.const(1)).smul(Fraction(1, 2))
        lhs = (incf - m.smul(c)).smul(2)
        rhs = m ** 2 + (PP + AA + P4.const(1 - c)).smul(2) * m + \
            (PP - AA + P4.const(1)) ** 2 - P4.const(1)
        expect(lhs == rhs,
               f"C-x{c}: 2(inc - {c}m) == m^2 + (2p+2a+2-{2*c})m + "
               "(p-a+1)^2 - 1 [polynomial identity]", log)
    # c=20 table vs the published census chains (14 chains, 88 ms)
    d = json.load(open("oneoff-structure.json"))
    def chain_blocks(cch):
        ep = [(Fraction(x[0]), Fraction(x[1])) for x in cch["endpoint_forms"]]
        return [(ep[2 * i][0], ep[2 * i][1], ep[2 * i + 1][0],
                 ep[2 * i + 1][1]) for i in range(len(ep) // 2)]
    def Wform(p, a):
        t = Fraction(p + a, 2)
        return [(Fraction(0), Fraction(-1 - p), Fraction(0),
                 Fraction(-1 - p)),
                (Fraction(0), Fraction(-a), Fraction(0), Fraction(-a)),
                (Fraction(0), Fraction(1), Fraction(1, 2), Fraction(-2) - t),
                (Fraction(1, 2), Fraction(1) - t, Fraction(4),
                 Fraction(0))]
    matched = 0
    ms_total = 0
    for cch in d["chains"]:
        cb = chain_blocks(cch)
        hit = None
        for p in range(1, 40):
            for a in range(1, p):
                if cb == Wform(p, a):
                    hit = (p, a)
                    break
            if hit:
                break
        if hit is None:
            continue
        p, a = hit
        reg = region_ms(p, a, 20, M20)
        expect(reg == cch["ms"],
               f"C20-chain W({p},{a}): cap-20 presence region on "
               f"[1,111) == published census ms "
               f"({reg[0]}..{reg[-1]}, len {len(reg)})", log)
        matched += 1
        ms_total += len(reg)
    expect(matched == 14 and ms_total == 88,
           "C20: all 14 published W-form census chains matched; "
           "88 member states; every chain's ms list equals the "
           "cap-20 region exactly (biconditional census match)", log)
    # BFS spot checks (published byte-exact bfs), both directions
    inside = [(2, 1, 9), (2, 1, 31), (3, 1, 10), (3, 2, 11), (5, 3, 14),
              (5, 3, 20), (4, 3, 13), (6, 3, 15), (7, 1, 14), (5, 4, 15)]
    outside = [(2, 1, 33), (3, 1, 30), (5, 3, 22), (4, 3, 25), (7, 1, 20),
               (5, 4, 21), (6, 3, 21)]
    for (p, a, mm) in inside:
        seen, _par = bfs(mm, 20 * mm)
        expect(W_state(p, a, mm) in seen,
               f"C-in W({p},{a}) m={mm}: present in the published "
               f"bfs at cap 20m (region predicts present)", log)
    for (p, a, mm) in outside:
        seen, _par = bfs(mm, 20 * mm)
        expect(W_state(p, a, mm) not in seen,
               f"C-out W({p},{a}) m={mm}: absent from the published "
               f"bfs at cap 20m (region predicts absent: inc > cap)",
               log)
    # c=24 table: regions move up; spot check one in/out pair with bfs
    reg24 = {("table",): None}
    tbl = {}
    for p in range(1, 9):
        for a in range(1, p):
            r = region_ms(p, a, 24, M20)
            if r:
                tbl[f"W({p},{a})"] = [r[0], r[-1], len(r)]
    pin, pout = (2, 1, 45), (2, 1, 51)
    # region for (2,1) at c=24: m^2 + (6-48)m + 3 <= 0 -> roots of
    # m^2-42m+3: [0.07, 41.9] -> m <= 41 -> pick valid spots instead:
    seen, _ = bfs(39, 24 * 39)
    expect(W_state(2, 1, 39) in seen,
           "C24-in W(2,1) m=39: present at cap 24m (region: "
           "m^2-42m+3 <= 0 holds for m in [1,41], m=39 valid)", log)
    seen, _ = bfs(45, 24 * 45)
    expect(W_state(2, 1, 45) not in seen,
           "C24-out W(2,1) m=45: absent at cap 24m (region ends at "
           "m=41; inc > cap beyond)", log)
    reg24 = tbl
    log.append("C24-table: cap-24 presence starts (p,a)->[lo,hi,len] "
               "on [1,111): " + json.dumps(reg24, sort_keys=True))
    return log


# =====================================================================
# Part E: census reconciliation against the regenerated pool.
# =====================================================================
def part_e():
    log = []
    import q20_theorem
    import oneoff_structure
    from ladder_reachability import L_state
    from split_ladder import G_state, Gt_state
    from cap_threshold_curve import Q_state, Qt_state
    q20_theorem.load()
    assert len(q20_theorem.PATTERNS) == 207
    oneoff, _stateinc = oneoff_structure.decompose()
    n833 = sum(len(v) for v in oneoff.values())
    expect(n833 == 833, "E0a: regenerated one-off pool has 833 states "
           "(verbatim published decompose(), local q20_patterns.json "
           "regeneration disclosed in the README)", log)
    for mm in range(1, M20):
        if mm % 2 == 0 and 2 <= mm <= 38:
            assert Q_state(mm) in oneoff[mm]
            oneoff[mm].discard(Q_state(mm))
        if mm % 2 == 1 and 3 <= mm <= 35:
            assert Qt_state(mm) in oneoff[mm]
            oneoff[mm].discard(Qt_state(mm))
    n797 = sum(len(v) for v in oneoff.values())
    expect(n797 == 797, "E0b: Q/Q~ removed (36): 797 remaining "
           "one-offs, verbatim", log)

    # BICONDITIONAL: for every valid (p,a,m), m in [1,111):
    # W(p,a)(m) in pool  <=>  m in the cap-20 presence region.
    n_present = 0
    for p in range(1, 105):
        for a in range(1, p):
            if p + a > 104:
                break
            reg = set(region_ms(p, a, 20, M20))
            mm = p + a + 6
            while mm < M20:
                inpool = W_state(p, a, mm) in oneoff[mm]
                inreg = mm in reg
                assert inpool == inreg, (p, a, mm, inpool, inreg)
                if inpool:
                    n_present += 1
                mm += 2
    expect(n_present == 93,
           "E1: BICONDITIONAL over ALL (p,a) with p+a <= 104 and ALL "
           "valid m in [1,111): pool membership == cap-20 region "
           "exactly, both directions; 93 present states", log)
    # Exact accounting vs the published chains (which report only
    # len >= 3 chains): the 93 = 88 chain members + 5 states whose
    # (p,a) region on [1,111) has length < 3 (structurally invisible
    # to the published chain census): the len-2 slice W(7,2) at
    # m = 15, 17 and the singletons W(6,4)@16, W(7,3)@16, W(8,1)@15.
    d = json.load(open("oneoff-structure.json"))
    present_set = set()
    for p in range(1, 105):
        for a in range(1, p):
            if p + a > 104:
                break
            mm = p + a + 6
            while mm < M20:
                if W_state(p, a, mm) in oneoff[mm]:
                    present_set.add((p, a, mm))
                mm += 2

    def _chain_blocks(cch):
        ep = [(Fraction(x[0]), Fraction(x[1]))
              for x in cch["endpoint_forms"]]
        return [(ep[2 * i][0], ep[2 * i][1], ep[2 * i + 1][0],
                 ep[2 * i + 1][1]) for i in range(len(ep) // 2)]

    def _Wform(p, a):
        t = Fraction(p + a, 2)
        return [(Fraction(0), Fraction(-1 - p), Fraction(0),
                 Fraction(-1 - p)),
                (Fraction(0), Fraction(-a), Fraction(0),
                 Fraction(-a)),
                (Fraction(0), Fraction(1), Fraction(1, 2),
                 Fraction(-2) - t),
                (Fraction(1, 2), Fraction(1) - t, Fraction(4),
                 Fraction(0))]

    chain_members = set()
    for cch in d["chains"]:
        cb = _chain_blocks(cch)
        hit = None
        for p in range(1, 40):
            for a in range(1, p):
                if cb == _Wform(p, a):
                    hit = (p, a)
                    break
            if hit:
                break
        if hit:
            for mm in cch["ms"]:
                chain_members.add((hit[0], hit[1], mm))
    extras = {(6, 4, 16), (7, 2, 15), (7, 2, 17), (7, 3, 16),
              (8, 1, 15)}
    expect(len(present_set) == 93 and len(chain_members) == 88 and
           present_set == chain_members | extras,
           "E1b: exact accounting: the 93 pool W-members == the 88 "
           "members of the 14 published len >= 3 chains PLUS exactly "
           "5 states: W(7,2)@{15,17} (len-2 slice), W(6,4)@16, "
           "W(7,3)@16, W(8,1)@15 (isolated); the published chain "
           "census reports only len >= 3 chains, so these were "
           "structurally invisible to it", log)
    for (p, a, mm) in [(6, 4, 16), (7, 2, 15), (7, 2, 17), (7, 3, 16),
                       (8, 1, 15)]:
        reg = region_ms(p, a, 20, M20)
        assert mm in reg and W_state(p, a, mm) in oneoff[mm]
    expect(True,
           "E1c: each of the 5 extra states is present in the "
           "regenerated pool AND in its cap-20 region (spot-verified "
           "individually)", log)

    # Corollary W1 block-form identity on the census box:
    for s in range(2, 30):
        for mm in range(2 * s + 5, M20, 2):
            assert Gt_state(s, mm) == W_state(2 * s - 2, 1, mm)
    expect(True,
           "E2 (Corollary W1, block form): G~_s(m) == W(2s-2,1)(m) "
           "for all s in [2,30), all valid odd m in [1,111) "
           "(concrete box)", log)

    # Coverage of the 797 by L_k + G_s + W(p,a) (G~_s inside W).
    cov = {"L": 0, "G": 0, "W": 0, "none": 0}
    remainder = []
    for mm in range(1, M20):
        pool = oneoff[mm]
        fams = {}
        for k in range(0, mm - 1):
            if (mm - k) % 2 == 0:
                fams.setdefault(L_state(k, mm), "L")
        if mm % 2 == 0:
            for s in range(2, (mm - 4) // 2 + 1):
                fams.setdefault(G_state(s, mm), "G")
        for p in range(1, 105):
            for a in range(1, p):
                if p + a + 6 <= mm and (mm - p - a) % 2 == 0 and \
                        mm - p - a >= 6 and mm < M20:
                    fams.setdefault(W_state(p, a, mm), "W")
        for st in pool:
            tag = fams.get(st)
            if tag is None:
                cov["none"] += 1
                remainder.append([mm, [list(b) for b in st]])
            else:
                cov[tag] += 1
    expect(cov["W"] == 93,
           f"E3: coverage of the 797 one-offs: L_k {cov['L']}, G_s "
           f"{cov['G']}, W(p,a) {cov['W']} (includes the G~_s states "
           "as the a=1 slice and the 5 sub-chain-length states), "
           "uncovered " + str(cov["none"]), log)
    with open("crosswalk-partE.json", "w") as f:
        json.dump({"coverage": cov, "remainder": remainder,
                   "n_present_W": n_present}, f, sort_keys=True, indent=1)
    log.append("E4: remainder list (states not in L/G/W) written to "
               "crosswalk-partE.json: " + str(cov["none"]) +
               " states (right-split 4m+1, left-drift slope-1/2, "
               "negative-slope, multi-pass close families; NOT "
               "covered by Theorem W)")
    return log


# =====================================================================
# Main.
# =====================================================================
def main():
    out = {"X": part_x(), "S": part_s(), "B": part_b(),
           "C": part_c(), "E": part_e()}
    with open("crosswalk-log.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    n = sum(len(v) for v in out.values())
    print(f"cross_walk: {n} checks passed across parts "
          + ", ".join(f"{k}:{len(v)}" for k, v in sorted(out.items())))
    print("CROSSWALK_OK")


if __name__ == "__main__":
    main()
