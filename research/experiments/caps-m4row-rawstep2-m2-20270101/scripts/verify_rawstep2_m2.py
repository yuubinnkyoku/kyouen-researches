#!/usr/bin/env python3
"""verify_rawstep2_m2.py - Theorem RAW-STEP-2-M2 + reduction/structure kit
(0115z fast lane, 2027-01-01).

TARGET. Conjecture RAW-STEP-2 of the caps m=4 row program:
    s2 > (M+3)*s1    for all v >= 2, a >= 6
(s_u = NumL_a(M+1+u, v), M = floor((a-1)/(v+1)), r = (a-1) mod (v+1),
c = v - r).  It implies G-CONV (d_{M+3}(0) = s2 - (M+3)s1 + C(M+3,2)s0 > 0,
row-0 column-2 entry) because the s0 coefficient is positive, and hence
(via K8365 ROW-0-DOMINANCE (i) with n=2, K8362 BFP-ALL, K8367/K8368 G-STEP)
would close column-2 positivity in ALL rows.  It also implies the second
g-ascent step g(M+3) > g(M+2) since (M+3)/2 < M+3.

THIS KIT PROVES the M = 2 slice completely:

  Theorem RAW-STEP-2-M2 (M = 2, all v >= 2, all r in [0, v]):
    s2 > 5*s1.
  Proof chain (all steps machine-verified here):
    (P1) TAIL-5TERM (K8365 (5)): s_u = P_u*Br_u - corr_u, corr_u >= 0
         (t5, t6 >= 0 always), so s1 <= P1*Br1.
    (P2) corr2 = t5(2)*(2 + (M+2)(M+3)/delta2)   [t6(2)*delta2 identity]
         t5(2) = P2*Q3'_2*L2, L2 = prod_{x=delta2}^{tv2-4} x/(x+M+3)
               = (delta2)^{overline{5}} / (tv2-3)^{overline{5}}  [M=2]
         Br2 > 4*Q3'_2  (part2_2+part3_2 = C0(v) + r*t2*R3'_2, C0 Newton
         cert at v0=2 all-nonneg, slope > 0)
         => tau2 = corr2/(P2*Br2) <= rb2x :=
            2*(d+1)(d+2)(d+3)(d+4)(d+10) / (4*(tv2-3)(tv2-2)(tv2-1)tv2(tv2+1))
         (delta-cancellation: the 1/delta2 factor cancels the first rising
         factor; exact identity), with d = delta2 = 3v-2-r, tv2 = 5v.
    (P3) rb2x is increasing in delta2 (algebraic: numerator polynomial in d
         with positive step differences, denominator fixed) => decreasing
         in r; W2-bound factors F_0, F_v increase in r => worst case r = 0.
    (P4) W2 = P2/P1 = prod_{i=0}^{v} (N1-3+i)/(c+v+2+i)  [telescope, K8366
         hockey-stick at u-shift], factors decreasing in i
         (F_i - F_{i+1} = (N1-c-v-5)/(...) > 0), so
         W2 >= F_0 * F_v^v,  F_0 = (4v+1)/(2v+2), F_v = (5v+1)/(3v+2).
         F_0, F_v increasing in v (difference certs) and F_v >= 11/8 > 1
         => W2 >= Wb(3) = 6656/1331 for all v >= 3.
    (P5) ratio Br2/Br1 >= 2: Br2 - 2*Br1 is linear in r (only w_u depends
         on r), so its min on r in [0, v] is at an endpoint; both endpoint
         polynomials E0(v), EV(v) have all-nonneg Newton coefficients at
         v0=2 with positive constant terms (certs).
    (P6) rb2x(v, r=0) <= rb2x(3) = 187/1456 for all v >= 3
         (cross-multiplied polynomial cert at v0=3, all-nonneg coeffs).
    (P7) Final: Wb(3)*2*(1 - 187/1456) = 81216/9317 > 5 (exact constants).
         v = 2 (r in {0,1,2}): finite exact checks.
  Hence s2 >= P2*Br2*(1-rb2x) > 5*P1*Br1 >= 5*s1.

ALSO PROVED here (structure, all M >= 2):
  - Br2 > Br1 > 0: Br2-Br1 = A(M,v)*r + B(M,v), 2D Newton certs at
    (M0,v0)=(2,2) all-nonneg, A(2,2)=6960>0, B(2,2)=16296>0.
  - Br2 > 4*Q3'_2 for M >= 3 (part3_2 >= 0 since w_2 = (M-2)v+r-2 >= v-2
    >= 0, part2_2 > 0) and for M = 2 (cert above).
  - Exact reformulation: RAW-STEP-2 <=> W2*(Br2/Br1)*(1-tau2)/(1-tau1) >
    M+3 (s1 > 0 by G-STEP so 1-tau1 > 0).
  - tau_u decomposition + L_u rising-factorial closed forms (u=1,2).

CENSUS (computation, NOT proof): RAW-STEP-2 and G-CONV hold with 0
violations on v in [2,16] x a in [6,120], v=2 x a in [6,900], v in {3,4,5}
x a in [6,400]; worst margins 5235/3836 (RAW) and 5625/3836 (G-CONV), both
at the anchor (a,v,M,r) = (7,2,2,0).  M >= 3 sharp-chain worst point
(v,M,r) = (2,3,0) margin 47677/47476 with ratio >= 1 (needs per-M ratio
certs; next-session target).  11x11 empty board remains UNKNOWN, verdicts
not consumed, WIN/LOSS adjudication is the chain owner's prerogative.

All arithmetic exact (int / fractions.Fraction). stdlib only. Deterministic.
"""
import sys
import os
from fractions import Fraction
from math import comb

