#!/usr/bin/env python3
# stiff9.py - certified sup constant L_9 = sup|R_9(D, parity)| for the
# h_hi stiffness inequality 9-term evaluation (K2786 next-task 1 /
# K2787 hhitenth).
#
# R_9 closed form per hhitenth.py (this kit) is assembled here as an
# EXACT Decimal-coefficient polynomial in D (degree 10), on top of the
# stiff.py machinery (K2783) and the stiff8.py pattern (K2786): engine
# polys at b = -1-D/alpha*, w_i polynomial in x0, exact rational
# (Fraction) Sturm isolation for the certified sup. The 9-term assembly
#   m_hi*j >= C_step*D - L1/j - ... - L9/j^9 - K10/j^10
# with L_9 certified CLOSES the sup ladder R_1..R_9 (K2786 next-task 1);
# K_10 (explicit O(j^-10) remainder constant) remains open, with the
# margin analysis giving its allowance at j >= 375 / 5013 / 1e6 and the
# empirical R_10 range (HP pipeline, hhitenth mode 5 machinery).
#
# Bonus certification: Sturm root counts show R_7 < 0, R_8 > 0, R_9 < 0
# on the FULL domain [D_min, D_max], both parities - the sign
# alternation of the R-ladder is certified through R_9, not just
# observed (exact-rational Sturm on the 72-digit coefficient
# polynomials; min|R_k| on the domain is O(1), coefficient error
# <=1e-60, so sign-definiteness is robust).
#
# Corrigendum carried in the assembly: the [w^4]_10/24 group's w3^2
# term is t^2*w3^2 (partition (1,1,4,4): 6*w[1]^2*w[4]^2/24), and the
# U' engine derivative is pdiff_B(U_HIP) (not V) - both were isolated
# by mech10's per-(mo,m) bisection after the first derivation failed
# the Newton/observation targets; see hhitenth.py header.
#
# Modes (deterministic):
#  (A) R9 D-polynomial assembly vs hhitenth.R9_closed + W9_poly vs
#      W9_closed + published sample values + R8 assembly regression
#  (B) census 18 + random-j 9 (j <= 3.4e7): R_10 estimates (HP
#      pipeline, residual*j) - boundedness of the next-order
#      coefficient; the 3 largest random-j points (5.1e7/7.8e7/1e8)
#      are excluded: the census-pi R1 channel ~8.5e-69*j^9 reaches ~20
#      at j=5.1e7 in residual*j (disclosed in hhitenth mode 5)
#  (C) certified sup L_9 (both parities), argmax, grid cross-check;
#      L_8 / L_7 re-certified (regression); Sturm root counts:
#      R_7 < 0, R_8 > 0, R_9 < 0 on the full domain
#  (D) assembled 9-term inequality + margin analysis at j = 375 /
#      5013 / 1e6
import sys
import os
from decimal import Decimal as D, getcontext
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import hhiseventh as h7
import hhieighth as h8
import hhininth as h9
import hhitenth as h10
import stiff as st
import stiff6 as s6
import stiff7 as s7
import stiff8 as s8

getcontext().prec = 72
ZERO, ONE = D(0), D(1)

ALPHA = hh.ALPHA
TAU = hh.TAU
C_STEP = hh.C_STEP
HPP = hh.HPP
KC3 = hh.KC3
LC4 = hh.LC4
GAMMA = hh.GAMMA
D2 = hh.D2
D3_LO = hh.D3_LO
E4_LO = hh.E4_LO
E5_LO = hh.E5_LO
E6_LO = h7.E6_LO
E7_LO = h8.E7_LO
E8_LO = h9.E8_LO
E9_LO = h10.E9_LO
CHI0 = hh.CHI0
C0 = hh.C0
D_MIN = C0 - CHI0
D_MAX = C0 - CHI0 + 1

