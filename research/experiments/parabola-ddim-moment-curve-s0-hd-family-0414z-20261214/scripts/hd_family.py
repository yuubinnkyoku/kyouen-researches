#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem HD, family kit (symbolic proof + finite accounting).

New two-parameter family HD(a,k), generalizing the census chains
11 and 12 (the two slope-(-1/2) B1-drift one-off chains, which
cross XR at single points):

    HD(a, k)(m) = {-(a+1)} u {2-k} u [3, 4m-1] u {4m+1},
    domain a >= k-1, k >= 2, relation m = a + k + 1,
    grammar (uniform template):
        (0,0), (0,1)^a, [(1,1) iff k >= 3], (1,2)^(k-2)
        (k = 2: the single (1,2) both creates the walker {0}
        from the singleton block [1,1] and splits the B3 max).

inc closed form (exact norm identity, Part X):
    inc = m^2 + 8m + (a+1)^2 + (k-2)^2 - 4.

Overlap: HD(a, 3) = XR(a, 0) for every a >= 2 (the whole r=0
subfamily of Theorem XR, K2306).  Census chains: 11 = the even
diagonal a = m/2 - 1 (k = m/2 + 1... i.e. (a,k) = (1,2),(2,3),
(3,4) at m = 4,6,8), 12 = the odd diagonal (a,k) = (2,2),(3,3),
(4,4) at m = 5,7,9).

Parts:
  S  Universal symbolic sufficiency proof.  Every state form
     along the grammar is AFFINE in (a, k, u) (u = round index)
     after substituting m = a+k+1, so every legality / merge /
     non-merge / emptiness decision is proved by an exact affine
     comparison.  Prover soundness (_min_sub): EXACT sequential
     minimization, one variable at a time (u, then a, then k):
       - u: min at ulo if the u-coefficient is positive, at uhi
         if negative (affine bounds substituted exactly);
       - a: positive coefficient -> min at the exact coupling
         bound a = k-1 (shared prefix) / a = K+3 (k>=4 branch,
         after k := K+4) / a = 1 (k=2 branch); negative ->
         unbounded below -> None (loud FAIL);
       - k (or K): positive -> min at the branch minimum;
         negative -> None.
     Case splits: k = 2 / k = 3 / k >= 4 (the (1,1) remainder
     emptiness flips at k = 3: block [1, k-1] is a pair at k=3;
     at k = 2 it is a singleton and (1,1) is illegal).  In the
     k >= 4 branch the generic round loop runs t in [1, K+1]
     INCLUDING the singleton-middle round t = K+1 (the step
     handles the singleton block exactly), so no further split;
     the exit state has an empty middle block, dropped before
     the final round.
  X  inc closed form: coefficient-exact bivariate polynomial
     identity in (a, k) (Faulhaber), plus numeric grid replay.
  B  Census reconciliation (nov-chains.json): chains 11 and 12
     all 6 members byte-exact with inc match; TWO overlap lines:
     HD(a,3) == XR(a,0) (the whole r=0 subfamily of XR) and
     HD(a,2) == RS(a,0,1) (the e=0/w=0/f=1 degenerate line of
     RS -- the k=2 subfamily is not new); genuinely new states
     are k >= 4 (B2 = {2-k} <= -2); visibility accounting of
     all 10 reachable window HD states against the 25 published
     chains (all in chains; none singleton).
  E  Window accounting m in [3, 22], BFS cap 20m: 100 predicted
     HD states; the reachable ones are EXACTLY the 10
     ellipse-visible ones; no reachable state solves the HD form
     with a violated relation; none outside the prediction list.
  E2 Census visibility = the inc sublevel set, EXACTLY (the
     K2306 Addendum-10 argument): the bfs caps the cumulative
     PATH INC, inc is path-independent, so visible iff
     inc <= 20m iff the ellipse a^2+ak+k^2-4a-7k <= 5
     (inc - 20m = 2*(a^2+ak+k^2-4a-7k-5), coefficient-exact).
     Pointwise equivalence on all 100 window predictions.
  C  Concrete box replay a in [k-1, 60] x k in [2, 20] plus far
     spots, byte-exact, path inc == norm identity == closed form.

Epistemic status: sufficiency PROVED (symbolic, exact domains);
inc PROVED (polynomial identity); visibility region PROVED (the
ellipse); the necessity direction (every reachable HD-shape
state satisfies the relation) is window-computed only (Part E).

