#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_rawstep4_mstructure.py - M-dependence structure survey kit for the
RAW-STEP-4 certificate families (K8396, 0330z fast lane, third batch).

CONTEXT.  K8390/K8391/K8392 proved RAW-STEP-4 (s4 > (M+5)*s3) for
M in {5..12} via a fixed certificate architecture per slice:
  (P3) Psi3/Psi4 > 0 via e0=1 quadrant certificates (+ strips),
  (P4) R-MONO via the Delta4 offset-0 single all-nonneg quadrant,
  (P5) V-MONO via the D4_exact all-nonneg 1D certificate,
  (P6) FINAL chain margin(v,c) >= margin(v,v) >= margin(2,2) > 1.
This kit surveys HOW THOSE FAMILIES DEPEND ON M and pins the
structure needed for a general-M induction:

LEMMA DELTA4-ORIGIN (universal, every M >= 2; PROVED by the
algebraic derivation in README.md, machine cross-checked here):
    Delta4(0,0) = 20*(M+4)!*(M+5)!  > 0,
via the point evaluations (valid for every M >= 2)
    Psi_u(0,0) = -u*(M+1+u)!,
    Psi_u(0,1) = -(u+1)*(M+1+u)!   (u in {3,4}),
both from the build_psi product structure (B(0,0) = B(0,1) = 0 for
M >= 2 / M >= 1 resp., A*Br = -(u+c)*(M+1+u)! at (0,c)).  Hence also
b00(M+1)/b00(M) = (M+5)(M+6) for every M >= 2.  M=1 is the sole
exception (B(0,1) != 0 there; b00(1) = 3456000 = 2*20*5!*6!).

CENSUS FACTS (machine-verified finite bands, NOT universal claims):
  - Delta4 offset-0 quadrant: 14 negative entries at M=0, ZERO
    negative entries for EVERY M in {1..30}  (so the R-MONO
    machinery never fails past M=0, including the boundary slices
    M in {1..4} where RAW-STEP-4 itself fails on boundary boards);
    degree 2M+10 throughout.
  - Psi3/Psi4 e0=1 quadrants: negatives 6/9 (M=0), 2/2 (M=1),
    1/1 (M=2), ZERO for EVERY M in {3..30}; Psi3 b00 < 0 exactly
    for M in {0,1,2} (the positivity failure starts at the
    quadrant origin); degrees M+4 / M+5.
  - D4_exact: 15 negative coefficients at M=0, ZERO for EVERY
    M in {1..30}; degree 3M+18 (M=0 exceptional: 14).
  - Anchor margin(2,2)(M) EXACT for M in {1..40}: <= 1 for
    M in {1..4}, > 1 for M in {5..40}; STRICTLY INCREASING on
    [2..40]; M in {5..12} match the published K8390/K8391/K8392
    anchors exactly (cross-kit regression).

CONJECTURE RAW-STEP-4-GEN (stated in K8396; census-backed):
  (a) Delta4 offset-0 quadrant all-nonneg for every M >= 1,
  (b) D4_exact all-nonneg for every M >= 1,
  (c) Psi quadrants (e0=1) all-nonneg for every M >= 3,
  (d) margin(2,2)(M) strictly increasing for M >= 2.
(a)-(d) plus the proved chain (P3)-(P6) imply RAW-STEP-4 for ALL
M >= 5, i.e. the full conjecture RAW-STEP-4-M>=5 (K8389).

Machinery: identical to the published K8392 kit (K8331 lineage
NumL engine, general-M closed forms).  stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.

Gates (fail-closed):
  G1-ENGINE   closed forms vs raw engine (M in 1..12, v in 2..10)
  G2-PSIPT    Psi_u(0,0), Psi_u(0,1) point identities, M in 2..30
  G3-B00      Delta4(0,0) == 20(M+4)!(M+5)!, M in 2..30 (lemma
              cross-check) + M=1 exception pinned + ratio corollary
  G4-QUAD     Delta4 offset-0 quadrants M in 0..30: nneg pattern,
              degrees, b00 via newton2d (cross-checks G3)
  G5-PSI      Psi3/Psi4 e0=1 quadrants M in 0..30: nneg pattern,
              degrees, b00 sign pattern
  G6-D4EXACT  D4_exact certificates M in 0..30: nneg pattern, degs
  G7-ANCHOR   pinned exact anchors M in 1..40, gt1 iff M >= 5,
              strict increase on [2..39], K8390/91/92 regression