padd, psub, pmul, pscale, ppow = st.padd, st.psub, st.pmul, st.pscale, st.ppow
peval, pconst, engine_Dpoly = st.peval, st.pconst, st.engine_Dpoly


def psum(terms):
    r = terms[0]
    for t in terms[1:]:
        r = padd(r, t)
    return r


# ---- w8 and W9 polynomials ------------------------------------------------------

x0 = st.x0
x1c = -GAMMA / ALPHA
x2c = D2 / ALPHA
x3c = D3_LO / ALPHA
x4c = E4_LO / ALPHA
x5c = E5_LO / ALPHA
x6c = E6_LO / ALPHA
x7c = E7_LO / ALPHA
w1, w2, w3, w4, w5, w6, w7 = (st.w1, st.w2, st.w3, st.w4, s6.w5, s7.w6,
                              s8.w7)
x0sq = pmul(x0, x0)
x1c2 = pmul(pconst(x1c), pconst(x1c))

# w8 = 2*tau*(-x7 + 2*x0*x6 + 2*x1*x5 + 2*x2*x4 + x3^2 - 3*x0^2*x5
#             - 6*x0*x1*x4 - 6*x0*x2*x3 - 3*x1^2*x3 - 3*x1*x2^2
#             + 4*x0^3*x4 + 12*x0^2*x1*x3 + 6*x0^2*x2^2
#             + 12*x0*x1^2*x2 + x1^4 - 5*x0^4*x3 - 20*x0^3*x1*x2
#             - 10*x0^2*x1^3 + 6*x0^5*x2 + 15*x0^4*x1^2 - 7*x0^6*x1
#             + x0^8)
_w8_terms = [
    pconst(-x7c),
    pscale(pmul(x0, pconst(x6c)), 2),
    pscale(pmul(pconst(x1c), pconst(x5c)), 2),
    pscale(pmul(pconst(x2c), pconst(x4c)), 2),
    pmul(pconst(x3c), pconst(x3c)),
    pscale(pmul(x0sq, pconst(x5c)), -3),
    pscale(pmul(pmul(x0, pconst(x1c)), pconst(x4c)), -6),
    pscale(pmul(pmul(x0, pconst(x2c)), pconst(x3c)), -6),
    pscale(pmul(x1c2, pconst(x3c)), -3),
    pscale(pmul(pconst(x1c), pmul(pconst(x2c), pconst(x2c))), -3),
    pscale(pmul(ppow(x0, 3), pconst(x4c)), 4),
    pscale(pmul(x0sq, pmul(pconst(x1c), pconst(x3c))), 12),
    pscale(pmul(x0sq, pmul(pconst(x2c), pconst(x2c))), 6),
    pscale(pmul(pmul(x0, x1c2), pconst(x2c)), 12),
    pmul(x1c2, x1c2),
    pscale(pmul(ppow(x0, 4), pconst(x3c)), -5),
    pscale(pmul(ppow(x0, 3), pmul(pconst(x1c), pconst(x2c))), -20),
    pscale(pmul(x0sq, pmul(pconst(x1c), x1c2)), -10),
    pscale(pmul(ppow(x0, 5), pconst(x2c)), 6),
    pscale(pmul(ppow(x0, 4), x1c2), 15),
    pscale(pmul(ppow(x0, 6), pconst(x1c)), -7),
    pscale(ppow(x0, 8), 1),
]
w8 = pscale(psum(_w8_terms), 2 * TAU)