Output: HD_FAMILY_OK on success; hd-family-log.json (all Part S
proof decisions logged individually; routine checks counted and
summarized; byte-identical across runs).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

LOG = []
CHECKS = [0]


def ok(cond, msg, log=True):
    CHECKS[0] += 1
    if log:
        LOG.append(msg)
    if not cond:
        LOG.append("FAIL: " + msg)
        raise AssertionError(msg)


# ----------------------------------------------------------------------
# Part S: affine forms over variables (a, k, u).
# ----------------------------------------------------------------------

class Aff:
    __slots__ = ("A", "K", "U", "C")

    def __init__(self, A=0, K=0, U=0, C=0):
        self.A, self.K, self.U, self.C = (
            Fraction(A), Fraction(K), Fraction(U), Fraction(C))

    def __add__(self, o):
        o = aff(o)
        return Aff(self.A + o.A, self.K + o.K, self.U + o.U,
                   self.C + o.C)

    __radd__ = __add__

    def __sub__(self, o):
        o = aff(o)
        return Aff(self.A - o.A, self.K - o.K, self.U - o.U,
                   self.C - o.C)

    def __rsub__(self, o):
        return aff(o) - self

    def __neg__(self):
        return Aff(-self.A, -self.K, -self.U, -self.C)

    def __mul__(self, k):
        k = Fraction(k)
        return Aff(k * self.A, k * self.K, k * self.U, k * self.C)

    __rmul__ = __mul__

    def __eq__(self, o):
        o = aff(o)
        return (self.A == o.A and self.K == o.K and self.U == o.U
                and self.C == o.C)

    def __hash__(self):
        return hash((self.A, self.K, self.U, self.C))

    def __repr__(self):
        return f"Aff({self.A}a+{self.K}k+{self.U}u+{self.C})"


def aff(x):
    return x if isinstance(x, Aff) else Aff(C=x)


def subst_u(f, expr):
    """Replace u by the affine expression expr (u-free)."""
    expr = aff(expr)
    ok(expr.U == 0, "u-substitution must be u-free")
    return Aff(f.A + expr.A * f.U, f.K + expr.K * f.U, 0,
               f.C + expr.C * f.U)


def _min_sub(f, ulo, uhi, amin, kmin):
    """Exact infimum of f on a >= amin, k >= kmin, u in [ulo, uhi]
    (amin affine in k, u-free; all bounds exact), or None."""
    f = aff(f)
    ulo = aff(ulo)
    uhi = aff(uhi)
    amin = aff(amin)
    kmin = aff(kmin)
    ok(ulo.U == 0 and uhi.U == 0, "u-bounds must be u-free")
    ok(amin.U == 0 and amin.A == 0, "a-min must be a-free, u-free")
    ok(kmin.U == 0 and kmin.A == 0 and kmin.K == 0,
       "k-min must be a constant")
    if f.U > 0:
        f = subst_u(f, ulo)
    elif f.U < 0:
        f = subst_u(f, uhi)
    if f.A > 0:
        # min over a >= amin at a = amin (exact, increasing in a)
        f = Aff(0, f.K + f.A * amin.K, f.U,
                f.C + f.A * amin.C)
    elif f.A < 0:
        return None
    if f.K > 0:
        f = Aff(f.A, 0, f.U, f.C + f.K * kmin.C)
    elif f.K < 0:
        return None
    return f.C


def prove_pos(f, ulo=0, uhi=None, amin=None, kmin=0, what=""):
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi, amin, kmin)
    ok(v is not None and v > 0,
       f"prove_pos FAILED {what}: {f} -> {v}")


def prove_nonneg(f, ulo=0, uhi=None, amin=None, kmin=0, what=""):
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi, amin, kmin)
    ok(v is not None and v >= 0,
       f"prove_nonneg FAILED {what}: {f} -> {v}")


def prove_eq(f, g, what=""):
    ok(aff(f) == aff(g), f"prove_eq FAILED {what}: {f} vs {g}")


def blk(lo, hi):
    return (aff(lo), aff(hi))


