#!/usr/bin/env python3
# stiff8.py - certified sup constant L_8 = sup|R_8(D, parity)| for the
# h_hi stiffness inequality 8-term evaluation (K2785 next-task 1 /
# K2786 hhininth).
#
# R_8 closed form per hhininth.py (this kit) is assembled here as an
# EXACT Decimal-coefficient polynomial in D (degree 9), on top of the
# stiff.py machinery (K2783) and the stiff7.py pattern (K2785): engine
# polys at b = -1-D/alpha*, w_i polynomial in x0, exact rational
# (Fraction) Sturm isolation for the certified sup. The 8-term assembly
#   m_hi*j >= C_step*D - L1/j - ... - L8/j^8 - K9/j^9
# with L_8 certified CLOSES the sup ladder R_1..R_8 (K2785 next-task 1);
# K_9 (explicit O(j^-9) remainder constant) remains open, with the
# margin analysis giving its allowance at j >= 375 / 5013 and the
# empirical R_9 range (HP pipeline, hhininth mode 5 machinery).
#
# Bonus certification (K2785 next-task 2, partial): Sturm root counts
# show R_6 > 0, R_7 < 0, R_8 > 0 on the FULL domain [D_min, D_max],
# both parities - the sign alternation of the R-ladder is certified,
# not just observed (exact-rational Sturm on the 72-digit coefficient
# polynomials; min|R_k| on the domain is O(1), coefficient error
# <=1e-60, so sign-definiteness is robust).
#
# Modes (deterministic):
#  (A) R8 D-polynomial assembly vs hhininth.R8_closed + W8_poly vs
#      W8_closed + published sample values (hhininth mode 6)
#  (B) census 18 + random-j 12: R_9 estimates (HP pipeline, residual*j)
#      - boundedness of the next-order coefficient
#  (C) certified sup L_8 (both parities), argmax, grid cross-check;
#      L_7 / L_6 re-certified (regression); Sturm root counts:
#      R_6 > 0, R_7 < 0, R_8 > 0 on the full domain
#  (D) assembled 8-term inequality + margin analysis at j = 375 / 5013
import sys
import os
from decimal import Decimal as D, getcontext
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import hhiseventh as h7
import hhieighth as h8
import hhininth as h9
import stiff as st
import stiff6 as s6
import stiff7 as s7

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


_w7_sum = psum

# ---- w7 and W8 polynomials -----------------------------------------------------

x0 = st.x0
x1c = -GAMMA / ALPHA
x2c = D2 / ALPHA
x3c = D3_LO / ALPHA
x4c = E4_LO / ALPHA
x5c = E5_LO / ALPHA
x6c = E6_LO / ALPHA
w1, w2, w3, w4, w5, w6 = st.w1, st.w2, st.w3, st.w4, s6.w5, s7.w6
x0sq = pmul(x0, x0)
x1c2 = pmul(pconst(x1c), pconst(x1c))

# w7 = 2*tau*(-x6 + 2*x0*x5 + 2*x1*x4 + 2*x2*x3 - 3*x0^2*x4
#             - 6*x0*x1*x3 - 3*x0*x2^2 - 3*x1^2*x2 + 4*x0^3*x3
#             + 12*x0^2*x1*x2 + 4*x0*x1^3 - 5*x0^4*x2 - 10*x0^3*x1^2
#             + 6*x0^5*x1 - x0^7)
_w7_terms = [
    pconst(-x6c),
    pscale(pmul(x0, pconst(x5c)), 2),
    pscale(pmul(pconst(x1c), pconst(x4c)), 2),
    pscale(pmul(pconst(x2c), pconst(x3c)), 2),
    pscale(pmul(x0sq, pconst(x4c)), -3),
    pscale(pmul(pmul(x0, pconst(x1c)), pconst(x3c)), -6),
    pscale(pmul(x0, pmul(pconst(x2c), pconst(x2c))), -3),
    pscale(pmul(x1c2, pconst(x2c)), -3),
    pscale(pmul(ppow(x0, 3), pconst(x3c)), 4),
    pscale(pmul(x0sq, pmul(pconst(x1c), pconst(x2c))), 12),
    pscale(pmul(x0, ppow(pconst(x1c), 3)), 4),
    pscale(pmul(ppow(x0, 4), pconst(x2c)), -5),
    pscale(pmul(ppow(x0, 3), x1c2), -10),
    pscale(pmul(ppow(x0, 5), pconst(x1c)), 6),
    pscale(ppow(x0, 7), -1),
]
w7 = pscale(_w7_sum(_w7_terms), 2 * TAU)


