#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem XR, family kit (symbolic proof + finite accounting).

New two-parameter family XR(p, r), discovered by generalizing the
census chain idx 14 (the only one of the 25 published no-V chains
with zero RS states and zero LD states):

    XR(p, r)(m) = {-(p+1)} u [-1, r-1] u [r+3, 4m-1] u {4m+1},
    domain p >= 2, r >= 0, relation m = p + 3r + 4,
    grammar (uniform template):
        (0,0), (0,1)^p, (1,1), (1,2), [(2,2),(2,3)]^r.

inc closed form (exact norm identity, Part X):
    inc = m^2 + 8m + (p+1)^2 - 3r^2 - 6r - 3.

Parts:
  S  Universal symbolic sufficiency proof.  Every state form
     along the grammar is AFFINE in (p, r, u), so every legality /
     merge / non-merge / emptiness decision is proved by an exact
     affine comparison on the domain p >= 2, r >= 0, u in [ulo,
     uhi] (affine u-free bounds), with m = p+3r+4 substituted.
     Prover soundness (_min_sub): EXACT sequential minimization,
     one variable at a time (u, then p, then r):
       - u: min at ulo if the u-coefficient is positive, at uhi
         if negative (bounds substituted exactly);
       - p: positive coefficient -> min at p = 2 (exact); negative
         -> unbounded below -> None (loud FAIL);
       - r: positive -> min at r = 0; negative -> None.
     No unsound lower-bound substitution of unbounded variables is
     ever performed.  Every decision is an exact affine equality,
     an inequality proved by _min_sub, or a loud FAIL demanding a
     case split.  The only case splits: r = 0 vs r >= 1 (the P2
     remainder emptiness flips exactly at r = 0); the r >= 1
     branch reparametrizes r := R+1 (prover minimum 0 stays
     exact).  Rounds: generic j in [1, R] (vacuous when R = 0,
     i.e. r = 1) plus an explicit final round j = R+1.
  X  inc closed form: exact Faulhaber derivation as a polynomial
     identity in (p, r) (coefficient-exact comparison), plus a
     numeric grid replay cross-check.
  B  Census reconciliation (nov-chains.json): chain idx 14 = the
     diagonal p + r = 4 (3 members byte-exact, inc match);
     intersections with chains 11 and 12; the singleton (2,1)@9
     is reachable but in no published chain.
  E  Window accounting m in [3, 22], BFS cap 20m (census
     convention): every predicted XR state with p + r <= 4 is
     reachable with inc = closed form; every predicted state with
     p + r >= 5 is beyond the cap (NOT unreachable: sufficiency
     is unconditional by Part S); no reachable state solves the
     XR form with a violated relation; no reachable XR-form
     state outside the prediction list.
  E2 Census visibility = the inc sublevel set, EXACTLY.  The
     published bfs caps the cumulative PATH INC (not a node
     count); inc is path-independent; hence a reachable XR state
     is in the cap-20m census iff inc <= 20m, which by the
     closed form is the ELLIPSE p^2+3pr+3r^2-p-9r <= 17
     (inc - 20m = 2*(p^2+3pr+3r^2-p-9r-17), coefficient-exact).
     Symbolic identity + pointwise equivalence against the BFS
     on all 57 window predictions.  The small-window shadow of
     the ellipse is the triangle p + r <= 4.
  C  Concrete box replay p in [2, 40] x r in [0, 15] plus far
     spots, byte-exact against the final form, path inc == norm
     identity == closed form.

Epistemic status: sufficiency PROVED (symbolic, exact domains);
inc PROVED (polynomial identity); the necessity direction (every
reachable XR-shape state satisfies the relation) is
window-computed only (Part E).  BFS non-reachability within cap
20m is a budget artifact, not unreachability.

Output: XR_FAMILY_OK on success; xr-family-log.json (all
Part S proof decisions logged individually; routine replay /
window checks counted and summarized; byte-identical across
runs).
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
# Part S: affine forms over variables (p, r, u).
# ----------------------------------------------------------------------

