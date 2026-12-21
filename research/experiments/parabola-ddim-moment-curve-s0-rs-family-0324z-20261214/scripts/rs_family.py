#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RS(g,w,f) right-split family verifier (group A of the 25 no-V
4-block census chains, K2303 next steps).

Family (state form, relative coords A=0, d=2m, W=[0..m-1]u[m+1..4m]):
  RS(g,w,f)(m) = B1 u B2 u B3 u B4 with
    B1 = {-(g+1)}                     (w = 0)
    B1 = [-(g+1), -g+w-1]             (w >= 1)
    B2 = [w, w+e+f-1],  B3 = [w+e+f+2, 4m-f],  B4 = [4m-f+2, 4m+1]
    e  = (m - 2 - g - w(g+2) - f)/2
  domain: g >= 1, w >= 0, f >= 1, e >= e_min = max(1-f, -1)
    (e = -1 only with w = 0; then f >= 2 keeps B2 nonempty).

Reachability grammar (canonical chain, derived from the BFS canon
paths of all 46 census member states, here verified symbolically):
  e >= 1:  (0,0), (0,1)xg, (1,1), [(1,2)xg, (1,1)]xw, (2,2)x(e-1),
           (2,3)xf
  e = 0, w = 0:  (0,0), (0,1)xg, (1,2), (2,3)x(f-1)
  e = 0, w >= 1: (0,0), (0,1)xg, (1,1), [(1,2)xg,(1,1)]x(w-1),
                 (1,2)xg, (1,2), (2,3)x(f-1)
  e = -1 (w=0):  (0,0), (0,1)x(g-1), (0,2), (1,2), (2,3)x(f-2)
Every step is a legal unit exchange (y-x >= 1, x != y, x != y+2) and
every merge / non-merge / emptiness decision is proved unconditional
on the parameter box (master_walk.py decision procedure, composite
coordinates).

Parts:
  X  inc closed form:  inc = m^2/2 + (1+7f+g+gw)m + C,
     C(w=0)  = 3f + g - 3f^2/2 + fg + g^2/2
     C(w>=1) = C(w=0) + fgw - gw^2 - g^2w^2/2
     two independent derivations (symbolic Faulhaber identity in
     composite coordinates + exact numeric evaluation on a 4-params
     grid), cross-checked against the published census inc_form.
  S  symbolic chain verification, 16 subdomain runs:
     R1-R4 (e >= 1: w=0/w>=1 x e=1/e>=2, prefix + widen rounds +
     descent + F(0) stitch), F1/F2 (the F phase for e >= 1, split
     f=1 / f>=2 on the box e>=1: entry F(0)->F(1), body F(k)->F(k+1)
     for k in [1,f-2], last F(f-1)->RS), R5-R8b (e = 0: w=0/w=1/
     w>=2 x f=1/f>=2; at w=1 the affine substitution Y:=g+1), and
     R9-R12 (e = -1: g=1/g>=2 x f=2/f>=3).  Widen rounds are
     verified at symbolic (t, Z) over the rectangle box
     t in [1, T_HI], Z in [0, Z_HI] containing the curve
     Z = (t-1)(g+1); for e >= 1 the rectangle is [1,w] x [0,Y-g-1]
     (on-curve corner (w, Y-g-1) = the descent entry), for e = 0
     full rounds it tightens to [1,w-1] x [0,Y-2g-2] (the looser
     corner (w-1, Y-g-1) is off-curve and falsifies the closing-step
     walker emptiness at e=0, f=1).
  B  byte-exact reproduction of the 8 census group-A chains (46
     states): grammar path applied with the published sym_apply
     reproduces every census state; canon path agrees; norm-inc ==
     census inc == closed form.
  E  visibility accounting + biconditional RS slice: inc <= 20m
     predicts each census chain's ms list exactly; a complete scan
     over all (g,w,f) with m(e_min) inside the census window [3,22]
     finds 11 RS chains (the census eight plus (5,0,1), (1,3,1),
     (1,4,1)); at every m in the window the published census BFS
     contains every predicted RS state with inc == closed form, and
     every BFS state that structurally solves the RS parametrization
     is among the predictions.  (The extra three chains' states are
     census-reachable; the published one-off chain grouping is a
     schema grouping, not a partition: the g-varies form-chains
     idx 10/13/16/23 of the 25 no-V chains are RS states too.)

Epistemic status: X/S/B/E all machine-checked in this run (twice,
byte-identical). 11x11 empty board: UNKNOWN, untouched. Verdicts:
not consumed. check.py/build.py: not run (no repo checkout in this
environment; fast-lane convention, disclosed).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

# ----------------------------------------------------------------------
# Polynomial core (poly_core.P reused; RS decision procedure below).
# ----------------------------------------------------------------------
from poly_core import P, const

E = P.var("e")
G = P.var("g")
Wv = P.var("w")
Y = P.var("Y")          # composite: Y = w(g+1), so X=w(g+2)=w+Y
F = P.var("f")
U = P.var("u")          # loop index (bounded per loop)

RS_VARS = ("e", "g", "w", "Y", "f", "u")

# Domain box per run: (emin, gmin, wmin, ymin, fmin); u is always
# substituted at a corner by the caller (loop bound or 0).
BOX = {"e": 1, "g": 1, "w": 0, "Y": 0, "f": 1}
# Fixed-variable substitutions of the current run (run splits):
# st_eq compares and rs_amin decides AFTER these substitutions, so
# the uniform builders degenerate correctly on split runs.
RUN_SUBST = {}
# Rectangle box for the widen-round composite vars, set per run:
#   t in [1, T_HI],  Z in [0, Z_HI]
# (contains the curve Z = (t-1)(g+1); the on-curve corner is
# (T_HI, Z_HI)).  None -> the var must not occur.
T_HI = None
Z_HI = None


def prep(f):
    for name, val in RUN_SUBST.items():
        f = f.subst(name, val if isinstance(val, P) else const(val))
    return f


def st_prep(st):
    return [(prep(lo), prep(hi)) for (lo, hi) in st]


def rs_lin(f):
    """Decompose an affine form into {var: coeff} plus 'c'."""
    assert f.is_affine(), f.d
    out = {v: Fraction(0) for v in ("e", "g", "w", "Y", "f", "u", "t", "Z")}
    out["c"] = Fraction(0)
    for m, v in f.d.items():
        if m == ():
            out["c"] += v
        else:
            assert len(m) == 1 and m[0][0] in out, m
            out[m[0][0]] += v
    return out