def check_sorted(st, ulo, uhi, amin, kmin, ctx):
    for (lo, hi) in st:
        prove_nonneg(hi - lo, ulo, uhi, amin, kmin,
                     f"{ctx} nonempty")
    for i in range(len(st) - 1):
        prove_nonneg(st[i + 1][0] - st[i][1] - 1, ulo, uhi,
                     amin, kmin, f"{ctx} gap after block {i}")


def classify(p, lo, hi, ulo, uhi, amin, kmin):
    p, lo, hi = aff(p), aff(lo), aff(hi)
    v = _min_sub(lo - 2 - p, ulo, uhi, amin, kmin)
    if v is not None and v >= 0:
        return "below"
    v = _min_sub(p - hi - 2, ulo, uhi, amin, kmin)
    if v is not None and v >= 0:
        return "above"
    if p == lo - 1:
        return "merge-lo"
    if p == hi + 1:
        return "merge-hi"
    return None


def step(st, i, j, ulo, uhi, amin, kmin, ctx):
    """One symbolic sym_apply step (i, j), decisions proved."""
    st = list(st)
    x, e = st[i][0], st[i][1]
    y, s = st[j][1], st[j][0]
    prove_pos(y - x, ulo, uhi, amin, kmin,
              f"{ctx} legality y-x>=1")
    prove_pos(y + 2 - x, ulo, uhi, amin, kmin,
              f"{ctx} no add-add collision")
    out = []
    singles = []
    if i == j:
        if aff(e) == aff(x) + 1:
            rem = None
        else:
            prove_pos(e - x - 1, ulo, uhi, amin, kmin,
                      f"{ctx} rem nonempty")
            rem = [x + 1, e - 1]
        for k in range(len(st)):
            if k == i:
                out.append([x - 1, x - 1])
                singles.append((len(out) - 1, x - 1))
                if rem is not None:
                    out.append(rem)
                out.append([e + 1, e + 1])
                singles.append((len(out) - 1, e + 1))
            else:
                out.append([st[k][0], st[k][1]])
    else:
        if aff(e) == aff(x):
            rem_i = None
        else:
            prove_pos(e - x, ulo, uhi, amin, kmin,
                      f"{ctx} rem_i nonempty")
            rem_i = [x + 1, e]
        if aff(y) == aff(s):
            rem_j = None
        else:
            prove_pos(y - s, ulo, uhi, amin, kmin,
                      f"{ctx} rem_j nonempty")
            rem_j = [s, y - 1]
        for k in range(len(st)):
            if k == i:
                out.append([x - 1, x - 1])
                singles.append((len(out) - 1, x - 1))
                if rem_i is not None:
                    out.append(rem_i)
            elif k == j:
                if rem_j is not None:
                    out.append(rem_j)
                out.append([y + 1, y + 1])
                singles.append((len(out) - 1, y + 1))
            else:
                out.append([st[k][0], st[k][1]])
    for (slot, p) in singles:
        _place_single(out, slot, p, ulo, uhi, amin, kmin, ctx)
    res = [blk(b[0], b[1]) for b in out if b is not None]
    check_sorted(res, ulo, uhi, amin, kmin, ctx)
    return res


def _place_single(out, slot, p, ulo, uhi, amin, kmin, ctx):
    rels = []
    for k in range(len(out)):
        if k == slot or out[k] is None:
            continue
        rels.append((k, classify(p, out[k][0], out[k][1],
                                 ulo, uhi, amin, kmin)))
    merges = [(k, r) for (k, r) in rels
              if r in ("merge-lo", "merge-hi")]
    ok(len(merges) <= 1,
       f"{ctx}: new single {p} adjacent to {len(merges)} blocks")
    if merges:
        k, r = merges[0]
        b = out[k]
        if r == "merge-lo":
            out[k] = [b[0] - 1, b[1]]
        else:
            out[k] = [b[0], b[1] + 1]
        out[slot] = None
        return
    for (k, r) in rels:
        want = "above" if k < slot else "below"
        ok(r == want,
           f"{ctx}: new single {p} vs block {k}: {r}, want {want}")


A = Aff(A=1)
K = Aff(K=1)
U = Aff(U=1)


def subst_k(st, expr):
    """Replace k by the affine expr (k-free).  k := K+4 is the
    reparametrization (K >= 0 keeps the prover minimum exact)."""
    expr = aff(expr)
    ok(expr.U == 0 and expr.K == 0, "k-expr must be k-free, u-free")

    def fn(f):
        return Aff(f.A + f.K * expr.A, 0, f.U, f.C + f.K * expr.C)

    return [blk(fn(lo), fn(hi)) for (lo, hi) in st]