FAILURES = []
CHECKS = [0]
GATES = []

def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILURES.append(msg)
        print(f"FAIL: {msg}")
        return False
    return True

def gate(name):
    def deco(fn):
        fn.gate_name = name
        GATES.append(fn)
        return fn
    return deco

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

# ---------------------------------------------------------------- engine
def NumL_a(a, t, v):
    """Exact NumL_a row value at (t, v) (K8365 definitions; identical to the
    published K8368 kit engine)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def geom(a, u, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    t = M + 1 + u
    N = t * (v + 1)
    tv = t * v
    P = prodr(N - j for j in range(4, a))
    R3 = prodr(N - j for j in range(1, 4))
    Q3 = prodr(tv - i for i in range(0, 4))
    Q2 = prodr(tv - i for i in range(0, 3))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    w = (M - 2) * v + r - u
    part1 = 4 * Q3
    part2 = 2 * (t - 1) * t * Q2
    part3 = t * R3 * w
    Br = part1 + part2 + part3
    return dict(M=M, r=r, t=t, N=N, tv=tv, P=P, R3=R3, Q3=Q3, Q2=Q2,
                t5=t5, t6=t6, w=w, part1=part1, part2=part2, part3=part3, Br=Br)

def svals(a, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    c = v - r
    return M, r, c, NumL_a(a, M + 1, v), NumL_a(a, M + 2, v), NumL_a(a, M + 3, v)

def fallfact(n, k):
    r = 1
    for i in range(k):
        r *= n - i
    return r

# ------------------------------------------------------- cert helpers
def newton1d_coeffs(F, v0, deg):
    vals = [F(v0 + k) for k in range(deg + 1)]
    coeffs = []
    cur = vals
    for _ in range(deg + 1):
        coeffs.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return coeffs

def newton_cert1d(coeffs, F, v0, deg, v_hi, name, require_b0_pos=True):
    ok = check(all(b >= 0 for b in coeffs), f"{name} coeff-nonneg")
    if require_b0_pos:
        ok &= check(coeffs[0] > 0, f"{name} b0>0")
    else:
        ok &= check(coeffs[0] >= 0, f"{name} b0>=0")
    for v in range(v0, v_hi + 1):
        recon = sum(b * comb(v - v0, k) for k, b in enumerate(coeffs))
        ok &= check(recon == F(v), f"{name} recon v={v}")
    return ok

def newton2d_coeffs(F, x0, y0, dx, dy):
    vals = [[F(x0 + i, y0 + j) for j in range(dy + 1)] for i in range(dx + 1)]
    out = []
    for i in range(dx + 1):
        cur = [row[:] for row in vals]
        for _ in range(i):
            cur = [[cur[p + 1][q] - cur[p][q] for q in range(len(cur[0]))]
                   for p in range(len(cur) - 1)]
        cc = [rw[:] for rw in cur]
        coeffs = []
        for _ in range(dy + 1):
            coeffs.append(cc[0][0])
            cc = [[cc[p][q + 1] - cc[p][q] for q in range(len(cc[0]) - 1)]
                  for p in range(len(cc))]
        out.append(coeffs)
    return out

def newton_cert2d(coeffs, F, x0, y0, dx, dy, x_hi, y_hi, name):
    ok = check(all(all(b >= 0 for b in row) for row in coeffs), f"{name} coeff-nonneg")
    ok &= check(coeffs[0][0] > 0, f"{name} c00>0")
    for x in range(x0, x_hi + 1):
        for y in range(y0, y_hi + 1):
            recon = sum(coeffs[i][j] * comb(x - x0, i) * comb(y - y0, j)
                        for i in range(dx + 1) for j in range(dy + 1))
            ok &= check(recon == F(x, y), f"{name} recon x={x} y={y}")
    return ok

# =========================================================== G1 REG
@gate("G1-REG")
def g1():
    n = 0
    # published anchors
    s0 = NumL_a(7, 3, 2); s1 = NumL_a(7, 4, 2); s2 = NumL_a(7, 5, 2)
    check(Fraction(s1, s0) == Fraction(3836, 195), "anchor s1/s0")
    check(Fraction(s2, 5 * s1) == Fraction(5235, 3836), "anchor s2/(5s1)")
    n += 2
    # TAIL-5TERM identities u in {0,1,2} on grid
    for v in range(2, 13):
        for a in range(6, 60):
            for u in range(3):
                g = geom(a, u, v)
                su = NumL_a(a, g["t"], v)
                check(su == g["P"] * g["Br"] - 2 * g["t5"] - g["t6"],
                      f"tail5term v={v} a={a} u={u}")
                check(g["t5"] >= 0 and g["t6"] >= 0, f"corr-nonneg v={v} a={a} u={u}")
                n += 2
    return n

# =========================================================== G2 CENSUS
@gate("G2-CENSUS")
def g2():
    n = 0
    worst_raw = (None, None)
    worst_gconv = (None, None)
    viol = 0
    grids = [(range(2, 17), range(6, 121)), (range(2, 3), range(6, 901)),
             (range(3, 6), range(6, 401))]
    for vr, ar in grids:
        for v in vr:
            for a in ar:
                M, r, c, s0, s1, s2 = svals(a, v)
                if s2 <= (M + 3) * s1:
                    viol += 1
                    check(False, f"RAW census v={v} a={a}")
                d = s2 - (M + 3) * s1 + comb(M + 3, 2) * s0
                if d <= 0:
                    viol += 1
                    check(False, f"GCONV census v={v} a={a}")
                m1 = Fraction(s2, (M + 3) * s1)
                m2 = Fraction(s2 + comb(M + 3, 2) * s0, (M + 3) * s1)
                if worst_raw[0] is None or m1 < worst_raw[0]:
                    worst_raw = (m1, (v, a, M, r))
                if worst_gconv[0] is None or m2 < worst_gconv[0]:
                    worst_gconv = (m2, (v, a, M, r))
                n += 2
    check(viol == 0, "census violations")
    check(worst_raw[0] == Fraction(5235, 3836) and worst_raw[1] == (2, 7, 2, 0),
          f"RAW worst anchor {worst_raw}")
    check(worst_gconv[0] == Fraction(5625, 3836) and worst_gconv[1] == (2, 7, 2, 0),
          f"GCONV worst anchor {worst_gconv}")
    n += 3
    # direct column-2 check D(p,2) > 0 for all p in [0, M+1]
    for v in range(2, 11):
        for a in range(6, 81):
            M, r, c, s0, s1, s2 = svals(a, v)
            for p in range(0, M + 2):
                D = s2 - (p + 2) * s1 + comb(p + 2, 2) * s0
                check(D > 0, f"col2 v={v} a={a} p={p}")
                n += 1
    return n

# =========================================================== G3 REDUCE
@gate("G3-REDUCE")
def g3():
    n = 0
    # (i) RAW-STEP-2 => G-CONV (positive s0 coefficient), identity + implication
    for v in range(2, 15):
        for a in range(6, 90):
            M, r, c, s0, s1, s2 = svals(a, v)
            d = s2 - (M + 3) * s1 + comb(M + 3, 2) * s0
            check(comb(M + 3, 2) > 0, f"poscoef v={v} a={a}")
            if s2 > (M + 3) * s1:
                check(d > 0, f"raw->gconv v={v} a={a}")
            n += 2
    # (ii) weight identity (M+3)^{(M+1)} = ((M+3)/2) * (M+2)^{(M+1)}
    #      and g-ascent-2 equivalence
    for M in range(0, 51):
        check(fallfact(M + 3, M + 1) * 2 == (M + 3) * fallfact(M + 2, M + 1),
              f"weight-id M={M}")
        n += 1
    for v in range(2, 13):
        for a in range(6, 70):
            M, r, c, s0, s1, s2 = svals(a, v)
            # g(M+3) > g(M+2)  <=>  s2 > ((M+3)/2) s1
            g3v = Fraction(s2, fallfact(M + 3, M + 1))
            g2v = Fraction(s1, fallfact(M + 2, M + 1))
            lhs = s2 * 2 > (M + 3) * s1
            check(lhs == (g3v > g2v), f"gascent-equiv v={v} a={a}")
            # RAW-STEP-2 => g-ascent-2 (since (M+3)/2 < M+3 for M >= 0... M+3 >= 3 > (M+3)/2)
            if s2 > (M + 3) * s1:
                check(g3v > g2v, f"raw->gascent v={v} a={a}")
            n += 2
    # (iii) row-0 Newton entries positive on grid (BFP-ALL, G-STEP, G-CONV rows)
    for v in range(2, 15):
        for a in range(6, 90):
            M, r, c, s0, s1, s2 = svals(a, v)
            d1 = NumL_a(a, M + 1, v)                       # = s0 > 0 (BFP-ALL)
            d2 = s1 - (M + 2) * s0                          # > 0 (G-STEP)
            d3 = s2 - (M + 3) * s1 + comb(M + 3, 2) * s0    # > 0 (G-CONV, census)
            check(d1 > 0 and d2 > 0 and d3 > 0, f"row0newton v={v} a={a}")
            n += 1
    return n

# =========================================================== G4 STRUCT
@gate("G4-STRUCT")
def g4():
    n = 0
    for v in range(2, 15):
        for M in range(2, 22):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                c = v - r
                g1_ = geom(a, 1, v)
                g2_ = geom(a, 2, v)
                N1 = g1_["N"]
                # W2 telescope identity
                W2 = Fraction(g2_["P"], g1_["P"])
                tel = prodr([Fraction(N1 - 3 + i, c + v + 2 + i) for i in range(v + 1)])
                check(W2 == tel, f"W2-tel v={v} M={M} r={r}")
                # factor monotonicity F_i decreasing (N1 - c - v - 5 > 0)
                check(N1 - c - v - 5 > 0, f"F-mon v={v} M={M} r={r}")
                for i in range(v + 1):
                    if i < v:
                        Fi = Fraction(N1 - 3 + i, c + v + 2 + i)
                        Fj = Fraction(N1 - 2 + i, c + v + 3 + i)
                        check(Fi >= Fj, f"F-dec v={v} M={M} r={r} i={i}")
                n += 2 + v
                # W2 >= F_0 * F_v^v
                F0 = Fraction(N1 - 3, c + v + 2)
                Fv = Fraction(N1 - 3 + v, c + 2 * v + 2)
                check(W2 >= F0 * Fv ** v, f"W2-bound v={v} M={M} r={r}")
                n += 1
                # tau decomposition identities (u = 1, 2)
                for u in (1, 2):
                    gu = geom(a, u, v)
                    delta = (u + 1) * v - M - r
                    if delta >= 1:
                        check(gu["t6"] * delta == (M + u) * (M + 1 + u) * gu["t5"],
                              f"t6-id v={v} M={M} r={r} u={u}")
                        L = prodr([Fraction(x, x + M + 1 + u)
                                   for x in range(delta, gu["tv"] - 3)])
                        check(Fraction(gu["t5"], gu["P"] * gu["Q3"]) == L,
                              f"L-id v={v} M={M} r={r} u={u}")
                        # rising factorial closed form
                        num = den = 1
                        for i in range(M + 1 + u):
                            num *= delta + i
                            den *= gu["tv"] - 3 + i
                        check(L == Fraction(num, den),
                              f"L-rise v={v} M={M} r={r} u={u}")
                        n += 3
                # Br2 - Br1 linear in r; part2_2+part3_2 linear in r
                a0 = M * (v + 1) + 1
                g1b = geom(a0, 1, v)
                g2b = geom(a0, 2, v)
                A = g2b["t"] * g2b["R3"] - g1b["t"] * g1b["R3"]
                B = g2b["Br"] - g1b["Br"]
                check(g2_["Br"] - g1_["Br"] == A * r + B, f"AB-id v={v} M={M} r={r}")
                C0 = g2b["part2"] + g2b["part3"]
                check(g2_["part2"] + g2_["part3"] == C0 + r * g2_["t"] * g2_["R3"],
                      f"C0-id v={v} M={M} r={r}")
                n += 2
    return n

# =========================================================== G5 M2 CERT
def E0_m2(v):
    a = 2 * (v + 1) + 1
    g1 = geom(a, 1, v); g2 = geom(a, 2, v)
    return g2["Br"] - 2 * g1["Br"]

def EV_m2(v):
    a = 2 * (v + 1) + v + 1
    g1 = geom(a, 1, v); g2 = geom(a, 2, v)
    return g2["Br"] - 2 * g1["Br"]

def C0_m2(v):
    a = 2 * (v + 1) + 1
    g2 = geom(a, 2, v)
    return g2["part2"] + g2["part3"]

def rb2x_m2(v, r):
    """Sharp relb bound at M=2: exact closed form after delta-cancellation."""
    d = 3 * v - 2 - r
    tv = 5 * v
    return Fraction(2 * (d + 1) * (d + 2) * (d + 3) * (d + 4) * (d + 10),
                    4 * (tv - 3) * (tv - 2) * (tv - 1) * tv * (tv + 1))

def Wb_m2(v):
    F0 = Fraction(4 * v + 1, 2 * v + 2)
    Fv = Fraction(5 * v + 1, 3 * v + 2)
    return F0 * Fv ** v

@gate("G5-M2CERT")
def g5():
    n = 0
    # (P5) ratio >= 2: endpoint Newton certs + linearity in r
    cE0 = newton1d_coeffs(E0_m2, 2, 4)
    newton_cert1d(cE0, E0_m2, 2, 4, 60, "m2-E0-cert")
    cEV = newton1d_coeffs(EV_m2, 2, 4)
    newton_cert1d(cEV, EV_m2, 2, 4, 60, "m2-EV-cert")
    n += 2
    for v in range(2, 40):
        base0 = E0_m2(v)
        slope = E0_m2(v) - (lambda: 0)()  # placeholder, compute below
        # linearity: value at r = base0 + slope*r, slope from r=1
        a1 = 2 * (v + 1) + 2
        g1 = geom(a1, 1, v); g2 = geom(a1, 2, v)
        val1 = g2["Br"] - 2 * g1["Br"]
        slope = val1 - base0
        for r in range(0, v + 1):
            a = 2 * (v + 1) + r + 1
            g1 = geom(a, 1, v); g2 = geom(a, 2, v)
            check(g2["Br"] - 2 * g1["Br"] == base0 + slope * r,
                  f"m2-lin v={v} r={r}")
            # ratio >= 2 (linear in r, both endpoints > 0)
            check(g2["Br"] - 2 * g1["Br"] > 0, f"m2-ratio2 v={v} r={r}")
            n += 2
    # (P2b) Br2 > 4 Q3'_2 at M=2: C0 cert + positive slope
    cC0 = newton1d_coeffs(C0_m2, 2, 4)
    newton_cert1d(cC0, C0_m2, 2, 4, 60, "m2-C0-cert")
    n += 1
    for v in range(2, 40):
        for r in range(0, v + 1):
            a = 2 * (v + 1) + r + 1
            g2 = geom(a, 2, v)
            check(g2["part2"] + g2["part3"] == C0_m2(v) + r * g2["t"] * g2["R3"],
                  f"m2-C0lin v={v} r={r}")
            check(g2["Br"] > 4 * g2["Q3"], f"m2-br4Q3 v={v} r={r}")
            n += 2
    # (P2) rb2x closed form identity + delta-cancellation + monotonicity
    for v in range(2, 40):
        for r in range(0, v + 1):
            a = 2 * (v + 1) + r + 1
            g2 = geom(a, 2, v)
            d = 3 * v - 2 - r
            L2 = prodr([Fraction(x, x + 5) for x in range(d, g2["tv"] - 3)])
            rb_direct = L2 * Fraction(1, 4) * (2 + Fraction(20, d))
            check(rb_direct == rb2x_m2(v, r), f"m2-rb2x-id v={v} r={r}")
            # tau2 <= rb2x (Br2 > 4Q3'_2 gives Q3'/Br <= 1/4)
            corr2 = 2 * g2["t5"] + g2["t6"]
            tau2 = Fraction(corr2, g2["P"] * g2["Br"])
            check(tau2 <= rb2x_m2(v, r), f"m2-tau-rb v={v} r={r}")
            n += 2
        # rb2x decreasing in r (increasing in delta)
        for r in range(0, v):
            check(rb2x_m2(v, r + 1) <= rb2x_m2(v, r), f"m2-rb2x-rmon v={v} r={r}")
            n += 1
    # (P6) rb2x(v, 0) <= rb2x(3) for all v >= 3: cross-multiplied cert
    r3 = rb2x_m2(3, 0)
    check(r3 == Fraction(187, 1456), "m2-rb2x(3) value")
    def CERT(v):
        return (r3 * 4 * (5 * v - 3) * (5 * v - 2) * (5 * v - 1) * (5 * v) * (5 * v + 1)
                - 2 * (3 * v - 1) * (3 * v) * (3 * v + 1) * (3 * v + 2) * (3 * v + 8))
    cC = newton1d_coeffs(CERT, 3, 6)
    newton_cert1d(cC, CERT, 3, 6, 80, "m2-rb2x-cert", require_b0_pos=False)
    n += 2
    for v in range(3, 80):
        check(rb2x_m2(v, 0) <= r3, f"m2-rb2x-mon v={v}")
        n += 1
    # (P4) F_0, F_v increasing in v (exact difference identities); F_v >= 11/8;
    #      Wb(v) >= Wb(3)
    def F0f(v):
        return Fraction(4 * v + 1, 2 * v + 2)
    def Fvf(v):
        return Fraction(5 * v + 1, 3 * v + 2)
    for v in range(2, 80):
        d0 = F0f(v + 1) - F0f(v)
        check(d0 == Fraction(6, (2 * v + 2) * (2 * v + 4)) and d0 > 0,
              f"m2-F0-inc v={v}")
        dv = Fvf(v + 1) - Fvf(v)
        check(dv == Fraction(7, (3 * v + 2) * (3 * v + 5)) and dv > 0,
              f"m2-Fv-inc v={v}")
        n += 2
    for v in range(2, 60):
        check(Fvf(v) >= Fraction(11, 8), f"m2-Fv-ge v={v}")
        if v >= 3:
            check(Wb_m2(v) >= Wb_m2(3), f"m2-Wb-mon v={v}")
        n += 2
    check(Wb_m2(3) == Fraction(6656, 1331), "m2-Wb(3) value")
    n += 1
    # (P7) final constant comparison: Wb(3)*2*(1-rb2x(3)) > 5
    final = Wb_m2(3) * 2 * (1 - r3)
    check(final == Fraction(81216, 9317), "m2-final value")
    check(final > 5, "m2-final >5")
    n += 2
    # v = 2 finite checks (r in {0,1,2})
    for a in (7, 8, 9):
        M, r, c, s0, s1, s2 = svals(a, 2)
        check(M == 2, f"m2-v2-M a={a}")
        check(s2 > 5 * s1, f"m2-v2-finite a={a}")
        n += 2
    # end-to-end: theorem conclusion on the M=2 grid
    for v in range(2, 61):
        for r in range(0, v + 1):
            a = 2 * (v + 1) + r + 1
            M, r2, c, s0, s1, s2 = svals(a, v)
            check(M == 2, f"m2-e2e-M v={v} r={r}")
            check(s2 > 5 * s1, f"m2-e2e v={v} r={r}")
            n += 2
    return n

# =========================================================== G6 M>=2 STRUCT
def A_gen(M, v):
    a0 = M * (v + 1) + 1
    g1 = geom(a0, 1, v); g2 = geom(a0, 2, v)
    return g2["t"] * g2["R3"] - g1["t"] * g1["R3"]

def B_gen(M, v):
    a0 = M * (v + 1) + 1
    g1 = geom(a0, 1, v); g2 = geom(a0, 2, v)
    return g2["Br"] - g1["Br"]

@gate("G6-M2P-STRUCT")
def g6():
    n = 0
    # Br2 > Br1 for all M >= 2: 2D Newton certs
    cA = newton2d_coeffs(A_gen, 2, 2, 6, 6)
    newton_cert2d(cA, A_gen, 2, 2, 6, 6, 20, 20, "gen-A-cert")
    cB = newton2d_coeffs(B_gen, 2, 2, 6, 6)
    newton_cert2d(cB, B_gen, 2, 2, 6, 6, 20, 20, "gen-B-cert")
    n += 2
    # Br2 > 4 Q3'_2 for M >= 3 (w_2 >= v-2 >= 0 so part3_2 >= 0, part2_2 > 0)
    for v in range(2, 25):
        for M in range(3, 25):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                g2 = geom(a, 2, v)
                check(g2["w"] >= v - 2 and v - 2 >= 0, f"m3p-w v={v} M={M} r={r}")
                check(g2["part3"] >= 0 and g2["part2"] > 0, f"m3p-p23 v={v} M={M} r={r}")
                check(g2["Br"] > 4 * g2["Q3"], f"m3p-br4Q3 v={v} M={M} r={r}")
                n += 3
    # exact reformulation identity on grid: s2/(P2Br2) = 1-tau2 etc.
    for v in range(2, 16):
        for M in range(2, 18):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                g1_ = geom(a, 1, v); g2_ = geom(a, 2, v)
                s1 = g1_["P"] * g1_["Br"] - 2 * g1_["t5"] - g1_["t6"]
                s2 = g2_["P"] * g2_["Br"] - 2 * g2_["t5"] - g2_["t6"]
                W2 = Fraction(g2_["P"], g1_["P"])
                R = Fraction(g2_["Br"], g1_["Br"])
                tau1 = Fraction(2 * g1_["t5"] + g1_["t6"], g1_["P"] * g1_["Br"])
                tau2 = Fraction(2 * g2_["t5"] + g2_["t6"], g2_["P"] * g2_["Br"])
                check(s1 > 0, f"ref-s1pos v={v} M={M} r={r}")
                lhs = Fraction(s2, (M + 3) * s1)
                rhs = W2 * R * (1 - tau2) / (1 - tau1) / (M + 3)
                check(lhs == rhs, f"ref-id v={v} M={M} r={r}")
                n += 2
    # M >= 3 sharp-chain census (computation): worst point + ratio minima
    worst = (None, None)
    for v in range(2, 26):
        for M in range(3, 60):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                g1_ = geom(a, 1, v); g2_ = geom(a, 2, v)
                c = v - r
                N1 = g1_["N"]
                Wb = Fraction(N1 - 3, c + v + 2) * Fraction(N1 - 3 + v, c + 2 * v + 2) ** v
                d2 = 3 * v - M - r
                tv2 = g2_["tv"]
                if d2 >= 1:
                    num = den = 1
                    for i in range(M + 3):
                        num *= d2 + i
                        den *= tv2 - 3 + i
                    rb2x = Fraction(num, den) * Fraction(1, 4) * (2 + Fraction((M + 2) * (M + 3), d2))
                else:
                    rb2x = Fraction(0)
                m = Fraction(Wb * 1 * (1 - rb2x), M + 3)
                if worst[0] is None or m < worst[0]:
                    worst = (m, (v, M, r))
                n += 1
    check(worst[0] == Fraction(6811, 6864) and worst[1] == (2, 3, 0),
          f"m3p-worst {worst}")
    n += 1
    # with the rb1 division kept (exact 1-tau1 >= 1-rb1x), the same worst
    # point reaches 47677/47476 > 1 (computation, recorded for next session)
    a = 3 * 3 + 0 + 1
    g1_ = geom(a, 1, 2); g2_ = geom(a, 2, 2)
    d1 = 2 * 2 - 3 - 0
    num = den = 1
    for i in range(3 + 2):
        num *= d1 + i
        den *= g1_["tv"] - 3 + i
    rb1x = Fraction(num, den) * Fraction(1, 4) * (2 + Fraction(4 * 5, d1))
    # chain_with_rb1 = Wb*(1-rb2x)/(1-rb1x)/(M+3)
    Wb = Fraction(g1_["N"] - 3, 2 + 2 + 2) * Fraction(g1_["N"] - 3 + 2, 2 + 4 + 2) ** 2
    d2 = 3 * 2 - 3 - 0
    num2 = den2 = 1
    for i in range(3 + 3):
        num2 *= d2 + i
        den2 *= g2_["tv"] - 3 + i
    rb2x = Fraction(num2, den2) * Fraction(1, 4) * (2 + Fraction(5 * 6, d2))
    m_with_rb1 = Fraction(Wb * (1 - rb2x), (1 - rb1x) * 6)
    check(m_with_rb1 == Fraction(47677, 47476), f"m3p-worst-withrb1 {m_with_rb1}")
    n += 1
    return n

def main():
    results = {}
    for fn in GATES:
        results[fn.gate_name] = fn()
    total = CHECKS[0]
    print(f"gates: {len(GATES)}")
    for k, val in results.items():
        print(f"  {k}: {val}")
    print(f"checks: {total}")
    print(f"failures: {len(FAILURES)}")
    if FAILURES:
        print("STATUS: FAIL")
        for m in FAILURES[:20]:
            print(f"  {m}")
        sys.exit(1)
    print("STATUS: ALL GATES PASS")
    out = ('{"script": "verify_rawstep2_m2.py", "theorem": "RAW-STEP-2-M2", '
           f'"gates": {len(GATES)}, "checks": {total}, "failures": 0, '
           '"status": "ALL GATES PASS"}')
    os.makedirs("output", exist_ok=True)
    with open("output/rawstep2_m2_verification.json", "w") as f:
        f.write(out + "\n")

if __name__ == "__main__":
    main()