def rs_amin(f):
    """Exact min of affine f over the run box (u must be eliminated
    by the caller).  The widen-round rectangle vars t in [1, T_HI],
    Z in [0, Z_HI] are eliminated first (positive coeff -> lower
    bound, negative -> upper bound); the on-curve corner is
    (T_HI, Z_HI).  Loud failure on unresolvable signs."""
    f = prep(f)
    for name, lo_b, hi_b in (("t", const(1), T_HI), ("Z", const(0), Z_HI)):
        c = rs_lin(f)[name]
        if c == 0:
            continue
        if c > 0:
            f = f.subst(name, prep(lo_b))
        else:
            assert hi_b is not None, \
                f"negative coeff on {name}, no upper bound: {f.d}"
            f = f.subst(name, prep(hi_b))
    Lf = rs_lin(f)
    assert Lf["u"] == 0, f"u not eliminated: {f.d}"
    assert Lf["t"] == 0 and Lf["Z"] == 0, \
        f"t/Z not eliminated: {f.d}"
    val = Lf["c"]
    for name in ("e", "g", "w", "Y", "f"):
        c = Lf[name]
        if c == 0:
            continue
        if c > 0:
            val += c * BOX[name]
        else:
            raise AssertionError(
                f"negative coeff on unbounded var {name}: {f.d}")
    return val


class Checker:
    def __init__(self):
        self.log = []
        self.n = 0

    def expect(self, cond, msg):
        if not cond:
            raise AssertionError(msg)
        self.n += 1
        self.log.append(msg)


CHK = Checker()
LOG = {"X": [], "S": [], "B": [], "E": []}


def note(part, msg):
    LOG[part].append(msg)
    CHK.expect(True, msg)


# ----------------------------------------------------------------------
# Shared symbolic state builders (composite coordinates).
#   m = 2e+2+g+f+w+Y  (== 2e+2+g+X+f with X = w(g+2) = w+Y).
# ----------------------------------------------------------------------
def Mv():
    return E.smul(2) + const(2) + G + F + Wv + Y


def st_W():
    m = Mv()
    return [(const(0), m - const(1)), (m + const(1), m.smul(4))]


def st_A(u):
    """After (0,0) and u rounds of (0,1):
    {-(1+u)} u [1, m-2-u] u [m-u, 4m]."""
    m = Mv()
    return [(-const(1) - u, -const(1) - u),
            (const(1), m - const(2) - u),
            (m - u, m.smul(4))]


def st_birth():
    """After the (1,1) birth round (widen entry WID(1))."""
    m = Mv()
    return [(-const(1) - G, -const(1) - G),
            (const(0), const(0)),
            (const(2), m - const(3) - G),
            (m - const(1) - G, m.smul(4))]


def st_WID(t):
    """Widen-round entry t (t = 1..w): B1(t) u {t-1} u walker u top."""
    m = Mv()
    R = m - const(3) - G - (t - const(1)) * (G + const(1))
    T = m - const(1) - G - (t - const(1)) * (G + const(1))
    return [(-const(1) - G, -G + t - const(2)),
            (t - const(1), t - const(1)),
            (t + const(1), R),
            (T, m.smul(4))]


def st_WIDk(t, k):
    """Round t, after k of the g (1,2) steps (bump at t-1-k)."""
    m = Mv()
    R = m - const(3) - G - (t - const(1)) * (G + const(1))
    T = m - const(1) - G - (t - const(1)) * (G + const(1))
    return [(-const(1) - G, -G + t - const(2)),
            (t - const(1) - k, t - const(1) - k),
            (t + const(1), R - k),
            (T - k, m.smul(4))]


def st_post_widen(t):
    """After the closing (1,1) of round t == WID(t+1)."""
    return st_WID(t + const(1))


def st_D(k):
    """Descent state after k descents (w full widen rounds done):
    B1 u [w, w+k] u [w+2+k, R-k] u [T-k, 4m]."""
    m = Mv()
    R = m - const(3) - G - Wv * (G + const(1))
    T = m - const(1) - G - Wv * (G + const(1))
    return [(-const(1) - G, -G + Wv - const(1)),
            (Wv, Wv + k),
            (Wv + const(2) + k, R - k),
            (T - k, m.smul(4))]


def st_F(k):
    """F-round state after k F rounds (k >= 1), walker still alive:
    B1 u [w, w+e-1+k] u [w+e+1+k, e+f+w] u [e+f+w+2, 4m-k]
         u [4m+2-k, 4m+1]."""
    m = Mv()
    return [(-const(1) - G, -G + Wv - const(1)),
            (Wv, Wv + E - const(1) + k),
            (Wv + E + const(1) + k, E + F + Wv),
            (E + F + Wv + const(2), m.smul(4) - k),
            (m.smul(4) + const(2) - k, m.smul(4) + const(1))]


def st_RS():
    """The final family state RS(g,w,f)(m)."""
    m = Mv()
    b1 = (-const(1) - G, -const(1) - G)
    return [b1,
            (Wv, Wv + E + F - const(1)),
            (Wv + E + F + const(2), m.smul(4) - F),
            (m.smul(4) - F + const(2), m.smul(4) + const(1))]


def st_RS_wide():
    m = Mv()
    return [(-const(1) - G, -G + Wv - const(1)),
            (Wv, Wv + E + F - const(1)),
            (Wv + E + F + const(2), m.smul(4) - F),
            (m.smul(4) - F + const(2), m.smul(4) + const(1))]


# ----------------------------------------------------------------------
# Symbolic step executor (mirrors q20_extract.sym_apply exactly:
# x = st[i].lo -> x-1, y = st[j].hi -> y+1, shrunk blocks, two
# singletons, drop empties, sort, merge adjacent; every decision
# asserted unconditional on the box).
# ----------------------------------------------------------------------
_EVAL_PT = {"e": 3, "g": 2, "w": 1, "Y": 4, "f": 2, "u": 0,
            "t": 1, "Z": 0}


def _sort_key(b):
    lo = b[0]
    Lf = rs_lin(lo)
    val = Lf["c"]
    for v in ("e", "g", "w", "Y", "f", "u", "t", "Z"):
        if Lf[v]:
            val += Lf[v] * _EVAL_PT[v]
    return (val, tuple(Lf[v] for v in ("e", "g", "w", "Y", "f", "u",
                                       "t", "Z")),
            Lf["c"])


def _elim_u(f, ubound=None):
    """Eliminate u from affine f: coeff > 0 -> u := 0; coeff < 0 ->
    u := ubound (a P form without u).  Returns the substituted P."""
    Lf = rs_lin(f)
    cu = Lf["u"]
    if cu == 0:
        return f
    assert ubound is not None, f"negative u coeff, no bound: {f.d}"
    assert rs_lin(ubound)["u"] == 0, f"bound depends on u: {ubound.d}"
    return f.subst("u", ubound if cu < 0 else const(0))


def decide_gap(gap, W, what):
    """Merge decision for adjacency gap: 0 identically -> merge;
    >= 1 on the box -> no merge."""
    gap = prep(_elim_u(gap, W))
    if gap.is_const():
        v = gap.const_value()
        if v == 0:
            CHK.expect(True, what + ": merge (gap == 0 identity)")
            return True
        CHK.expect(v >= 1, what + f": no merge (gap == {v} >= 1)")
        return False
    mn = rs_amin(gap)
    CHK.expect(mn >= 1,
               what + f": no merge (gap >= 1 on box, min {mn})")
    return False