def subst_k_reparam(st, shift):
    """Reparametrize k := K + shift (K >= 0): old k-coefficients
    carry over to K unchanged (coefficient 1); constants shift
    by shift * k-coeff.  (subst_k is for constant substitutions
    only; it asserts this.)"""
    def fn(f):
        return Aff(f.A, f.K, f.U, f.C + shift * f.K)
    return [blk(fn(lo), fn(hi)) for (lo, hi) in st]


def subst_u_state(st, expr):
    return [blk(subst_u(lo, expr), subst_u(hi, expr))
            for (lo, hi) in st]


def prove_eq_state(x, y, what):
    ok(len(x) == len(y), f"{what}: block count {len(x)} vs {len(y)}")
    for k, (bx, by) in enumerate(zip(x, y)):
        prove_eq(bx[0], by[0], f"{what} block {k} lo")
        prove_eq(bx[1], by[1], f"{what} block {k} hi")


def HD_form(m):
    """Uniform final form HD(a, k) at board size m (Aff)."""
    return [blk(-(A + 1), -(A + 1)), blk(2 - K, 2 - K),
            blk(3, 4 * m - 1), blk(4 * m + 1, 4 * m + 1)]


def run_symbolic():
    m = A + K + 1
    tag = "S"
    SH = dict(amin=K - 1, kmin=2)   # shared prefix domain

    # ---- P0: seed (0,0);  S1(u) = {-(u+1)},[1,m-2-u],[m-u,4m]
    def S1(u, mm):
        return [blk(-(u + 1), -(u + 1)), blk(1, mm - 2 - u),
                blk(mm - u, 4 * mm)]

    W = [blk(0, m - 1), blk(m + 1, 4 * m)]
    check_sorted(W, 0, 0, SH["amin"], SH["kmin"], f"{tag} W entry")
    st = step(W, 0, 0, 0, 0, SH["amin"], SH["kmin"], f"{tag} P0")
    prove_eq_state(st, S1(aff(0), m), f"{tag} P0 form")

    # ---- P1: prefix (0,1)^a, generic u in [0, a-1]
    st2 = step(S1(U, m), 0, 1, 0, A - 1, SH["amin"], SH["kmin"],
               f"{tag} P1 generic")
    prove_eq_state(st2, S1(U + 1, m), f"{tag} P1 preserves form")
    st = S1(A, m)
    check_sorted(st, A, A, SH["amin"], SH["kmin"], f"{tag} P1 exit")
    # P1 exit form: {-(a+1)}, [1, k-1], [k+1, 4m]
    prove_eq_state(st, [blk(-(A + 1), -(A + 1)), blk(1, K - 1),
                        blk(K + 1, 4 * m)], f"{tag} P1 exit form")

    # ---- branch k = 2: block1 = [1,1] singleton, single (1,2)
    st2 = subst_k(st, 2)
    m2 = A + 3
    d2 = dict(amin=1, kmin=0)
    st2 = step(st2, 1, 2, A, A, d2["amin"], d2["kmin"],
               f"{tag} k=2 final")
    FIN2 = [blk(-(A + 1), -(A + 1)), blk(0, 0),
            blk(3, 4 * m2 - 1), blk(4 * m2 + 1, 4 * m2 + 1)]
    prove_eq_state(st2, FIN2, f"{tag} k=2 final form")
    prove_eq_state(FIN2, subst_k(HD_form(m), 2),
                   f"{tag} k=2 final == uniform HD(a,2)")
    print("HD_SYMBOLIC branch k=2 proved")

    # ---- branch k = 3: (1,1) splits the pair [1,2], no rounds
    st3 = subst_k(st, 3)
    m3 = A + 4
    d3 = dict(amin=2, kmin=0)
    st3 = step(st3, 1, 1, A, A, d3["amin"], d3["kmin"],
               f"{tag} k=3 P2")
    S2_3 = [blk(-(A + 1), -(A + 1)), blk(0, 0),
            blk(3, 4 * m3)]
    prove_eq_state(st3, S2_3, f"{tag} k=3 P2 form")
    st3 = step(st3, 1, 2, A, A, d3["amin"], d3["kmin"],
               f"{tag} k=3 final")
    FIN3 = [blk(-(A + 1), -(A + 1)), blk(-1, -1),
            blk(3, 4 * m3 - 1), blk(4 * m3 + 1, 4 * m3 + 1)]
    prove_eq_state(st3, FIN3, f"{tag} k=3 final form")
    prove_eq_state(FIN3, subst_k(HD_form(m), 3),
                   f"{tag} k=3 final == uniform HD(a,3)")
    print("HD_SYMBOLIC branch k=3 proved")

    # ---- branch k >= 4: reparametrize k := K+4 (K >= 0)
    st4 = subst_k_reparam(st, 4)
    m4 = A + K + 5
    d4 = dict(amin=K + 3, kmin=0)
    st4 = step(st4, 1, 1, A, A, d4["amin"], d4["kmin"],
               f"{tag} k>=4 P2")
    S2_4 = [blk(-(A + 1), -(A + 1)), blk(0, 0),
            blk(2, K + 2), blk(K + 4, 4 * m4)]
    prove_eq_state(st4, S2_4, f"{tag} k>=4 P2 form")

    # ---- rounds (1,2)^(k-2): generic t in [1, K] (vacuous at
    #      K = 0), then the singleton-middle round t = K+1
    #      (block2 = [2,2]: rem empty EXACTLY, y == s), then the
    #      final round.
    def R(t):
        return [blk(-(A + 1), -(A + 1)), blk(-(t - 1), -(t - 1)),
                blk(2, K + 3 - t), blk(K + 5 - t, 4 * m4)]

    prove_eq_state(S2_4, R(aff(1)), f"{tag} R entry")
    st2_ = step(R(U), 1, 2, 1, K, d4["amin"], d4["kmin"],
                f"{tag} R generic")
    prove_eq_state(st2_, R(U + 1), f"{tag} R preserves form")
    # singleton-middle round t = K+1: state R(K+1), block2 = [2,2]
    st3_ = step(R(K + 1), 1, 2, 0, 0, d4["amin"], d4["kmin"],
                f"{tag} R singleton-middle")
    EXIT = [blk(-(A + 1), -(A + 1)), blk(-(K + 1), -(K + 1)),
            blk(3, 4 * m4)]
    prove_eq_state(st3_, EXIT, f"{tag} R exit form")
    stf = step(EXIT, 1, 2, K + 2, K + 2, d4["amin"], d4["kmin"],
               f"{tag} R final")
    FIN4 = [blk(-(A + 1), -(A + 1)), blk(-(K + 2), -(K + 2)),
            blk(3, 4 * m4 - 1), blk(4 * m4 + 1, 4 * m4 + 1)]
    prove_eq_state(stf, FIN4, f"{tag} k>=4 final form")
    prove_eq_state(FIN4, subst_k_reparam(HD_form(m), 4),
                   f"{tag} k>=4 final == uniform HD(a,k)")
    print("HD_SYMBOLIC branch k>=4 proved")