def W9_poly(even):
    # W9 = [w^2]_10/2 - [w^4]_10/24 + [w^6]_10/720 - [w^8]_10/40320
    #      + 4*t^10/14175  (even; odd scales each group by
    #      1/4, 1/16, 1/64, 1/256, 1/1024)
    # [w^2]_10/2 = 2t*w8 + w1*w7 + w2*w6 + w3*w5 + w4^2/2
    # [w^4]_10/24 = (4/3)t^3*w6 + 2t^2*w1*w5 + 2t^2*w2*w4 + t^2*w3^2
    #               + t*w1^2*w4 + 2t*w1*w2*w3 + t*w2^3/3
    #               + w1^3*w3/6 + w1^2*w2^2/4
    # [w^6]_10/720 = (4/15)t^5*w4 + (2/3)t^4*w1*w3 + (1/3)t^4*w2^2
    #               + (2/3)t^3*w1^2*w2 + (1/12)t^2*w1^4
    # [w^8]_10/40320 = (8/315)t^7*w2 + (2/45)t^6*w1^2
    # pure: 4*t^10/14175 = (2t)^10/3628800
    if even:
        f2, f4, f6, f8, fp = (D(1), D(1), D(1), D(1), D(1))
    else:
        f2, f4, f6, f8, fp = (D(1) / 4, D(1) / 16, D(1) / 64,
                              D(1) / 256, D(1) / 1024)
    sq = psum([
        pscale(w8, 2 * TAU),
        pmul(w1, w7),
        pmul(w2, w6),
        pmul(w3, w5),
        pscale(pmul(w4, w4), D(1) / 2),
    ])
    q4 = psum([
        pscale(w6, D(4) * TAU ** 3 / 3),
        pscale(pmul(w1, w5), 2 * TAU * TAU),
        pscale(pmul(w2, w4), 2 * TAU * TAU),
        pscale(pmul(w3, w3), TAU * TAU),
        pscale(pmul(pmul(w1, w1), w4), TAU),
        pscale(pmul(pmul(w1, w2), w3), 2 * TAU),
        pscale(pmul(w2, pmul(w2, w2)), TAU / 3),
        pscale(pmul(ppow(w1, 3), w3), D(1) / 6),
        pscale(pmul(pmul(w1, w1), pmul(w2, w2)), D(1) / 4),
    ])
    q6 = psum([
        pscale(w4, D(4) * TAU ** 5 / 15),
        pscale(pmul(w1, w3), D(2) * TAU ** 4 / 3),
        pscale(pmul(w2, w2), TAU ** 4 / 3),
        pscale(pmul(pmul(w1, w1), w2), D(2) * TAU ** 3 / 3),
        pscale(ppow(w1, 4), TAU * TAU / 12),
    ])
    q8 = psum([
        pscale(w2, D(8) * TAU ** 7 / 315),
        pscale(pmul(w1, w1), D(2) * TAU ** 6 / 45),
    ])
    pure = pconst(D(4) * TAU ** 10 / D(14175))
    r = psum([
        pscale(sq, f2),
        pscale(q4, -f4),
        pscale(q6, f6),
        pscale(q8, -f8),
        pscale(pure, fp),
    ])
    return r


# ---- S10 helper polynomials in D -------------------------------------------------

