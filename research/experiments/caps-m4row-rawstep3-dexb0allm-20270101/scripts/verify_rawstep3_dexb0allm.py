#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_rawstep3_dexb0allm.py - K8397 kit: Theorem DEXB0-ALLM.

THEOREM DEXB0-ALLM (universal, all M >= 13):
  d_exact b0(M) > 0 for every M >= 13, where
  d_exact b0 = D_exact(2) = NUM_X(2) - DEN_X(2) is the V-MONO corner
  numerator of the u=3 RAW-STEP-3 program at the anchor step
  (v,c) = (2,2) -> (3,3):
    NUM_X(x) = prod_{k=1..T3}(k+T3*x) * (3+3x)(4+3x)(5+3x)
               * Psi3(x+1,x+1) * Psi2(x,x)
    DEN_X(x) = prod_{k=1..T2}(k+T2*x) * (4+4x)(5+4x)(6+4x)(7+4x)
               * Psi3(x,x) * Psi2(x+1,x+1)
  (T2 = M+3, T3 = M+4; margin(v+1,v+1)/margin(v,v) = NUM_X(v)/DEN_X(v),
  K8388/K8394/K8395 lineage).  K8395 A8 verified d_exact b0 > 0 only on
  M in 13..24; this kit removes the band restriction.