# ----------------------------------------------------------------------
# Part X: inc closed form as an exact polynomial identity.
# ----------------------------------------------------------------------

class Poly:
    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def var(which):
        return Poly({(1, 0): Fraction(1)} if which == "a"
                   else {(0, 1): Fraction(1)})

    @staticmethod
    def const(k):
        return Poly({(0, 0): Fraction(k)}) if k else Poly()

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

    def __mul__(self, o):
        o = poly(o)
        d = {}
        for (i1, j1), v1 in self.d.items():
            for (i2, j2), v2 in o.d.items():
                k = (i1 + i2, j1 + j2)
                d[k] = d.get(k, Fraction(0)) + v1 * v2
        return Poly(d)

    __rmul__ = __mul__

    def __pow__(self, k):
        r = Poly.const(1)
        for _ in range(k):
            r = r * self
        return r

    def __eq__(self, o):
        return self.d == poly(o).d


def poly(x):
    if isinstance(x, Poly):
        return x
    return Poly.const(x)


def affine2(ca, ck, cc):
    return (Poly.var("a") * ca + Poly.var("k") * ck + poly(cc))


def F2(n):
    return (n ** 3) * Fraction(1, 3) + (n ** 2) * Fraction(1, 2) \
        + n * Fraction(1, 6)