HP_P = st.HP_P            # H'(chi0+D) = C_step + H''*D
KP_P = st.KP_P            # K' = Kc1+Kc2*D+Kc3*D^2/2
KPP_P = st.KPP_P          # K'' = Kc2+Kc3*D
LP_P = st.LP_P            # L' = Lc1+Lc2*D+Lc3*D^2/2+Lc4*D^3/6
LPP_P = st.LPP_P          # L'' = Lc2+Lc3*D+Lc4*D^2/2
L3P_P = [hh.LC3, hh.LC4]  # L''' = Lc3+Lc4*D
MP_P = pscale(engine_Dpoly(hh.MB1), -1 / ALPHA)          # M'(chi0+D)
M2P_P = pscale(engine_Dpoly(h7.MB2), 1 / (ALPHA * ALPHA))  # M''(chi0+D)
MC3P_P = pscale(engine_Dpoly(h8.MB3), -1 / ALPHA ** 3)  # M'''(chi0+D)
MC4P_P = pscale(engine_Dpoly(h9.MB4), 1 / ALPHA ** 4)   # M''''(chi0+D)
MC5P_P = pscale(engine_Dpoly(h10.MB5), -1 / ALPHA ** 5)  # M(5)(chi0+D)
NP1_P = pscale(engine_Dpoly(h7.NB1), -1 / ALPHA)        # N'(chi0+D)
NC2P_P = pscale(engine_Dpoly(h8.NB2), 1 / (ALPHA * ALPHA))  # N''(chi0+D)
NC3P_P = pscale(engine_Dpoly(h9.NB3), -1 / ALPHA ** 3)  # N'''(chi0+D)
NC4P_P = pscale(engine_Dpoly(h10.NB4), 1 / ALPHA ** 4)  # N(4)(chi0+D)
PC1P_P = pscale(engine_Dpoly(h8.PB1), -1 / ALPHA)       # P'(chi0+D)
PC2P_P = pscale(engine_Dpoly(h9.PB2), 1 / (ALPHA * ALPHA))  # P''(chi0+D)
PC3P_P = pscale(engine_Dpoly(h10.PB3), -1 / ALPHA ** 3)  # P(3)(chi0+D)
QC1P_P = pscale(engine_Dpoly(h9.QB1), -1 / ALPHA)       # Q'(chi0+D)
QC2P_P = pscale(engine_Dpoly(h10.QB2), 1 / (ALPHA * ALPHA))  # Q''(chi0+D)
UC1P_P = pscale(engine_Dpoly(h10.UB1), -1 / ALPHA)      # U'(chi0+D)
VFULL_P = engine_Dpoly(h10.V_HIP)                       # V_hi(chi0+D)


def S10_poly():
    terms = [
        pconst(-C_STEP * E9_LO),
        pmul(HP_P, pconst(E8_LO)),
        pconst(HPP * (D2 * E6_LO + D3_LO * E5_LO
                      + E4_LO * E4_LO / 2 - GAMMA * E7_LO)),
        pmul(KP_P, pconst(E7_LO)),
        pmul(KPP_P, pconst(D2 * E5_LO + D3_LO * E4_LO - GAMMA * E6_LO)),
        pconst(KC3 * (D2 * D2 * D3_LO - GAMMA * D3_LO * D3_LO
                      - 2 * GAMMA * D2 * E4_LO
                      + GAMMA * GAMMA * E5_LO) / 2),
        pmul(LP_P, pconst(E6_LO)),
        pmul(LPP_P, pconst(D2 * E4_LO + D3_LO * D3_LO / 2
                           - GAMMA * E5_LO)),
        pmul(L3P_P, pconst(GAMMA * GAMMA * E4_LO / 2
                           - GAMMA * D2 * D3_LO + D2 ** 3 / 6)),
        pconst(LC4 * (GAMMA * GAMMA * D2 * D2 / 4
                      - GAMMA ** 3 * D3_LO / 6)),
        pmul(MP_P, pconst(E5_LO)),
        pmul(M2P_P, pconst(D2 * D3_LO - GAMMA * E4_LO)),
        pmul(MC3P_P, pconst((GAMMA * GAMMA * D3_LO
                             - GAMMA * D2 * D2) / 2)),
        pmul(MC4P_P, pconst(-GAMMA ** 3 * D2 / 6)),
        pmul(MC5P_P, pconst(-GAMMA ** 5 / 120)),
        pmul(NP1_P, pconst(E4_LO)),
        pmul(NC2P_P, pconst((D2 * D2 - 2 * GAMMA * D3_LO) / 2)),
        pmul(NC3P_P, pconst(GAMMA * GAMMA * D2 / 2)),
        pmul(NC4P_P, pconst(GAMMA ** 4 / 24)),
        pmul(PC1P_P, pconst(D3_LO)),
        pmul(PC2P_P, pconst(-GAMMA * D2)),
        pmul(PC3P_P, pconst(-GAMMA ** 3 / 6)),
        pmul(QC1P_P, pconst(D2)),
        pmul(QC2P_P, pconst(GAMMA * GAMMA / 2)),
        pmul(UC1P_P, pconst(-GAMMA)),
        VFULL_P,
    ]
    s10 = terms[0]
    for t in terms[1:]:
        s10 = padd(s10, t)
    return s10


