#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem LD, symbolic proof (companion to ld_groundwork.py).

Universal sufficiency proof of the LD(a,c,s,t) grammar by the
rs_family.py method, specialized: every state form along the
grammar is AFFINE in (a, c, t, u) (u = loop index), so every
legality / merge / non-merge / emptiness decision is proved by an
exact affine comparison on the domain

    a >= c+1, c >= 2, t >= 0, u in [u_lo, u_hi]   (u bounds affine),

with the relation m = a + c + 7 + 3t (s=0) / m = a + 2c + 9 + 3t
(s=1) substituted throughout.

Prover soundness (_min_sub): EXACT sequential minimization, one
variable at a time in the order u, a, c, t:
  - u: min at u_lo if the u-coefficient is positive, at u_hi if
    negative (both bounds affine in a,c,t -- substituted exactly);
  - a: if the a-coefficient is positive, min at a = c+1 (exact);
    if negative, f is unbounded below -> None (proof fails);
  - c: positive -> min at c = 2; negative -> unbounded -> None;
  - t: positive -> min at t = 0; negative -> unbounded -> None.
Each step is the exact infimum over that variable with the others
fixed, so the returned constant is the exact infimum of f on the
domain (or None = -infinity).  No unsound lower-bound substitution
of unbounded variables is ever performed; a failing proof raises.

Decidability: every decision is either an exact affine equality
(proved by coefficient equality), a strict/weak inequality proved
by _min_sub, or it FAILS loudly (demanding a case split).  The
only case splits needed in the grammar are t = 0 vs t >= 1 (the
P5/C2 remainder emptiness flips exactly at t = 0); the t >= 1
branch substitutes t := T+1 with T >= 0 (prover t-minimum 0 stays
exact).  No c case split: the s=1 extras loop runs u in [0, c-3]
(vacuous when c = 2) with the last extra at u = c-2.

Phases (both s): P0 seed (0,0); P1 prefix (0,1)^a; P2 bridge
(1,1); P3 second walker (1,2)^c; P4 (2,2); P5 (2,3).
s=0: rounds [(3,3),(3,4)]^t.
s=1: extras (2,3)^(c-1) (the B3 seed walks left, merging into B2
exactly at the last extra), close (2,2),(2,3), rounds.

Every loop is verified as: entry form, generic-step preservation
(u in [u_lo, u_hi]), and an explicit last step at u = u_hi with
its own decisions (the merge/emptiness boundary cases).

Epistemic status: PROVED (symbolic, exact domains) -- the grammar
reaches LD(a,c,s,t)(m) from W(m) for EVERY domain point
(a > c >= 2, s in {0,1}, t >= 0), every step legal with
inc = 2(y-x)+2 >= 4, hence r(LD) = inc(LD) = the closed form of
ld_groundwork.py (there proved as the exact norm identity).
The necessity direction (every reachable LD-shape state is in the
family) remains window-computed only (ld_groundwork.py S1).

Output: LD_SYMBOLIC_OK on success; ld-symbolic-log.json with the
full deterministic check log (byte-identical across runs).
No BFS, no cap: this is the universal proof.
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

LOG = []
CHECKS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    LOG.append(msg)
    if not cond:
        raise AssertionError(msg)


# ----------------------------------------------------------------------
# Affine forms over variables (a, c, t, u): value = A*a + C*c + T*t
# + U*u + K, coefficients exact Fractions.
# ----------------------------------------------------------------------

class Aff:
    __slots__ = ("A", "C", "T", "U", "K")

    def __init__(self, A=0, C=0, T=0, U=0, K=0):
        self.A, self.C, self.T, self.U, self.K = (
            Fraction(A), Fraction(C), Fraction(T), Fraction(U),
            Fraction(K))

    def __add__(self, o):
        o = aff(o)
        return Aff(self.A + o.A, self.C + o.C, self.T + o.T,
                   self.U + o.U, self.K + o.K)

    __radd__ = __add__

    def __sub__(self, o):
        o = aff(o)
        return Aff(self.A - o.A, self.C - o.C, self.T - o.T,
                   self.U - o.U, self.K - o.K)

    def __rsub__(self, o):
        return aff(o) - self

    def __neg__(self):
        return Aff(-self.A, -self.C, -self.T, -self.U, -self.K)

    def __mul__(self, k):
        k = Fraction(k)
        return Aff(k * self.A, k * self.C, k * self.T, k * self.U,
                   k * self.K)

    __rmul__ = __mul__

    def __eq__(self, o):
        o = aff(o)
        return (self.A == o.A and self.C == o.C and self.T == o.T
                and self.U == o.U and self.K == o.K)

    def __hash__(self):
        return hash((self.A, self.C, self.T, self.U, self.K))

    def __repr__(self):
        return f"Aff({self.A}a+{self.C}c+{self.T}t+{self.U}u+{self.K})"