def inc_poly():
    """inc = sum(HD) - sum(W(m)) as a Poly in (a, k)."""
    a = Poly.var("a")
    k = Poly.var("k")
    m = affine2(1, 1, 1)
    # sum(W(m)) = F2(4m) - m^2
    # sum(HD) = (a+1)^2 + (k-2)^2 + [F2(4m-1) - F2(2)] + (4m+1)^2
    return ((a + 1) ** 2
            + (k - 2) ** 2
            + (F2(4 * m - 1) - F2(poly(2)))
            + (4 * m + 1) ** 2
            - (F2(4 * m) - m ** 2))


def run_inc():
    a = Poly.var("a")
    k = Poly.var("k")
    m = affine2(1, 1, 1)
    got = inc_poly()
    want = m ** 2 + 8 * m + (a + 1) ** 2 + (k - 2) ** 2 - 4
    ok(got == want, "X: inc polynomial identity FAILED")
    LOG.append("X: inc = m^2 + 8m + (a+1)^2 + (k-2)^2 - 4 "
               "(coefficient-exact)")
    print("HD_INC polynomial identity proved")


def inc_closed(a, k, m):
    return m * m + 8 * m + (a + 1) ** 2 + (k - 2) ** 2 - 4


# ----------------------------------------------------------------------
# Concrete helpers (published q20_extract).
# ----------------------------------------------------------------------