class Aff:
    __slots__ = ("P", "R", "U", "K")

    def __init__(self, P=0, R=0, U=0, K=0):
        self.P, self.R, self.U, self.K = (
            Fraction(P), Fraction(R), Fraction(U), Fraction(K))

    def __add__(self, o):
        o = aff(o)
        return Aff(self.P + o.P, self.R + o.R, self.U + o.U,
                   self.K + o.K)

    __radd__ = __add__

    def __sub__(self, o):
        o = aff(o)
        return Aff(self.P - o.P, self.R - o.R, self.U - o.U,
                   self.K - o.K)

    def __rsub__(self, o):
        return aff(o) - self

    def __neg__(self):
        return Aff(-self.P, -self.R, -self.U, -self.K)

    def __mul__(self, k):
        k = Fraction(k)
        return Aff(k * self.P, k * self.R, k * self.U, k * self.K)

    __rmul__ = __mul__

    def __eq__(self, o):
        o = aff(o)
        return (self.P == o.P and self.R == o.R and self.U == o.U
                and self.K == o.K)

    def __hash__(self):
        return hash((self.P, self.R, self.U, self.K))

    def __repr__(self):
        return f"Aff({self.P}p+{self.R}r+{self.U}u+{self.K})"


def aff(x):
    return x if isinstance(x, Aff) else Aff(K=x)


def subst_u(f, expr):
    """Replace u by the affine expression expr (u-free)."""
    expr = aff(expr)
    ok(expr.U == 0, "u-substitution must be u-free")
    return Aff(f.P + expr.P * f.U, f.R + expr.R * f.U, 0,
               f.K + expr.K * f.U)


def _min_sub(f, ulo, uhi):
    """Exact infimum of f on p >= 2, r >= 0, u in [ulo, uhi], as a
    Fraction, or None (unbounded below).  Sequential exact
    minimization: u, then p, then r."""
    f = aff(f)
    ulo = aff(ulo)
    uhi = aff(uhi)
    ok(ulo.U == 0 and uhi.U == 0, "u-bounds must be u-free")
    if f.U > 0:
        f = subst_u(f, ulo)
    elif f.U < 0:
        f = subst_u(f, uhi)
    if f.P > 0:
        f = Aff(0, f.R, f.U, f.K + 2 * f.P)
    elif f.P < 0:
        return None
    if f.R > 0:
        f = Aff(f.P, 0, f.U, f.K)
    elif f.R < 0:
        return None
    return f.K


def prove_pos(f, ulo=0, uhi=None, what=""):
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi)
    ok(v is not None and v > 0,
       f"prove_pos FAILED {what}: {f} -> {v}")


def prove_nonneg(f, ulo=0, uhi=None, what=""):
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi)
    ok(v is not None and v >= 0,
       f"prove_nonneg FAILED {what}: {f} -> {v}")


def prove_eq(f, g, what=""):
    ok(aff(f) == aff(g), f"prove_eq FAILED {what}: {f} vs {g}")


def blk(lo, hi):
    return (aff(lo), aff(hi))


def check_sorted(st, ulo, uhi, ctx):
    for (lo, hi) in st:
        prove_nonneg(hi - lo, ulo, uhi, f"{ctx} nonempty")
    for i in range(len(st) - 1):
        prove_nonneg(st[i + 1][0] - st[i][1] - 1, ulo, uhi,
                     f"{ctx} gap after block {i}")


def classify(p, lo, hi, ulo, uhi):
    p, lo, hi = aff(p), aff(lo), aff(hi)
    v = _min_sub(lo - 2 - p, ulo, uhi)
    if v is not None and v >= 0:
        return "below"
    v = _min_sub(p - hi - 2, ulo, uhi)
    if v is not None and v >= 0:
        return "above"
    if p == lo - 1:
        return "merge-lo"
    if p == hi + 1:
        return "merge-hi"
    return None


