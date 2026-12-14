#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem R: universal reachability of the quadratic ladder L_k.

K2297 (published) found the quadratic ladder

    L_k(m) = {-k-1} u [0, (m-k)/2 - 2] u [(m-k)/2 + 1, 4m]   (m = k mod 2)

with inc(L_k(m)) = (m+k)(m+k+2)/2 (algebraic identity, proved) and
presence at cap 20m on the closed interval [k+2, m_max(k)]
COMPUTED by finite enumeration on [1, 111) (absence outside PROVED
by inc > cap).  K2297 residual task 1 left the reachability side
open: "ladder reachability, universal proof (canonical chain
construction)".  This kit closes it.

THE CHAIN (explicit, for all k >= 0, h = (m-k)/2 >= 1):

    C_k(m) = (0,0), (0,1) x k, (1,1), (j,j) x (h-2),
             j = 1 if k = 0 else 2,
             h = 1: phase 1 only; h = 2: no (j,j) tail.
    (step count k+h; block indices refer to the current block list,
    exactly as the published q20_extract.sym_apply semantics.)

THEOREM R (proved, universal over k >= 0 and m = k mod 2, m >= k+2):
  (a) VALIDITY: C_k(m) is a legal unit-exchange path W(m) -> L_k(m).
      Verified SYMBOLICALLY: every state along the path is an affine
      form in (h, k, u) (u = loop index), every merge/non-merge and
      empty/nonempty decision is h,k,u-uniform on its exact domain
      (asserted as polynomial identities + sign checks at domain
      corners), and the lemma chain stitches by induction:
        L0  (0,0) base     : W -> {-1} u [1, m-2] u [m, 4m]
        L1g (0,1) step     : state_t -> state_{t+1} (h >= 2: t = 0..k-1;
                             h = 1: t = 0..k-2)
        L1f (0,1) final    : h = 1 only, t = k-1 (middle collapses)
        L2  (1,1) bridge   : E_k -> D_0 (h >= 3) / -> final (h = 2)
        L3  (j,j) step     : D_s -> D_{s+1} (s = 0..h-4, h >= 4)
        L4  (j,j) final    : D_{h-3} -> L_k (h >= 3)
      k = 0 and k >= 1 are separate instances wherever a merge
      decision depends on k (the L2 bridge: {0} merges into {-1}
      iff k = 0); each instance is internally uniform.
  (b) MONOTONICITY: every step inc = 2(y-x)+2 >= 4 > 0 on its
      domain (symbolic sign checks), so the cumulative inc is
      strictly increasing along the path and telescopes to exactly
      (m+k)(m+k+2)/2 (polynomial identity in (h, k), asserted per
      h-case h >= 3 / h = 2 / h = 1).
  (c) CONSEQUENCE: r(L_k(m)) = inc(L_k(m)) = (m+k)(m+k+2)/2 for all
      valid (k, m) -- ">=" because any path ends at the state (inc
      is a state function), "<=" by the monotone chain.  Hence for
      EVERY cap C (not just 20m):
          L_k(m) in reachable(m, C)  <=>  C >= (m+k)(m+k+2)/2.

COROLLARY R1 (cap c*m presence region, proved).  For integer
c >= 1: L_k(m) in reachable(m, cm) iff k <= kmax(c) :=
floor((c-1)^2/(2c)) and k+2 <= m <= mmax_c(k) :=
(c-1-k) + isqrt((c-1)^2 - 2ck) adjusted down to parity k.
c = 20 reproduces K2297's intervals exactly (presence now PROVED,
upgrading the computed side; kmax(20) = 9).  c = 24: kmax = 11,
intervals [2,46], [3,43], [4,40], ... (table in output).

COROLLARY R2: U4 (K2296: r(X) = inc(X), computed on [1, 110]) holds
for the ladder states at EVERY m (all k), not just m < 111.

THEOREM T (truncation family, proved, universal).  Part E of the
first run revealed that B415 -- the published rho-achiever family
on [23, 110] (inc 22m-220, state ((-1,9),(11,m-12),(m-10,4m))) --
has canonical parent chain (0,0),(1,1) x 10 at every probed m: a
CONSTANT-length prefix of the very descent whose full collapse is
Q.  Generalizing: for every t >= 0 and every m >= 2t+3,

    T_t(m) = [-1, t-1] u [t+1, m-2-t] u [m-t, 4m],
    chain (0,0), (1,1) x t   (t+1 steps, m-independent length),
    inc(T_t(m)) = 2(t+1)(m-t)   (affine in m, slope 2(t+1)),
    r(T_t(m)) = inc(T_t(m))  (same monotone-chain argument),
    T_t(m) in reachable(m, C)  <=>  C >= 2(t+1)(m-t).