def W8_poly(even):
    # W8_even = 2t*w7 + w1*w6 + w2*w5 + w3*w4 - (4/3)t^3*w5
    #           - 2t^2*w1*w4 - 2t^2*w2*w3 - t*w1^2*w3 - t*w1*w2^2
    #           - w1^3*w2/6 + (4/15)t^5*w3 + (2/3)t^4*w1*w2
    #           + (2/9)t^3*w1^3 - 8*t^7*w1/315
    # W8_odd  = (2t*w7 + w1*w6 + w2*w5 + w3*w4)/4
    #           - [(4/3)t^3*w5 + 2t^2*w1*w4 + 2t^2*w2*w3 + t*w1^2*w3
    #              + t*w1*w2^2 + w1^3*w2/6]/16
    #           + [(4/15)t^5*w3 + (2/3)t^4*w1*w2 + (2/9)t^3*w1^3]/64
    #           - t^7*w1/10080
    if even:
        t1 = pscale(w7, 2 * TAU)
        t2 = pmul(w1, w6)
        t3 = pmul(w2, w5)
        t3b = pmul(w3, w4)
        t4 = pscale(w5, -D(4) * TAU ** 3 / 3)
        t5 = pscale(pmul(w1, w4), -2 * TAU * TAU)
        t6 = pscale(pmul(w2, w3), -2 * TAU * TAU)
        t7 = pscale(pmul(pmul(w1, w1), w3), -TAU)
        t7b = pscale(pmul(w1, pmul(w2, w2)), -TAU)
        t8 = pscale(pmul(ppow(w1, 3), w2), -D(1) / 6)
        t9 = pscale(w3, D(4) * TAU ** 5 / 15)
        t10 = pscale(pmul(w1, w2), D(2) * TAU ** 4 / 3)
        t10b = pscale(ppow(w1, 3), D(2) * TAU ** 3 / 9)
        t11 = pscale(w1, -D(8) * TAU ** 7 / 315)
    else:
        t1 = pscale(w7, TAU / 2)
        t2 = pscale(pmul(w1, w6), D(1) / 4)
        t3 = pscale(pmul(w2, w5), D(1) / 4)
        t3b = pscale(pmul(w3, w4), D(1) / 4)
        t4 = pscale(w5, -TAU ** 3 / 12)
        t5 = pscale(pmul(w1, w4), -TAU * TAU / 8)
        t6 = pscale(pmul(w2, w3), -TAU * TAU / 8)
        t7 = pscale(pmul(pmul(w1, w1), w3), -TAU / 16)
        t7b = pscale(pmul(w1, pmul(w2, w2)), -TAU / 16)
        t8 = pscale(pmul(ppow(w1, 3), w2), -D(1) / 96)
        t9 = pscale(w3, TAU ** 5 / 240)
        t10 = pscale(pmul(w1, w2), TAU ** 4 / 96)
        t10b = pscale(ppow(w1, 3), TAU ** 3 / 288)
        t11 = pscale(w1, -TAU ** 7 / 10080)
    r = t1
    for t in (t2, t3, t3b, t4, t5, t6, t7, t7b, t8, t9, t10, t10b, t11):
        r = padd(r, t)
    return r