def step(st, i, j, ulo, uhi, ctx):
    """One symbolic sym_apply step (i, j), decisions proved
    (same semantics as the published ld_symbolic.step)."""
    st = list(st)
    x, e = st[i][0], st[i][1]
    y, s = st[j][1], st[j][0]
    prove_pos(y - x, ulo, uhi, f"{ctx} legality y-x>=1")
    prove_pos(y + 2 - x, ulo, uhi, f"{ctx} no add-add collision")
    out = []
    singles = []
    if i == j:
        if aff(e) == aff(x) + 1:
            rem = None
        else:
            prove_pos(e - x - 1, ulo, uhi, f"{ctx} rem nonempty")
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
            prove_pos(e - x, ulo, uhi, f"{ctx} rem_i nonempty")
            rem_i = [x + 1, e]
        if aff(y) == aff(s):
            rem_j = None
        else:
            prove_pos(y - s, ulo, uhi, f"{ctx} rem_j nonempty")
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
        _place_single(out, slot, p, ulo, uhi, ctx)
    res = [blk(b[0], b[1]) for b in out if b is not None]
    check_sorted(res, ulo, uhi, ctx)
    return res


def _place_single(out, slot, p, ulo, uhi, ctx):
    rels = []
    for k in range(len(out)):
        if k == slot or out[k] is None:
            continue
        rels.append((k, classify(p, out[k][0], out[k][1],
                                 ulo, uhi)))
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


P = Aff(P=1)
R = Aff(R=1)
U = Aff(U=1)


def subst_var(st, which, expr):
    """Replace 'p' or 'r' by the affine expr (free of the replaced
    variable).  r := R+1 is a reparametrization: the new variable
    keeps domain >= 0, matching the prover minimum 0 exactly."""
    expr = aff(expr)
    ok(expr.U == 0, "substitution expr must be u-free")

    def fn(f):
        cp, cr, cu, ck = f.P, f.R, f.U, f.K
        if which == "p":
            ok(expr.P == 0, "p-expr must be p-free")
            return Aff(0, cr + cp * expr.R, cu, ck + cp * expr.K)
        if which == "r":
            ok(expr.R == 0 or expr.R == 1, "r-expr must be r-free "
               "or the reparametrization r := R+1")
            return Aff(cp + cr * expr.P, cr * expr.R, cu,
                       ck + cr * expr.K)
        raise ValueError(which)

    return [blk(fn(lo), fn(hi)) for (lo, hi) in st]


def subst_u_state(st, expr):
    return [blk(subst_u(lo, expr), subst_u(hi, expr))
            for (lo, hi) in st]


def prove_eq_state(x, y, what):
    ok(len(x) == len(y), f"{what}: block count {len(x)} vs {len(y)}")
    for k, (bx, by) in enumerate(zip(x, y)):
        prove_eq(bx[0], by[0], f"{what} block {k} lo")
        prove_eq(bx[1], by[1], f"{what} block {k} hi")


def XR_form(m):
    """Uniform final form XR(p, r) at board size m (Aff)."""
    return [blk(-(P + 1), -(P + 1)), blk(-1, R - 1),
            blk(R + 3, 4 * m - 1), blk(4 * m + 1, 4 * m + 1)]