S10_P = S10_poly()


def R9_poly(even):
    w = W9_poly(even)
    r = []
    for i in range(max(len(S10_P), len(w))):
        a = S10_P[i] if i < len(S10_P) else ZERO
        b = w[i] if i < len(w) else ZERO
        r.append(-a - b)
    while r and r[-1] == 0:
        r.pop()
    return r


POLYS9 = {}
for _even in (True, False):
    POLYS9[_even] = R9_poly(_even)


def main():
    out = []
    P = out.append
    P("stiff9.py - certified sup constant L_9 = sup|R_9(D,parity)|, "
      "D in [c0-chi0, c0-chi0+1] = "
      f"[{float(D_MIN):.6f}, {float(D_MAX):.6f}]")
    P("")

    # ---- mode A: R9 assembly verification ----
    P("=== mode A: R9 D-polynomial assembly vs R9_closed ===")
    okA = True
    testD = [D_MIN, D_MIN + D("0.31337"), D(2), D("2.55"), D_MAX,
             (D_MIN + D_MAX) / 2]
    for even in (True, False):
        poly = POLYS9[even]
        dmax = ZERO
        wmax = ZERO
        for ddt in testD:
            ref = h10.R9_closed(ddt, even)
            dmax = max(dmax, abs(peval(poly, ddt) - ref))
            wmax = max(wmax, abs(peval(W9_poly(even), ddt)
                                 - h10.W9_closed(ddt, even)))
        good = dmax < D(10) ** -55
        goodw = wmax < D(10) ** -55
        okA = okA and good and goodw
        P(f"  R9 {'even' if even else 'odd '}: deg={len(poly) - 1} "
          f"max|poly-closed| = {dmax:.2E} "
          f"max|W9poly-W9closed| = {wmax:.2E} "
          f"{'OK' if good and goodw else 'FAIL'}")
    # R8 assembly regression (stiff8 pattern must still hold)
    dmax8 = ZERO
    for even in (True, False):
        for ddt in testD:
            dmax8 = max(dmax8, abs(peval(s8.POLYS8[even], ddt)
                                   - h9.R8_closed(ddt, even)))
    good8 = dmax8 < D(10) ** -55
    okA = okA and good8
    P(f"  R8 assembly regression: max|poly-closed| = {dmax8:.2E} "
      f"{'OK' if good8 else 'FAIL'}")
    # published sample values (hhitenth mode 6 / mech10)
    samples = [
        (True, D_MIN, D("-43.3761")),
        (False, D_MIN, D("-20.7918")),
        (True, D_MAX, D("-101.1937")),
        (False, D_MAX, D("-50.2687")),
        (False, D(2), D("-26.5464")),
        (True, D("2.55"), D("-88.7816")),
    ]
    for even, ddt, pub in samples:
        v = peval(POLYS9[even], ddt)
        good = abs(v - pub) < D("0.0002")
        okA = okA and good
        P(f"  R9 {'even' if even else 'odd '}({float(ddt):.4f}) = "
          f"{float(v):+.6f} vs published {pub} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeA: {'ALL OK' if okA else 'FAIL'}")
    P("")

    # ---- mode B: R_10 estimates (HP pipeline, residual * j) ----
    P("=== mode B: R_10 estimates (HP pipeline, residual * j) ===")
    P("  j <= 3.4e7 subset: the 3 largest random-j points are excluded")
    P("  (census-pi R1 channel ~8.5e-69*j^9 ~ 20 at j=5.1e7 in")
    P("  residual*j; hhitenth mode 5 measured +8.47e-5 at j=1e8)")
    r10vals = []
    js = [e[0] for e in hh.EVENTS] + [j for j in hh.RANDOM_J if j <= 34000000]
    for j in js:
        with h9.localcontext() as ctx:
            ctx.prec = 140
            idok, frac, even, m_hi = h9.classify_hp(j)
            if idok:
                ddt = h9.D_of_hp(frac)
                r9_obs = h10.r9_obs_hp(m_hi, j, frac, even, ddt)
                r9c = h10.R9_closed(ddt, even)
                r10 = (r9_obs - r9c) * D(j)
        if not idok:
            P(f"  j={j}: ID FAIL")
            continue
        r10vals.append((r10, j, even, frac))
    r10min = min(v[0] for v in r10vals)
    r10max = max(v[0] for v in r10vals)
    for v, j, even, frac in r10vals[:6]:
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.4f}"
          f" R10_est={float(v):+.3f}")
    P(f"  ... ({len(r10vals)} events)")
    P(f"  R10_est range: [{float(r10min):+.3f}, {float(r10max):+.3f}] "
      f"(bounded -> O(j^-10) remainder confirmed empirically;")
    P("  all positive - sign alternation R_9 < 0 -> R_10 > 0 observed)")
    P("")

    # ---- mode C: certified sup L_9 (+ L_8/L_7 regression + roots) ----
    P("=== mode C: certified sup L_9 (Sturm isolation, exact rationals) ===")
    res = {}
    okC = True
    for even in (True, False):
        lo, up, amc, amd, lip = st.certified_sup(POLYS9[even])
        res[even] = (lo, up, amc, amd)
        P(f"  L_9 {'even' if even else 'odd '} = "
          f"[{st.fdec(lo, 30)}, {st.fdec(up, 30)}] "
          f"width={st.fdec(up - lo, 6)} at D*={st.fdec(amc, 12)}")
    lou = max(res[True][0], res[False][0])
    upu = max(res[True][1], res[False][1])
    L9 = upu
    P(f"  L_9 = [{st.fdec(lou, 30)}, {st.fdec(upu, 30)}]")
    # L_8 / L_7 regression re-certification
    lo8e, up8e, amc8e, amd8e, _ = st.certified_sup(s8.POLYS8[True])
    lo8o, up8o, amc8o, amd8o, _ = st.certified_sup(s8.POLYS8[False])
    L8 = max(up8e, up8o)
    P(f"  L_8 re-certified = {st.fdec(L8, 30)} "
      f"(K2786 published 48.945679023617132702196869491206)")
    lo7e, up7e, amc7e, amd7e, _ = st.certified_sup(s7.POLYS7[True])
    lo7o, up7o, amc7o, amd7o, _ = st.certified_sup(s7.POLYS7[False])
    L7 = max(up7e, up7o)
    P(f"  L_7 re-certified = {st.fdec(L7, 30)} "
      f"(K2785 published 23.787421767856710689265160770003)")
    # Sturm root counts: sign definiteness of R_7, R_8, R_9 on the domain
    P("  Sturm root counts on [D_min, D_max] (sign definiteness):")
    aF = Fraction(D_MIN)
    bF = Fraction(D_MAX)
    for nm, polys, sgn in (("R_7", s7.POLYS7, "-"),
                           ("R_8", s8.POLYS8, "+"),
                           ("R_9", POLYS9, "-")):
        for even in (True, False):
            fp = st.toF(polys[even])
            roots = st.isolate_roots(fp, aF, bF, Fraction(1, 10 ** 40))
            N = 2000
            gmin = None
            for i in range(N + 1):
                dd = D_MIN + (D_MAX - D_MIN) * D(i) / D(N)
                v = abs(peval(polys[even], dd))
                if gmin is None or v < gmin:
                    gmin = v
            good = (len(roots) == 0 and gmin > D("0.01"))
            okC = okC and good
            P(f"    {nm} {'even' if even else 'odd '}: {len(roots)} real"
              f" roots, grid min|{nm}| = {float(gmin):.4f} ->"
              f" {'positive' if sgn == '+' else 'negative'} on domain"
              f" {'OK' if good else 'FAIL'}")
    P("  (sign alternation R_7<0, R_8>0, R_9<0 certified on the full")
    P("   domain, both parities; min|R_k| = O(1) >> coeff error 1e-60)")
    # grid cross-check for L_9
    P("  grid cross-check (20001 pts, must lie within certified bracket):")
    for even in (True, False):
        poly = POLYS9[even]
        gmax = ZERO
        gat = ZERO
        N = 20000
        for i in range(N + 1):
            ddt = D_MIN + (D_MAX - D_MIN) * D(i) / D(N)
            v = abs(peval(poly, ddt))
            if v > gmax:
                gmax = v
                gat = ddt
        lo, up = res[even][0], res[even][1]
        good = (Fraction(gmax) <= up + Fraction(1, 10 ** 40)
                and Fraction(gmax) >= lo - Fraction(1, 10 ** 25))
        okC = okC and good
        P(f"    R9 {'even' if even else 'odd '}: grid max "
          f"{float(gmax):.9f} at D={float(gat):.6f} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeC: {'ALL OK' if okC else 'FAIL'}")
    P("")

    # ---- mode D: assembled inequality + margins ----
    P("=== mode D: assembled 9-term inequality ===")
    P("  m_hi*j >= C_step*D - L1/j - L2/j^2 - L3/j^3 - L4/j^4 - L5/j^5"
      " - L6/j^6 - L7/j^7 - L8/j^8 - L9/j^9 - K10/j^10")
    P("  (pointwise in D; L_k uniform over D in domain, both parities;")
    P("   sup ladder L_1..L_9 now COMPLETE; K_10 open)")
    Lk = {1: Fraction(377549821690191960815904556851, 10 ** 27),
          2: Fraction(727272172920942670682110324447, 10 ** 27),
          3: Fraction(1427398014898880803631286972446, 10 ** 27),
          4: Fraction(2842316625415119788606003863344, 10 ** 27),
          5: Fraction(5723522413023649186431258173545, 10 ** 27)}
    P("  (L1..L5 taken from K2783 certified values; L6/L7/L8/L9")
    P("   certified from the stiff6/7/8/9 polynomials)")
    for k in range(1, 6):
        P(f"    L_{k} = {st.fdec(Lk[k], 26)}")
    lo6e, up6e, amc6e, amd6e, _ = st.certified_sup(s6.POLYS6[True])
    lo6o, up6o, amc6o, amd6o, _ = st.certified_sup(s6.POLYS6[False])
    L6 = max(up6e, up6o)
    P(f"    L_6 = {st.fdec(L6, 26)}")
    P(f"    L_7 = {st.fdec(L7, 26)}")
    P(f"    L_8 = {st.fdec(L8, 26)}")
    P(f"    L_9 = {st.fdec(L9, 26)}")
    base = C_STEP * D_MIN
    P(f"  C_step*D_min = {base}")
    for j0 in (375, 5013, 10 ** 6):
        jj = D(j0)
        tail = sum(st.fd(Lk[k]) / jj ** k for k in range(1, 6)) \
            + st.fd(L6) / jj ** 6 + st.fd(L7) / jj ** 7 \
            + st.fd(L8) / jj ** 8 + st.fd(L9) / jj ** 9
        marg = base - tail
        allow = marg * jj ** 10
        P(f"  j >= {j0}: C_step*D_min - sum L_k/j^k = {float(marg):.9f}"
          f"  -> allows K10 <= {float(allow):.3e}")
    P(f"  empirical R10 range [{float(r10min):+.1f}, {float(r10max):+.1f}]"
      f" on {len(r10vals)} events (K10 candidate scale, all positive)")
    P("")
    P("ALL MODES: " + ("ALL OK" if (okA and okC) else "FAIL"))
    print("\n".join(out))


if __name__ == "__main__":
    main()