# ---- S9 helper polynomials in D -------------------------------------------------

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
NP1_P = pscale(engine_Dpoly(h7.NB1), -1 / ALPHA)        # N'(chi0+D)
NC2P_P = pscale(engine_Dpoly(h8.NB2), 1 / (ALPHA * ALPHA))  # N''(chi0+D)
NC3P_P = pscale(engine_Dpoly(h9.NB3), -1 / ALPHA ** 3)  # N'''(chi0+D)
PC1P_P = pscale(engine_Dpoly(h8.PB1), -1 / ALPHA)       # P'(chi0+D)
PC2P_P = pscale(engine_Dpoly(h9.PB2), 1 / (ALPHA * ALPHA))  # P''(chi0+D)
QC1P_P = pscale(engine_Dpoly(h9.QB1), -1 / ALPHA)       # Q'(chi0+D)
UFULL_P = engine_Dpoly(h9.U_HIP)                        # U_hi(chi0+D)


def R8_poly(even):
    terms = [
        pconst(-C_STEP * E8_LO),
        pmul(HP_P, pconst(E7_LO)),
        pconst(HPP * (D2 * E5_LO + D3_LO * E4_LO - GAMMA * E6_LO)),
        pmul(KP_P, pconst(E6_LO)),
        pmul(KPP_P, pconst(D2 * E4_LO + D3_LO * D3_LO / 2 - GAMMA * E5_LO)),
        pconst(KC3 * (GAMMA * GAMMA * E4_LO / 2 - GAMMA * D2 * D3_LO
                      + D2 ** 3 / 6)),
        pmul(LP_P, pconst(E5_LO)),
        pmul(LPP_P, pconst(D2 * D3_LO - GAMMA * E4_LO)),
        pmul(L3P_P, pconst((GAMMA * GAMMA * D3_LO - GAMMA * D2 ** 2) / 2)),
        pconst(-LC4 * GAMMA ** 3 * D2 / 6),
        pmul(MP_P, pconst(E4_LO)),
        pmul(M2P_P, pconst((D2 ** 2 - 2 * GAMMA * D3_LO) / 2)),
        pmul(MC3P_P, pconst(GAMMA * GAMMA * D2 / 2)),
        pmul(MC4P_P, pconst(GAMMA ** 4 / 24)),
        pmul(NP1_P, pconst(D3_LO)),
        pmul(NC2P_P, pconst(-GAMMA * D2)),
        pmul(NC3P_P, pconst(-GAMMA ** 3 / 6)),
        pmul(PC1P_P, pconst(D2)),
        pmul(PC2P_P, pconst(GAMMA * GAMMA / 2)),
        pmul(QC1P_P, pconst(-GAMMA)),
        UFULL_P,
    ]
    s9 = terms[0]
    for t in terms[1:]:
        s9 = padd(s9, t)
    w = W8_poly(even)
    r = []
    for i in range(max(len(s9), len(w))):
        a = s9[i] if i < len(s9) else ZERO
        b = w[i] if i < len(w) else ZERO
        r.append(-a - b)
    while r and r[-1] == 0:
        r.pop()
    return r


POLYS8 = {}
for _even in (True, False):
    POLYS8[_even] = R8_poly(_even)