def aff(x):
    return x if isinstance(x, Aff) else Aff(K=x)


def subst_u(f, expr):
    """Replace u by the affine expression expr (in a, c, t)."""
    expr = aff(expr)
    assert expr.U == 0, "u-substitution must be u-free"
    return Aff(f.A + expr.A * f.U, f.C + expr.C * f.U,
               f.T + expr.T * f.U, 0, f.K + expr.K * f.U)


# Domain: a >= c+1, c >= 2, t >= 0, u in [ulo, uhi] (affine,
# u-free bounds).  The infimum is exact (see module docstring).

def _min_sub(f, ulo, uhi):
    """Exact infimum of f on the domain, as a Fraction, or None
    (unbounded below).  Sequential exact minimization: u, then a,
    then c, then t."""
    f = aff(f)
    ulo = aff(ulo)
    uhi = aff(uhi)
    ok(ulo.U == 0 and uhi.U == 0, "u-bounds must be u-free")
    if f.U > 0:
        f = subst_u(f, ulo)
    elif f.U < 0:
        f = subst_u(f, uhi)
    if f.A > 0:
        # min over a >= c+1 at a = c+1 (exact, increasing in a)
        f = Aff(0, f.C + f.A, f.T, f.U, f.K + f.A)
    elif f.A < 0:
        return None
    if f.C > 0:
        f = Aff(f.A, 0, f.T, f.U, f.K + 2 * f.C)
    elif f.C < 0:
        return None
    if f.T > 0:
        f = Aff(f.A, f.C, 0, f.U, f.K)
    elif f.T < 0:
        return None
    return f.K


def prove_pos(f, ulo=0, uhi=None, what=""):
    """Prove f > 0 on the domain (strict)."""
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi)
    ok(v is not None and v > 0,
       f"prove_pos FAILED {what}: {f} -> {v}")


def prove_nonneg(f, ulo=0, uhi=None, what=""):
    """Prove f >= 0 on the domain."""
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi)
    ok(v is not None and v >= 0,
       f"prove_nonneg FAILED {what}: {f} -> {v}")


def prove_eq(f, g, what=""):
    ok(aff(f) == aff(g), f"prove_eq FAILED {what}: {f} vs {g}")


# ----------------------------------------------------------------------
# Symbolic states: list of blocks (lo, hi), lo <= hi, Aff each.
# ----------------------------------------------------------------------

def blk(lo, hi):
    return (aff(lo), aff(hi))


def check_sorted(st, ulo, uhi, ctx):
    """Blocks sorted, nonempty, pairwise non-adjacent (gap >= 1)."""
    for (lo, hi) in st:
        prove_nonneg(hi - lo, ulo, uhi, f"{ctx} nonempty")
    for i in range(len(st) - 1):
        prove_nonneg(st[i + 1][0] - st[i][1] - 1, ulo, uhi,
                     f"{ctx} gap after block {i}")


