#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem V: universal reachability of the MASTER CROSS-WALK family
V(p, k, a, l).

K2301 (Theorem W) structured the 14 published cross-walk chains; the
0110z session's Addendum 2 mapped the remaining 26 same-signature
chains as "second cross-walk" candidates.  This kit closes that lead:
ALL 40 chains of the dominant [0,0,0,0,0,1/2,1/2,4] cluster -- the 14
W chains AND the 26 others -- are members of ONE five-parameter
family, and this file proves its reachability universally.

THE FAMILY (p = q + a, m = 2h + M0, M0 = p+5+(k-1)(p+1)+a+k+l(a+2);
           domain q >= 1, a >= 1, k >= 1, l >= 0, h >= 0):

    V(p,k,a,l)(m) = [-1-p, -p+k-2] u [k-1-a, k+l-1-a]
                    u [k+l, k+l+h] u [m-2-p-S-l(a+1)-h, 4m],
    S = (k-1)(p+1)+a.

    inc(V(p,k,a,l)(m)) = m^2/2 + (pk + al + a + 1) m
        + (p+2) k (p - a - pk/2 - al) + (a(a+2)/2)(1 - l^2).

THE CHAIN (explicit, m-uniform):

    C(p,k,a,l,h) = (0,0), (0,1) x p, (1,1),
                   [ (1,2) x p, (1,1) ]^(k-1),   <-- merging rounds
                   (1,2) x a,                     <-- last level-1 run
                   (2,2),
                   [ (2,3) x a, (2,2) ]^l,        <-- level-2 rounds
                   (3,3) x h                      <-- descent

Structure: the (0,1)^p prefix pushes the left walker down; each of the
k-1 MERGING level-1 rounds walks a fresh walker (created by a (1,1)
bridge) down exactly p steps so it lands adjacent to the accumulated
left interval (unconditional merge); the LAST level-1 run walks only
a <= p-1 steps (unconditional non-merge, q = p-a >= 1); the (2,2)
closing splits the fresh walker {k} off the middle block; each of the
l level-2 rounds walks a fresh walker down exactly a steps (adjacent
to the walker complex: unconditional merge) and re-bridges; the
(3,3)^h descent dissolves the middle block exactly.  Theorem W is
the slice (k,l) = (1,0); Theorem H (K2299) is V(2s-2, 1, 1, 0).

METHOD (composite coordinates).  The state forms contain the degree-2
combinations (k-1)(p+1), l(a+1), (i-1)(p+1); they are introduced as
AUXILIARY VARIABLES S = (k-1)(p+1)+a, T = l(a+1) and r = (i-1)(p+1)
(level-1) / (i-1)(a+1) (level-2), which keeps every state form
AFFINE.  Decisions are proved over the box i in [1,imax], r in
[0, rmax] (rmax affine in S or T), which CONTAINS the true curve
r = (i-1)(p+1), so box decisions are sound; polynomial identities
are proved in composite coordinates and instantiated (S, T, r sub-
stituted by their definitions) before comparison with full-
coordinate claims.