def decide_empty(blk, W, what):
    """Emptiness: hi-lo < 0 identically -> empty; >= 0 on box ->
    nonempty."""
    lo, hi = blk
    d = prep(_elim_u(hi - lo, W))
    if d.is_const():
        v = d.const_value()
        if v < 0:
            CHK.expect(True, what + f": empty (hi-lo = {v} < 0)")
            return True
        CHK.expect(True, what + f": nonempty (hi-lo = {v} >= 0)")
        return False
    mn = rs_amin(d)
    CHK.expect(mn >= 0,
               what + f": nonempty (hi-lo >= 0 on box, min {mn})")
    return False


def st_eq(got, exp):
    return st_prep(got) == st_prep(exp)


def sym_step(st, i, j, W, tag):
    """One symbolic unit exchange; all decisions asserted."""
    x = st[i][0]
    y = st[j][1]
    d = prep(_elim_u(y - x, W))
    mn = rs_amin(d)
    CHK.expect(mn >= 1, tag + f": legal (y-x >= 1 on box, min {mn};"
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
        if not decide_empty(blk, W, f"{tag}: cand[{bidx}]"):
            keep.append(blk)
    keep.sort(key=_sort_key)
    merged = []
    for blk in keep:
        if merged:
            gap = blk[0] - merged[-1][1] - const(1)
            if decide_gap(gap, W, f"{tag}: gap {merged[-1]} | {blk}"):
                merged[-1] = (merged[-1][0], blk[1])
                continue
        merged.append(blk)
    return merged


def verify_uniform(Sf, N, i, j, tag):
    """Steps (i,j): Sf(u) -> Sf(u+1) for ALL u in [0, N-1] (uniform
    pattern), N >= 1 a P form without u.  Verified once via
    u := (N-1)-U."""
    pre = Sf(N - const(1) - U)
    exp = Sf(N - U)
    got = sym_step(pre, i, j, N - const(1), tag + " body")
    CHK.expect(st_eq(got, exp), tag + ": uniform body step identity "
               "S(u)->S(u+1), u in [0,N-1]")


def verify_merge_loop(Sf, N, i, j, post, tag):
    """Steps (i,j): Sf(u) -> Sf(u+1) for u in [0, N-2] (no merge),
    then the last step at u = N-1 merges; N >= 1."""
    pre = Sf(N - const(2) - U)
    exp = Sf(N - const(1) - U)
    got = sym_step(pre, i, j, N - const(2), tag + " body")
    CHK.expect(st_eq(got, exp), tag + ": body step identity "
               "S(u)->S(u+1), u in [0,N-2] (vacuous when N=1)")
    got = sym_step(Sf(N - const(1)), i, j, None, tag + " last")
    CHK.expect(st_eq(got, post), tag + ": last step (merge) -> post")


# ----------------------------------------------------------------------
# Part X: inc closed form.
# ----------------------------------------------------------------------
def sq_sum_poly(lo, hi):
    """Faulhaber: sum of x^2 over [lo, hi] as a P in the endpoints
    (valid for all integer lo <= hi, signed convention)."""
    def s2(n):
        return (n * (n + const(1)) * (n + n + const(1))
                ).smul(Fraction(1, 6))
    return s2(hi) - s2(lo - const(1))


def part_x():
    m = Mv()
    # family state in composite coordinates (w=0 vs w>=1 B1)
    for wzero, st in ((True, st_RS()), (False, st_RS_wide())):
        norm = P()
        for (a, b) in st:
            norm = norm + sq_sum_poly(a, b)
        Wn = (sq_sum_poly(const(0), m - const(1))
              + sq_sum_poly(m + const(1), m.smul(4)))
        inc = norm - Wn
        # substitute the composite Y = w(g+1) -> full coordinates in
        # (e,g,w,f)
        incf = inc.subst("Y", Wv * G + Wv)
        # closed form: inc = m^2/2 + Bm + C with m = 2e+2+g+f+w+Y...
        # claim in (e,g,w,f): substitute m out and compare against
        # the asserted quadratic in m (m kept symbolic via relation).
        # Direct approach: express incf in terms of m symbolically by
        # substituting e := (m-2-g-f-w-Y)/2 is not affine-safe; instead
        # verify the closed form numerically + by identity in (m,...)
        # with X-substitution (below, part X2).
        if wzero:
            incf_w0 = incf
        else:
            incf_w1 = incf
    # X2: closed form in (m,g,w,X,f), X = w(g+2) composite.
    X = P.var("X")
    Mx = P.var("m")
    Ex = (Mx - const(2) - G - X - F).smul(Fraction(1, 2))
    blocks0 = [(-const(1) - G, -const(1) - G),
               (const(0), Ex + F - const(1)),
               (Ex + F + const(2), Mx.smul(4) - F),
               (Mx.smul(4) - F + const(2), Mx.smul(4) + const(1))]
    blocks1 = [(-const(1) - G, -G + Wv - const(1)),
               (Wv, Wv + Ex + F - const(1)),
               (Wv + Ex + F + const(2), Mx.smul(4) - F),
               (Mx.smul(4) - F + const(2), Mx.smul(4) + const(1))]
    out = {}
    for lbl, blocks in (("w=0", blocks0), ("w>=1", blocks1)):
        norm = P()
        for (a, b) in blocks:
            norm = norm + sq_sum_poly(a, b)
        Wn = (sq_sum_poly(const(0), Mx - const(1))
              + sq_sum_poly(Mx + const(1), Mx.smul(4)))
        inc = norm - Wn
        # substitute X -> w*g + 2w
        incf = inc.subst("X", Wv * G + Wv.smul(2))
        out[lbl] = incf
    # asserted closed form
    Bc = const(1) + F.smul(7) + G + G * Wv
    C0 = (F.smul(3) + G - F.smul(3).smul(Fraction(1, 2)) * F
          + F * G + G * G.smul(Fraction(1, 2)))
    Cw = C0 + F * G * Wv - G * Wv * Wv - G * G.smul(Fraction(1, 2)) * Wv * Wv
    claim0 = Mx * Mx.smul(Fraction(1, 2)) + Bc * Mx + C0
    claim1 = Mx * Mx.smul(Fraction(1, 2)) + Bc * Mx + Cw
    CHK.expect(out["w=0"].subst("w", const(0))
               == claim0.subst("w", const(0)),
               "X: inc closed form identity (w=0): inc = m^2/2 + "
               "(1+7f+g+gw)m + 3f+g-3f^2/2+fg+g^2/2")
    CHK.expect(out["w>=1"] == claim1,
               "X: inc closed form identity (w>=1): inc = m^2/2 + "
               "(1+7f+g+gw)m + C0+fgw-gw^2-g^2w^2/2")
    note("X", "closed-form identity proved symbolically (Faulhaber "
         "telescope in composite coordinates), both B1 branches")

    # X3: independent numeric validation on a parameter grid
    def sqn(a, b):
        if b < a:
            return Fraction(0)
        def s2n(n):
            return Fraction(n * (n + 1) * (2 * n + 1), 6)
        if a <= 0 <= b:
            return s2n(b) + s2n(-a)
        if a > 0:
            return s2n(b) - s2n(a - 1)
        return s2n(-a) - s2n(-b - 1)

    def rs_state_num(g, w, f, m):
        e = m - 2 - g - w * (g + 2) - f
        assert e % 2 == 0
        e //= 2
        b1 = (-(g + 1), -(g + 1)) if w == 0 else (-(g + 1), -g + w - 1)
        return (b1, (w, w + e + f - 1), (w + e + f + 2, 4 * m - f),
                (4 * m - f + 2, 4 * m + 1))

    def inc_num(g, w, f, m):
        st = rs_state_num(g, w, f, m)
        return (sum(sqn(a, b) for (a, b) in st)
                - (sqn(0, m - 1) + sqn(m + 1, 4 * m)))

    def inc_form_num(g, w, f, m):
        B = 1 + 7 * f + g + g * w
        C0n = (3 * f + g - Fraction(3 * f * f, 2) + f * g
               + Fraction(g * g, 2))
        C = C0n if w == 0 else (C0n + f * g * w - g * w * w
                                - Fraction(g * g * w * w, 2))
        return Fraction(m * m, 2) + B * m + C

    nbad = ntot = 0
    for g in range(1, 7):
        for w in range(0, 4):
            for f in range(1, 4):
                for m in range(3, 45):
                    if (m - 2 - g - w * (g + 2) - f) % 2:
                        continue
                    e = (m - 2 - g - w * (g + 2) - f) // 2
                    if e < -1 or (e == -1 and (w != 0 or f < 2)):
                        continue
                    if e == -1 and w == 0 and f >= 2 and g == 1 \
                            and m != g + f:
                        pass
                    ntot += 1
                    if inc_num(g, w, f, m) != inc_form_num(g, w, f, m):
                        nbad += 1
    CHK.expect(nbad == 0,
               f"X: numeric grid validation {ntot} domain points, "
               f"{nbad} mismatches (independent evaluation)")
    note("X", f"numeric grid: {ntot} points, 0 mismatches")

    # X4: cross-check against the published census inc_form
    dch = json.load(open("oneoff-structure.json"))["chains"]
    groupA = [c for c in dch
              if c["blocks"] == 4
              and tuple(sorted(str(Fraction(x[0]))
                               for x in c["endpoint_forms"]))
              == ("0", "0", "0", "1/2", "1/2", "4", "4", "4")]
    note("X", f"census group A chains: {len(groupA)}")
    for c in groupA:
        if c.get("inc_form") is None:
            note("X", f"chain ms={c['ms'][:3]}...: inc_form unfitted "
                 "(census), computed by closed form instead")
            continue
        # derive (g,w,f) from the first member state
        m0 = c["ms"][0]
        ep = [(Fraction(x[0]), Fraction(x[1])) for x in c["endpoint_forms"]]
        st0 = [tuple(int(e[0] * m0 + e[1]) for e in ep[2 * b:2 * b + 2])
               for b in range(4)]
        g = -st0[0][0] - 1
        w = 0 if st0[0][0] == st0[0][1] else st0[0][1] + g + 1
        f = 4 * m0 + 2 - st0[3][0]
        for m in c["ms"]:
            iv = inc_form_num(g, w, f, m)
            cf = c["inc_form"]
            # census inc_form: [c0, c1, c2] for c0 + c1 m + c2 m^2
            c0, c1, c2 = [Fraction(x) for x in cf]
            Bn = 1 + 7 * f + g + g * w
            Cn = (inc_form_num(g, w, f, 0))
            CHK.expect(Fraction(c2) == Fraction(1, 2)
                       and Fraction(c1) == Bn and Fraction(c0) == Cn,
                       f"X: census inc_form match chain ms={c['ms']}")
            # exact check per m
            CHK.expect(c0 + c1 * m + c2 * m * m == iv,
                       f"X: census inc_form value match m={m}")
    note("X", "census inc_form cross-checked on all fitted chains")
    return inc_form_num


# ----------------------------------------------------------------------
# Part S: symbolic chain verification (subdomain runs).
#
# Composite coordinates for the widen rounds: round index t with
# shift Z = (t-1)(g+1); box 1 <= t <= w, 0 <= Z <= Y-g-1 (contains
# the curve).  Upper-bound substitutions in rs_amin: t := w,
# Z := Y-g-1 (then g, Y, w cancel against m).
# ----------------------------------------------------------------------
TV = P.var("t")
ZV = P.var("Z")


def st_WIDz(t, z):
    """Widen-round entry at (t, Z): B1(t) u {t-1} u walker u top."""
    m = Mv()
    return [(-const(1) - G, -G + t - const(2)),
            (t - const(1), t - const(1)),
            (t + const(1), m - const(3) - G - z),
            (m - const(1) - G - z, m.smul(4))]


def st_WIDkz(t, z, k):
    """Round (t, Z) after k of the g (1,2) steps (bump at t-1-k)."""
    m = Mv()
    return [(-const(1) - G, -G + t - const(2)),
            (t - const(1) - k, t - const(1) - k),
            (t + const(1), m - const(3) - G - z - k),
            (m - const(1) - G - z - k, m.smul(4))]


def st_post_inner(t, z):
    """After the inner (1,2)xg loop of round (t, z): B1 extended,
    walker [t+1, R-g], top [T-g, 4m]."""
    m = Mv()
    return [(-const(1) - G, -G + t - const(1)),
            (t + const(1), m - const(3) - G - z - G),
            (m - const(1) - G - z - G, m.smul(4))]


def st_Dz(k):
    """Descent state after k descents (all widen rounds done):
    B1 u [w, w+k] u [w+2+k, m-3-g-Y-k] u [m-1-g-Y-k, 4m]."""
    m = Mv()
    return [(-const(1) - G, -G + Wv - const(1)),
            (Wv, Wv + k),
            (Wv + const(2) + k, m - const(3) - G - Y - k),
            (m - const(1) - G - Y - k, m.smul(4))]


def st_Fz(k):
    """F-round state after k F rounds (k >= 1), walker alive:
    5 blocks (B1, B2, walker, top, cap); degenerates correctly at
    w = 0 and e in {-1, 0}."""
    m = Mv()
    return [(-const(1) - G, -G + Wv - const(1)),
            (Wv, Wv + E - const(1) + k),
            (Wv + E + const(1) + k, E + F + Wv),
            (E + F + Wv + const(2), m.smul(4) - k),
            (m.smul(4) + const(2) - k, m.smul(4) + const(1))]


def run_prefix_A(desc, nrounds):
    """(0,0) then nrounds x (0,1) uniform loop (nrounds >= 1)."""
    lbl = ("g" if nrounds == G else
           "g-1" if nrounds == G - const(1) else repr(nrounds))
    note("S", f"[{desc}] phase A: (0,0) + (0,1) x {lbl}")
    got = sym_step(st_W(), 0, 0, None, f"{desc} (0,0)")
    CHK.expect(st_eq(got, st_A(const(0))), f"{desc}: W -> A(0)")
    verify_uniform(st_A, nrounds, 0, 1, f"{desc} A-loop")


def run_birth(desc):
    got = sym_step(st_A(G), 1, 1, None, f"{desc} birth (1,1)")
    CHK.expect(st_eq(got, st_birth()), f"{desc}: A(g) -> birth")


def run_widen_inner(desc, t, z):
    """The (1,2)xg inner loop of round (t, z), then nothing else."""
    verify_merge_loop(lambda k: st_WIDkz(t, z, k), G, 1, 2,
                      st_post_inner(t, z),
                      f"{desc} inner (1,2)xg t={t!r} z={z!r}")


def run_widen_full_round(desc, t, z):
    """Full widen round at symbolic (t, z): WID -> inner loop ->
    closing (1,1) -> WID(t+1, z+g+1)."""
    run_widen_inner(desc, t, z)
    got = sym_step(st_post_inner(t, z), 1, 1, None,
                   f"{desc} close (1,1) t={t!r}")
    CHK.expect(st_eq(got, st_WIDz(t + const(1), z + G + const(1))),
               f"{desc}: round t={t!r} stitches WID(t,z)->WID(t+1,z+g+1)")


def run_descent(desc):
    """(2,2)x(e-1) uniform descent loop, N = e-1 >= 1 (e >= 2)."""
    verify_uniform(st_Dz, E - const(1), 2, 2, f"{desc} descent loop")


def run_stitch_F0(desc):
    """F(0) cap empty; F(0) with cap dropped == D(e-1) (f-free)."""
    cap0 = st_Fz(const(0))[4]
    CHK.expect(decide_empty(cap0, None, f"{desc} F(0) cap"),
               f"{desc}: F(0) cap empty (identity)")
    CHK.expect(st_eq(st_Fz(const(0))[:4], st_Dz(E - const(1))),
               f"{desc}: F(0) (cap dropped) == D(e-1)")


def run_F_phase_f1(desc):
    """f = 1 run: the single F step F(0) -> RS (entry doubles as the
    last round; walker and cap die together)."""
    run_stitch_F0(desc)
    got = sym_step(st_Fz(const(0)), 2, 3, None, f"{desc} F(0)->RS (2,3)")
    CHK.expect(st_eq(got, st_RS_wide()), f"{desc}: F(0) -> RS")


def run_F_phase_f2(desc):
    """f >= 2 run: entry F(0) -> F(1) (cap born), body F(k) -> F(k+1)
    for k in [1, f-2], last F(f-1) -> RS (walker dies)."""
    run_stitch_F0(desc)
    got = sym_step(st_Fz(const(0))[:4], 2, 3, None,
                   f"{desc} entry F(0)->F(1) (2,3)")
    CHK.expect(st_eq(got, st_Fz(const(1))), f"{desc}: F(0) -> F(1)")
    verify_merge_loop(lambda u: st_Fz(u + const(1)), F - const(1),
                      2, 3, st_RS_wide(), f"{desc} F loop (N=f-1)")


def run_F1_entry(desc, pre):
    """F1 = (1,2) on a 3-block pre-state [B1, middle, top] (e = 0):
    x = middle.lo, y = top.hi; B2 = {w} born, cap born.  Gives
    st_Fz(1); at f = 1 the walker candidate is empty and the post is
    RS (run split by f)."""
    return sym_step(pre, 1, 2, None, f"{desc} F1 (1,2)")


def run_F_loop_shift(desc, nshift):
    """F loop after F(nshift) (nshift >= 1): Sf(u) = F(u+nshift),
    N = f-nshift >= 1; body k in [nshift, f-2], last k = f-1 -> RS."""
    N = F - const(nshift)
    verify_merge_loop(lambda u: st_Fz(u + const(nshift)), N, 2, 3,
                      st_RS_wide(), f"{desc} F loop (N=f-{nshift})")


def run_e_minus_1_prefix(desc, gfix):
    """e = -1 prefix (w = 0): (0,0), then (0,1)x(g-1) when g >= 2,
    then F'#1 = (0,2) on A(g-1) -> the 4-block post1.  Returns
    post1 (B1 final + cap born)."""
    if gfix:
        note("S", f"[{desc}] phase A: (0,0) only (g = 1)")
        got = sym_step(st_W(), 0, 0, None, f"{desc} (0,0)")
        CHK.expect(st_eq(got, st_A(const(0))), f"{desc}: W -> A(0)")
    else:
        run_prefix_A(desc, G - const(1))
    got = sym_step(st_A(G - const(1)), 0, 2, None, f"{desc} F'#1 (0,2)")
    m = Mv()
    post1 = [(-const(1) - G, -const(1) - G),
             (const(1), m - const(1) - G),
             (m - G + const(1), m.smul(4) - const(1)),
             (m.smul(4) + const(1), m.smul(4) + const(1))]
    CHK.expect(st_eq(got, post1),
               f"{desc}: F'#1 (0,2) -> B1 final + cap born")
    return post1


def part_s():
    # Per run: BOX = lower-bound corner for the free vars, RUN_SUBST =
    # fixed assignments of the run split (constants or affine forms,
    # e.g. Y := g+1 at w = 1), T_HI/Z_HI = widen-round rectangle.
    def set_run(box, subst, t_hi=None, z_hi=None):
        global BOX, RUN_SUBST, T_HI, Z_HI
        BOX = box
        RUN_SUBST = subst
        T_HI = t_hi
        Z_HI = z_hi

    # ---------------- generic e >= 1 ----------------
    # R1: w=0, e=1 (no widen, no descent)
    set_run({"e": 1, "g": 1, "w": 0, "Y": 0, "f": 1},
            {"w": 0, "e": 1, "Y": 0})
    run_prefix_A("R1(w=0,e=1)", G)
    run_birth("R1")
    CHK.expect(st_eq(st_birth(), st_Dz(const(0))),
               "R1: birth == D(0) (descent entry, e-1 = 0 rounds)")
    run_stitch_F0("R1")
    note("S", "R1 (w=0, e=1): prefix chain + F(0) stitch verified")

    # R2: w=0, e>=2 (descent)
    set_run({"e": 2, "g": 1, "w": 0, "Y": 0, "f": 1}, {"w": 0, "Y": 0})
    run_prefix_A("R2(w=0,e>=2)", G)
    run_birth("R2")
    CHK.expect(st_eq(st_birth(), st_Dz(const(0))),
               "R2: birth == D(0)")
    run_descent("R2")
    run_stitch_F0("R2")
    note("S", "R2 (w=0, e>=2): prefix chain + descent + stitch verified")

    # R3: w>=1, e=1 (all w widen rounds full, no descent)
    set_run({"e": 1, "g": 1, "w": 1, "Y": 0, "f": 1}, {"e": 1},
            t_hi=Wv, z_hi=Y - G - const(1))
    run_prefix_A("R3(w>=1,e=1)", G)
    run_birth("R3")
    CHK.expect(st_eq(st_birth(), st_WIDz(const(1), const(0))),
               "R3: birth == WID(1, 0)")
    run_widen_full_round("R3", TV, ZV)
    CHK.expect(st_eq(st_WIDz(Wv + const(1), Y), st_Dz(const(0))),
               "R3: WID(w+1, Y) == D(0) (descent entry, e-1 = 0)")
    run_stitch_F0("R3")
    note("S", "R3 (w>=1, e=1): prefix + widen rounds + stitch verified")

    # R4: w>=1, e>=2 (widen rounds + descent)
    set_run({"e": 2, "g": 1, "w": 1, "Y": 0, "f": 1}, {},
            t_hi=Wv, z_hi=Y - G - const(1))
    run_prefix_A("R4(w>=1,e>=2)", G)
    run_birth("R4")
    CHK.expect(st_eq(st_birth(), st_WIDz(const(1), const(0))),
               "R4: birth == WID(1, 0)")
    run_widen_full_round("R4", TV, ZV)
    CHK.expect(st_eq(st_WIDz(Wv + const(1), Y), st_Dz(const(0))),
               "R4: WID(w+1, Y) == D(0)")
    run_descent("R4")
    run_stitch_F0("R4")
    note("S", "R4 (w>=1, e>=2): full generic chain verified")

    # ---------------- F phase for the e >= 1 classes (f split) ----
    # Box e >= 1, g >= 1, w >= 0, Y >= 0: a sound superset of every
    # R1-R4 chain point (the e = 0 / e = -1 classes enter the F family
    # at F(1) / F(2) and verify their own loops in R5-R12).
    set_run({"e": 1, "g": 1, "w": 0, "Y": 0, "f": 1}, {"f": 1})
    run_F_phase_f1("F1(f=1)")
    note("S", "F1 (f=1): F(0) -> RS single-step phase verified")

    set_run({"e": 1, "g": 1, "w": 0, "Y": 0, "f": 2}, {})
    run_F_phase_f2("F2(f>=2)")
    note("S", "F2 (f>=2): entry + body + last F rounds verified")

    # ---------------- e = 0 ----------------
    # R5: w=0, e=0, f=1: A(g) -> F1=(1,2) -> RS (walker dies at once)
    set_run({"e": 0, "g": 1, "w": 0, "Y": 0, "f": 1},
            {"w": 0, "e": 0, "f": 1, "Y": 0})
    run_prefix_A("R5(w=0,e=0,f=1)", G)
    got = run_F1_entry("R5", st_A(G))
    CHK.expect(st_eq(got, st_RS_wide()),
               "R5: F1 (1,2) on A(g) -> RS (f=1, walker candidate "
               "empty)")
    note("S", "R5 (w=0, e=0, f=1): chain verified")

    # R6: w=0, e=0, f>=2: A(g) -> F1 -> F(1), loop N=f-1
    set_run({"e": 0, "g": 1, "w": 0, "Y": 0, "f": 2},
            {"w": 0, "e": 0, "Y": 0})
    run_prefix_A("R6(w=0,e=0,f>=2)", G)
    got = run_F1_entry("R6", st_A(G))
    CHK.expect(st_eq(got, st_Fz(const(1))),
               "R6: F1 (1,2) on A(g) -> F(1)")
    run_F_loop_shift("R6", 1)
    note("S", "R6 (w=0, e=0, f>=2): chain verified")

    # R7a: w=1, e=0, f=1 (Y := g+1 affine at w=1; partial round only)
    set_run({"e": 0, "g": 1, "w": 1, "Y": 0, "f": 1},
            {"e": 0, "f": 1, "w": 1, "Y": G + const(1)})
    run_prefix_A("R7a(w=1,e=0,f=1)", G)
    run_birth("R7a")
    CHK.expect(st_eq(st_birth(), st_WIDz(Wv, Y - G - const(1))),
               "R7a: birth == WID(w, Y-g-1) (the single, partial round "
               "at t=w=1, z=0)")
    run_widen_inner("R7a", Wv, Y - G - const(1))
    got = run_F1_entry("R7a", st_post_inner(Wv, Y - G - const(1)))
    CHK.expect(st_eq(got, st_RS_wide()),
               "R7a: F1 (1,2) on partial-round post -> RS (f=1)")
    note("S", "R7a (w=1, e=0, f=1): chain verified")

    # R7b: w>=2, e=0, f=1: full rounds t=1..w-1 then partial round
    set_run({"e": 0, "g": 1, "w": 2, "Y": 0, "f": 1}, {"e": 0, "f": 1},
            t_hi=Wv - const(1), z_hi=Y - G.smul(2) - const(2))
    run_prefix_A("R7b(w>=2,e=0,f=1)", G)
    run_birth("R7b")
    CHK.expect(st_eq(st_birth(), st_WIDz(const(1), const(0))),
               "R7b: birth == WID(1, 0)")
    run_widen_full_round("R7b", TV, ZV)
    # the last full round (t = w-1 on-curve: Z = Y-2g-2) exits to the
    # partial-round entry WID(w, Y-g-1)
    _c_t = Wv - const(1)
    _c_z = Y - G.smul(2) - const(2)
    _exit = [(lo.subst("t", _c_t).subst("Z", _c_z),
              hi.subst("t", _c_t).subst("Z", _c_z))
             for (lo, hi) in st_WIDz(TV + const(1), ZV + G + const(1))]
    CHK.expect(st_eq(_exit, st_WIDz(Wv, Y - G - const(1))),
               "R7b: full-round exit at t=w-1 == partial-round entry "
               "WID(w, Y-g-1)")
    run_widen_inner("R7b", Wv, Y - G - const(1))
    got = run_F1_entry("R7b", st_post_inner(Wv, Y - G - const(1)))
    CHK.expect(st_eq(got, st_RS_wide()),
               "R7b: F1 (1,2) on partial-round post -> RS (f=1)")
    note("S", "R7b (w>=2, e=0, f=1): chain verified")

    # R8a: w=1, e=0, f>=2
    set_run({"e": 0, "g": 1, "w": 1, "Y": 0, "f": 2},
            {"e": 0, "w": 1, "Y": G + const(1)})
    run_prefix_A("R8a(w=1,e=0,f>=2)", G)
    run_birth("R8a")
    CHK.expect(st_eq(st_birth(), st_WIDz(Wv, Y - G - const(1))),
               "R8a: birth == WID(w, Y-g-1)")
    run_widen_inner("R8a", Wv, Y - G - const(1))
    got = run_F1_entry("R8a", st_post_inner(Wv, Y - G - const(1)))
    CHK.expect(st_eq(got, st_Fz(const(1))),
               "R8a: F1 (1,2) on partial-round post -> F(1)")
    run_F_loop_shift("R8a", 1)
    note("S", "R8a (w=1, e=0, f>=2): chain verified")

    # R8b: w>=2, e=0, f>=2
    set_run({"e": 0, "g": 1, "w": 2, "Y": 0, "f": 2}, {"e": 0},
            t_hi=Wv - const(1), z_hi=Y - G.smul(2) - const(2))
    run_prefix_A("R8b(w>=2,e=0,f>=2)", G)
    run_birth("R8b")
    CHK.expect(st_eq(st_birth(), st_WIDz(const(1), const(0))),
               "R8b: birth == WID(1, 0)")
    run_widen_full_round("R8b", TV, ZV)
    _c_t = Wv - const(1)
    _c_z = Y - G.smul(2) - const(2)
    _exit = [(lo.subst("t", _c_t).subst("Z", _c_z),
              hi.subst("t", _c_t).subst("Z", _c_z))
             for (lo, hi) in st_WIDz(TV + const(1), ZV + G + const(1))]
    CHK.expect(st_eq(_exit, st_WIDz(Wv, Y - G - const(1))),
               "R8b: full-round exit at t=w-1 == partial-round entry "
               "WID(w, Y-g-1)")
    run_widen_inner("R8b", Wv, Y - G - const(1))
    got = run_F1_entry("R8b", st_post_inner(Wv, Y - G - const(1)))
    CHK.expect(st_eq(got, st_Fz(const(1))),
               "R8b: F1 (1,2) on partial-round post -> F(1)")
    run_F_loop_shift("R8b", 1)
    note("S", "R8b (w>=2, e=0, f>=2): chain verified")

    # ---------------- e = -1 (w = 0, f >= 2) ----------------
    # R9: g=1, f=2: F'#2 -> RS directly
    set_run({"e": -1, "g": 1, "w": 0, "Y": 0, "f": 2},
            {"w": 0, "e": -1, "g": 1, "f": 2, "Y": 0})
    post1 = run_e_minus_1_prefix("R9(w=0,e=-1,g=1,f=2)", True)
    got = sym_step(post1, 1, 2, None, "R9 F'#2 (1,2)")
    CHK.expect(st_eq(got, st_RS_wide()),
               "R9: F'#2 (1,2) -> RS (f=2, walker candidate empty)")
    note("S", "R9 (w=0, e=-1, g=1, f=2): chain verified")

    # R10: g>=2, f=2
    set_run({"e": -1, "g": 2, "w": 0, "Y": 0, "f": 2},
            {"w": 0, "e": -1, "f": 2, "Y": 0})
    post1 = run_e_minus_1_prefix("R10(w=0,e=-1,g>=2,f=2)", False)
    got = sym_step(post1, 1, 2, None, "R10 F'#2 (1,2)")
    CHK.expect(st_eq(got, st_RS_wide()),
               "R10: F'#2 (1,2) -> RS (f=2)")
    note("S", "R10 (w=0, e=-1, g>=2, f=2): chain verified")

    # R11: g=1, f>=3: F'#2 -> F(2), loop N=f-2
    set_run({"e": -1, "g": 1, "w": 0, "Y": 0, "f": 3},
            {"w": 0, "e": -1, "g": 1, "Y": 0})
    post1 = run_e_minus_1_prefix("R11(w=0,e=-1,g=1,f>=3)", True)
    got = sym_step(post1, 1, 2, None, "R11 F'#2 (1,2)")
    CHK.expect(st_eq(got, st_Fz(const(2))),
               "R11: F'#2 (1,2) -> F(2)")
    run_F_loop_shift("R11", 2)
    note("S", "R11 (w=0, e=-1, g=1, f>=3): chain verified")

    # R12: g>=2, f>=3
    set_run({"e": -1, "g": 2, "w": 0, "Y": 0, "f": 3},
            {"w": 0, "e": -1, "Y": 0})
    post1 = run_e_minus_1_prefix("R12(w=0,e=-1,g>=2,f>=3)", False)
    got = sym_step(post1, 1, 2, None, "R12 F'#2 (1,2)")
    CHK.expect(st_eq(got, st_Fz(const(2))),
               "R12: F'#2 (1,2) -> F(2)")
    run_F_loop_shift("R12", 2)
    note("S", "R12 (w=0, e=-1, g>=2, f>=3): chain verified")


# ----------------------------------------------------------------------
# Part B: byte-exact census reproduction (numerical).
# ----------------------------------------------------------------------
def grammar_steps(g, w, f, e):
    """The RS(g,w,f) chain step sequence at depth e (the Part S
    grammar, unfolded).  Indices refer to the current block tuple,
    exactly as in sym_step/sym_apply."""
    steps = [(0, 0)]
    if e == -1:                              # w = 0, f >= 2
        steps += [(0, 1)] * (g - 1)
        steps += [(0, 2), (1, 2)]            # F'#1, F'#2
        steps += [(2, 3)] * (f - 2)
        return steps
    steps += [(0, 1)] * g                    # phase A -> A(g)
    if e == 0 and w == 0:                   # no birth, no widen
        steps += [(1, 2)]                   # F1
        steps += [(2, 3)] * (f - 1)
        return steps
    steps += [(1, 1)]                        # birth
    if e >= 1:
        steps += ([(1, 2)] * g + [(1, 1)]) * w      # w full rounds
        steps += [(2, 2)] * (e - 1)                  # descent
        steps += [(2, 3)] * f                        # F phase
    else:                                   # e = 0, w >= 1
        steps += ([(1, 2)] * g + [(1, 1)]) * (w - 1)  # full rounds
        steps += [(1, 2)] * g                        # partial round
        steps += [(1, 2)]                           # F1
        steps += [(2, 3)] * (f - 1)
    return steps


def inc_closed(m, g, w, f):
    """Part X closed form: inc = m^2/2 + (1+7f+g+gw)m + C,
    C(w=0) = 3f+g-3f^2/2+fg+g^2/2,
    C(w>=1) = C(w=0) + fgw - gw^2 - g^2w^2/2."""
    B = 1 + 7 * f + g + g * w
    C0 = (Fraction(3 * f + g) - Fraction(3, 2) * f * f
          + f * g + Fraction(g * g, 2))
    C = C0 + (f * g * w - g * w * w - Fraction(g * g * w * w, 2)
              if w >= 1 else 0)
    return Fraction(m * m, 2) + B * m + C


def part_b():
    """For each of the 46 group-A census states: derive (g,w,f) from
    B1/B4, unfold the grammar, execute it with the census's own
    sym_apply, and require byte-exact agreement with the census
    state, the canon path, and the inc closed form."""
    sys.path.insert(0, ".")
    from q20_extract import sym_apply, W_blocks
    census = json.load(open("nov-canon.json"))
    n_states = 0
    chain_params = []
    for ci, ch in enumerate(census["A"]):
        params = set()
        for mm in ch["members"]:
            m = mm["m"]
            state = mm["state"]
            b1lo, b1hi = state[0]
            g = -1 - b1lo
            w = b1hi + g + 1
            f = 4 * m + 2 - state[-1][0]
            Y = w * (g + 1)
            num = m - 2 - g - f - w - Y
            CHK.expect(num % 2 == 0,
                       f"B chain{ci} m={m}: e integral "
                       f"(g,w,f)=({g},{w},{f})")
            e = num // 2
            CHK.expect(e >= -1, f"B chain{ci} m={m}: e >= -1 (e={e})")
            if e == -1:
                CHK.expect(w == 0 and f >= 2,
                           f"B chain{ci} m={m}: e=-1 guard (w=0, f>=2)")
            params.add((g, w, f))
            # grammar execution
            st = W_blocks(m)
            for (i, j) in grammar_steps(g, w, f, e):
                nxt = sym_apply(st, i, j)
                CHK.expect(nxt is not None,
                           f"B chain{ci} m={m}: grammar step {(i, j)} "
                           f"legal")
                st = nxt
            CHK.expect([list(b) for b in st] == state,
                       f"B chain{ci} m={m}: grammar reproduces the "
                       f"census state byte-exact")
            # canon path execution (census BFS parent tree)
            st2 = W_blocks(m)
            for (i, j) in mm["canon"]:
                nxt = sym_apply(st2, i, j)
                CHK.expect(nxt is not None,
                           f"B chain{ci} m={m}: canon step {(i, j)} "
                           f"legal")
                st2 = nxt
            CHK.expect(st2 == st,
                       f"B chain{ci} m={m}: canon path reaches the same "
                       f"state")
            # inc closed form vs census
            CHK.expect(inc_closed(m, g, w, f) == mm["inc"],
                       f"B chain{ci} m={m}: inc closed form == census "
                       f"inc")
            n_states += 1
        CHK.expect(len(params) == 1,
                   f"B chain{ci}: (g,w,f) constant across members")
        chain_params.append(params.pop())
    CHK.expect(n_states == 46, "B: all 46 group-A states reproduced")
    note("B", f"Part B: {n_states} states byte-exact; chains (g,w,f) "
         f"= {sorted(chain_params)}")
    return sorted(chain_params)


# ----------------------------------------------------------------------
# Part E: visibility accounting + biconditional RS slice of the
# census BFS (inc <= 20m cap).
# ----------------------------------------------------------------------
def rs_params_of(st, m):
    """If the 4-block state st is an RS final at m, return
    (g,w,f,e); else None.  Purely structural (no reachability)."""
    if len(st) != 4:
        return None
    (b1lo, b1hi), (b2lo, b2hi), (b3lo, b3hi), (b4lo, b4hi) = st
    if b4hi != 4 * m + 1:
        return None
    g = -1 - b1lo
    w = b1hi + g + 1
    f = 4 * m + 2 - b4lo
    if g < 1 or w < 0 or f < 1:
        return None
    Y = w * (g + 1)
    num = m - 2 - g - f - w - Y
    if num % 2:
        return None
    e = num // 2
    if e < -1 or (e == -1 and not (w == 0 and f >= 2)):
        return None
    exp = ((-1 - g, -g + w - 1), (w, w + e + f - 1),
           (w + e + f + 2, 4 * m - f), (4 * m - f + 2, 4 * m + 1))
    return (g, w, f, e) if tuple(st) == exp else None


def part_e(chain_params):
    """(1) The census window is contiguous; for each of the eight
    census group-A chains the inc <= 20m visible-m set equals the
    census ms exactly.  (2) A complete (g,w,f) scan (every parameter
    with m(e_min) inside the window) predicts the full RS slice.
    (3) BICONDITIONAL against the published census BFS at every m in
    the window: every predicted RS state is reachable with inc equal
    to the closed form, and every BFS state that structurally solves
    the RS parametrization is among the predictions."""
    sys.path.insert(0, ".")
    from q20_extract import bfs
    census = json.load(open("nov-canon.json"))
    window = sorted({mm["m"] for grp in census.values()
                     for ch in grp for mm in ch["members"]})
    lo, hi = window[0], window[-1]
    CHK.expect(window == list(range(lo, hi + 1)),
               f"E: census window contiguous [{lo}, {hi}]")
    census_ms = {}
    for ch in census["A"]:
        mm0 = ch["members"][0]
        m = mm0["m"]
        st = mm0["state"]
        g = -1 - st[0][0]
        w = st[0][1] + g + 1
        f = 4 * m + 2 - st[-1][0]
        census_ms[(g, w, f)] = ch["ms"]

    def visible_ms(g, w, f):
        Y = w * (g + 1)
        out = []
        for m in range(lo, hi + 1):
            num = m - 2 - g - f - w - Y
            if num % 2:
                continue
            e = num // 2
            if e < -1 or (e == -1 and not (w == 0 and f >= 2)):
                continue
            if inc_closed(m, g, w, f) <= 20 * m:
                out.append(m)
        return out

    # (1) per census chain: visibility == census ms
    for (g, w, f) in chain_params:
        vis = visible_ms(g, w, f)
        CHK.expect(vis == census_ms[(g, w, f)],
                   f"E chain (g,w,f)=({g},{w},{f}): visible ms {vis} "
                   f"== census ms {census_ms[(g, w, f)]}")

    # (2) complete scan: every (g,w,f) with m(e_min) <= hi
    scan = {}
    for f in range(1, hi + 1):
        for g in range(1, hi + 1):
            for w in range(0, hi):
                Y = w * (g + 1)
                m_min = (g + f + w + Y if (w == 0 and f >= 2)
                         else 2 + g + f + w + Y)
                if m_min > hi:
                    continue
                vis = visible_ms(g, w, f)
                if vis:
                    scan[(g, w, f)] = vis
    census_set = set(chain_params)
    extras = sorted(set(scan) - census_set)
    CHK.expect(census_set <= set(scan),
               "E scan: all census chains rediscovered by the scan")
    note("E", f"Part E scan: {len(scan)} RS chains visible in "
         f"[{lo},{hi}]: census eight + {extras}")

    # (3) biconditional vs the published census BFS, every m
    pred = {}          # m -> {(g,w,f,e): state}
    for (g, w, f), vis in scan.items():
        Y = w * (g + 1)
        for m in vis:
            e = (m - 2 - g - f - w - Y) // 2
            st = ((-1 - g, -g + w - 1), (w, w + e + f - 1),
                  (w + e + f + 2, 4 * m - f),
                  (4 * m - f + 2, 4 * m + 1))
            pred.setdefault(m, {})[(g, w, f, e)] = st
    n_pred = sum(len(v) for v in pred.values())
    for m in range(lo, hi + 1):
        seen, parent = bfs(m, 20 * m)[:2]
        # (3a) every predicted state reachable, inc == closed form
        for (g, w, f, e), st in pred.get(m, {}).items():
            CHK.expect(st in seen,
                       f"E m={m}: predicted RS state {st} "
                       f"(g,w,f,e)={(g, w, f, e)} reachable")
            CHK.expect(seen[st] == inc_closed(m, g, w, f),
                       f"E m={m}: BFS inc == closed form for {st}")
        # (3b) every RS-shaped BFS state is predicted
        for st in seen:
            p = rs_params_of(st, m)
            if p is None:
                continue
            CHK.expect(st in pred.get(m, {}).values(),
                       f"E m={m}: BFS RS-shaped state {st} "
                       f"(params {p}) is predicted by the scan")
    note("E", f"Part E biconditional: {n_pred} predicted RS states "
         f"all reachable with matching inc, and no unpredicted "
         f"RS-shaped BFS state, at every m in [{lo},{hi}]")


# ----------------------------------------------------------------------
# main
# ----------------------------------------------------------------------
def main():
    part_x()
    part_s()
    chain_params = part_b()
    part_e(chain_params)
    print(f"RS_FAMILY_OK  checks={CHK.n}")
    print(json.dumps({k: len(v) for k, v in LOG.items()}))
    with open("rs-family-log.json", "w") as fh:
        json.dump({"checks": CHK.n, "parts": LOG,
                   "log": CHK.log}, fh, indent=1)


if __name__ == "__main__":
    main()