Proof chain (each step machine-verified):
  D1  IDENTITY: d_exact b0 = 990*p3*Psi_3(3,3)Psi_2(2,2)
        - 32760*p2*Psi_3(2,2)Psi_2(3,3),
      p3 = (3T3)!/(2T3)!, p2 = (3T2)!/(2T2)! (exact for M >= 13,
      tied to the Psi tables and, for M in {13..16}, to the pinned
      D_exact b0 values of the published K8395 kit).
  D2  BRPOS: Psi_u = (tv+t-4)!/(tv)! * Br_u at the four corner points
      (u,v,c) in {(3,3,3),(2,2,2),(3,2,2),(2,3,3)} (all in the B=0
      region for M >= 13), and Br_u there is positive for ALL M >= 13:
      shifted 1D certificates (M -> M+13), 6 monomials each, all
      coefficients >= 0, constants 238552500 / 48869760 / 61968672 /
      186672096 > 0.
  D3  LHS >= 1: dividing d_exact b0 > 0 by the positive quantity
      32760*p2*Psi_3(2,2)Psi_2(3,3) gives LHS > RHS with
        LHS = Psi_3(3,3)Psi_2(2,2) / (Psi_3(2,2)Psi_2(3,3)),
        RHS = (32760/990) * p2/p3.
      After the exact factorial cancellation
        LHS = F' * Br_3(3,3)Br_2(2,2) / (Br_3(2,2)Br_2(3,3)),
        F' = (4M+9)(4M+10)(4M+11)(4M+12)(2M+7)(2M+8)
             / ((3M+6)(3M+7)(3M+8)(3M+10)(3M+11)(3M+12)),
      so LHS >= 1 iff N(M) := fnum*Br_3(3,3)Br_2(2,2)
        - fden*Br_3(2,2)Br_2(3,3) >= 0 (fnum/fden = F'), and N has a
      shifted 1D certificate (M -> M+13): 17 monomials, ALL
      coefficients >= 0, constant 58838598932977299469824000 > 0.
      Hence LHS > 1 for all M >= 13.
  D4  RHS < 1: p2/p3 = (2T2+1)(2T2+2)/((3T2+1)(3T2+2)(3T2+3))
      =: h(T2), and h is decreasing for x >= 16 (shifted certificate
      x -> x+16, 5 monomials, all >= 0, constant 9543528 > 0), so
      RHS(M) <= RHS(13) = 52/175 < 1 for all M >= 13.
  D5  FINAL: LHS > 1 > 52/175 >= RHS, hence d_exact b0 > 0 for ALL
      M >= 13; direct exact confirmation on M in 13..60.

Stdlib only. Exact arithmetic. Deterministic.

Usage: python3 verify_rawstep3_dexb0allm.py [--json OUT.json]
"""
import json, sys, time
from fractions import Fraction
from math import comb, factorial

# pinned D_exact b0 values from the published K8395 kit (Part B slices)
PINNED_DEXB0 = {
    13: 39613836731583936318399253084228237280989567703022693828927891036909209439436800000000000,
    14: 102513651243039804441857097285875216747354145231396892044974062654149183965123680665600000000000,
    15: 310372089021396719625632211441312347457711352287222790038870061349012192517497872535519232000000000000,
    16: 1091390467822854999292292496395668098369632822991279450205695984275035776885582013136828891136000000000000000,
}

# ---------------------------------------------------------------- engine
def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def NumL_a(a, t, v):
    """CAPS cross-divisor counting engine (K8331 lineage, 6-term form)."""
    N = t*(v+1); tv = t*v
    t1 = prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,4))
    t2 = (t-1)*t*prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,3))
    t3 = tv*prodr(N-j for j in range(1,a))
    t4 = (t-a)*t*prodr(N-j for j in range(1,a))
    t5 = prodr(tv-i for i in range(0,a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0,a-1))
    return 4*t1+2*t2-2*t3-t4-2*t5-t6

def a_of(v, c, M):
    return (M+1)*v - c + (M+1)

# ------------------------------------------------------- polynomial tools
def padd(*ps):
    r = {}
    for p in ps:
        for k, x in p.items(): r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x != 0}
def pmul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            r[(i+k, j+l)] = r.get((i+k, j+l), 0) + a*b
    return {k: x for k, x in r.items() if x != 0}
def pcon(cc, p): return {(i,j): cc*a for (i,j),a in p.items() if cc*a != 0}
def K(n): return {(0,0): n}
V = {(1,0): 1}; C = {(0,1): 1}
def pev2(p, v, c): return sum(a*(v**i)*(c**j) for (i,j),a in p.items())
def subst(p, vexpr, cexpr):
    r = {}
    for (i, j), a in p.items():
        t = {(0,0): a}
        for _ in range(i): t = pmul(t, vexpr)
        for _ in range(j): t = pmul(t, cexpr)
        for k, x in t.items(): r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x != 0}
def to1d(p):
    r = {}
    for (i,j), a in p.items():
        if j != 0: raise AssertionError("stray c-degree %d,%d" % (i,j))
        r[(i,)] = r.get((i,), 0) + a
    return {k: x for k, x in r.items() if x != 0}
def mul1(*ps):
    r = {(0,): 1}
    for p in ps:
        t = {}
        for (i,), a in r.items():
            for (k,), b in p.items():
                t[(i+k,)] = t.get((i+k,), 0) + a*b
        r = {k: x for k, x in t.items() if x != 0}
    return r
def lin1(c, k): return {(0,): c, (1,): k}
def ev1(p, v): return sum(a*(v**i) for (i,),a in p.items())

# ------------------------------------------ general-M closed form (K8384)
def build_psi(M_, u):
    t = M_+1+u
    T = pcon(t, V)
    A = {(0,0): 1}
    for k in range(1, t-3):
        A = pmul(A, padd(T, K(k)))
    Q4 = pmul(pmul(pmul(T, padd(T, K(-1))), padd(T, K(-2))), padd(T, K(-3)))
    Q3 = pmul(pmul(T, padd(T, K(-1))), padd(T, K(-2)))
    R3 = pmul(pmul(padd(T, K(t-1)), padd(T, K(t-2))), padd(T, K(t-3)))
    w = padd(pcon(M_-1, V), pcon(-1, C), K(-u))
    Br = padd(pcon(4, Q4), pcon(2*(t-1)*t, Q3), pcon(t, pmul(w, R3)))
    L = padd(pcon(2*u, V), pcon(2, C), K(2*(-M_) + (t-1)*t))
    UVC = padd(pcon(u, V), C)
    B = {(0,0): 1}
    for k in range(-M_+1, u+1):
        B = pmul(B, padd(UVC, K(k)))
    AB = pmul(A, Br)
    return AB, padd(pcon(1, AB), pcon(-1, pmul(L, B)))

def Br_cf(u, v, c, M):
    t = M+1+u; T = t*v
    return (4*T*(T-1)*(T-2)*(T-3)
            + 2*(t-1)*t*T*(T-1)*(T-2)
            + t*((M-1)*v-c-u)*(T+t-1)*(T+t-2)*(T+t-3))

def Psi_cf(u, v, c, M):
    t = M+1+u
    return factorial(t*v+t-4)//factorial(t*v)*Br_cf(u, v, c, M)

# --------------------------------------------------- 1D dict poly helpers
def mul1d(*ps):
    r = {0: 1}
    for p in ps:
        t = {}
        for i, a in r.items():
            for k, b in p.items():
                t[i+k] = t.get(i+k, 0) + a*b
        r = {k: x for k, x in t.items() if x != 0}
    return r
def add1d(*ps):
    r = {}
    for p in ps:
        for k, x in p.items(): r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x != 0}
def con1d(cc, p): return {k: cc*x for k, x in p.items() if cc*x != 0}
def lin1d(c, k): return {0: c, 1: k}   # c + k*x
def ev1d(p, x): return sum(a*(x**i) for i, a in p.items())
def shift1d(p, s):
    """compose p with (x+s): all coefficients of the shifted polynomial"""
    r = {}
    for j, a in p.items():
        for i in range(j+1):
            c = a * comb(j, i) * (s**(j-i))
            if c: r[i] = r.get(i, 0) + c
    return {k: x for k, x in r.items() if x != 0}

def Br_poly1d(u, v, c):
    """Br_u(v,c) as an exact 1D polynomial in M (stdlib dict arithmetic)."""
    t = add1d(lin1d(1+u, 1))                    # M + (1+u)
    T = mul1d(t, {0: v})                        # t*v (v constant)
    Tm1 = add1d(T, {0: -1}); Tm2 = add1d(T, {0: -2}); Tm3 = add1d(T, {0: -3})
    Q4 = mul1d(T, Tm1, Tm2, Tm3)
    Q3 = mul1d(T, Tm1, Tm2)
    R3 = mul1d(add1d(T, t, {0: -1}), add1d(T, t, {0: -2}), add1d(T, t, {0: -3}))
    w = lin1d(-v-c-u, v)                       # (M-1)v - c - u
    tm1 = add1d(t, {0: -1})
    return add1d(con1d(4, Q4), mul1d(con1d(2, mul1d(tm1, t)), Q3), mul1d(t, mul1d(w, R3)))

# ------------------------------------------------------------------ kit
COUNTS = {}
TOTAL = [0]
def check(cond, msg=""):
    TOTAL[0] += 1
    if not cond:
        raise AssertionError("CHECK FAILED: " + msg)

CORNERS = [(3, 3, 3), (2, 2, 2), (3, 2, 2), (2, 3, 3)]
BR_CONSTS = {(3,3,3): 238552500, (2,2,2): 48869760, (3,2,2): 61968672, (2,3,3): 186672096}

def dex_tables(M):
    """NUM_X/DEN_X construction from the Psi tables (K8395 A8 lineage)."""
    T2, T3 = M+3, M+4
    PSI2 = build_psi(M, 2)[1]; PSI3 = build_psi(M, 3)[1]
    Vp = padd(V, K(1))
    P21 = to1d(subst(PSI2, Vp, Vp)); P31 = to1d(subst(PSI3, Vp, Vp))
    P20 = to1d(subst(PSI2, V, V));   P30 = to1d(subst(PSI3, V, V))
    NUM_X = mul1(*[lin1(k, T3) for k in range(1, T3+1)],
                 lin1(3,3), lin1(4,3), lin1(5,3), P31, P20)
    DEN_X = mul1(*[lin1(k, T2) for k in range(1, T2+1)],
                 lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4), P30, P21)
    return NUM_X, DEN_X

def dex_b0_cf(M):
    T2, T3 = M+3, M+4
    p3 = factorial(3*T3)//factorial(2*T3)
    p2 = factorial(3*T2)//factorial(2*T2)
    return (990*p3*Psi_cf(3,3,3,M)*Psi_cf(2,2,2,M)
            - 32760*p2*Psi_cf(3,2,2,M)*Psi_cf(2,3,3,M))

def d1():
    """D1-IDENT: d_exact b0 closed form == table value; pinned ties; engine tie."""
    for M in range(13, 25):
        NUM_X, DEN_X = dex_tables(M)
        dex2 = ev1(NUM_X, 2) - ev1(DEN_X, 2)
        cf = dex_b0_cf(M)
        check(dex2 == cf, "dexb0 cf M=%d" % M)
        check(dex2 > 0, "dexb0 > 0 M=%d" % M)
        if M in PINNED_DEXB0:
            check(dex2 == PINNED_DEXB0[M], "dexb0 pinned tie M=%d" % M)
        # engine connection: corner identity margin(3,3)/margin(2,2)
        a22 = a_of(2, 2, M); a33 = a_of(3, 3, M)
        m22 = Fraction(NumL_a(a22, M+4, 2), (M+4)*NumL_a(a22, M+3, 2))
        m33 = Fraction(NumL_a(a33, M+4, 3), (M+4)*NumL_a(a33, M+3, 3))
        check(Fraction(ev1(NUM_X, 2), ev1(DEN_X, 2)) == m33/m22,
              "corner identity M=%d" % M)

def d2():
    """D2-BRPOS: Br corner positivity for ALL M >= 13 (shifted certificates)."""
    for (u, v, c) in CORNERS:
        p = Br_poly1d(u, v, c)
        # cross-tie with the integer closed form
        for M in range(13, 31):
            check(ev1d(p, M) == Br_cf(u, v, c, M), "Br poly tie M=%d" % M)
        ps = shift1d(p, 13)
        check(all(x >= 0 for x in ps.values()), "Br pos coeffs u=%d v=%d c=%d" % (u, v, c))
        check(ps.get(0, 0) == BR_CONSTS[(u, v, c)], "Br pos const u=%d v=%d c=%d" % (u, v, c))
        check(ps[0] > 0, "Br pos const > 0 u=%d v=%d c=%d" % (u, v, c))
    # Psi four-point values positive (tables + closed form), M in 13..30
    for M in range(13, 31):
        for (u, v, c) in CORNERS:
            PSI = build_psi(M, u)[1]
            check(pev2(PSI, v, c) == Psi_cf(u, v, c, M), "Psi cf tie M=%d u=%d" % (M, u))
            check(Psi_cf(u, v, c, M) > 0, "Psi > 0 M=%d u=%d v=%d c=%d" % (M, u, v, c))

def d3():
    """D3-LHS1: N(M) >= 0 for ALL M >= 13 (17-monomial shifted certificate)."""
    fnum = mul1d(*[lin1d(k, 4) for k in (9, 10, 11, 12)], lin1d(7, 2), lin1d(8, 2))
    fden = mul1d(*[lin1d(k, 3) for k in (6, 7, 8, 10, 11, 12)])
    B33 = Br_poly1d(3, 3, 3); B22 = Br_poly1d(2, 2, 2)
    B32 = Br_poly1d(3, 2, 2); B23 = Br_poly1d(2, 3, 3)
    N = add1d(mul1d(fnum, B33, B22), con1d(-1, mul1d(fden, B32, B23)))
    # cross-tie with direct integer computation
    for M in range(13, 31):
        lhs = 1
        for k in (9, 10, 11, 12): lhs *= 4*M+k
        lhs *= (2*M+7)*(2*M+8)
        rhs = 1
        for k in (6, 7, 8, 10, 11, 12): rhs *= 3*M+k
        check(ev1d(N, M) == lhs*Br_cf(3,3,3,M)*Br_cf(2,2,2,M)
                       - rhs*Br_cf(3,2,2,M)*Br_cf(2,3,3,M), "N tie M=%d" % M)
    Ns = shift1d(N, 13)
    check(len(Ns) == 17, "N monomial count %d" % len(Ns))
    check(all(x >= 0 for x in Ns.values()), "N coeffs nonneg")
    check(Ns.get(0, 0) == 58838598932977299469824000, "N const")
    check(Ns[0] > 0, "N const > 0")
    # LHS > 1 exact-fraction grid
    for M in range(13, 41):
        lhs = Fraction(Psi_cf(3,3,3,M)*Psi_cf(2,2,2,M),
                      Psi_cf(3,2,2,M)*Psi_cf(2,3,3,M))
        check(lhs > 1, "LHS > 1 M=%d" % M)

def d4():
    """D4-RHS: RHS(M) <= 52/175 < 1 for ALL M >= 13."""
    # h(x) = (2x+1)(2x+2)/((3x+1)(3x+2)(3x+3)) decreasing for x >= 16:
    # h(x+1) <= h(x) iff
    #   (2x+1)(2x+2)(3x+4)(3x+5)(3x+6) >= (2x+3)(2x+4)(3x+1)(3x+2)(3x+3)
    D = add1d(mul1d(*[lin1d(k, 2) for k in (1, 2)], *[lin1d(k, 3) for k in (4, 5, 6)]),
              con1d(-1, mul1d(*[lin1d(k, 2) for k in (3, 4)], *[lin1d(k, 3) for k in (1, 2, 3)])))
    for x in range(16, 61):
        check(ev1d(D, x) >= 0, "h-mono direct x=%d" % x)
    Ds = shift1d(D, 16)
    check(len(Ds) == 5, "h-mono monomial count %d" % len(Ds))
    check(all(x >= 0 for x in Ds.values()), "h-mono coeffs nonneg")
    check(Ds.get(0, 0) == 9543528, "h-mono const")
    check(Ds[0] > 0, "h-mono const > 0")
    # RHS(13) = 52/175 < 1; RHS decreasing in M
    check(Fraction(32760*1122, 990*124950) == Fraction(52, 175), "RHS(13) value")
    check(Fraction(52, 175) < 1, "RHS(13) < 1")
    for M in range(13, 61):
        T2 = M+3
        rhs = Fraction(32760*(2*T2+1)*(2*T2+2), 990*(3*T2+1)*(3*T2+2)*(3*T2+3))
        check(rhs <= Fraction(52, 175), "RHS <= RHS(13) M=%d" % M)
        check(rhs < 1, "RHS < 1 M=%d" % M)

def d5():
    """D5-FINAL: chain assembly + direct confirmation, M in 13..60."""
    for M in range(13, 61):
        lhs = Fraction(Psi_cf(3,3,3,M)*Psi_cf(2,2,2,M),
                      Psi_cf(3,2,2,M)*Psi_cf(2,3,3,M))
        T2 = M+3
        rhs = Fraction(32760*(2*T2+1)*(2*T2+2), 990*(3*T2+1)*(3*T2+2)*(3*T2+3))
        check(lhs > 1, "chain LHS > 1 M=%d" % M)
        check(rhs < 1, "chain RHS < 1 M=%d" % M)
        check(lhs > rhs, "chain LHS > RHS M=%d" % M)
        d = dex_b0_cf(M)
        check(d > 0, "dexb0 direct > 0 M=%d" % M)

GATES = [
    ("D1-IDENT", d1), ("D2-BRPOS", d2), ("D3-LHS1", d3),
    ("D4-RHS", d4), ("D5-FINAL", d5),
]

def main():
    t0 = time.time()
    for name, fn in GATES:
        tg = time.time()
        n0 = TOTAL[0]
        fn()
        COUNTS[name] = TOTAL[0] - n0
        sys.stderr.write("%s: %d checks (%.1fs)\n" % (name, COUNTS[name], time.time()-tg))
    elapsed = time.time() - t0
    total = TOTAL[0]
    sys.stderr.write("\n")
    print("KIT: verify_rawstep3_dexb0allm (K8397)")
    print("THEOREM: DEXB0-ALLM  d_exact b0 > 0 for ALL M >= 13")
    print("  (d_exact b0 = D_exact(2), the u=3 V-MONO corner numerator at (2,2)->(3,3);")
    print("   K8395 A8 had verified only M in 13..24)")
    for name, _ in GATES:
        print("  %-10s %6d" % (name, COUNTS[name]))
    print("TOTAL     %6d checks, 0 failures" % total)
    print("ELAPSED   %.1f s" % elapsed)
    print("ALL GATES PASS")
    if "--json" in sys.argv:
        out = {
            "kit": "verify_rawstep3_dexb0allm",
            "theorems": ["DEXB0-ALLM"],
            "claims": {
                "dexb0_allm": "d_exact b0(M) > 0 for every M >= 13 "
                              "(identity D1 + Br corner positivity D2 + LHS>1 certificate D3 "
                              "+ RHS<1 monotonicity D4 + chain D5)",
            },
            "gates": COUNTS,
            "total_checks": total,
            "failures": 0,
            "all_gates_pass": True,
            "elapsed_seconds": round(elapsed, 2),
        }
        path = sys.argv[sys.argv.index("--json") + 1]
        with open(path, "w") as f:
            json.dump(out, f, indent=1)
        print("JSON written to %s" % path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