THEOREM V (proved, universal over q>=1, a>=1, k>=1, l>=0, h>=0):
  (a) VALIDITY: C(p,k,a,l,h) is a legal unit-exchange path
      W(m) -> V(p,k,a,l)(m).  Verified SYMBOLICALLY with a generic
      assertive executor: every state along the path is affine in
      (h,q,a,k,l,S,T,i,r,u); every merge / non-merge / emptiness
      decision is resolved UNCONDITIONALLY on the run domain
      (polynomial identity or exact affine corner minimum); every
      step passes the census legality check y-x >= 1 (which subsumes
      both sym_apply skips x == y and x == y+2).  The proof is
      executed on SIX sub-domains -- h in {0}, {1}, {>=2} crossed
      with l in {0}, {>=1} -- because block EMPTINESS at the minimal
      m is degenerate there (the middle block dissolves one step
      earlier at h=0, and the level-2 closing of the last round
      empties it only at h=0); the merge pattern itself is identical
      on all six.  Within l >= 1 the last level-2 round is verified
      separately (i := l, r := T-a-1 substituted) from the body
      rounds (i in [1, l-1]) for the same reason.  No other splits.
  (b) MONOTONICITY: every step inc = 2(y-x)+2 >= 4 > 0 on the domain
      (asserted per step in part B's concrete runs as well).
  (c) TELESCOPE: cumulative inc == inc(V) == norm difference (the
      per-step identity 2(y-x)+2 is the exact norm change; part X
      proves the closed form as a Faulhaber polynomial identity X1,
      and X3 re-derives the SAME closed form by summing the step
      incs symbolically -- two independent derivations).
  CONSEQUENCE: inc is path-independent (it telescopes to the norm
  difference), so r(V(p,k,a,l)(m)) = inc(V(p,k,a,l)(m)) and, for
  every cap c,  V in reachable(m,c) <=> c >= inc formula (Corollary
  V4, proved; the presence region is the quadratic interval).

COROLLARY V1: W(p,a) = V(p,1,a,0) -- the block form and inc formula
  of K2301 reproduce exactly (polynomial identity X2).
COROLLARY V2: G~_s = V(2s-2,1,1,0) -- K2299 is a slice of a slice
  (V1 with a=1, p=2s-2; K2301's published E2 verified G~_s == W
  concretely, so V2 follows by transitivity, no new computation).
COROLLARY V3 (census, computed): all 40 chains of the dominant
  cluster are V-instances (14 with (k,l)=(1,0), 26 with k>=2 or
  l>=1); the full V-scan of [1,111) is biconditional w.r.t. the
  cap-20 region against the published pool (part E).  ERRATUM
  (E2b, supersedes the 0158z claim): the sorted-signature filter
  yields 45 published chains; the 5 beyond the 40 are DIAGONAL
  V-chains (every one of their 15 member states solves uniquely
  to V-parameters): 4 are a=2 anti-diagonals (k=1, l+h_d const;
  heads are the l=0 corners W(3,2)/W(4,2)), 1 is the a=1
  k-diagonal (p=3, h_d=0, k+l=3).  Census chains share states
  (13 of the 15 diagonal members also lie in the 40 fixed-line
  chains): the chain decomposition is a schema grouping, not a
  partition.  inc along a diagonal is not quadratic in m, hence
  the census inc fit is unfitted.
COROLLARY V4 (cap regions, proved): V(p,k,a,l)(m) is present under
  cap c*m iff m^2 + 2(B-c)m + 2C <= 0 within the parity domain.

Parts:
  X  inc identity: Faulhaber norm computation (X1), W-slice (X2),
     step-sum telescope (X3).
  S  symbolic chain proof with the generic assertive executor
     (phase lemmas SV0..SV7, induction-stitched over the round
     index i; six h x l sub-domain runs).
  B  concrete cross-check with the byte-exact published
     q20_extract.sym_apply over a large parameter box + far spots.
  E  census reconciliation against the published K2301 part-E
     artifacts (crosswalk-partE.json remainder + oneoff-structure
     json chains): the 40 chains, the full V-scan of [1,111) with
     the cap-20 biconditional, coverage recount.
  F  full-census V-scan: every member of every 4-block census
     chain solved against the V template; 238 of 446 chains are
     entirely V-states, each a straight line of the V lattice
     (single constant direction in (p,k,a,l,h_d)); 238 of the
     244 present V-states covered, 6 in no chain; 9 crossing
     chains; 25 no-V 4-block chains (new grammar).

Epistemic status: Theorem V parts (a),(b),(c) PROVED (symbolic
polynomial verification over the exact domains; induction stitching;
all decisions unconditional on each run domain).  Concrete
cross-check on a large finite box with the published byte-exact
machinery.  Corollaries V1 proved (polynomial identity), V2 by
transitivity, V3 computed (finite complete enumeration on [1,111),
machine-verified per m; the biconditional passing also proves no
V-state on [1,111) is a Q/Q~ state and none is an L or G state, as
those are 2- or 3-block while V-states are 4-block), V4 proved.  The
off-family remainder (3-block right-split chains etc.) is NOT
covered and stays one-off.  11x11 empty board: UNKNOWN, untouched;
verdicts not consumed; n11 lane not touched; check.py/build.py not
run (no repo checkout, fast-lane convention, disclosed); user's
computer unreachable (scheduled task).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from poly_core import (P, H, Q, A, K, L, SV, TV, I, RV, U, const,
                       affine_min, VARS)
from q20_extract import sym_apply, W_blocks

M20 = 111
CAP_C = 20

# Run configuration: degenerate substitutions (hval, lval), domain
# minima (hmin, lmin, tmin), phase bounds (imax, rmax).
RUN = {"hval": None, "hmin": 0, "lval": None, "lmin": 0, "tmin": 0,
       "imax": None, "rmax": None}


# =====================================================================
# Parameter conventions (symbolic and concrete).
#   p = q + a,  M0 = p + 5 + S + k + T + l  (composite form),
#   m = 2h + M0.
# =====================================================================
def m0_of(p, k, a, l):
    return p + 5 + (k - 1) * (p + 1) + a + k + l * (a + 2)


def prep(f):
    """Apply the run's degenerate substitutions: h, then l (and the
    composite T = l(a+1) when l is substituted)."""
    if RUN["hval"] is not None:
        f = f.subst("h", RUN["hval"])
    if RUN["lval"] is not None:
        f = f.subst("l", RUN["lval"])
        if RUN["lval"] == 0:
            f = f.subst("T", const(0))
    return f


def M0f():
    return (Q + A) + const(5) + SV + K + TV + L


def MP():
    return prep(H).smul(2) + M0f()


def PP():
    return Q + A


def expand(f):
    """Instantiate the composites S, T by their definitions (full
    coordinates h,q,a,k,l)."""
    f = f.subst("S", (K - const(1)) * (PP() + const(1)) + A)
    f = f.subst("T", L * (A + const(1)))
    return f


# =====================================================================
# Exact affine corner minimum over the run domain.
# =====================================================================
def amin(f, W=None):
    """Exact min of affine f over the run domain: h >= hmin (or h ==
    hval substituted), q >= 1, a >= 1, k >= 1, l >= lmin (or l == lval
    substituted), S >= 1, T >= tmin, i in [1, imax], r in [0, rmax],
    u(w) in [0, W].  f is affine, so the min sits at a corner; each
    coordinate is substituted at its sign-appropriate endpoint and
    the remaining form is minimized exactly.  Loud failure on any
    unresolvable sign."""
    f = prep(f)
    if W is not None:
        W = prep(W)
    Lf = f.lin()
    cu = Lf["u"]
    if cu > 0:
        f = f.subst("u", const(0))
    elif cu < 0:
        assert W is not None, f"negative u coeff, no bound: {f.d}"
        assert not W.lin()["u"], f"bound depends on u: {W.d}"
        f = f.subst("u", W)
    Lf = f.lin()
    assert Lf["u"] == 0
    ci = Lf["i"]
    if ci > 0:
        f = f.subst("i", const(1))
    elif ci < 0:
        assert RUN["imax"] is not None, f"neg i coeff, no imax: {f.d}"
        f = f.subst("i", RUN["imax"])
    Lf = f.lin()
    assert Lf["i"] == 0
    cr = Lf["r"]
    if cr > 0:
        f = f.subst("r", const(0))
    elif cr < 0:
        assert RUN["rmax"] is not None, f"neg r coeff, no rmax: {f.d}"
        f = f.subst("r", RUN["rmax"])
    Lf = f.lin()
    assert Lf["r"] == 0
    return affine_min(f, RUN["hmin"], RUN["lmin"], RUN["tmin"])


class Checker:
    def __init__(self):
        self.log = []
        self.n = 0

    def expect(self, cond, msg):
        if not cond:
            raise AssertionError(msg)
        self.n += 1
        self.log.append(msg)


# =====================================================================
# Generic assertive symbolic executor (mirrors q20_extract.sym_apply
# exactly: x = st[i].lo -> x-1, y = st[j].hi -> y+1, shrunk blocks,
# two singletons, drop empties, sort, merge adjacent).
# =====================================================================
_EVAL_PT = {"h": 9, "q": 3, "a": 2, "k": 2, "l": 1, "S": 7, "T": 3,
            "i": 1, "r": 0, "u": 0}


def _sort_key(b):
    lo = b[0]
    lf = lo.lin()
    val = lf["c"]
    for v in VARS:
        if lf[v]:
            val += lf[v] * _EVAL_PT[v]
    return (val, tuple(lf[v] for v in VARS), lf["c"])


def decide_gap(chk, gap, W, what):
    """Merge decision for adjacency gap (above.lo - below.hi - 1):
    0 identically -> merge; >= 1 on the domain -> no merge."""
    gap = prep(gap)
    if gap.is_const():
        v = gap.const_value()
        if v == 0:
            chk.expect(True, what + ": merge (gap == 0 identity)")
            return True
        chk.expect(v >= 1, what + f": no merge (gap == {v} >= 1)")
        return False
    mn = amin(gap, W)
    chk.expect(mn >= 1,
               what + f": no merge (gap >= 1 on domain, min {mn})")
    return False


def decide_empty(chk, blk, W, what):
    """Emptiness decision: hi - lo < 0 identically -> empty;
    hi - lo >= 0 on the domain -> nonempty."""
    lo, hi = blk
    d = prep(hi - lo)
    if d.is_const():
        v = d.const_value()
        if v < 0:
            chk.expect(True, what + f": empty (hi-lo = {v} < 0)")
            return True
        chk.expect(True, what + f": nonempty (hi-lo = {v} >= 0)")
        return False
    mn = amin(d, W)
    chk.expect(mn >= 0,
               what + f": nonempty (hi-lo >= 0 on domain, min {mn})")
    return False


def st_prep(st):
    """Specialize a state's endpoints under the current run (h, l)."""
    return [(prep(lo), prep(hi)) for (lo, hi) in st]


def st_eq(got, exp):
    """State equality under the run's specialization: within a sub-domain
    run h and l are fixed, so equality of prep-specialized forms is the
    exact claim (plain symbolic equality is stronger than needed)."""
    return st_prep(got) == st_prep(exp)


def sym_step(chk, st, i, j, W, tag):
    """One symbolic unit exchange on state st (list of (lo,hi) P
    pairs), indices (i,j), loop-body bound W (None for u-free
    states).  Returns the new state; every decision asserted."""
    x = st[i][0]
    y = st[j][1]
    d = y - x
    mn = amin(d, W)
    chk.expect(mn >= 1, tag + f": legal (y-x >= 1 on domain, min {mn};"
               " subsumes x != y and x != y+2)")
    cand = []
    for bidx, (lo, hi) in enumerate(st):
        if bidx == i and bidx == j:
            cand.append((x + const(1), y - const(1)))
        elif bidx == i:
            cand.append((x + const(1), hi))
        elif bidx == j:
            cand.append((lo, y - const(1)))
        else:
            cand.append((lo, hi))
    cand.append((x - const(1), x - const(1)))
    cand.append((y + const(1), y + const(1)))
    keep = []
    for bidx, blk in enumerate(cand):
        if not decide_empty(chk, blk, W,
                            f"{tag}: cand[{bidx}] {blk}"):
            keep.append(blk)
    keep.sort(key=_sort_key)
    merged = []
    for blk in keep:
        if merged:
            gap = blk[0] - merged[-1][1] - const(1)
            if decide_gap(chk, gap, W,
                          f"{tag}: gap {merged[-1]} | {blk}"):
                merged[-1] = (merged[-1][0], blk[1])
                continue
        merged.append(blk)
    return merged


def drop_empty(chk, st, W=None, tag="drop"):
    out = []
    for bidx, blk in enumerate(st):
        if not decide_empty(chk, blk, W, f"{tag}[{bidx}] {blk}"):
            out.append(blk)
    return out


# =====================================================================
# State builders (composite coordinates; all forms affine).
#   level-1 round index i with shift r = (i-1)(p+1),
#   level-2 round index i with shift s (passed in the r slot).
# =====================================================================
def st_W():
    m = MP()
    return [(const(0), m - const(1)), (m + const(1), m.smul(4))]


def st_S1(u):
    m = MP()
    return [(-const(1) - u, -const(1) - u),
            (const(1), m - const(2) - u), (m - u, m.smul(4))]


def st_pre(i, r):
    m = MP()
    p = PP()
    return [(-const(1) - p, -p + i - const(2)),
            (i - const(1), i - const(1)),
            (i + const(1), m - const(3) - p - r),
            (m - const(1) - p - r, m.smul(4))]


def st_run(i, r, u):
    pre = st_pre(i, r)
    return [pre[0], (i - const(1) - u, i - const(1) - u),
            (pre[2][0], pre[2][1] - u), (pre[3][0] - u, pre[3][1])]


def post_l1(i, r):
    """State after round i's merging run (walker absorbed by L)."""
    pre = st_pre(i, r)
    return [(pre[0][0], pre[0][1] + const(1)),
            (pre[2][0], pre[2][1] - PP()), (pre[3][0] - PP(), pre[3][1])]


def st_pre2(i, s):
    m = MP()
    p = PP()
    return [(-const(1) - p, -p + K - const(2)),
            (K - const(1) - A, K + i - const(2) - A),
            (K + i - const(1), K + i - const(1)),
            (K + i + const(1), m - const(4) - p - SV - s),
            (m - const(2) - p - SV - s, m.smul(4))]


def st_run2(i, s, u):
    pre = st_pre2(i, s)
    return [pre[0], pre[1],
            (K + i - const(1) - u, K + i - const(1) - u),
            (pre[3][0], pre[3][1] - u), (pre[4][0] - u, pre[4][1])]


def post_l2(i, s):
    """State after level-2 round i's merging run (walker absorbed by
    the complex)."""
    pre = st_pre2(i, s)
    return [pre[0], (pre[1][0], pre[1][1] + const(1)),
            (pre[3][0], pre[3][1] - A), (pre[4][0] - A, pre[4][1])]


def st_d(t):
    m = MP()
    p = PP()
    return [(-const(1) - p, -p + K - const(2)),
            (K - const(1) - A, K + L - const(1) - A),
            (K + L, K + L + t),
            (K + L + const(2) + t, m - const(4) - p - SV - TV - t),
            (m - const(2) - p - SV - TV - t, m.smul(4))]


def st_final():
    m = MP()
    p = PP()
    hh = prep(H)
    return [(-const(1) - p, -p + K - const(2)),
            (K - const(1) - A, K + L - const(1) - A),
            (K + L, K + L + hh),
            (m - const(2) - p - SV - TV - hh, m.smul(4))]


# =====================================================================
# Loop verification (symbolic induction step).
# =====================================================================
def verify_uniform(chk, Sf, N, i, j, tag):
    """Steps (i,j): Sf(u) -> Sf(u+1) for ALL u in [0, N-1] (uniform
    merge pattern).  Verified once symbolically via u := (N-1)-w."""
    pre = Sf(N - const(1) - U)
    exp = Sf(N - U)
    got = sym_step(chk, pre, i, j, N - const(1), tag + " body")
    chk.expect(st_eq(got, exp), tag + ": uniform body step identity "
               "S(u)->S(u+1), u in [0,N-1]")


def verify_merge_loop(chk, Sf, N, i, j, post, tag):
    """Steps (i,j): Sf(u) -> Sf(u+1) for u in [0, N-2] (no merge),
    then the last step at u = N-1 merges; post = claimed post."""
    pre = Sf(N - const(2) - U)
    exp = Sf(N - const(1) - U)
    got = sym_step(chk, pre, i, j, N - const(2), tag + " body")
    chk.expect(st_eq(got, exp), tag + ": body step identity S(u)->S(u+1),"
               " u in [0,N-2] (vacuous when N=1)")
    got = sym_step(chk, Sf(N - const(1)), i, j, None, tag + " last")
    chk.expect(st_eq(got, post), tag + ": last step (merge) -> post")


def verify_round_l1(chk, i, r):
    """Level-1 round at symbolic (i, r): merging run (1,2)^p plus
    bridge (1,1); pre_(i,r) -> pre_(i+1, r+p+1)."""
    verify_merge_loop(chk, lambda u: st_run(i, r, u), PP(), 1, 2,
                      post_l1(i, r), f"SV3 run i={i!r} r={r!r}")
    got = sym_step(chk, post_l1(i, r), 1, 1, None,
                   f"SV3 bridge i={i!r}")
    chk.expect(st_eq(got, st_pre(i + const(1), r + PP() + const(1))),
               f"SV3: round i={i!r} stitches pre_(i) -> pre_(i+1)")


def verify_round_l2(chk, i, s):
    """Level-2 round at round index i with shift s (P forms):
    merging run (2,3)^a plus closing (2,2); pre2_(i,s) ->
    pre2_(i+1, s+a+1)."""
    verify_merge_loop(chk, lambda u: st_run2(i, s, u), A, 2, 3,
                      post_l2(i, s), f"SV6 run i={i!r} s={s!r}")
    got = sym_step(chk, post_l2(i, s), 2, 2, None,
                   f"SV6 close i={i!r}")
    chk.expect(st_eq(got, drop_empty(chk, st_pre2(i + const(1),
                                                s + A + const(1)))),
               f"SV6: round i={i!r} stitches pre2_(i) -> pre2_(i+1)")


# =====================================================================
# Part S: the six sub-domain runs.
# =====================================================================
def part_s_run(hval, hmin, lval, lmin):
    chk = Checker()
    RUN["hval"] = hval
    RUN["hmin"] = hmin
    RUN["lval"] = lval
    RUN["lmin"] = lmin
    RUN["tmin"] = 2 * lmin
    RUN["imax"] = None
    RUN["rmax"] = None
    tag = f"h{'=' + str(hval) if hval is not None else '>=' + str(hmin)}" \
          f", l{'=' + str(lval) if lval is not None else '>=' + str(lmin)}"
    # SV0: base step (0,0)
    st = sym_step(chk, st_W(), 0, 0, None, "SV0 (0,0)")
    chk.expect(st_eq(st, st_S1(const(0))), "SV0: W(m) -> S1(0)")
    # SV1: prefix loop (0,1) x p, uniform
    verify_uniform(chk, st_S1, PP(), 0, 1, "SV1 (0,1)^p")
    # SV2: bridge (1,1)
    st = sym_step(chk, st_S1(PP()), 1, 1, None, "SV2 (1,1)")
    chk.expect(st_eq(st, st_pre(const(1), const(0))),
               "SV2: bridge -> pre_1")
    # SV3: level-1 rounds i in [1, k-1] (vacuous when k=1)
    RUN["imax"] = K - const(1)
    RUN["rmax"] = SV - A - PP() - const(1)
    verify_round_l1(chk, I, RV)
    RUN["imax"] = None
    RUN["rmax"] = None
    # SV4: last level-1 run (1,2) x a, uniform (never merges)
    verify_uniform(chk, lambda u: st_run(K, SV - A, u), A, 1, 2,
                   "SV4 (1,2)^a")
    # SV5: closing (2,2)
    st5 = sym_step(chk, st_run(K, SV - A, A), 2, 2, None, "SV5 (2,2)")
    chk.expect(st_eq(st5, drop_empty(chk, st_pre2(const(1), const(0)))),
               "SV5: closing -> pre2_1")
    # SV6: level-2 rounds (only when l >= 1)
    if lval is None:
        RUN["imax"] = L - const(1)
        RUN["rmax"] = TV - A.smul(2) - const(2)
        verify_round_l2(chk, I, RV)   # body rounds i in [1, l-1]
        RUN["imax"] = None
        RUN["rmax"] = None
        verify_round_l2(chk, L, TV - A - const(1))  # last round
        st = st_pre2(L + const(1), TV)
    else:
        assert lval == 0
        st = st_pre2(const(1), const(0))  # l = 0: pre2_1 pre-descent
    # SV6b: the pre-descent state equals the descent-lineage form Sd(0)
    # (symbolic identity when l >= 1; needs the run specialization l:=0,
    # T:=0 when l = 0).
    chk.expect(st_eq(st, st_d(const(0))),
               "SV6b: pre-descent state == Sd(0)")
    # SV7: descent (3,3) x h
    if hval == 0:
        fin = drop_empty(chk, st, None, "SV7 h=0 pre-descent")
        chk.expect(st_eq(fin, st_final()), "SV7 h=0: no descent steps; "
                   "pre-descent (M empty, dropped) == final state")
    elif hval == 1:
        st1 = sym_step(chk, st_d(const(0)), 3, 3, None,
                       "SV7 h=1 (3,3)")
        chk.expect(st_eq(st1, drop_empty(chk, st_d(const(1)))),
                   "SV7 h=1: single descent step dissolves M -> final")
        chk.expect(st_eq(st1, st_final()), "SV7 h=1: == claimed final")
    else:
        st1 = sym_step(chk, st_d(const(0)), 3, 3, None, "SV7 t=0")
        chk.expect(st_eq(st1, st_d(const(1))), "SV7 t=0: Sd(0) -> Sd(1)")
        pre = st_d(prep(H) - const(2) - U)
        exp = st_d(prep(H) - const(1) - U)
        got = sym_step(chk, pre, 3, 3, prep(H) - const(3), "SV7 body")
        chk.expect(st_eq(got, exp), "SV7: body step identity Sd(t)->"
                   "Sd(t+1), t in [1,h-2] (vacuous when h=2)")
        stl = sym_step(chk, st_d(prep(H) - const(1)), 3, 3, None,
                       "SV7 last")
        chk.expect(st_eq(stl, drop_empty(chk, st_d(prep(H)))),
                   "SV7: last step dissolves M -> final")
        chk.expect(st_eq(stl, st_final()), "SV7: == claimed final state")
    RUN["hval"] = None
    RUN["hmin"] = 0
    RUN["lval"] = None
    RUN["lmin"] = 0
    RUN["tmin"] = 0
    return [f"[run {tag}] " + line for line in chk.log], chk.n


def part_s():
    log = []
    n = 0
    for (hval, hmin) in ((0, 0), (1, 0), (None, 2)):
        for (lval, lmin) in ((0, 0), (None, 1)):
            lines, cnt = part_s_run(hval, hmin, lval, lmin)
            log.extend(lines)
            n += cnt
    log.append(f"S: six sub-domain runs complete, {n} asserted "
               "decisions, all unconditional")
    return log


# =====================================================================
# Part X: inc identities.
# =====================================================================
def sq_sum_poly(lo, hi):
    """Sum of squares sum_{x=lo}^{hi} x^2 as a polynomial identity
    (Faulhaber S(n) = n(n+1)(2n+1)/6)."""
    def S(n):
        return (n * (n + const(1)) * (n.smul(2) + const(1))
                ).smul(Fraction(1, 6))
    return S(hi) - S(lo - const(1))


def sum_u(f, N):
    """Sum_{u=0}^{N-1} f(u), f affine in u."""
    from poly_core import _mkmon as _mk
    by = {}
    for mon, v in f.d.items():
        key = dict(mon).get("u", 0)
        by[key] = by.get(key, Fraction(0)) + v

    def strip(e):
        d2 = {}
        for mon, v in f.d.items():
            dd = dict(mon)
            if dd.get("u", 0) == e:
                dd.pop("u", None)
                m = _mk(dd)
                d2[m] = d2.get(m, Fraction(0)) + v
        return P(d2)

    tot = const(0)
    if 0 in by:
        tot = tot + strip(0) * N
    if 1 in by:
        tot = tot + strip(1) * (N ** 2 - N).smul(Fraction(1, 2))
    assert set(by) <= {0, 1}, "degree in u too high"
    return tot


def sum_round(f, N, shift):
    """Sum_{i=1}^{N} f(i, (i-1)*shift), f affine in (i, r)."""
    from poly_core import _mkmon as _mk
    d0 = {}
    di = {}
    dr = {}
    for mon, v in f.d.items():
        dd = dict(mon)
        if dd.get("i", 0) == 1:
            dd.pop("i")
            m = _mk(dd)
            di[m] = di.get(m, Fraction(0)) + v
        elif dd.get("r", 0) == 1:
            dd.pop("r")
            m = _mk(dd)
            dr[m] = dr.get(m, Fraction(0)) + v
        else:
            d0[mon] = d0.get(mon, Fraction(0)) + v
    tot = P(d0) * N
    tot = tot + P(di) * N * (N + const(1)).smul(Fraction(1, 2))
    tot = tot + P(dr) * shift * (N * (N - const(1))
                                 ).smul(Fraction(1, 2))
    return tot


def step_inc(st, i, j):
    """Exact norm change of one unit exchange: 2(y-x)+2."""
    x = st[i][0]
    y = st[j][1]
    return (y - x).smul(2) + const(2)


def part_x():
    log = []
    chk = Checker()
    RUN["hval"] = None
    RUN["hmin"] = 0
    RUN["lval"] = None
    RUN["lmin"] = 0
    RUN["tmin"] = 0
    RUN["imax"] = None
    RUN["rmax"] = None
    m = MP()
    # X1: Faulhaber norm difference == claimed closed form.
    normV = const(0)
    for (lo, hi) in st_final():
        normV = normV + sq_sum_poly(lo, hi)
    normW = sq_sum_poly(const(0), m - const(1)) \
        + sq_sum_poly(m + const(1), m.smul(4))
    inc = expand(normV - normW)
    p = PP()
    B = p * K + A * L + A + const(1)
    C = (p + const(2)) * K * (p - A
                              - p * K.smul(Fraction(1, 2)) - A * L) \
        + (A * (A + const(2))).smul(Fraction(1, 2)) \
        * (const(1) - L ** 2)
    claimed = (m ** 2).smul(Fraction(1, 2)) + B * m + C
    chk.expect(inc == expand(claimed),
               "X1: inc(V(p,k,a,l)(m)) == m^2/2 + (pk+al+a+1)m + "
               "(p+2)k(p-a-pk/2-al) + (a(a+2)/2)(1-l^2) as a "
               "polynomial identity in (h,q,a,k,l) [Faulhaber, "
               "composites instantiated]")
    # X2 (Corollary V1): the W slice k=1, l=0.
    inc_W = inc.subst("k", const(1)).subst("l", const(0))
    mW = H.smul(2) + Q + A.smul(2) + const(6)
    claimed_W = (mW ** 2).smul(Fraction(1, 2)) \
        + (Q + A.smul(2) + const(1)) * mW \
        + ((Q + const(1)) ** 2 - const(1)).smul(Fraction(1, 2))
    chk.expect(inc_W == claimed_W,
               "X2 (Corollary V1): k=1, l=0 slice == K2301 inc "
               "m^2/2 + (p+a+1)m + ((p-a+1)^2-1)/2 (polynomial "
               "identity; p = q+a)")
    # X3: step-sum telescope (independent re-derivation).
    tot = step_inc(st_W(), 0, 0)
    tot = tot + sum_u(step_inc(st_S1(U), 0, 1), PP())
    tot = tot + step_inc(st_S1(PP()), 1, 1)
    round_l1 = sum_u(step_inc(st_run(I, RV, U), 1, 2), PP()) \
        + step_inc(post_l1(I, RV), 1, 1)
    tot = tot + sum_round(round_l1, K - const(1), PP() + const(1))
    tot = tot + sum_u(step_inc(st_run(K, SV - A, U), 1, 2), A)
    tot = tot + step_inc(st_run(K, SV - A, A), 2, 2)
    round_l2 = sum_u(step_inc(st_run2(I, RV, U), 2, 3), A) \
        + step_inc(post_l2(I, RV), 2, 2)
    tot = tot + sum_round(round_l2, L, A + const(1))
    tot = tot + sum_u(step_inc(st_d(U), 3, 3), H)
    chk.expect(expand(tot) == inc,
               "X3: symbolic step-sum telescope over the whole chain "
               "== the same closed form (independent derivation)")
    return log + chk.log


# =====================================================================
# Part B: concrete cross-check with the published byte-exact machine.
# =====================================================================
def chain_steps(p, k, a, l, h):
    st = [(0, 0)] + [(0, 1)] * p + [(1, 1)]
    for _ in range(k - 1):
        st += [(1, 2)] * p + [(1, 1)]
    st += [(1, 2)] * a + [(2, 2)]
    for _ in range(l):
        st += [(2, 3)] * a + [(2, 2)]
    st += [(3, 3)] * h
    return st


def V_state_int(p, k, a, l, h):
    m = 2 * h + m0_of(p, k, a, l)
    S = (k - 1) * (p + 1) + a
    return ((-1 - p, -p + k - 2), (k - 1 - a, k + l - 1 - a),
            (k + l, k + l + h),
            (m - 2 - p - S - l * (a + 1) - h, 4 * m)), m


def inc_frac(p, k, a, l, m):
    B = p * k + a * l + a + 1
    C = (p + 2) * k * (p - a - Fraction(p * k, 2) - a * l) \
        + Fraction(a * (a + 2), 2) * (1 - l * l)
    return Fraction(m * m, 2) + B * m + C


def run_chain(p, k, a, l, h):
    """Run the chain concretely with the published sym_apply; returns
    (final state, cumulative inc, m)."""
    m = 2 * h + m0_of(p, k, a, l)
    w = W_blocks(m)
    inc = Fraction(0)
    for (i, j) in chain_steps(p, k, a, l, h):
        x = w[i][0]
        y = w[j][1]
        assert x != y and x != y + 2, (p, k, a, l, h, i, j, x, y)
        step = 2 * (y - x) + 2
        assert step >= 4, (p, k, a, l, h, i, j, step)
        inc += step
        w = sym_apply(w, i, j)
        assert w is not None, (p, k, a, l, h, i, j)
    return w, inc, m


def _norm_int(st):
    tot = 0
    for (lo, hi) in st:
        tot += sum(t * t for t in range(lo, hi + 1))
    return tot


def part_b():
    log = []
    n = 0
    nfar = 0
    # B1: box p in [2,12], a in [1,p-1], k in [1,3], l in [0,3],
    # all parity-valid m in [M0, min(M0+30, 340)].
    for p in range(2, 13):
        for a in range(1, p):
            for k in range(1, 4):
                for l in range(0, 4):
                    M0 = m0_of(p, k, a, l)
                    hi = min(M0 + 30, 340)
                    for m in range(M0, hi + 1, 2):
                        h = (m - M0) // 2
                        w, inc, mm = run_chain(p, k, a, l, h)
                        assert mm == m
                        exp, em = V_state_int(p, k, a, l, h)
                        assert em == m
                        assert w == exp, (p, k, a, l, h, w, exp)
                        assert inc == inc_frac(p, k, a, l, m)
                        assert inc == _norm_int(w) - _norm_int(W_blocks(m))
                        n += 1
    log.append(f"B1: box p=2..12, a=1..p-1, k=1..3, l=0..3, all "
               f"parity-valid m in [M0, min(M0+30,340)]: {n} chains, "
               "every chain legal (byte-exact published sym_apply), "
               "endpoint == V(p,k,a,l)(m), cum inc == formula == norm "
               "difference, every step inc >= 4")
    # B2: far spots at parameter extremes.
    spots = []
    for (p, k, a, l) in [(40, 1, 1, 0), (40, 1, 39, 0), (12, 3, 11, 3),
                         (2, 1, 1, 9), (2, 9, 1, 0), (5, 2, 4, 5),
                         (3, 4, 2, 4), (30, 2, 1, 1), (7, 3, 3, 7),
                         (25, 1, 24, 2)]:
        M0 = m0_of(p, k, a, l)
        for h in [0, 1, 2, 3, 500, 1999]:
            m = 2 * h + M0
            if m > 4001:
                continue
            spots.append((p, k, a, l, h))
    for (p, k, a, l, h) in spots:
        w, inc, m = run_chain(p, k, a, l, h)
        exp, em = V_state_int(p, k, a, l, h)
        assert em == m and w == exp, (p, k, a, l, h)
        assert inc == inc_frac(p, k, a, l, m)
        assert inc == _norm_int(w) - _norm_int(W_blocks(m))
        nfar += 1
    log.append(f"B2: {nfar} far-spot chains (p up to 40, k up to 9, "
               "l up to 9, a=p-1 extremes, m up to 4001): all legal, "
               "endpoints exact, inc identities hold")
    return log


# =====================================================================
# Part E: census reconciliation against the published K2301 part-E
# artifacts.
# =====================================================================
def region_ms(p, k, a, l, c, m_hi):
    """All parity-valid m in [M0, m_hi) with inc <= c*m."""
    M0 = m0_of(p, k, a, l)
    out = []
    for m in range(M0, m_hi, 2):
        if inc_frac(p, k, a, l, m) <= c * m:
            out.append(m)
    return out


def part_e():
    log = []
    # E0: published remainder artifact.
    d = json.load(open("crosswalk-partE.json"))
    assert d["coverage"] == {"G": 40, "L": 72, "W": 93, "none": 592}
    pool592 = {}
    for mm, blocks in d["remainder"]:
        pool592.setdefault(mm, set()).add(
            tuple(tuple(b) for b in blocks))
    n592 = sum(len(v) for v in pool592.values())
    assert n592 == 592
    log.append("E0: published K2301 part-E remainder loaded: 592 "
               "states not covered by L/G/W (crosswalk-partE.json, "
               "committed in the K2301 kit); coverage L72+G40+W93+592"
               " = 797 = the published one-off pool minus Q/Q~")
    # W set: K2301 E1 proved W-state in pool <=> cap-20 region; the
    # 93 present states are exactly the cap-20 W slice.
    wset = {}
    nW = 0
    for p in range(2, 105):
        for a in range(1, p):
            if p + a > 104:
                break
            for m in range(p + a + 6, M20, 2):
                h = (m - p - a - 6) // 2
                st, mm = V_state_int(p, 1, a, 0, h)
                if inc_frac(p, 1, a, 0, mm) <= CAP_C * mm:
                    wset.setdefault(mm, set()).add(st)
                    nW += 1
    assert nW == 93
    log.append("E0b: W slice regenerated from the V formula: 93 "
               "cap-20 W-states on [1,111), matching the published "
               "n_present_W = 93 (K2301 E1)")
    # E1: V-scan biconditional on [1,111).
    n_present = 0
    n_present_nonW = 0
    for p in range(2, 105):
        for a in range(1, p):
            for k in range(1, 40):
                if m0_of(p, k, a, 0) >= M20:
                    break
                for l in range(0, 40):
                    M0 = m0_of(p, k, a, l)
                    if M0 >= M20:
                        break
                    for m in range(M0, M20, 2):
                        h = (m - M0) // 2
                        st, mm = V_state_int(p, k, a, l, h)
                        inpool = st in pool592.get(mm, set()) \
                            or st in wset.get(mm, set())
                        incap = inc_frac(p, k, a, l, mm) <= CAP_C * mm
                        assert inpool == incap, \
                            (p, k, a, l, mm, inpool, incap)
                        if inpool:
                            n_present += 1
                            if (k, l) != (1, 0):
                                n_present_nonW += 1
    log.append(f"E1: BICONDITIONAL over ALL (p,k,a,l) with M0 < 111 "
               f"and ALL parity-valid m in [1,111): V-state in pool "
               f"<=> inc <= 20m, both directions; {n_present} present "
               f"states ({nW} W-slice + {n_present_nonW} with k>=2 or "
               "l>=1).  Passing also proves no V-state on [1,111) is "
               "a Q/Q~ state and none is an L or G state (those are "
               "2- or 3-block; V-states are 4-block)")
    # E2: the dominant-cluster chains. 45 published chains carry the
    # sorted c_m signature [0,0,0,0,0,1/2,1/2,4] with 4 blocks; the 40
    # dominant ones are separated by V's POSITIONAL c_m pattern
    # [0,0,0,0,0,1/2,1/2,4] (B1,B2 endpoints constant in m, B3 hi and
    # cap lo growing as m/2, cap hi 4m). A chain with a different
    # positional pattern cannot be a FIXED-(p,k,a,l) V line (each V
    # endpoint's m-coefficient is parameter-free), but it can still
    # be a DIAGONAL grouping of V-states (see the E2b erratum).
    dch = json.load(open("oneoff-structure.json"))["chains"]
    sig = [Fraction(0)] * 5 + [Fraction(1, 2), Fraction(1, 2),
                               Fraction(4)]
    sig4 = [c for c in dch if c["blocks"] == 4
            and sorted(Fraction(x[0]) for x in c["endpoint_forms"])
            == sig]
    assert len(sig4) == 45, len(sig4)
    vch = [c for c in sig4
           if [Fraction(x[0]) for x in c["endpoint_forms"]] == sig]
    extras = [c for c in sig4 if c not in vch]
    assert len(vch) == 40 and len(extras) == 5, \
        (len(vch), len(extras))
    # the 5 extras: ERRATUM of the 0158z publish. These len-3 chains
    # with unfitted inc forms are DIAGONAL chains of the V parameter
    # lattice, not non-V chains: every member state solves uniquely
    # to V-parameters. The earlier positional-pattern argument only
    # rules out a chain being a FIXED-(p,k,a,l) line (l constant
    # along the chain); a census chain can also run diagonally, with
    # consecutive members at different (l,h_d) (resp. (k,l)) while
    # the endpoint schema stays constant along the chain. 4 chains
    # are a=2 anti-diagonals (k=1, p fixed, l+h_d constant, l
    # increasing by 1 per step); 1 chain is the a=1 k-diagonal
    # (p=3, h_d=0, k+l constant, k increasing by 1 per step).
    def solve_V(st, m):
        # unique V-template assignment of a 4-block state: the
        # endpoint values force (p,k,a,l,h_d); all other relations
        # are consistency checks.
        (b1lo, b1hi), (b2lo, b2hi), (b3lo, b3hi), (c1, c2) = st
        if c2 != 4 * m:
            return None
        p = -b1lo - 1
        if p < 2:
            return None
        k = b1hi + p + 2
        if k < 1:
            return None
        a = k - 1 - b2lo
        if not 1 <= a <= p - 1:
            return None
        l = b2hi - k + 1 + a
        if l < 0:
            return None
        if b3lo != k + l:
            return None
        h_d = b3hi - k - l
        if h_d < 0:
            return None
        S = (k - 1) * (p + 1) + a
        if c1 != m - 2 - p - S - l * (a + 1) - h_d:
            return None
        if m != 2 * h_d + m0_of(p, k, a, l):
            return None
        return (p, k, a, l, h_d)
    # fixed-parameter lines of the 40 dominant chains
    line_ms = {}
    for cline in vch:
        epl = [(Fraction(x[0]), Fraction(x[1])) for x in
               cline["endpoint_forms"]]
        pl = int(-epl[0][1] - 1)
        kl = int(epl[1][1] + pl + 2)
        al = int(kl - 1 - epl[2][1])
        ll = int(epl[3][1] - kl + 1 + al)
        line_ms[(pl, kl, al, ll)] = cline["ms"]
    n_extra_states = 0
    n_extra_w_heads = 0
    n_diag_states = 0
    n_in_lines = 0
    n_short_lines = 0
    diag_desc = []
    for c in extras:
        assert c["inc_kind"] == "unfitted" and len(c["ms"]) == 3, c
        params = []
        states = []
        for m in c["ms"]:
            ep = [(Fraction(x[0]), Fraction(x[1])) for x in
                  c["endpoint_forms"]]
            st = tuple(tuple(int(e[0] * m + e[1]) for e in
                             ep[2 * bidx:2 * bidx + 2])
                       for bidx in range(4))
            n_extra_states += 1
            n_diag_states += 1
            assert st in pool592.get(m, set()) \
                or st in wset.get(m, set()), (m, st)
            states.append(st)
            v = solve_V(st, m)
            assert v is not None, (c["ms"], m, st)
            p, k, a, l, h_d = v
            # each diagonal member also lies on its fixed-parameter
            # line: either that line is one of the 40 chains (with m
            # among its ms), or its cap-20 presence region is too
            # short for the census (len < 3)
            if (p, k, a, l) in line_ms:
                assert m in line_ms[(p, k, a, l)], (p, k, a, l, m)
                n_in_lines += 1
            else:
                assert len(region_ms(p, k, a, l, CAP_C, M20)) < 3, \
                    (p, k, a, l)
                n_short_lines += 1
            params.append((p, k, a, l, h_d))
        (p1, k1, a1, l1, h1), (p2, k2, a2, l2, h2), \
            (p3, k3, a3, l3, h3) = params
        assert p1 == p2 == p3, params
        incs = [inc_frac(*params[i][:4], c["ms"][i])
                for i in range(3)]
        d1 = incs[1] - incs[0]
        d2 = incs[2] - incs[1]
        assert d1 != d2, (params, incs)
        if a1 == 2 and k1 == 1:
            # a=2 anti-diagonal: l+h_d constant, l walks up
            assert k1 == k2 == k3 == 1 and a1 == a2 == a3 == 2, \
                params
            assert l1 + 1 == l2 and l2 + 1 == l3, params
            assert h1 == h2 + 1 and h2 == h3 + 1, params
            assert l1 + h1 == l2 + h2 == l3 + h3, params
            assert (k1, l1) == (1, 0), params
            assert states[0] in wset.get(c["ms"][0], set()), params
            n_extra_w_heads += 1
            diag_desc.append(f"anti a=2 k=1 p={p1} l+h_d={l1+h1}")
        else:
            # a=1 k-diagonal: k+l constant at h_d=0, k walks up
            assert a1 == a2 == a3 == 1 and h1 == h2 == h3 == 0, \
                params
            assert k1 + 1 == k2 and k2 + 1 == k3, params
            assert l1 == l2 + 1 and l2 == l3 + 1, params
            assert k1 + l1 == k2 + l2 == k3 + l3, params
            diag_desc.append(f"kdiag a=1 p={p1} h_d=0 k+l={k1+l1}")
    assert n_extra_states == 15 and n_extra_w_heads == 4 \
        and n_in_lines == 13 and n_short_lines == 2, \
        (n_extra_states, n_extra_w_heads, n_in_lines, n_short_lines)
    log.append(f"E2b (erratum of the 0158z publish): the 5 remaining "
               f"signature chains are DIAGONAL V-chains, and the "
               f"earlier claim that they are NOT V for any parameters "
               f"is RETRACTED; all {n_diag_states} member states "
               f"solve uniquely to V-parameters ({diag_desc}); the "
               f"{n_extra_w_heads} anti-diagonal heads are the l=0 "
               f"corners W(p,2); {n_in_lines} members also lie in the "
               f"40 fixed-line chains (census chains share states: "
               f"the decomposition is a schema grouping, not a "
               f"partition), {n_short_lines} lie on len<3 lines; "
               f"inc along a diagonal is not quadratic in m "
               f"(consecutive first differences differ), which is "
               f"why the census inc fit is unfitted")
    n_w_chain = 0
    n_v_chain = 0
    chain_members = 0
    for c in vch:
        ep = [(Fraction(x[0]), Fraction(x[1])) for x in
              c["endpoint_forms"]]
        p = int(-ep[0][1] - 1)
        k = int(ep[1][1] + p + 2)
        a = int(k - 1 - ep[2][1])
        l = int(ep[3][1] - k + 1 + a)
        assert 1 <= a <= p - 1 and k >= 1 and l >= 0, (p, k, a, l)
        M0 = m0_of(p, k, a, l)
        S = (k - 1) * (p + 1) + a
        assert ep[0] == (Fraction(0), Fraction(-1 - p)), (p, k, a, l)
        assert ep[1] == (Fraction(0), Fraction(-p + k - 2))
        assert ep[2] == (Fraction(0), Fraction(k - 1 - a))
        assert ep[3] == (Fraction(0), Fraction(k + l - 1 - a))
        assert ep[4] == (Fraction(0), Fraction(k + l)), (p, k, a, l)
        assert ep[5] == (Fraction(1, 2),
                         Fraction(k + l) - Fraction(M0, 2))
        assert ep[6] == (Fraction(1, 2),
                         Fraction(M0, 2) - 2 - p - S - l * (a + 1))
        assert ep[7] == (Fraction(4), Fraction(0))
        B = p * k + a * l + a + 1
        C = (p + 2) * k * (p - a - Fraction(p * k, 2) - a * l) \
            + Fraction(a * (a + 2), 2) * (1 - l * l)
        if c["inc_form"] is not None:
            # published inc_form ordering is [C, B, A] (constant
            # first), calibrated on the W(2,1) chain.
            assert [Fraction(x) for x in c["inc_form"]] == \
                [Fraction(C), Fraction(B), Fraction(1, 2)], \
                (p, k, a, l, c["inc_form"])
        for m in c["ms"]:
            h = (m - M0) // 2
            assert 2 * h + M0 == m
            w, inc, mm = run_chain(p, k, a, l, h)
            exp, em = V_state_int(p, k, a, l, h)
            assert mm == em == m and w == exp, (p, k, a, l, m)
            assert inc == inc_frac(p, k, a, l, m)
        assert c["ms"] == region_ms(p, k, a, l, CAP_C, M20), \
            (p, k, a, l)
        chain_members += len(c["ms"])
        if (k, l) == (1, 0):
            n_w_chain += 1
        else:
            n_v_chain += 1
    assert n_w_chain == 14 and n_v_chain == 26
    log.append(f"E2: of the 45 published chains with the sorted "
               f"signature [0,0,0,0,0,1/2,1/2,4] (4 blocks), the 40 "
               f"with V's positional pattern solve to V-parameters: "
               f"14 with (k,l)=(1,0) (the W chains) and 26 with "
               f"k>=2 or l>=1; every endpoint form, every fitted inc "
               f"form and every member m (byte-exact chain run, "
               f"{chain_members} member states total) reproduce; each "
               f"chain's ms == its cap-20 presence region on [1,111)")
    # E3: coverage recount.
    cov_v = nW + n_present_nonW
    cov_none = 592 - n_present_nonW
    assert cov_none >= n_extra_states - n_extra_w_heads
    log.append(f"E3: coverage recount of the 797: L 72 + G 40 + "
               f"V {cov_v} (93 W-slice + {n_present_nonW} new) + "
               f"uncovered {cov_none} (was 592 before Theorem V; "
               f"the 15 E2b diagonal-chain members are V-states "
               f"counted in the V term, 11 via the remainder, 4 in "
               f"the W-slice); the 26 non-W chains are exactly the "
               f"new V members")
    # E4: sub-chain-length accounting for the non-W slice.
    ms_in_chains = set()
    for c in vch:
        ep = [(Fraction(x[0]), Fraction(x[1])) for x in
              c["endpoint_forms"]]
        p = int(-ep[0][1] - 1)
        k = int(ep[1][1] + p + 2)
        a = int(k - 1 - ep[2][1])
        l = int(ep[3][1] - k + 1 + a)
        for m in c["ms"]:
            ms_in_chains.add((p, k, a, l, m))
    iso = []
    for p in range(2, 105):
        for a in range(1, p):
            for k in range(1, 40):
                if m0_of(p, k, a, 0) >= M20:
                    break
                for l in range(0, 40):
                    M0 = m0_of(p, k, a, l)
                    if M0 >= M20:
                        break
                    for m in region_ms(p, k, a, l, CAP_C, M20):
                        if (k, l) != (1, 0) and \
                                (p, k, a, l, m) not in ms_in_chains:
                            iso.append((p, k, a, l, m))
    log.append(f"E4: non-W V-members outside the 40 dominant line "
               f"chains: {iso} (like the 5 W states of K2301 E1b, "
               "these are sub-chain-length on their fixed lines; "
               "part F below shows 20 of them still lie in other "
               "census chains and only 6 are in no chain at all)")
    # F: full-census V-scan. Solve EVERY member of EVERY 4-block
    # census chain against the V template (unique assignment).
    # The E2b diagonals were the tip of an iceberg: V lattice
    # lines run in many directions (h_d-walks = the fixed lines,
    # l-walks, k-walks, p-walks with compensating moves, mixed
    # diagonals), each keeping every endpoint form affine in m
    # with chain-constant coefficients, and the census picks up
    # whichever direction has >= 3 present members.
    present_set = set()
    for p in range(2, 105):
        if m0_of(p, 1, 1, 0) >= M20:
            break
        for a in range(1, p):
            if m0_of(p, 1, a, 0) >= M20:
                break
            for k in range(1, 40):
                if m0_of(p, k, a, 0) >= M20:
                    break
                for l in range(0, 40):
                    M0 = m0_of(p, k, a, l)
                    if M0 >= M20:
                        break
                    for m in range(M0, M20):
                        if (m - M0) % 2:
                            continue
                        if inc_frac(p, k, a, l, m) <= CAP_C * m:
                            present_set.add((p, k, a, l, m))
    assert len(present_set) == 244, len(present_set)
    n_fullv = 0
    n_partial = 0
    n_nonv4 = 0
    vseen = set()
    partial_desc = []
    nonv_sigs = {}
    for c in dch:
        if c["blocks"] != 4:
            continue
        solved = []
        n_fail = 0
        for m in c["ms"]:
            ep = [(Fraction(x[0]), Fraction(x[1])) for x in
                  c["endpoint_forms"]]
            st = tuple(tuple(int(e[0] * m + e[1]) for e in
                             ep[2 * bidx:2 * bidx + 2])
                       for bidx in range(4))
            v = solve_V(st, m)
            if v is None:
                n_fail += 1
            else:
                solved.append(v + (m,))
        if not n_fail:
            dirs = set(tuple(solved[i + 1][j] - solved[i][j]
                             for j in range(5))
                       for i in range(len(solved) - 1))
            assert len(dirs) == 1, (c["ms"], dirs)
            n_fullv += 1
            for t in solved:
                vseen.add((t[0], t[1], t[2], t[3], t[5]))
        elif solved:
            n_partial += 1
            partial_desc.append((c["ms"], solved[0][:5],
                                 solved[0][5], n_fail))
        else:
            n_nonv4 += 1
            s = tuple(str(x) for x in sorted(
                Fraction(x[0]) for x in c["endpoint_forms"]))
            nonv_sigs[s] = nonv_sigs.get(s, 0) + 1
    assert n_fullv == 238 and n_partial == 9 and n_nonv4 == 25, \
        (n_fullv, n_partial, n_nonv4)
    assert len(vseen) == 238 and vseen <= present_set, len(vseen)
    invisible = sorted(present_set - vseen)
    assert invisible == [(3, 2, 1, 2, 21), (3, 2, 2, 1, 20),
                         (4, 2, 2, 0, 18), (4, 2, 2, 0, 20),
                         (4, 2, 3, 0, 19), (6, 1, 2, 1, 18)], \
        invisible
    for (p, k, a, l, m) in invisible:
        assert len(region_ms(p, k, a, l, CAP_C, M20)) < 3, \
            (p, k, a, l)
    iso_set = set(iso)
    assert len(iso_set) == 26
    assert invisible == sorted(x for x in iso_set
                               if x not in vseen)
    log.append(f"F1: full-census V-scan: solving every member of "
               f"every 4-block chain against the V template, "
               f"{n_fullv} of 446 chains are ENTIRELY V-states and "
               f"each is a STRAIGHT line of the V lattice (a single "
               f"constant direction vector in (p,k,a,l,h_d)); "
               f"{n_partial} chains share exactly one state with V "
               f"(crossing points {partial_desc}) and {n_nonv4} "
               f"have no V member; the {n_fullv} chains cover "
               f"{len(vseen)} of the 244 present V-states")
    log.append(f"F2: the 6 present V-states in NO census chain: "
               f"{invisible} (each on lines with < 3 present "
               f"members; of E4's 26 line-iso states, 20 lie in "
               f"other census chains, 6 in none)")
    log.append(f"F3: the {n_nonv4} no-V 4-block chains by sorted "
               f"signature: {nonv_sigs} -- the genuinely new "
               f"4-block grammar (the largest group has THREE "
               f"endpoints with m-coefficient 4), next family "
               f"candidate")
    return log


# =====================================================================
# Main.
# =====================================================================
def main():
    log = {}
    log["X"] = part_x()
    log["S"] = part_s()
    log["B"] = part_b()
    log["E"] = part_e()
    with open("master-walk-log.json", "w") as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("MASTER_WALK_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