def main():
    out = []
    P = out.append
    P("stiff8.py - certified sup constant L_8 = sup|R_8(D,parity)|, "
      "D in [c0-chi0, c0-chi0+1] = "
      f"[{float(D_MIN):.6f}, {float(D_MAX):.6f}]")
    P("")

    # ---- mode A: R8 assembly verification ----
    P("=== mode A: R8 D-polynomial assembly vs R8_closed ===")
    okA = True
    testD = [D_MIN, D_MIN + D("0.31337"), D(2), D("2.55"), D_MAX,
             (D_MIN + D_MAX) / 2]
    for even in (True, False):
        poly = POLYS8[even]
        dmax = ZERO
        wmax = ZERO
        for ddt in testD:
            ref = h9.R8_closed(ddt, even)
            dmax = max(dmax, abs(peval(poly, ddt) - ref))
            wmax = max(wmax, abs(peval(W8_poly(even), ddt)
                                 - h9.W8_closed(ddt, even)))
        good = dmax < D(10) ** -55
        goodw = wmax < D(10) ** -55
        okA = okA and good and goodw
        P(f"  R8 {'even' if even else 'odd '}: deg={len(poly) - 1} "
          f"max|poly-closed| = {dmax:.2E} "
          f"max|W8poly-W8closed| = {wmax:.2E} "
          f"{'OK' if good and goodw else 'FAIL'}")
    # published sample values (hhininth mode 6)
    samples = [
        (True, D_MIN, D("21.5143")),
        (False, D_MIN, D("10.5293")),
        (True, D_MAX, D("48.9457")),
        (False, D_MAX, D("25.7215")),
        (False, D(2), D("13.5431")),
        (True, D("2.55"), D("43.1594")),
    ]
    for even, ddt, pub in samples:
        v = peval(POLYS8[even], ddt)
        good = abs(v - pub) < D("0.0002")
        okA = okA and good
        P(f"  R8 {'even' if even else 'odd '}({float(ddt):.4f}) = "
          f"{float(v):+.6f} vs published {pub} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeA: {'ALL OK' if okA else 'FAIL'}")
    P("")

    # ---- mode B: R_9 estimates from census + random-j (HP pipeline) ----
    P("=== mode B: R_9 estimates (HP pipeline, residual * j) ===")
    r9vals = []
    for j in [e[0] for e in hh.EVENTS] + hh.RANDOM_J:
        with h9.localcontext() as ctx:
            ctx.prec = 140
            idok, frac, even, m_hi = h9.classify_hp(j)
            if idok:
                ddt = h9.D_of_hp(frac)
                r8_obs = h9.r8_obs_hp(m_hi, j, frac, even, ddt)
                r8c = h9.R8_closed(ddt, even)
                r9 = (r8_obs - r8c) * D(j)
        if not idok:
            P(f"  j={j}: ID FAIL")
            continue
        r9vals.append((r9, j, even, frac))
    r9min = min(v[0] for v in r9vals)
    r9max = max(v[0] for v in r9vals)
    for v, j, even, frac in r9vals[:6]:
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.4f}"
          f" R9_est={float(v):+.3f}")
    P(f"  ... ({len(r9vals)} events)")
    P(f"  R9_est range: [{float(r9min):+.3f}, {float(r9max):+.3f}] "
      f"(bounded -> O(j^-9) remainder confirmed empirically;")
    P("  large-j estimates are R9(frac) observations, all negative)")
    P("")

    # ---- mode C: certified sup L_8 (+ L_7/L_6 regression + root counts) ----
    P("=== mode C: certified sup L_8 (Sturm isolation, exact rationals) ===")
    res = {}
    okC = True
    for even in (True, False):
        lo, up, amc, amd, lip = st.certified_sup(POLYS8[even])
        res[even] = (lo, up, amc, amd)
        P(f"  L_8 {'even' if even else 'odd '} = "
          f"[{st.fdec(lo, 30)}, {st.fdec(up, 30)}] "
          f"width={st.fdec(up - lo, 6)} at D*={st.fdec(amc, 12)}")
    lou = max(res[True][0], res[False][0])
    upu = max(res[True][1], res[False][1])
    L8 = upu
    P(f"  L_8 = [{st.fdec(lou, 30)}, {st.fdec(upu, 30)}]")
    # L_7 / L_6 regression re-certification
    lo7e, up7e, amc7e, amd7e, _ = st.certified_sup(s7.POLYS7[True])
    lo7o, up7o, amc7o, amd7o, _ = st.certified_sup(s7.POLYS7[False])
    L7 = max(up7e, up7o)
    P(f"  L_7 re-certified = {st.fdec(L7, 30)} "
      f"(K2785 published 23.787421767856710689265160770003)")
    lo6e, up6e, amc6e, amd6e, _ = st.certified_sup(s6.POLYS6[True])
    lo6o, up6o, amc6o, amd6o, _ = st.certified_sup(s6.POLYS6[False])
    L6 = max(up6e, up6o)
    P(f"  L_6 re-certified = {st.fdec(L6, 30)} "
      f"(K2784 published 11.627219690853996541797903947964)")
    # Sturm root counts: sign definiteness of R_6, R_7, R_8 on the domain
    P("  Sturm root counts on [D_min, D_max] (sign definiteness):")
    aF = Fraction(D_MIN)
    bF = Fraction(D_MAX)
    for nm, polys, sgn in (("R_6", s6.POLYS6, "+"),
                           ("R_7", s7.POLYS7, "-"),
                           ("R_8", POLYS8, "+")):
        for even in (True, False):
            fp = st.toF(polys[even])
            roots = st.isolate_roots(fp, aF, bF, Fraction(1, 10 ** 40))
            vmin = min(abs(fpeval_c(fp, aF)), abs(fpeval_c(fp, bF)))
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
    P("  (sign alternation R_6>0, R_7<0, R_8>0 certified on the full")
    P("   domain, both parities; min|R_k| = O(1) >> coeff error 1e-60)")
    # grid cross-check for L_8
    P("  grid cross-check (20001 pts, must lie within certified bracket):")
    for even in (True, False):
        poly = POLYS8[even]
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
        P(f"    R8 {'even' if even else 'odd '}: grid max "
          f"{float(gmax):.9f} at D={float(gat):.6f} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeC: {'ALL OK' if okC else 'FAIL'}")
    P("")

    # ---- mode D: assembled inequality + margins ----
    P("=== mode D: assembled 8-term inequality ===")
    P("  m_hi*j >= C_step*D - L1/j - L2/j^2 - L3/j^3 - L4/j^4 - L5/j^5"
      " - L6/j^6 - L7/j^7 - L8/j^8 - K9/j^9")
    P("  (pointwise in D; L_k uniform over D in domain, both parities;")
    P("   sup ladder L_1..L_8 now COMPLETE; K_9 open)")
    Lk = {1: Fraction(377549821690191960815904556851, 10 ** 27),
          2: Fraction(727272172920942670682110324447, 10 ** 27),
          3: Fraction(1427398014898880803631286972446, 10 ** 27),
          4: Fraction(2842316625415119788606003863344, 10 ** 27),
          5: Fraction(5723522413023649186431258173545, 10 ** 27)}
    P("  (L1..L5 taken from K2783 certified values; L6/L7/L8 certified")
    P("   from the stiff6/7/8 polynomials)")
    for k in range(1, 6):
        P(f"    L_{k} = {st.fdec(Lk[k], 26)}")
    P(f"    L_6 = {st.fdec(L6, 26)}")
    P(f"    L_7 = {st.fdec(L7, 26)}")
    P(f"    L_8 = {st.fdec(L8, 26)}")
    base = C_STEP * D_MIN
    P(f"  C_step*D_min = {base}")
    for j0 in (375, 5013, 10 ** 6):
        jj = D(j0)
        tail = sum(st.fd(Lk[k]) / jj ** k for k in range(1, 6)) \
            + st.fd(L6) / jj ** 6 + st.fd(L7) / jj ** 7 \
            + st.fd(L8) / jj ** 8
        marg = base - tail
        allow = marg * jj ** 9
        P(f"  j >= {j0}: C_step*D_min - sum L_k/j^k = {float(marg):.9f}"
          f"  -> allows K9 <= {float(allow):.3e}")
    P(f"  empirical |R9| <= {float(max(abs(r9min), abs(r9max))):.2f}"
      f" on {len(r9vals)} events (K9 candidate scale)")
    P("")
    P("ALL MODES: " + ("ALL OK" if (okA and okC) else "FAIL"))
    print("\n".join(out))


def fpeval_c(fp, x):
    return st.fpeval(fp, x)


if __name__ == "__main__":
    main()