def run_symbolic():
    m = P + 3 * R + 4
    tag = "S"

    # ---- P0: seed (0,0);  S1(u) = {-(u+1)},[1,m-2-u],[m-u,4m]
    def S1(u):
        return [blk(-(u + 1), -(u + 1)), blk(1, m - 2 - u),
                blk(m - u, 4 * m)]

    W = [blk(0, m - 1), blk(m + 1, 4 * m)]
    check_sorted(W, 0, 0, f"{tag} W entry")
    st = step(W, 0, 0, 0, 0, f"{tag} P0 (0,0)")
    prove_eq_state(st, S1(aff(0)), f"{tag} P0 form")

    # ---- P1: prefix (0,1)^p, generic u in [0, p-1]
    st2 = step(S1(U), 0, 1, 0, P - 1, f"{tag} P1 generic")
    prove_eq_state(st2, S1(U + 1), f"{tag} P1 preserves form")
    st = S1(P)
    check_sorted(st, P, P, f"{tag} P1 exit")

    # ---- branch r = 0: m' = p + 4
    st0 = subst_var(st, "r", 0)
    m0 = P + 4
    st0 = step(st0, 1, 1, P, P, f"{tag} r=0 P2")
    S2_0 = [blk(-(P + 1), -(P + 1)), blk(0, 0), blk(3, 4 * m0)]
    prove_eq_state(st0, S2_0, f"{tag} r=0 P2 form")
    st0 = step(st0, 1, 2, P, P, f"{tag} r=0 P3")
    FIN0 = [blk(-(P + 1), -(P + 1)), blk(-1, -1),
            blk(3, 4 * m0 - 1), blk(4 * m0 + 1, 4 * m0 + 1)]
    prove_eq_state(st0, FIN0, f"{tag} r=0 final")
    prove_eq_state(FIN0, subst_var(XR_form(m), "r", 0),
                   f"{tag} r=0 final == uniform XR(p,0)")
    print("XR_SYMBOLIC branch r=0 proved")

    # ---- branch r >= 1: reparametrize r := R+1 (R >= 0)
    st1 = subst_var(st, "r", R + 1)
    m1 = P + 3 * R + 7
    st1 = step(st1, 1, 1, P, P, f"{tag} r>=1 P2")
    S2_1 = [blk(-(P + 1), -(P + 1)), blk(0, 0),
            blk(2, 3 * R + 4), blk(3 * R + 6, 4 * m1)]
    prove_eq_state(st1, S2_1, f"{tag} r>=1 P2 form")
    st1 = step(st1, 1, 2, P, P, f"{tag} r>=1 P3")
    S3_1 = [blk(-(P + 1), -(P + 1)), blk(-1, -1),
            blk(2, 3 * R + 3), blk(3 * R + 5, 4 * m1)]
    prove_eq_state(st1, S3_1, f"{tag} r>=1 P3 form")

    # ---- rounds [(2,2),(2,3)]^r, r = R+1 total:
    #      Rr(j) = {-(p+1)},[-1,j-2],[j+1,3R-2j+5],[3R-2j+7,4m1]
    def Rr(j):
        return [blk(-(P + 1), -(P + 1)), blk(-1, j - 2),
                blk(j + 1, 3 * R - 2 * j + 5),
                blk(3 * R - 2 * j + 7, 4 * m1)]

    prove_eq_state(S3_1, Rr(aff(1)), f"{tag} R entry")
    st2 = step(Rr(U), 2, 2, 1, R, f"{tag} R a generic")
    st2 = step(st2, 2, 3, 1, R, f"{tag} R b generic")
    prove_eq_state(st2, Rr(U + 1), f"{tag} R preserves form")
    # final round j = R+1 (r rounds total)
    stf = subst_u_state(Rr(R + 1), R + 1)
    stf = step(stf, 2, 2, R + 1, R + 1, f"{tag} R a last")
    S4_1 = [blk(-(P + 1), -(P + 1)), blk(-1, R - 1),
            blk(R + 1, R + 1), blk(R + 4, 4 * m1)]
    prove_eq_state(stf, S4_1, f"{tag} R a last form")
    stf = step(stf, 2, 3, R + 1, R + 1, f"{tag} R b last")
    FIN1 = [blk(-(P + 1), -(P + 1)), blk(-1, R),
            blk(R + 4, 4 * m1 - 1), blk(4 * m1 + 1, 4 * m1 + 1)]
    prove_eq_state(stf, FIN1, f"{tag} r>=1 final")
    prove_eq_state(FIN1, subst_var(XR_form(m), "r", R + 1),
                   f"{tag} r>=1 final == uniform XR(p,r)")
    print("XR_SYMBOLIC branch r>=1 proved")