def hd_state(a, k, m):
    return ((-(a + 1), -(a + 1)), (2 - k, 2 - k), (3, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def xr_state(p, r, m):
    return ((-(p + 1), -(p + 1)), (-1, r - 1), (r + 3, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def grammar(a, k):
    g = [(0, 0)] + [(0, 1)] * a
    if k >= 3:
        g.append((1, 1))
    g += [(1, 2)] * (k - 2 if k >= 3 else 1)
    return g


def ssum(st):
    return sum(b * b for (lo, hi) in st for b in range(lo, hi + 1))


def replay(a, k):
    from q20_extract import W_blocks, sym_apply
    m = a + k + 1
    st = W_blocks(m)
    inc = 0
    for (i, j) in grammar(a, k):
        x, y = st[i][0], st[j][1]
        inc += 2 * (y - x) + 2
        st = sym_apply(st, i, j)
        ok(st is not None,
           f"replay ({a},{k}): sym_apply returned None", log=False)
    norm = ssum(st) - ssum(W_blocks(m))
    ok(inc == norm, f"replay ({a},{k}): path inc {inc} != norm "
       f"{norm}", log=False)
    return tuple(st), inc, norm


# ----------------------------------------------------------------------
# Part B: census reconciliation.
# ----------------------------------------------------------------------

def rs_state(g, w, f, m):
    """RS(g,w,f)(m) at the e=0 degenerate point (published form).
    e = (m-2-g-w(g+2)-f)/2; here only the w=0, f=1 line is used,
    where e = (m-3-g)/2 = 0 exactly on the relation m = g+3."""
    e = (m - 2 - g - w * (g + 2) - f)
    ok(e % 2 == 0, f"rs_state: e parity at ({g},{w},{f},{m})",
       log=False)
    e = e // 2
    ok(w == 0 and f == 1 and e == 0,
       f"rs_state: not the e=0/w=0/f=1 line", log=False)
    return ((-(g + 1), -(g + 1)), (w, w + e + f - 1),
            (w + e + f + 2, 4 * m - f), (4 * m - f + 2, 4 * m + 1))


def run_census():
    chains = json.load(open("nov-chains.json"))
    ok(chains[11]["ms"] == [4, 6, 8], "B: chain 11 ms")
    ok(chains[12]["ms"] == [5, 7, 9], "B: chain 12 ms")
    for (idx, pts) in [(11, [(1, 2), (2, 3), (3, 4)]),
                       (12, [(2, 2), (3, 3), (4, 4)])]:
        for (a, k) in pts:
            m = a + k + 1
            got = tuple(tuple(b) for b in chains[idx]
                       ["states"][str(m)])
            want = hd_state(a, k, m)
            ok(got == want,
               f"B: chain {idx} m={m}: {got} vs HD({a},{k}) {want}")
            _, inc, _ = replay(a, k)
            ok(inc == inc_closed(a, k, m),
               f"B: chain {idx} m={m} inc {inc} vs closed",
               log=False)
            LOG.append(f"B: chain {idx} m={m} = HD({a},{k}) "
                       f"byte-exact, inc={inc}")
    # overlap line 1: HD(a,3) == XR(a,0) for a >= 2 (the whole
    # r=0 subfamily of Theorem XR, K2306)
    for a in (2, 3, 4, 5, 10, 40):
        m = a + 4
        ok(hd_state(a, 3, m) == xr_state(a, 0, m),
           f"B: overlap HD({a},3) != XR({a},0)")
    LOG.append("B: overlap line HD(a,3) == XR(a,0) byte-exact "
               "(a in {2,3,4,5,10,40}); the whole XR r=0 "
               "subfamily lies in HD")
    # overlap line 2: HD(a,2) == RS(a,0,1) for a >= 1 (the
    # e=0, w=0, f=1 degenerate line of Theorem RS, K2304)
    for a in (1, 2, 3, 4, 5, 10, 40):
        m = a + 3
        ok(hd_state(a, 2, m) == rs_state(a, 0, 1, m),
           f"B: overlap HD({a},2) != RS({a},0,1)")
    LOG.append("B: overlap line HD(a,2) == RS(a,0,1) byte-exact "
               "(a in {1,2,3,4,5,10,40}); the k=2 subfamily IS "
               "the RS e=0/w=0/f=1 degenerate line")
    # genuinely new content: k >= 4 (B2 = {2-k} <= -2, below any
    # RS B2 (w >= 0), XR B2 (lo = -1), LD (B4 differs), V)
    # visibility of the 10 reachable window HD states
    key_index = {}
    for ch in chains:
        for ms, st in ch["states"].items():
            key = ",".join("%d:%d" % tuple(b) for b in st)
            key_index.setdefault(key, []).append((ch["idx"],
                                                  int(ms)))
    vis = {}
    for (a, k) in [(1, 2), (2, 2), (2, 3), (3, 2), (3, 3),
                   (3, 4), (4, 2), (4, 3), (4, 4), (5, 2)]:
        m = a + k + 1
        key = ",".join("%d:%d" % b for b in hd_state(a, k, m))
        vis[(a, k, m)] = key_index.get(key, [])
    for pt, mem in vis.items():
        ok(len(mem) >= 1, f"B: {pt} in no published chain")
    ok(vis[(1, 2, 4)] == [(0, 4), (10, 4), (11, 4)]
       and vis[(2, 2, 5)] == [(1, 5), (12, 5)]
       and vis[(2, 3, 6)] == [(11, 6)]
       and vis[(3, 2, 6)] == [(3, 6), (10, 6)]
       and vis[(3, 3, 7)] == [(12, 7)]
       and vis[(3, 4, 8)] == [(11, 8)]
       and vis[(4, 2, 7)] == [(5, 7)]
       and vis[(4, 3, 8)] == [(14, 8)]
       and vis[(4, 4, 9)] == [(12, 9)]
       and vis[(5, 2, 8)] == [(10, 8), (13, 8)],
       f"B: visibility map {vis}")
    LOG.append("B: visibility: all 10 window HD states lie in "
               "published chains; chains 11/12 members are "
               "exactly the 6 HD diagonal states; the 5 k=2 "
               "states sit on RS lines (chains 0/1/3/5/10/13), "
               "the 3 k=3 states on the XR r=0 line (chains "
               "11/12/14); no census singletons")
    print("HD_CENSUS reconciliation OK")


# ----------------------------------------------------------------------
# Part E: window accounting + Part E2: visibility ellipse.
# ----------------------------------------------------------------------

def solve_hd(st, m):
    """Solve the HD form WITHOUT imposing the relation."""
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b4[0] != 4 * m + 1 or b4[1] != 4 * m + 1:
        return None
    if b3[0] != 3 or b3[1] != 4 * m - 1:
        return None
    if b1[0] != b1[1] or b2[0] != b2[1]:
        return None
    a = -b1[0] - 1
    k = 2 - b2[0]
    if a < 1 or k < 2 or a < k - 1:
        return None
    return (a, k)


def run_window():
    from q20_extract import bfs, W_blocks
    LO, HI = 3, 22
    preds = {}
    for k in range(2, 25):
        for a in range(k - 1, 40):
            m = a + k + 1
            if LO <= m <= HI:
                preds.setdefault(m, []).append((a, k))
    n_pred = sum(len(v) for v in preds.values())
    ok(n_pred == 100, f"E: prediction count {n_pred} != 100")
    reachable = []
    for m in range(LO, HI + 1):
        seen, _ = bfs(m, 20 * m)
        pl = preds.get(m, [])
        for (a, k) in pl:
            want = hd_state(a, k, m)
            if want in seen:
                norm = ssum(want) - ssum(W_blocks(m))
                ok(norm == inc_closed(a, k, m),
                   f"E: m={m} ({a},{k}) inc mismatch", log=False)
                reachable.append((a, k, m))
        for st in seen:
            sol = solve_hd(st, m)
            if sol is not None:
                (a, k) = sol
                ok(a + k + 1 == m,
                   f"E: SHAPE-NO-RELATION m={m} {st} -> "
                   f"({a},{k})")
                ok((a, k) in pl,
                   f"E: EXTRA m={m} {st} -> ({a},{k})")
    ok(sorted(reachable)
       == [(1, 2, 4), (2, 2, 5), (2, 3, 6), (3, 2, 6), (3, 3, 7),
           (3, 4, 8), (4, 2, 7), (4, 3, 8), (4, 4, 9), (5, 2, 8)],
       f"E: reachable set {sorted(reachable)}")
    LOG.append(f"E: reachable within cap-20m: {sorted(reachable)}")
    LOG.append("E: no reachable HD-shape state violates the "
               "relation; none outside the prediction list")
    print(f"HD_WINDOW accounting OK (reachable={len(reachable)})")

    # ---- E2: visibility = inc sublevel set = the ellipse
    aa, kk = Poly.var("a"), Poly.var("k")
    mm = affine2(1, 1, 1)
    lhs = inc_poly() - 20 * mm
    rhs = 2 * (aa ** 2 + aa * kk + kk ** 2 - 4 * aa - 7 * kk - 5)
    ok(lhs == rhs, "E2: inc - 20m ellipse identity FAILED")
    LOG.append("E2: inc - 20m = 2*(a^2+ak+k^2-4a-7k-5) "
               "(coefficient-exact); census visibility = the "
               "ellipse a^2+ak+k^2-4a-7k <= 5")
    n = 0
    for m in range(LO, HI + 1):
        seen, _ = bfs(m, 20 * m)
        for (a, k) in preds.get(m, []):
            ell = a * a + a * k + k * k - 4 * a - 7 * k - 5 <= 0
            ok(ell == (hd_state(a, k, m) in seen),
               f"E2: m={m} ({a},{k}) ellipse {ell} vs BFS",
               log=False)
            n += 1
    ok(n == 100, f"E2: checked {n} != 100")
    LOG.append("E2: ellipse membership == BFS cap-20m membership "
               "on all 100 window predictions")
    print("HD_VISIBILITY ellipse OK (100 predictions)")


# ----------------------------------------------------------------------
# Part C: concrete box replay.
# ----------------------------------------------------------------------

def run_box():
    pts = [(a, k) for k in range(2, 21) for a in range(k - 1, 61)]
    pts += [(99, 2), (60, 30), (150, 50), (200, 2)]
    for (a, k) in pts:
        m = a + k + 1
        st, inc, norm = replay(a, k)
        want = hd_state(a, k, m)
        ok(st == want, f"C: ({a},{k}) replay {st} vs {want}",
           log=False)
        ok(inc == inc_closed(a, k, m),
           f"C: ({a},{k}) inc {inc} vs closed "
           f"{inc_closed(a, k, m)}", log=False)
    LOG.append(f"C: box k in [2,20] x a in [k-1,60] + 4 far "
               f"spots: {len(pts)} replays byte-exact, inc == "
               "closed")
    print(f"HD_BOX {len(pts)} replays OK")


def main():
    print("HD_FAMILY preamble: universal grammar proof on "
          "a>=k-1>=1, k>=2, m=a+k+1")
    run_symbolic()
    run_inc()
    run_census()
    run_window()
    run_box()
    print(f"HD_FAMILY_OK checks={CHECKS[0]}")
    LOG.append(f"HD_FAMILY_OK checks={CHECKS[0]}")
    out = {"checks": CHECKS[0], "log": LOG}
    with open("hd-family-log.json", "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