def classify(p, lo, hi, ulo, uhi):
    """Position p vs block [lo, hi]: 'below' (p <= lo-2),
    'above' (p >= hi+2), 'merge-lo' (p == lo-1), 'merge-hi'
    (p == hi+1), or None if not uniformly decidable on the
    domain.  No silent acceptance: None forces a case split."""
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
    """One symbolic sym_apply step (i, j), decisions proved.

    Semantics (published sym_apply): block i min x -> x-1 (new
    singleton), block i remainder [x+1, e_i]; block j max y ->
    y+1 (new singleton), remainder [s_j, y-1]; new singletons
    merge with adjacent blocks; empty remainders vanish.  i == j
    allowed (single block splits).  Legality: y - x >= 1 and
    x != y+2 (add-add collision; implied by legality).
    """
    st = list(st)
    x, e = st[i][0], st[i][1]
    y, s = st[j][1], st[j][0]
    prove_pos(y - x, ulo, uhi, f"{ctx} legality y-x>=1")
    prove_pos(y + 2 - x, ulo, uhi, f"{ctx} no add-add collision")
    out = []
    singles = []
    if i == j:
        # rem [x+1, e-1]; empty iff e == x+1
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
        # rem_i [x+1, e]; empty iff e == x (block was a singleton)
        if aff(e) == aff(x):
            rem_i = None
        else:
            prove_pos(e - x, ulo, uhi, f"{ctx} rem_i nonempty")
            rem_i = [x + 1, e]
        # rem_j [s, y-1]; empty iff y == s (block was a singleton)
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
    """Place one new singleton p (at out[slot]): merge into the
    (at most one) adjacent block, or stay strictly separated."""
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
    # stays a singleton: strictly separated from every block,
    # and at the position it was built in (blocks before the slot
    # strictly below p, blocks after strictly above... i.e. p is
    # above all earlier blocks and below all later blocks).
    for (k, r) in rels:
        if k < slot:
            want = "above"
        else:
            want = "below"
        ok(r == want,
           f"{ctx}: new single {p} vs block {k}: {r}, want {want}")


# ----------------------------------------------------------------------
# The grammar, phase by phase.  m = relation; U = symbolic loop var.
# ----------------------------------------------------------------------

A = Aff(A=1)
C = Aff(C=1)
T = Aff(T=1)
U = Aff(U=1)


def subst_var(st, which, expr):
    """Replace variable 'a'/'c'/'t' by the affine expr (free of
    the replaced variable); u untouched."""
    expr = aff(expr)
    ok(expr.U == 0, "substitution expr must be u-free")

    def fn(f):
        ca, cc, ct, cu, ck = f.A, f.C, f.T, f.U, f.K
        if which == "a":
            ok(expr.A == 0, "a-expr must be a-free")
            return Aff(0, cc + ca * expr.C, ct + ca * expr.T,
                       cu, ck + ca * expr.K)
        if which == "c":
            ok(expr.C == 0, "c-expr must be c-free")
            return Aff(ca + cc * expr.A, 0, ct + cc * expr.T,
                       cu, ck + cc * expr.K)
        if which == "t":
            # t := T+k is a reparametrization: the new t-variable
            # T = t-k has domain T >= 0, matching the prover's
            # t-minimum 0 exactly.  expr.T is typically 1.
            return Aff(ca + ct * expr.A, cc + ct * expr.C,
                       ct * expr.T, cu, ck + ct * expr.K)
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


def run_s(s):
    """Full symbolic run for subfamily s (all t cases)."""
    m = A + C + 7 + 3 * T if s == 0 else A + 2 * C + 9 + 3 * T
    tag = f"s={s}"

    # ---- P0: seed (0,0);  S1(u) = {-(u+1)},[1,m-2-u],[m-u,4m]
    def S1(u):
        return [blk(-(u + 1), -(u + 1)), blk(1, m - 2 - u),
                blk(m - u, 4 * m)]

    W = [blk(0, m - 1), blk(m + 1, 4 * m)]
    check_sorted(W, 0, 0, f"{tag} W entry")
    st = step(W, 0, 0, 0, 0, f"{tag} P0 (0,0)")
    prove_eq_state(st, S1(aff(0)), f"{tag} P0 form")

    # ---- P1: prefix (0,1)^a
    st2 = step(S1(U), 0, 1, 0, A - 1, f"{tag} P1 generic")
    prove_eq_state(st2, S1(U + 1), f"{tag} P1 preserves form")
    st = S1(A)
    check_sorted(st, A, A, f"{tag} P1 exit")

    # ---- P2: bridge (1,1)
    st = step(st, 1, 1, A, A, f"{tag} P2")
    S2 = [blk(-(A + 1), -(A + 1)), blk(0, 0),
          blk(2, m - 3 - A), blk(m - 1 - A, 4 * m)]
    prove_eq_state(st, S2, f"{tag} P2 form")

    # ---- P3: second walker (1,2)^c;
    #      S3(u) = {-(a+1)},{-u},[2,m-3-a-u],[m-1-a-u,4m]
    def S3(u):
        return [blk(-(A + 1), -(A + 1)), blk(-u, -u),
                blk(2, m - 3 - A - u), blk(m - 1 - A - u, 4 * m)]

    st2 = step(S3(U), 1, 2, 0, C - 1, f"{tag} P3 generic")
    prove_eq_state(st2, S3(U + 1), f"{tag} P3 preserves form")
    st = S3(C)
    check_sorted(st, C, C, f"{tag} P3 exit")

    # ---- P4: (2,2)
    st = step(st, 2, 2, C, C, f"{tag} P4")
    S4 = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(1, 1),
          blk(3, m - 4 - A - C), blk(m - 2 - A - C, 4 * m)]
    prove_eq_state(st, S4, f"{tag} P4 form")

    if s == 0:
        s0_tail(S4, tag)
    else:
        s1_tail(S4, m, tag)
    print(f"LD_SYMBOLIC {tag}: all phases proved")