B415 = T_10 exactly (asserted for every m in [23, 110]), so the
rho-achiever side of K2296's closed form rho(m) = 22m-220 on
[23, 110] is now PROVED (reachability + inc), and at cap 20m the
presence interval of T_10 is proved to be [23, 110] (both sides).
At cap c*m the T-family presence region is: t <= (c-2)/2 -> all
m >= 2t+3; else m <= 2t(t+1)/(2t+2-c); at c = 20: t <= 9 unbounded
(T_9 has inc 20m-180 < cap for all m), t = 10..17 finite
([23,110], [25,66], [27,52], [29,45], [31,42], [33,40], [35,38],
[37,38]), t >= 18 empty.  Unified picture: the single descent
chain (0,0),(1,1),(1,1),... passes through the affine truncation
states T_t (fixed t, integer-slope schemas -- the affine regime of
the published 426-family pair-fit) and ends in the quadratic
collapse states L_0 (m even) / L_1 (m odd; for odd m the pure
descent stalls at a singleton middle block, which is exactly why
the ladder needs the k-shifted prefix).  The 426 affine families
and the 833 one-offs both emanate from this one object.

Parts:
  S  symbolic proof (Poly3 affine-in-(h,k,u) machinery, all lemmas)
  B  concrete cross-check with the byte-exact published
     q20_extract.sym_apply: k = 0..12, all m = k mod 2 in
     [k+2, 300] (1900+ chains) + spot checks at m = 1000/1001/411.
  C  canon consistency: k = 0, 1 canonical parent chains equal
     C_k (asserted at domain endpoints; published canons
     reproduced); k = 2, 3, 4 canon vs C_k reported (observation).
  D  cap-region closed forms: c = 20 reproduces K2297's published
     presence intervals (hardcoded expected); c = 24 table; kmax(c)
     scan c = 0..40.
  E  B415 (rho achiever, inc 22m-220) canon exploration at
     m = 23, 24, 30 (observation only, hook for the next session).