Run: python3 verify_rawstep4_mstructure.py [--json OUT.json]
"""

import sys, json, time
from fractions import Fraction
from math import comb, factorial

from math import comb, factorial
from fractions import Fraction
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

def tail5(a, v, u, M):
    """K8365 Lemma TAIL-5TERM general-u identity."""
    r = (a-1) % (v+1)
    t = M+1+u
    N = t*(v+1); tv = t*v
    P = prodr(N-j for j in range(4, a))
    R3 = prodr(N-j for j in range(1, 4))
    Q3 = prodr(tv-i for i in range(0, 4))
    Q2 = prodr(tv-i for i in range(0, 3))
    w = (M-2)*v + r - u
    t5 = prodr(tv-i for i in range(0, a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0, a-1))
    return P*(4*Q3 + 2*(t-1)*t*Q2 + t*R3*w) - 2*t5 - t6

def a_of(M, v, c):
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
def pcon(cc, p): return {(i,j): cc*a for (i,j),a in p.items()}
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
def newton2d(p, N):
    vals = [[pev2(p, i, j) for j in range(N)] for i in range(N)]
    tab = {}
    for i in range(N):
        for j in range(N):
            s = 0
            for m in range(i+1):
                ci = (-1)**(i-m)*comb(i, m)
                for n in range(j+1):
                    s += ci*(-1)**(j-n)*comb(j, n)*vals[m][n]
            tab[(i,j)] = s
    return tab
def recon2d(tab, x, y):
    return sum(b*comb(x, i)*comb(y, j) for (i,j), b in tab.items())
def newton1d(p, v0):
    d = max(i for (i,) in p)
    vals = [ev1(p, v0+m) for m in range(d+1)]
    b = []
    for i in range(d+1):
        s = 0
        for m in range(i+1):
            s += (-1)**(i-m)*comb(i, m)*vals[m]
        b.append(s)
    return b, d
def recon1d(b, v0, v):
    return sum(bi*comb(v-v0, i) for i, bi in enumerate(b))

# --------------------------------------------- general-M closed form (K8384 scope)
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


# ---------------------------------------------------------------- pinned
PINNED_ANCHORS = {
    1: (116, 251),
    2: (3313, 8772),
    3: (95430, 149591),
    4: (47114463, 55560869),
    5: (10795325, 10054023),
    6: (30654907, 23193336),
    7: (5524477157, 3467012248),
    8: (42492852200, 22490229027),
    9: (133375382817, 60357289447),
    10: (935686813595, 366266408144),
    11: (1770611, 605514),
    12: (27805482, 8379553),
    13: (1844675, 493623),
    14: (2032232, 486129),
    15: (5053125, 1087034),
    16: (31058072, 6040853),
    17: (17276176, 3052959),
    18: (372390, 60053),
    19: (65368349, 9658558),
    20: (35084650, 4767243),
    21: (304567461, 38186239),
    22: (810236, 94029),
    23: (114072445, 12288822),
    24: (78854316, 7906717),
    25: (221017850, 20678567),
    26: (197822614, 17310111),
    27: (10314327, 845938),
    28: (369014390, 28424851),
    29: (185542861, 13448877),
    30: (758106000, 51801113),
    31: (3226681, 208194),
    32: (2038112032, 124376343),
    33: (213459060, 12338963),
    34: (16038994, 879463),
    35: (3080756275, 160459026),
    36: (501425778, 24839347),
    37: (1328572619, 62672701),
    38: (322260500, 14493297),
    39: (318227202, 13659919),
    40: (146916500, 6025509),
}

# ---------------------------------------------------------------- gates
TOTAL = [0]
FAIL = []
def check(cond, msg=""):
    TOTAL[0] += 1
    if not cond:
        FAIL.append(msg)
        print("FAIL: %s" % msg)

GATES = []
def gate(name):
    def deco(f):
        GATES.append((name, f))
        return f
    return deco

@gate("G1-ENGINE")
def g1():
    for M in range(1, 13):
        _, PSI3 = build_psi(M, 3)
        _, PSI4 = build_psi(M, 4)
        for v in range(2, 11):
            for c in range(0, v+1):
                a = (M+1)*v - c + (M+1)
                s3 = Fraction(factorial((M+4)*v), factorial(3*v+c+3)) * pev2(PSI3, v, c)
                s4 = Fraction(factorial((M+5)*v), factorial(4*v+c+4)) * pev2(PSI4, v, c)
                check(s3 == NumL_a(a, M+4, v), "s3 cf M=%d v=%d c=%d" % (M, v, c))
                check(s4 == NumL_a(a, M+5, v), "s4 cf M=%d v=%d c=%d" % (M, v, c))

@gate("G2-PSIPT")
def g2():
    # Psi_u(0,0) = -u*(M+1+u)!, Psi_u(0,1) = -(u+1)*(M+1+u)! for M >= 2
    for M in range(2, 31):
        for u in (3, 4):
            _, P = build_psi(M, u)
            check(pev2(P, 0, 0) == -u*factorial(M+1+u),
                  "Psi%d(0,0) M=%d" % (u, M))
            check(pev2(P, 0, 1) == -(u+1)*factorial(M+1+u),
                  "Psi%d(0,1) M=%d" % (u, M))

def delta4_poly(M):
    _, PSI3 = build_psi(M, 3)
    _, PSI4 = build_psi(M, 4)
    Cp = padd(C, K(1))
    return padd(
        pmul(pmul(padd(pcon(4,V), C, K(5)), PSI4), subst(PSI3, V, Cp)),
        pcon(-1, pmul(pmul(padd(pcon(3,V), C, K(4)), subst(PSI4, V, Cp)), PSI3)),
    )

@gate("G3-B00")
def g3():
    for M in range(2, 31):
        D = delta4_poly(M)
        check(pev2(D, 0, 0) == 20*factorial(M+4)*factorial(M+5),
              "Delta4(0,0) lemma M=%d" % M)
    # M=1 exception and ratio corollary
    D1 = delta4_poly(1)
    check(pev2(D1, 0, 0) == 3456000, "Delta4(0,0) M=1 exception")
    check(3456000 == 2*20*factorial(5)*factorial(6), "M=1 factor-2 form")
    for M in range(2, 30):
        r = Fraction(20*factorial(M+5)*factorial(M+6), 20*factorial(M+4)*factorial(M+5))
        check(r == (M+5)*(M+6), "b00 ratio corollary M=%d" % M)

@gate("G4-QUAD")
def g4():
    for M in range(0, 31):
        D = delta4_poly(M)
        deg = max(i+j for (i,j) in D)
        check(deg == 2*M+10, "Delta4 deg M=%d" % M)
        tab = newton2d(subst(D, padd(C, K(0), V), C), deg+1)
        vals = list(tab.values())
        nneg = sum(1 for x in vals if x < 0)
        if M == 0:
            check(nneg == 14, "Delta4 nneg M=0")
            check(tab[(0,0)] == 207360, "Delta4 b00 M=0")
        else:
            check(nneg == 0, "Delta4 nneg M=%d" % M)
            if M == 1:
                check(tab[(0,0)] == 3456000, "Delta4 b00 M=1")
            else:
                check(tab[(0,0)] == 20*factorial(M+4)*factorial(M+5),
                      "Delta4 b00 M=%d" % M)

@gate("G5-PSI")
def g5():
    expected = {0: (6, 9), 1: (2, 2), 2: (1, 1)}
    for M in range(0, 31):
        for u, name in ((3, "Psi3"), (4, "Psi4")):
            _, P = build_psi(M, u)
            deg = max(i+j for (i,j) in P)
            check(deg == M+1+u, "%s deg M=%d" % (name, M))
            tab = newton2d(subst(P, padd(C, K(1), V), C), deg+1)
            vals = list(tab.values())
            nneg = sum(1 for x in vals if x < 0)
            if M in expected:
                check(nneg == expected[M][u-3], "%s nneg M=%d" % (name, M))
            else:
                check(nneg == 0, "%s nneg M=%d" % (name, M))
            if M <= 2:
                check(tab[(0,0)] < 0, "%s b00<0 M=%d" % (name, M))
            else:
                check(tab[(0,0)] > 0, "%s b00>0 M=%d" % (name, M))

def d4_exact_data(M):
    _, PSI3 = build_psi(M, 3)
    _, PSI4 = build_psi(M, 4)
    Vp = padd(V, K(1))
    T3, T4 = M+4, M+5
    P31 = to1d(subst(PSI3, Vp, Vp)); P41 = to1d(subst(PSI4, Vp, Vp))
    P30 = to1d(subst(PSI3, V, V));   P40 = to1d(subst(PSI4, V, V))
    NUM = mul1(*[lin1(k, T4) for k in range(1, T4+1)],
               *[lin1(k, 4) for k in range(4, 8)], P41, P30)
    DEN = mul1(*[lin1(k, T3) for k in range(1, T3+1)],
               *[lin1(k, 5) for k in range(5, 10)], P40, P31)
    DEX = {}
    for (i,), x in NUM.items(): DEX[(i,)] = DEX.get((i,), 0) + x
    for (i,), x in DEN.items(): DEX[(i,)] = DEX.get((i,), 0) - x
    DEX = {k: x for k, x in DEX.items() if x != 0}
    b, d = newton1d(DEX, 2)
    return b, d

@gate("G6-D4EXACT")
def g6():
    for M in range(0, 31):
        b, d = d4_exact_data(M)
        nneg = sum(1 for x in b if x < 0)
        if M == 0:
            check(nneg == 15, "D4_exact nneg M=0")
            check(d == 14, "D4_exact deg M=0")
            check(b[0] == -71383767417667584000, "D4_exact b0 M=0 (all 15 coeff negative)")
        else:
            check(nneg == 0, "D4_exact nneg M=%d" % M)
            check(d == 3*M+18, "D4_exact deg M=%d" % M)
            check(b[0] > 0, "D4_exact b0>0 M=%d" % M)

@gate("G7-ANCHOR")
def g7():
    def margin_anchor(M):
        a = 3*M+1
        return Fraction(NumL_a(a, M+5, 2), (M+5)*NumL_a(a, M+4, 2))
    prev = None
    for M in range(1, 41):
        m = margin_anchor(M)
        n, d = PINNED_ANCHORS[M]
        check(m == Fraction(n, d), "anchor exact M=%d" % M)
        check((m > 1) == (M >= 5), "anchor gt1 pattern M=%d" % M)
        if prev is not None and M >= 3:
            check(m > prev, "anchor strictly increasing M=%d" % M)
        prev = m
    # cross-kit regression: published K8390/K8391/K8392 anchors
    published = {
        5: (10795325, 10054023), 6: (30654907, 23193336),
        7: (5524477157, 3467012248), 8: (42492852200, 22490229027),
        9: (133375382817, 60357289447), 10: (935686813595, 366266408144),
        11: (1770611, 605514), 12: (27805482, 8379553),
    }
    for M, (n, d) in published.items():
        check(margin_anchor(M) == Fraction(n, d), "published anchor M=%d" % M)

def main():
    t0 = time.time()
    counts = {}
    for name, f in GATES:
        T0 = TOTAL[0]
        t1 = time.time()
        f()
        counts[name] = TOTAL[0] - T0
        sys.stderr.write("%s: %d checks (%.1fs)\n" % (name, counts[name], time.time()-t1))
    elapsed = time.time() - t0
    total = TOTAL[0]
    sys.stderr.write("\n")
    print("KIT: verify_rawstep4_mstructure")
    print("LEMMA DELTA4-ORIGIN: Delta4(0,0) = 20(M+4)!(M+5)! for every M >= 2")
    print("CENSUS: Delta4 offset-0 all-nonneg M in {1..30}; Psi quadrants all-nonneg M in {3..30};")
    print("        D4_exact all-nonneg M in {1..30}; anchors exact M in {1..40}, gt1 iff M>=5,")
    print("        strictly increasing on [2..40]")
    for name, _ in GATES:
        print("%-10s %7d checks" % (name, counts[name]))
    print("TOTAL     %7d checks, %d failures" % (total, len(FAIL)))
    print("ELAPSED   %.1f s" % elapsed)
    print("ALL GATES PASS" if not FAIL else "GATE FAILURES: %d" % len(FAIL))
    if len(sys.argv) >= 3 and sys.argv[1] == "--json":
        out = {
            "kit": "verify_rawstep4_mstructure",
            "lemma": "Delta4(0,0) = 20*(M+4)!*(M+5)! for every M >= 2",
            "census": {
                "delta4_offset0_all_nonneg_band": [1, 30],
                "psi_quadrant_all_nonneg_band": [3, 30],
                "d4_exact_all_nonneg_band": [1, 30],
                "anchor_exact_band": [1, 40],
                "anchor_gt1_iff_M_ge_5": True,
                "anchor_strictly_increasing_band": [2, 40],
                "M0_exceptional": {"delta4_nneg": 14, "psi3_nneg": 6, "psi4_nneg": 9,
                                   "d4_exact_nneg": 15},
                "degrees": {"psi3": "M+4", "psi4": "M+5", "delta4": "2M+10",
                            "d4_exact": "3M+18 (M=0: 14)"},
            },
            "anchors": {str(M): {"num": n, "den": d} for M, (n, d) in PINNED_ANCHORS.items()},
            "gates": counts,
            "total_checks": total,
            "failures": len(FAIL),
            "all_gates_pass": not FAIL,
            "elapsed_seconds": round(elapsed, 3),
        }
        with open(sys.argv[2], "w") as f:
            json.dump(out, f)
        print("JSON written to %s" % sys.argv[2])
    sys.exit(0 if not FAIL else 1)

if __name__ == "__main__":
    main()