# ---- s=0: P5 + rounds, cases t=0 / t>=1 --------------------------

def s0_tail(S4, tag):
    # t = 0: block 3 of S4 is the singleton {3}; P5 empties it,
    # the new point 4 merges into block 4; final LD(a,c,0,0).
    S4t0 = subst_var(S4, "t", 0)
    st = step(S4t0, 2, 3, C, C, f"{tag} t=0 P5")
    FIN0 = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, 0),
            blk(4, 4 * (A + C + 7))]
    prove_eq_state(st, FIN0, f"{tag} t=0 final")
    print(f"LD_SYMBOLIC {tag}: case t=0 proved")

    # t >= 1: substitute t := T+1 (T >= 0)
    S4x = subst_var(S4, "t", T + 1)
    mm = A + C + 10 + 3 * T
    st = step(S4x, 2, 3, C, C, f"{tag} t>=1 P5")
    S5 = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, 0),
          blk(3, mm - 5 - A - C), blk(mm - 3 - A - C, 4 * mm)]
    prove_eq_state(st, S5, f"{tag} t>=1 P5 form")

    def R(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, u),
                blk(3 + u, mm - 5 - A - C - 2 * u),
                blk(mm - 3 - A - C - 2 * u, 4 * mm)]

    prove_eq_state(S5, R(aff(0)), f"{tag} R entry")
    st2 = step(R(U), 3, 3, 0, T - 1, f"{tag} R a generic")
    st2 = step(st2, 3, 4, 0, T - 1, f"{tag} R b generic")
    prove_eq_state(st2, R(U + 1), f"{tag} R preserves form")
    # last round u = T (the t-th round; t = T+1 rounds total)
    st = subst_u_state(R(T), T)
    st = step(st, 3, 3, T, T, f"{tag} R a last")
    st = step(st, 3, 4, T, T, f"{tag} R b last")
    FIN = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, T + 1),
           blk(5 + T, 4 * mm)]
    prove_eq_state(st, FIN, f"{tag} t>=1 final")
    print(f"LD_SYMBOLIC {tag}: case t>=1 proved")


# ---- s=1: P5, extras (no c split), close, rounds (t=0 / t>=1) ----