# ----------------------------------------------------------------------
# Part X: inc closed form as an exact polynomial identity.
# ----------------------------------------------------------------------

class Poly:
    """Bivariate polynomial in (p, r), monomials (i, j) -> Fraction."""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def var(which):
        return Poly({(1, 0): Fraction(1)} if which == "p"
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


def affine(*coefs):
    """c0 * p + c1 * r + c2 as a Poly."""
    return (Poly.var("p") * coefs[0] + Poly.var("r") * coefs[1]
            + poly(coefs[2]))


def F2(n):
    """Faulhaber n(n+1)(2n+1)/6 as a Poly in the Poly n."""
    return (n ** 3) * Fraction(1, 3) + (n ** 2) * Fraction(1, 2) \
        + n * Fraction(1, 6)


def inc_poly():
    """inc as an exact bivariate polynomial in (p, r) (Part X)."""
    p = Poly.var("p")
    r = Poly.var("r")
    m = affine(1, 3, 4)
    return ((p + 1) ** 2
            + (F2(affine(0, 1, -1)) - F2(affine(0, 0, -2)))
            + (F2(4 * m - 1) - F2(affine(0, 1, 2)))
            + (4 * m + 1) ** 2
            - (F2(4 * m) - m ** 2))


def run_inc():
    p = Poly.var("p")
    r = Poly.var("r")
    m = affine(1, 3, 4)
    got = inc_poly()
    # claimed: m^2 + 8m + (p+1)^2 - 3r^2 - 6r - 3
    want = m ** 2 + 8 * m + (p + 1) ** 2 - 3 * r ** 2 - 6 * r - 3
    ok(got == want, "X: inc polynomial identity FAILED")
    LOG.append("X: inc = m^2 + 8m + (p+1)^2 - 3r^2 - 6r - 3 "
               "(coefficient-exact)")
    print("XR_INC polynomial identity proved")


def inc_closed(p, r, m):
    return m * m + 8 * m + (p + 1) ** 2 - 3 * r * r - 6 * r - 3


# ----------------------------------------------------------------------
# Concrete helpers (published q20_extract).
# ----------------------------------------------------------------------

def xr_state(p, r, m):
    return ((-(p + 1), -(p + 1)), (-1, r - 1), (r + 3, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def grammar(p, r):
    return ([(0, 0)] + [(0, 1)] * p + [(1, 1), (1, 2)]
            + [(2, 2), (2, 3)] * r)


def ssum(st):
    return sum(b * b for (lo, hi) in st for b in range(lo, hi + 1))


def replay(p, r):
    """Replay the grammar with the published sym_apply; return
    (final_state, path_inc, norm_inc)."""
    from q20_extract import W_blocks, sym_apply
    m = p + 3 * r + 4
    st = W_blocks(m)
    inc = 0
    for (i, j) in grammar(p, r):
        x, y = st[i][0], st[j][1]
        inc += 2 * (y - x) + 2
        st = sym_apply(st, i, j)
        ok(st is not None,
           f"replay ({p},{r}): sym_apply returned None", log=False)
    norm = ssum(st) - ssum(W_blocks(m))
    ok(inc == norm, f"replay ({p},{r}): path inc {inc} != norm {norm}",
       log=False)
    return tuple(st), inc, norm


# ----------------------------------------------------------------------
# Part B: census reconciliation.
# ----------------------------------------------------------------------

def run_census():
    chains = json.load(open("nov-chains.json"))
    ch14 = chains[14]
    ok(ch14["ms"] == [8, 10, 12], "B: chain 14 ms")
    for ms, st in sorted(ch14["states"].items(),
                         key=lambda kv: int(kv[0])):
        m = int(ms)
        # diagonal p + r = 4
        r = (m - 8) // 2
        p = 4 - r
        ok(m == p + 3 * r + 4, f"B: m={m} not on the diagonal")
        want = xr_state(p, r, m)
        got = tuple(tuple(b) for b in st)
        ok(got == want, f"B: chain 14 m={m}: {got} vs {want}")
        _, inc, _ = replay(p, r)
        ok(inc == inc_closed(p, r, m),
           f"B: chain 14 m={m} inc {inc} vs closed")
        LOG.append(f"B: chain 14 m={m} = XR({p},{r}) byte-exact, "
                   f"inc={inc}")
    # intersections with chains 11 and 12
    for (idx, m, p, r) in [(11, 6, 2, 0), (12, 7, 3, 0)]:
        ch = chains[idx]
        st = ch["states"][str(m)]
        want = xr_state(p, r, m)
        got = tuple(tuple(b) for b in st)
        ok(got == want,
           f"B: chain {idx} m={m}: {got} vs XR({p},{r}) {want}")
        LOG.append(f"B: chain {idx} m={m} = XR({p},{r}) "
                   "(intersection point)")
    # (2,1)@9: reachable, in no published chain
    key = ",".join("%d:%d" % b for b in xr_state(2, 1, 9))
    hits = []
    for ch in chains:
        for ms, st in ch["states"].items():
            k = ",".join("%d:%d" % tuple(b) for b in st)
            if k == key:
                hits.append((ch["idx"], int(ms)))
    ok(hits == [], f"B: (2,1)@9 unexpectedly in chains {hits}")
    LOG.append("B: XR(2,1)@m=9 in no published chain (census "
               "singleton under endpoint-form grouping)")
    print("XR_CENSUS reconciliation OK")


# ----------------------------------------------------------------------
# Part E: window accounting, m in [3, 22], BFS cap 20m.
# ----------------------------------------------------------------------

def solve_xr(st, m):
    """Solve the XR form WITHOUT imposing the relation."""
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b4[0] != 4 * m + 1 or b4[1] != 4 * m + 1:
        return None
    if b3[1] != 4 * m - 1:
        return None
    if b2[0] != -1:
        return None
    if b1[0] != b1[1]:
        return None
    p = -b1[0] - 1
    r = b2[1] + 1
    if p < 2 or r < 0:
        return None
    if b3[0] != r + 3:
        return None
    return (p, r)


def run_window():
    from q20_extract import bfs, W_blocks
    LO, HI = 3, 22
    preds = {}
    for p in range(2, 40):
        for r in range(0, 12):
            m = p + 3 * r + 4
            if LO <= m <= HI:
                preds.setdefault(m, []).append((p, r))
    reachable = []
    budget = []
    for m in range(LO, HI + 1):
        seen, _ = bfs(m, 20 * m)
        pl = preds.get(m, [])
        for (p, r) in pl:
            want = xr_state(p, r, m)
            if want in seen:
                norm = ssum(want) - ssum(W_blocks(m))
                ok(norm == inc_closed(p, r, m),
                   f"E: m={m} ({p},{r}) inc mismatch", log=False)
                reachable.append((p, r, m))
            else:
                budget.append((p, r, m))
        for st in seen:
            sol = solve_xr(st, m)
            if sol is not None:
                (p, r) = sol
                ok(p + 3 * r + 4 == m,
                   f"E: SHAPE-NO-RELATION m={m} {st} -> ({p},{r})")
                ok((p, r) in pl,
                   f"E: EXTRA m={m} {st} -> ({p},{r})")
    ok(sorted(reachable)
       == [(2, 0, 6), (2, 1, 9), (2, 2, 12), (3, 0, 7),
           (3, 1, 10), (4, 0, 8)],
       f"E: reachable set {sorted(reachable)}")
    ok(all(p + r >= 5 for (p, r, m) in budget),
       f"E: budget set {sorted(budget)}")
    LOG.append(f"E: reachable within cap-20m: "
               f"{sorted(reachable)} (exactly p+r <= 4)")
    LOG.append(f"E: beyond the cap-20m inc budget: {len(budget)} "
               "predicted states (all p+r >= 5; sufficiency "
               "unconditional by Part S)")
    LOG.append("E: no reachable XR-shape state violates the "
               "relation; none outside the prediction list")
    print(f"XR_WINDOW accounting OK "
          f"(reachable={len(reachable)}, budget={len(budget)})")


def run_visibility():
    """E2: census visibility = the inc sublevel set, EXACTLY.

    The published bfs caps the CUMULATIVE PATH INC (not a node
    count): a neighbor is admitted iff its discovery-path inc
    <= cap.  inc is path-independent (the Part X norm identity:
    every path to a state has inc = sum(state) - sum(W(m))), so
    a reachable state is in the cap-20m census iff
    inc(XR(p,r)) <= 20m.  By the closed form,

      inc - 20m = 2*(p^2 + 3pr + 3r^2 - p - 9r - 17),

    so the visible region is the ELLIPSE
    p^2 + 3pr + 3r^2 - p - 9r <= 17 (positive definite form,
    discriminant 9 - 12 < 0).  Symbolic identity + pointwise
    equivalence against the BFS on every window prediction.
    """
    from q20_extract import bfs
    pp, rr = Poly.var("p"), Poly.var("r")
    mm = affine(1, 3, 4)
    lhs = inc_poly() - 20 * mm
    rhs = 2 * (pp ** 2 + 3 * pp * rr + 3 * rr ** 2 - pp
               - 9 * rr - 17)
    ok(lhs == rhs, "E2: inc - 20m ellipse identity FAILED")
    LOG.append("E2: inc - 20m = 2*(p^2+3pr+3r^2-p-9r-17) "
               "(coefficient-exact); census visibility = the "
               "ellipse p^2+3pr+3r^2-p-9r <= 17")
    LO, HI = 3, 22
    n = 0
    for m in range(LO, HI + 1):
        seen, _ = bfs(m, 20 * m)
        for p in range(2, 40):
            for r in range(0, 12):
                if p + 3 * r + 4 != m:
                    continue
                st = xr_state(p, r, m)
                ell = (p * p + 3 * p * r + 3 * r * r - p
                       - 9 * r - 17 <= 0)
                ok(ell == (st in seen),
                   f"E2: m={m} ({p},{r}) ellipse {ell} vs "
                   f"BFS {st in seen}", log=False)
                n += 1
    ok(n == 57, f"E2: prediction count {n} != 57")
    LOG.append("E2: ellipse membership == BFS cap-20m "
               "membership on all 57 window predictions")
    print("XR_VISIBILITY ellipse OK (57 predictions)")


# ----------------------------------------------------------------------
# Part C: concrete box replay.
# ----------------------------------------------------------------------

def run_box():
    pts = [(p, r) for p in range(2, 41) for r in range(0, 16)]
    pts += [(99, 0), (2, 30), (60, 25), (200, 50)]
    for (p, r) in pts:
        m = p + 3 * r + 4
        st, inc, norm = replay(p, r)
        want = xr_state(p, r, m)
        ok(st == want, f"C: ({p},{r}) replay {st} vs {want}",
           log=False)
        ok(inc == inc_closed(p, r, m),
           f"C: ({p},{r}) inc {inc} vs closed {inc_closed(p, r, m)}",
           log=False)
    LOG.append(f"C: box p in [2,40] x r in [0,15] + 4 far spots: "
               f"{len(pts)} replays byte-exact, inc == closed")
    print(f"XR_BOX {len(pts)} replays OK")


def main():
    print("XR_FAMILY preamble: universal grammar proof on "
          "p>=2, r>=0, m=p+3r+4")
    run_symbolic()
    run_inc()
    run_census()
    run_window()
    run_visibility()
    run_box()
    print(f"XR_FAMILY_OK checks={CHECKS[0]}")
    LOG.append(f"XR_FAMILY_OK checks={CHECKS[0]}")
    out = {"checks": CHECKS[0], "log": LOG}
    with open("xr-family-log.json", "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