Epistemic status: Theorem R parts (a),(b) PROVED (symbolic
polynomial verification over the exact step domains; induction
stitching); concrete cross-check on a large finite box with the
published byte-exact machinery.  Corollary R1 proved (R + algebra).
Part C k >= 2 and Part E: computed observations.  11x11 empty
board: UNKNOWN, untouched; verdicts not consumed; n11 lane not
touched; check.py/build.py not run (no repo checkout, fast-lane
convention, disclosed); user's computer unreachable (scheduled
task).
"""
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from q20_extract import bfs, sym_apply, canon_of, W_blocks
from cap_threshold_curve import inc_algebraic, Q_state, Qt_state

# =====================================================================
# Poly3: polynomial in (h, k, u) with Fraction coefficients.
# =====================================================================
C000 = (0, 0, 0)
VARPOS = {"h": 0, "k": 1, "u": 2}


def _norm(d):
    return {m: Fraction(v) for m, v in d.items() if Fraction(v) != 0}


class P:
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = _norm(d) if d else {}

    def __add__(self, o):
        d = dict(self.d)
        for m, v in o.d.items():
            d[m] = d.get(m, Fraction(0)) + v
        return P(d)

    def __sub__(self, o):
        d = dict(self.d)
        for m, v in o.d.items():
            d[m] = d.get(m, Fraction(0)) - v
        return P(d)

    def __mul__(self, o):
        d = {}
        for m1, v1 in self.d.items():
            for m2, v2 in o.d.items():
                m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
                d[m] = d.get(m, Fraction(0)) + v1 * v2
        return P(d)

    def __rmul__(self, o):
        return self * P({C000: Fraction(o)})

    def __neg__(self):
        return P({m: -v for m, v in self.d.items()})

    def __eq__(self, o):
        return isinstance(o, P) and self.d == o.d

    def __hash__(self):
        return hash(frozenset(self.d.items()))

    def __repr__(self):
        return "P(%s)" % (dict(self.d),)


def pc(x):
    return P({C000: Fraction(x)})


def pv(name):
    idx = {"h": (1, 0, 0), "k": (0, 1, 0), "u": (0, 0, 1)}[name]
    return P({idx: Fraction(1)})


H, K, U = pv("h"), pv("k"), pv("u")
HALF = P({C000: Fraction(1, 2)})


def _is_const(p):
    return not p.d or (len(p.d) == 1 and C000 in p.d)


def psubst(f, var, expr):
    """f[var := expr].  Affine in var required unless expr is a
    constant (constant substitution may hit higher powers)."""
    pos = VARPOS[var]
    expr_const = _is_const(expr)
    out = P()
    for mon, c in f.d.items():
        e = mon[pos]
        assert e <= 1 or expr_const, ("non-affine subst", var, mon)
        mon2 = list(mon)
        mon2[pos] = 0
        term = P({tuple(mon2): c})
        if e == 1:
            term = term * expr
        elif e >= 2:
            term = term * (expr ** e if not expr_const else
                           P({C000: expr.d[C000] ** e}))
        out = out + term
    return out


def _lin_split(f, var):
    """(coeff, rest): coeff = linear coefficient of var, rest = f - coeff*var.
    Asserts no mixed or higher powers of var (sign-checked forms must be
    variable-pure multi-affine)."""
    pos = VARPOS[var]
    coeff = Fraction(0)
    rest = {}
    for mon, c in f.d.items():
        e = mon[pos]
        mon2 = list(mon)
        mon2[pos] = 0
        mon2 = tuple(mon2)
        if e == 0:
            rest[mon2] = rest.get(mon2, Fraction(0)) + c
        elif e == 1 and mon2 == C000:
            coeff += c
        else:
            raise AssertionError("sign form not var-pure: %s (%s)" % (mon, var))
    return coeff, P(rest)


def _f_bound(f, dom, want_min):
    """min/max of the var-pure multi-affine f over dom.
    dom: {var: (lo, hi)} with lo/hi in {int, P, None}; bounds for u may
    be P in (h, k); h/k bounds are ints.  Returns Fraction or None
    (unbounded).  Substitutes at the extreme corner (exact for
    variable-pure affine forms)."""
    for var in ("u", "h", "k"):
        coeff, rest = _lin_split(f, var)
        if coeff == 0:
            continue
        lo, hi = dom[var]
        if want_min:
            bnd = lo if coeff > 0 else hi
        else:
            bnd = hi if coeff > 0 else lo
        if bnd is None:
            return None
        bp = pc(bnd) if isinstance(bnd, int) else bnd
        f = rest + pc(coeff) * bp
    if f.d:
        assert list(f.d) == [C000], ("nonconstant after substitution", f.d)
        return f.d[C000]
    return Fraction(0)


def fmin(f, dom):
    return _f_bound(f, dom, True)


def fmax(f, dom):
    return _f_bound(f, dom, False)


def pos_on(f, dom, thresh=1):
    v = fmin(f, dom)
    assert v is not None and v >= thresh, ("not >= %s on domain" % thresh, f)


def no_zero(f, dom, what):
    mn = fmin(f, dom)
    mx = fmax(f, dom)
    ok = (mn is not None and mn > 0) or (mx is not None and mx < 0)
    assert ok, ("possible zero on domain", what)


# =====================================================================
# Symbolic exchange step (mirrors q20_extract.sym_apply semantics).
# state: list of (lo, hi) P-pairs.  dom: as above.  All merge / gap /
# emptiness decisions must be uniform on dom (asserted).
# =====================================================================
def sym_step_sym(state, i, j, dom, tag):
    assert i <= j
    x = state[i][0]
    y = state[j][1]
    xy = x - y
    no_zero(xy, dom, tag + ":x==y")
    no_zero(xy - pc(2), dom, tag + ":x==y+2")
    mx = fmax(xy, dom)
    assert mx is not None and mx < 0, (tag, "x<y")
    rem = []
    for idx, (s, e) in enumerate(state):
        if idx == i and idx == j:
            r = (x + pc(1), y - pc(1))
        elif idx == i:
            r = (x + pc(1), e)
        elif idx == j:
            r = (s, y - pc(1))
        else:
            r = (s, e)
        d = r[0] - r[1]
        m = fmax(d, dom)
        if m is not None and m <= 0:
            rem.append((idx, r))          # nonempty on the whole domain
        else:
            v = fmin(d, dom)
            assert v is not None and v >= 1, (tag, "nonuniform emptiness", idx)
            # empty on the whole domain: drop
    ordered = []
    for idx, r in rem:
        if idx < i:
            ordered.append(r)
    ordered.append((x - pc(1), x - pc(1)))
    for idx, r in rem:
        if i <= idx <= j:
            ordered.append(r)
    ordered.append((y + pc(1), y + pc(1)))
    for idx, r in rem:
        if idx > j:
            ordered.append(r)
    merged = []
    for blk in ordered:
        if merged and blk[0] == merged[-1][1] + pc(1):
            pos_on(blk[1] - merged[-1][1], dom, 1)
            merged[-1] = (merged[-1][0], blk[1])
        else:
            if merged:
                pos_on(blk[0] - merged[-1][1] - pc(1), dom, 1)
            merged.append(blk)
    incf = pc(2) * (y - x) + pc(2)
    return merged, incf


def expect(new_state, expected, tag):
    assert len(new_state) == len(expected), (tag, "block count",
                                             len(new_state), len(expected))
    for (a, b) in zip(new_state, expected):
        assert a[0] == b[0] and a[1] == b[1], (tag, "block mismatch", a, b)


# =====================================================================
# Part S: the lemma suite (symbolic, universal).
# =====================================================================
def part_s():
    log = []

    def rec(name, domdesc, incform, dom):
        pos_on(incform, dom, 1)
        log.append({"lemma": name, "domain": domdesc,
                    "inc_form": str(incform.d), "inc_positive": True})

    # ---- L0: base step (0,0) from W ----
    W = [(pc(0), 2 * H + K - pc(1)), (2 * H + K + pc(1), 8 * H + 4 * K)]
    S1 = [(pc(-1), pc(-1)), (pc(1), 2 * H + K - pc(2)),
          (2 * H + K, 8 * H + 4 * K)]
    d1 = {"h": (2, None), "k": (0, None), "u": (0, 0)}
    st, inc = sym_step_sym(W, 0, 0, d1, "L0(h>=2)")
    expect(st, S1, "L0(h>=2)")
    rec("L0(h>=2)", "h>=2, k>=0", inc, d1)
    d2 = {"h": (1, 1), "k": (1, None), "u": (0, 0)}
    st, inc = sym_step_sym(W, 0, 0, d2, "L0(h=1,k>=1)")
    expect(st, S1, "L0(h=1,k>=1)")
    rec("L0(h=1,k>=1)", "h=1, k>=1", inc, d2)
    d3 = {"h": (1, 1), "k": (0, 0), "u": (0, 0)}
    st, inc = sym_step_sym(W, 0, 0, d3, "L0(h=1,k=0)")
    expect(st, [(pc(-1), pc(-1)), (2 * H + K, 8 * H + 4 * K)],
           "L0(h=1,k=0)")
    rec("L0(h=1,k=0)", "h=1, k=0", inc, d3)

    # ---- L1g: generic (0,1) step, state_u -> state_{u+1} ----
    Pt = [(pc(-1) - U, pc(-1) - U), (pc(1), 2 * H + K - pc(2) - U),
          (2 * H + K - U, 8 * H + 4 * K)]
    Pt1 = [(pc(-2) - U, pc(-2) - U), (pc(1), 2 * H + K - pc(3) - U),
           (2 * H + K - pc(1) - U, 8 * H + 4 * K)]
    g1 = {"h": (2, None), "k": (1, None), "u": (0, K - pc(1))}
    st, inc = sym_step_sym(Pt, 0, 1, g1, "L1g(h>=2)")
    expect(st, Pt1, "L1g(h>=2)")
    rec("L1g(h>=2)", "h>=2, k>=1, 0<=u<=k-1", inc, g1)
    g2 = {"h": (1, 1), "k": (2, None), "u": (0, K - pc(2))}
    st, inc = sym_step_sym(Pt, 0, 1, g2, "L1g(h=1)")
    expect(st, Pt1, "L1g(h=1)")
    rec("L1g(h=1)", "h=1, k>=2, 0<=u<=k-2", inc, g2)
    # stitch: Pt(u=k) == E_k
    Ptk = [(psubst(b[0], "u", K), psubst(b[1], "u", K)) for b in Pt]
    Pe = [(pc(-1) - K, pc(-1) - K), (pc(1), 2 * H - pc(2)),
          (2 * H, 8 * H + 4 * K)]
    expect(Ptk, Pe, "stitch Pt(u=k)==E_k")

    # ---- L1f: h=1 final (0,1) step (middle collapses) ----
    Pf = [(psubst(b[0], "u", K - pc(1)), psubst(b[1], "u", K - pc(1)))
          for b in Pt]
    f1 = {"h": (1, 1), "k": (1, None), "u": (0, 0)}
    st, inc = sym_step_sym(Pf, 0, 1, f1, "L1f")
    expect(st, [(pc(-1) - K, pc(-1) - K), (2 * H, 8 * H + 4 * K)], "L1f")
    rec("L1f", "h=1, k>=1", inc, f1)

    # ---- L2: bridge (1,1) ----
    for kmin, ktag in ((1, "k>=1"), (0, "k=0")):
        kdom = (1, None) if kmin == 1 else (0, 0)
        Pei = Pe if kmin == 1 else \
            [(pc(-1), pc(-1)), (pc(1), 2 * H - pc(2)), (2 * H, 8 * H)]
        b1 = {"h": (3, None), "k": kdom, "u": (0, 0)}
        D0 = ([(pc(-1) - K, pc(-1) - K), (pc(0), pc(0)),
               (pc(2), 2 * H - pc(3)), (2 * H - pc(1), 8 * H + 4 * K)]
              if kmin == 1 else
              [(pc(-1), pc(0)), (pc(2), 2 * H - pc(3)),
               (2 * H - pc(1), 8 * H)])
        st, inc = sym_step_sym(Pei, 1, 1, b1, "L2(%s,h>=3)" % ktag)
        expect(st, D0, "L2(%s,h>=3)" % ktag)
        rec("L2(%s,h>=3)" % ktag, "h>=3, %s" % ktag, inc, b1)
        b2 = {"h": (2, 2), "k": kdom, "u": (0, 0)}
        F2 = ([(pc(-1) - K, pc(-1) - K), (pc(0), pc(0)),
               (2 * H - pc(1), 8 * H + 4 * K)] if kmin == 1 else
              [(pc(-1), pc(0)), (2 * H - pc(1), 8 * H)])
        st, inc = sym_step_sym(Pei, 1, 1, b2, "L2(%s,h=2)" % ktag)
        expect(st, F2, "L2(%s,h=2)" % ktag)
        rec("L2(%s,h=2)" % ktag, "h=2, %s" % ktag, inc, b2)

    # ---- L3: generic descent step D_u -> D_{u+1} (h >= 4) ----
    for kmin, ktag, ji in ((1, "k>=1", 2), (0, "k=0", 1)):
        kdom = (1, None) if kmin == 1 else (0, 0)
        Du = ([(pc(-1) - K, pc(-1) - K), (pc(0), U),
               (U + pc(2), 2 * H - pc(3) - U),
               (2 * H - pc(1) - U, 8 * H + 4 * K)] if kmin == 1 else
              [(pc(-1), U), (U + pc(2), 2 * H - pc(3) - U),
               (2 * H - pc(1) - U, 8 * H)])
        Du1 = ([(pc(-1) - K, pc(-1) - K), (pc(0), U + pc(1)),
                (U + pc(3), 2 * H - pc(4) - U),
                (2 * H - pc(2) - U, 8 * H + 4 * K)] if kmin == 1 else
               [(pc(-1), U + pc(1)), (U + pc(3), 2 * H - pc(4) - U),
                (2 * H - pc(2) - U, 8 * H)])
        d = {"h": (4, None), "k": kdom, "u": (0, H - pc(4))}
        st, inc = sym_step_sym(Du, ji, ji, d, "L3(%s)" % ktag)
        expect(st, Du1, "L3(%s)" % ktag)
        rec("L3(%s)" % ktag, "h>=4, 0<=u<=h-4, %s" % ktag, inc, d)
        # stitch: D_0 == L2 result (h>=3 instance)
        if kmin == 1:
            Du0 = [(psubst(b[0], "u", pc(0)), psubst(b[1], "u", pc(0)))
                   for b in Du]
            expect(Du0, [(pc(-1) - K, pc(-1) - K), (pc(0), pc(0)),
                         (pc(2), 2 * H - pc(3)),
                         (2 * H - pc(1), 8 * H + 4 * K)], "stitch D0")

    # ---- L4: final descent step at u = h-3 (h >= 3) ----
    for kmin, ktag, ji in ((1, "k>=1", 2), (0, "k=0", 1)):
        kdom = (1, None) if kmin == 1 else (0, 0)
        Du = ([(pc(-1) - K, pc(-1) - K), (pc(0), U),
               (U + pc(2), 2 * H - pc(3) - U),
               (2 * H - pc(1) - U, 8 * H + 4 * K)] if kmin == 1 else
              [(pc(-1), U), (U + pc(2), 2 * H - pc(3) - U),
               (2 * H - pc(1) - U, 8 * H)])
        Df = [(psubst(b[0], "u", H - pc(3)), psubst(b[1], "u", H - pc(3)))
              for b in Du]
        Lfin = ([(pc(-1) - K, pc(-1) - K), (pc(0), H - pc(2)),
                 (H + pc(1), 8 * H + 4 * K)] if kmin == 1 else
                [(pc(-1), H - pc(2)), (H + pc(1), 8 * H)])
        d = {"h": (3, None), "k": kdom, "u": (0, 0)}
        st, inc = sym_step_sym(Df, ji, ji, d, "L4(%s)" % ktag)
        expect(st, Lfin, "L4(%s)" % ktag)
        rec("L4(%s)" % ktag, "h>=3, u=h-3, %s" % ktag, inc, d)

    # ---- telescope + monotonicity (polynomial identities) ----
    p1 = (K + pc(1)) * (4 * H + 2 * K)          # phase 1: k+1 steps
    n = H - pc(3)                               # generic descent steps
    ssum = n * (4 * H - pc(8)) - pc(4) * (n * (n - pc(1))) * HALF
    tot_h3 = p1 + (4 * H - pc(4)) + ssum + pc(4)
    tgt = (2 * H + 2 * K) * (H + K + pc(1))
    assert tot_h3 == tgt, ("telescope h>=3", tot_h3, tgt)
    tot_h2 = psubst(p1, "h", pc(2)) + psubst(4 * H - pc(4), "h", pc(2))
    tgt_h2 = psubst(tgt, "h", pc(2))
    assert tot_h2 == tgt_h2, ("telescope h=2", tot_h2, tgt_h2)
    tot_h1 = psubst(p1, "h", pc(1))
    tgt_h1 = psubst(tgt, "h", pc(1))
    assert tot_h1 == tgt_h1, ("telescope h=1", tot_h1, tgt_h1)
    return {
        "lemmas": log,
        "telescope": {
            "h>=3": {"total": str(tot_h3.d), "target": str(tgt.d)},
            "h=2": {"total": str(tot_h2.d), "target": str(tgt_h2.d)},
            "h=1": {"total": str(tot_h1.d), "target": str(tgt_h1.d)},
        },
        "step_counts": {"h=1": "k+1", "h=2": "k+2", "h>=3": "k+h"},
    }


# =====================================================================
# Part B: concrete cross-check with the published byte-exact machinery.
# =====================================================================
def L_state(k, m):
    h = (m - k) // 2
    blocks = [(-k - 1, -k - 1)]
    if h - 2 >= 0:
        blocks.append((0, h - 2))
    blocks.append((h + 1, 4 * m))
    merged = [blocks[0]]
    for b in blocks[1:]:
        if merged[-1][1] + 1 == b[0]:
            merged[-1] = (merged[-1][0], b[1])
        else:
            merged.append(b)
    return tuple(merged)


def chain_steps(k, h):
    if h == 1:
        return [(0, 0)] + [(0, 1)] * k
    j = 1 if k == 0 else 2
    return [(0, 0)] + [(0, 1)] * k + [(1, 1)] + [(j, j)] * (h - 2)


def run_chain(k, m):
    h = (m - k) // 2
    steps = chain_steps(k, h)
    assert len(steps) == k + h
    st = W_blocks(m)
    cum = 0
    incs = []
    for (i, j) in steps:
        x = st[i][0]
        y = st[j][1]
        step_inc = 2 * (y - x) + 2
        assert step_inc >= 4, (k, m, "nonpositive step", step_inc)
        cum += step_inc
        incs.append(cum)
        nst = sym_apply(st, i, j)
        assert nst is not None, (k, m, "illegal step", (i, j))
        st = nst
    return st, cum, incs


def part_b():
    n_chains = 0
    for k in range(0, 13):
        for m in range(k + 2, 301, 2):
            st, cum, incs = run_chain(k, m)
            assert st == L_state(k, m), (k, m, "endpoint mismatch")
            assert cum == (m + k) * (m + k + 2) // 2, (k, m, "cum inc")
            assert incs == sorted(incs) and incs[-1] == cum, (k, m, "mono")
            assert inc_algebraic(st, m) == cum, (k, m, "algebraic inc")
            n_chains += 1
    for m in range(2, 40, 2):
        assert L_state(0, m) == Q_state(m), (m, "Q bridge")
    for m in range(3, 37, 2):
        assert L_state(1, m) == Qt_state(m), (m, "Q~ bridge")
    spots = []
    for (k, m) in ((0, 1000), (1, 1001), (9, 411), (12, 500)):
        st, cum, incs = run_chain(k, m)
        assert st == L_state(k, m) and cum == (m + k) * (m + k + 2) // 2
        assert inc_algebraic(st, m) == cum
        spots.append({"k": k, "m": m, "steps": k + (m - k) // 2,
                      "inc": cum})
    return {"chains_verified": n_chains,
            "box": "k=0..12, m=k+2..300 step 2", "spots": spots}


# =====================================================================
# Part C: canonical parent chains (published machinery).
# =====================================================================
def part_c():
    out = {}
    for m in (2, 20, 38):
        seen, par = bfs(m, 20 * m)
        st = Q_state(m)
        assert st in seen and seen[st] == m * (m + 2) // 2
        exp = tuple(chain_steps(0, m // 2))
        assert canon_of(st, par) == exp, (m, "Q canon != C_0")
    for m in (3, 19, 35):
        seen, par = bfs(m, 20 * m)
        st = Qt_state(m)
        assert st in seen and seen[st] == (m + 1) * (m + 3) // 2
        exp = tuple(chain_steps(1, (m - 1) // 2))
        assert canon_of(st, par) == exp, (m, "Q~ canon != C_1")
    out["k0_k1_canon_equals_Ck"] = True
    obs = {}
    for k, ms in ((2, (4, 18, 32)), (3, (5, 17, 31)), (4, (6, 16, 28))):
        for m in ms:
            seen, par = bfs(m, 20 * m)
            st = L_state(k, m)
            assert st in seen, (k, m, "absent?!")
            assert seen[st] == (m + k) * (m + k + 2) // 2
            cn = canon_of(st, par)
            ch = tuple(chain_steps(k, (m - k) // 2))
            obs["k%d_m%d" % (k, m)] = {
                "canon": [list(p) for p in cn],
                "chain": [list(p) for p in ch],
                "match": cn == ch,
            }
    out["k234_observation"] = obs
    return out


# =====================================================================
# Part D: cap c*m presence region (closed forms).
# =====================================================================
def mmax_c(c, k):
    disc = (c - 1) ** 2 - 2 * c * k
    if disc < 0:
        return None
    mm = (c - 1 - k) + math.isqrt(disc)
    while mm >= k + 2 and (mm * mm - (2 * c - 2 - 2 * k) * mm
                           + k * (k + 2) > 0 or mm % 2 != k % 2):
        mm -= 1
    if mm < k + 2 or mm % 2 != k % 2:
        return None
    assert mm * mm - (2 * c - 2 - 2 * k) * mm + k * (k + 2) <= 0
    return mm


def part_d():
    exp20 = {0: (2, 38), 1: (3, 35), 2: (4, 32), 3: (5, 31), 4: (6, 28),
             5: (7, 25), 6: (8, 24), 7: (9, 21), 8: (10, 16), 9: (11, 11)}
    c20 = {}
    for k in range(0, 13):
        mm = mmax_c(20, k)
        if mm is None:
            assert k >= 10
            continue
        assert (k + 2, mm) == exp20[k], (k, "c20 interval mismatch")
        c20[k] = [k + 2, mm]
        for m in range(k + 2, mm + 1, 2):
            assert (m + k) * (m + k + 2) <= 40 * m
        assert (mm + 2 + k) * (mm + 4 + k) > 40 * (mm + 2)
    assert len(c20) == 10
    c24 = {}
    for k in range(0, 13):
        mm = mmax_c(24, k)
        if mm is None:
            assert k >= 12
            continue
        c24[k] = [k + 2, mm]
        for m in range(k + 2, mm + 1, 2):
            assert (m + k) * (m + k + 2) <= 48 * m
        assert (mm + 2 + k) * (mm + 4 + k) > 48 * (mm + 2)
    assert len(c24) == 12 and c24[0] == [2, 46] and c24[11] == [13, 13]
    kmax_scan = {}
    for c in range(0, 41):
        km = ((c - 1) ** 2) // (2 * c) if c >= 1 else -1
        kk = -1
        if c >= 1:
            for k in range(0, 200):
                if (c - 1) ** 2 - 2 * c * k >= 0:
                    kk = k
        assert kk == km, (c, "kmax mismatch")
        kmax_scan[c] = km
    return {"c20_reproduces_K2297": c20, "c24": c24,
            "kmax_form": "floor((c-1)^2/(2c))", "kmax_scan": kmax_scan}


# =====================================================================
# Part E: B415 canon exploration (observation only).
# =====================================================================
def part_e():
    out = {}
    for m in (23, 24, 30):
        seen, par = bfs(m, 20 * m)
        st = ((-1, 9), (11, m - 12), (m - 10, 4 * m))
        assert st in seen, (m, "B415 absent")
        assert seen[st] == 22 * m - 220, (m, "B415 inc")
        out[str(m)] = {"canon": [list(p) for p in canon_of(st, par)],
                       "inc": seen[st]}
    return out


# =====================================================================
# Part S2: Theorem T (truncation family), symbolic in (m, t, s).
# Variable map: h := m, k := t, u := s (descent step index).
# =====================================================================
def part_s2():
    log = []

    def rec(name, domdesc, incform, dom):
        pos_on(incform, dom, 1)
        log.append({"lemma": name, "domain": domdesc,
                    "inc_form": str(incform.d), "inc_positive": True})

    # base (0,0): W -> T_0-state (m >= 3)
    W = [(pc(0), H - pc(1)), (H + pc(1), 4 * H)]
    S0 = [(pc(-1), pc(-1)), (pc(1), H - pc(2)), (H, 4 * H)]
    d0 = {"h": (3, None), "k": (0, None), "u": (0, 0)}
    st, inc = sym_step_sym(W, 0, 0, d0, "T0")
    expect(st, S0, "T0")
    rec("T0", "m>=3", inc, d0)
    # generic (1,1) step: state_s -> state_{s+1}
    #   domain: t >= 1, 0 <= s <= t-1, m >= 2t+3
    Ss = [(pc(-1), U - pc(1)), (U + pc(1), H - pc(2) - U),
          (H - U, 4 * H)]
    Ss1 = [(pc(-1), U), (U + pc(2), H - pc(3) - U),
           (H - pc(1) - U, 4 * H)]
    dg = {"h": (2 * K + pc(3), None), "k": (1, None), "u": (0, K - pc(1))}
    st, inc = sym_step_sym(Ss, 1, 1, dg, "Tg")
    expect(st, Ss1, "Tg")
    rec("Tg", "t>=1, 0<=s<=t-1, m>=2t+3", inc, dg)
    # stitch: state_0 == T0 result
    expect([(psubst(b[0], "u", pc(0)), psubst(b[1], "u", pc(0)))
            for b in Ss], S0, "stitch T state_0")
    # final state at s = t: T_t(m)
    St = [(psubst(b[0], "u", K), psubst(b[1], "u", K)) for b in Ss]
    expect(St, [(pc(-1), K - pc(1)), (K + pc(1), H - pc(2) - K),
                (H - K, 4 * H)], "stitch T state_t==T_t(m)")
    # telescope: 2m + sum_{s=0}^{t-1} (2m-4-4s) == 2(t+1)(m-t)
    n = K
    ssum = n * (2 * H - pc(4)) - pc(4) * (n * (n - pc(1))) * HALF
    tot = 2 * H + ssum
    tgt = pc(2) * (K + pc(1)) * (H - K)
    assert tot == tgt, ("telescope T", tot, tgt)
    return {"lemmas": log,
            "telescope": {"total": str(tot.d), "target": str(tgt.d)},
            "step_count": "t+1 (m-independent)"}


# =====================================================================
# Part B2: Theorem T concrete cross-check.
# =====================================================================
def T_state(t, m):
    return ((-1, t - 1), (t + 1, m - 2 - t), (m - t, 4 * m))


def run_chain_t(t, m):
    steps = [(0, 0)] + [(1, 1)] * t
    st = W_blocks(m)
    cum = 0
    incs = []
    for (i, j) in steps:
        x = st[i][0]
        y = st[j][1]
        step_inc = 2 * (y - x) + 2
        assert step_inc > 0, (t, m, "nonpositive step")
        cum += step_inc
        incs.append(cum)
        nst = sym_apply(st, i, j)
        assert nst is not None, (t, m, "illegal step")
        st = nst
    return st, cum, incs


def part_b2():
    n_chains = 0
    for t in range(0, 18):
        for m in range(2 * t + 3, 301):
            st, cum, incs = run_chain_t(t, m)
            assert st == T_state(t, m), (t, m, "endpoint mismatch")
            assert cum == 2 * (t + 1) * (m - t), (t, m, "cum inc")
            assert incs == sorted(incs) and incs[-1] == cum, (t, m, "mono")
            assert inc_algebraic(st, m) == cum, (t, m, "algebraic inc")
            n_chains += 1
    # B415 bridge: T_10 == the published B415 state on its full domain
    for m in range(23, 111):
        assert T_state(10, m) == ((-1, 9), (11, m - 12), (m - 10, 4 * m))
    spots = []
    for (t, m) in ((10, 1000), (17, 200), (0, 500), (5, 1000)):
        st, cum, incs = run_chain_t(t, m)
        assert st == T_state(t, m) and cum == 2 * (t + 1) * (m - t)
        assert inc_algebraic(st, m) == cum
        spots.append({"t": t, "m": m, "steps": t + 1, "inc": cum})
    return {"chains_verified": n_chains,
            "box": "t=0..17, m=2t+3..300", "b415_bridge": True,
            "spots": spots}


# =====================================================================
# Part C2: B415 canon asserts + T-family presence spot checks.
# =====================================================================
def part_c2():
    out = {}
    # B415 canon == (0,0),(1,1)x10 (asserted where probed)
    for m in (23, 24, 30):
        seen, par = bfs(m, 20 * m)
        st = ((-1, 9), (11, m - 12), (m - 10, 4 * m))
        assert st in seen, (m, "B415 absent")
        assert seen[st] == 22 * m - 220, (m, "B415 inc")
        assert canon_of(st, par) == tuple([(0, 0)] + [(1, 1)] * 10), \
            (m, "B415 canon")
    out["b415_canon_equals_prefix"] = True
    # T-family presence + inc at cap 20m (spot, published machinery)
    spots = {}
    for (t, m) in ((9, 21), (11, 25), (12, 27), (10, 110), (17, 38)):
        seen, par = bfs(m, 20 * m)
        st = T_state(t, m)
        assert st in seen, (t, m, "T absent")
        assert seen[st] == 2 * (t + 1) * (m - t), (t, m, "T inc")
        spots["t%d_m%d" % (t, m)] = seen[st]
    out["t_presence_spots"] = spots
    # T_10 death just beyond 110 (inc > cap, algebraic)
    assert 2 * 11 * (112 - 10) > 20 * 112
    return out


# =====================================================================
# Part D2: T-family presence region at cap c*m.
# =====================================================================
def part_d2():
    # c = 20: t <= 9 unbounded; t = 10..17 finite; t >= 18 empty
    region = {}
    for t in range(0, 26):
        lo = 2 * t + 3
        if t <= 9:
            hi = None                      # present for all m >= 2t+3
        else:
            hi = (2 * t * (t + 1)) // (2 * t + 2 - 20)
            while hi * (2 * t + 2 - 20) > 2 * t * (t + 1):
                hi -= 1
            if hi < lo:
                hi = None
                region[str(t)] = None
                continue
        region[str(t)] = [lo, hi] if hi is not None else \
            ("unbounded" if t <= 9 else None)
        if hi is not None:
            for m in range(lo, hi + 1):
                assert 2 * (t + 1) * (m - t) <= 20 * m, (t, m)
            assert 2 * (t + 1) * (hi + 1 - t) > 20 * (hi + 1), (t, "death")
    assert region["10"] == [23, 110], region["10"]
    assert region["11"] == [25, 66] and region["17"] == [37, 38]
    assert region["9"] == "unbounded" and region["18"] is None
    # B415 interval [23, 110] reproduced (published K2296/K2288)
    return {"c20": region,
            "note": "t<=9: inc slope <= 20, never dies; t>=18: empty"}


def main():
    print("== S: symbolic lemma suite (Theorem R parts a+b)")
    sym = part_s()
    print("  %d lemma instances PASS (validity + uniform decisions + "
          "inc>0)" % len(sym["lemmas"]))
    print("  telescope identities asserted (h>=3 / h=2 / h=1)")
    print("== B: concrete cross-check (byte-exact published sym_apply)")
    conc = part_b()
    print("  %d chains verified: endpoint==L_k(m), cum inc == "
          "(m+k)(m+k+2)/2 == inc_algebraic, monotone; Q/Q~ bridges; "
          "spots %s" % (conc["chains_verified"],
                        [(s["k"], s["m"]) for s in conc["spots"]]))
    print("== C: canonical parent chains")
    canon = part_c()
    n_match = sum(1 for v in canon["k234_observation"].values() if v["match"])
    print("  k=0,1 canon == C_k asserted (6 m-values); k=2,3,4 "
          "observation: %d/%d match" % (n_match,
                                       len(canon["k234_observation"])))
    print("== D: cap c*m presence region")
    region = part_d()
    print("  c=20 reproduces the K2297 intervals (10 rows, per-m "
          "inequalities asserted); c=24: kmax=11, L_0 on [2,46], "
          "... , L_11 on [13,13]")
    print("== E: B415 canon exploration (observation)")
    b415 = part_e()
    for m, v in sorted(b415.items()):
        print("  m=%s: canon len %d inc %d" % (m, len(v["canon"]), v["inc"]))
    print("== S2: Theorem T symbolic (truncation family)")
    symT = part_s2()
    print("  %d lemma instances PASS + telescope 2(t+1)(m-t) asserted"
          % len(symT["lemmas"]))
    print("== B2: Theorem T concrete cross-check")
    concT = part_b2()
    print("  %d chains verified (t=0..17); B415==T_10 bridge on "
          "[23,110]; spots %s" % (concT["chains_verified"],
                                  [(s["t"], s["m"]) for s in concT["spots"]]))
    print("== C2: B415 canon asserts + T presence spots")
    canonT = part_c2()
    print("  B415 canon == (0,0),(1,1)x10 asserted at m=23,24,30; "
          "T spots: %s" % (canonT["t_presence_spots"],))
    print("== D2: T-family cap-20m region")
    regionT = part_d2()
    print("  t<=9 unbounded; T_10=[23,110] (=B415); T_11=[25,66]; "
          "T_17=[37,38]; t>=18 empty (all asserted)")
    result = {"theorem": "R+T", "symbolic": sym, "concrete": conc,
              "canon": canon, "cap_region": region, "b415": b415,
              "theorem_T": {"symbolic": symT, "concrete": concT,
                            "canon": canonT, "cap_region_c20": regionT}}
    with open("ladder-reachability.json", "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
    print("THEOREM_R_AND_T_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