def s1_tail(S4, m, tag):
    # ---- P5: (2,3), uniform in t
    st = step(S4, 2, 3, C, C, f"{tag} P5")
    S5 = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, 0),
          blk(3, m - 5 - A - C), blk(m - 3 - A - C, 4 * m)]
    prove_eq_state(st, S5, f"{tag} P5 form")

    # ---- extras (2,3)^(c-1): seed {0} walks left, merging into
    #      B2 exactly at the last extra (u = c-2).
    def E(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(-u, -u),
                blk(3, m - 5 - A - C - u),
                blk(m - 3 - A - C - u, 4 * m)]

    prove_eq_state(S5, E(aff(0)), f"{tag} E entry")
    st2 = step(E(U), 2, 3, 0, C - 3, f"{tag} E generic")
    prove_eq_state(st2, E(U + 1), f"{tag} E preserves form")
    st = subst_u_state(E(C - 2), C - 2)
    st = step(st, 2, 3, C - 2, C - 2, f"{tag} E last")
    EX = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1),
          blk(3, m - 4 - A - 2 * C), blk(m - 2 - A - 2 * C, 4 * m)]
    prove_eq_state(st, EX, f"{tag} E exit")

    # ---- close: (2,2),(2,3); B3 seed reappears at {2} then {1}
    st = step(st, 2, 2, C, C, f"{tag} C1")
    S6 = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(2, 2),
          blk(4, m - 5 - A - 2 * C), blk(m - 3 - A - 2 * C, 4 * m)]
    prove_eq_state(st, S6, f"{tag} C1 form")

    # ---- C2 + rounds: cases t = 0 / t >= 1
    S6t0 = subst_var(S6, "t", 0)
    st = step(S6t0, 2, 3, C, C, f"{tag} t=0 C2")
    FIN0 = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(1, 1),
            blk(5, 4 * (A + 2 * C + 9))]
    prove_eq_state(st, FIN0, f"{tag} t=0 final")
    print(f"LD_SYMBOLIC {tag}: case t=0 proved")

    S6x = subst_var(S6, "t", T + 1)
    mm = A + 2 * C + 12 + 3 * T
    st = step(S6x, 2, 3, C, C, f"{tag} t>=1 C2")
    S7 = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(1, 1),
          blk(4, mm - 6 - A - 2 * C), blk(mm - 4 - A - 2 * C, 4 * mm)]
    prove_eq_state(st, S7, f"{tag} t>=1 C2 form")

    def R(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1),
                blk(1, 1 + u), blk(4 + u, mm - 6 - A - 2 * C - 2 * u),
                blk(mm - 4 - A - 2 * C - 2 * u, 4 * mm)]

    prove_eq_state(S7, R(aff(0)), f"{tag} R entry")
    st2 = step(R(U), 3, 3, 0, T - 1, f"{tag} R a generic")
    st2 = step(st2, 3, 4, 0, T - 1, f"{tag} R b generic")
    prove_eq_state(st2, R(U + 1), f"{tag} R preserves form")
    st = subst_u_state(R(T), T)
    st = step(st, 3, 3, T, T, f"{tag} R a last")
    st = step(st, 3, 4, T, T, f"{tag} R b last")
    FIN = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(1, T + 2),
           blk(6 + T, 4 * mm)]
    prove_eq_state(st, FIN, f"{tag} t>=1 final")
    print(f"LD_SYMBOLIC {tag}: case t>=1 proved")


# ----------------------------------------------------------------------
# Concrete cross-check: replay domain points with the published
# sym_apply and compare with the symbolic final form.
# ----------------------------------------------------------------------

def concrete_spot(s, a, c, t):
    from q20_extract import W_blocks, sym_apply
    m = a + c + 7 + 3 * t if s == 0 else a + 2 * c + 9 + 3 * t
    g = [(0, 0)] + [(0, 1)] * a + [(1, 1)] + [(1, 2)] * c \
        + [(2, 2), (2, 3)]
    if s == 1:
        g += [(2, 3)] * (c - 1) + [(2, 2), (2, 3)]
    g += [(3, 3), (3, 4)] * t
    st = W_blocks(m)
    for (i, j) in g:
        st = sym_apply(st, i, j)
        ok(st is not None,
           f"concrete spot s={s} ({a},{c},{t}): sym_apply None")

    def ev(f):
        return int(f.A * a + f.C * c + f.T * t + f.K)

    if s == 0:
        FIN = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, T),
               blk(4 + T, 4 * m)]
    else:
        FIN = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1),
               blk(1, 1 + T), blk(5 + T, 4 * m)]
    want = tuple((ev(lo), ev(hi)) for lo, hi in FIN)
    ok(tuple(st) == want,
       f"concrete spot s={s} ({a},{c},{t}): {tuple(st)} vs {want}")


def main():
    print("LD_SYMBOLIC preamble: universal grammar proof, "
          "exact affine decisions on a>c>=2, t>=0")
    for s in (0, 1):
        run_s(s)
    spots = [(0, 3, 2, 0), (0, 6, 2, 3), (0, 5, 4, 2),
             (0, 40, 39, 12), (1, 3, 2, 0), (1, 5, 2, 2),
             (1, 4, 3, 1), (1, 30, 25, 9)]
    for (s, a, c, t) in spots:
        concrete_spot(s, a, c, t)
        print(f"LD_SYMBOLIC concrete spot s={s} ({a},{c},{t}) OK")
    print(f"LD_SYMBOLIC_OK checks={CHECKS[0]}")
    LOG.append(f"LD_SYMBOLIC_OK checks={CHECKS[0]}")
    out = {"checks": CHECKS[0], "log": LOG}
    with open("ld-symbolic-log.json", "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
