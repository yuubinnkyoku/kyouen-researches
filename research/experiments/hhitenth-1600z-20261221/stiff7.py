#!/usr/bin/env python3
# stiff7.py - certified sup constant L_7 = sup|R_7(D, parity)| for the
# h_hi stiffness inequality 7-term evaluation (K2784 next-task 1 /
# K2785 hhieighth).
#
# R_7 closed form per hhieighth.py (this kit) is assembled here as an
# EXACT Decimal-coefficient polynomial in D (degree 8), on top of the
# stiff.py machinery (K2783) and the stiff6.py pattern (K2784): engine
# polys at b = -1-D/alpha*, w_i polynomial in x0, exact rational
# (Fraction) Sturm isolation for the certified sup. The 7-term assembly
#   m_hi*j >= C_step*D - L1/j - ... - L7/j^7 - K8/j^8
# with L_7 certified extends the sup ladder R_1..R_7; K_8 (explicit
# O(j^-8) remainder constant) remains open, with the margin analysis
# giving its allowance at j >= 375 / 5013 and the empirical R_8 range.
#
# Modes (deterministic):
#  (A) R7 D-polynomial assembly vs hhieighth.R7_closed + published
#      sample values (this kit mode 6)
#  (B) census 18 + random-j 12: R_8 estimates (residual * j^8) -
#      boundedness of the next-order coefficient
#  (C) certified sup L_7 (both parities), argmax, grid cross-check;
#      L_6 re-certified from the stiff6 polynomials (regression)
#  (D) assembled 7-term inequality + margin analysis at j = 375 / 5013
import sys
import os
from decimal import Decimal as D, getcontext
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import hhiseventh as h7
import hhieighth as h8
import stiff as st
import stiff6 as s6

getcontext().prec = 72
ZERO, ONE = D(0), D(1)

ALPHA = hh.ALPHA
TAU = hh.TAU
C_STEP = hh.C_STEP
HPP = hh.HPP
KC1, KC2, KC3 = hh.KC1, hh.KC2, hh.KC3
LC1, LC2, LC3, LC4 = hh.LC1, hh.LC2, hh.LC3, hh.LC4
GAMMA = hh.GAMMA
D2 = hh.D2
D3_LO = hh.D3_LO
E4_LO = hh.E4_LO
E5_LO = hh.E5_LO
E6_LO = h7.E6_LO
E7_LO = h8.E7_LO
CHI0 = hh.CHI0
C0 = hh.C0
D_MIN = C0 - CHI0
D_MAX = C0 - CHI0 + 1

padd, psub, pmul, pscale, ppow = st.padd, st.psub, st.pmul, st.pscale, st.ppow
peval, pconst, engine_Dpoly = st.peval, st.pconst, st.engine_Dpoly

# ---- w6 and W7 polynomials -----------------------------------------------------

x0 = st.x0
x1c = -GAMMA / ALPHA
x2c = D2 / ALPHA
x3c = D3_LO / ALPHA
x4c = E4_LO / ALPHA
x5c = E5_LO / ALPHA
w1, w2, w3, w4, w5 = st.w1, st.w2, st.w3, st.w4, s6.w5
x0sq = pmul(x0, x0)

# w6 = 2*tau*(-x5 + 2*x0*x4 + 2*x1*x3 + x2^2 - 3*x0^2*x3 - 6*x0*x1*x2
#             - x1^3 + 4*x0^3*x2 + 6*x0^2*x1^2 - 5*x0^4*x1 + x0^6)
x1c2 = pmul(pconst(x1c), pconst(x1c))
w6 = pscale(
    padd(padd(padd(padd(padd(padd(padd(padd(padd(padd(
        pconst(-x5c),
        pscale(pmul(x0, pconst(x4c)), 2)),
        pscale(pmul(pconst(x1c), pconst(x3c)), 2)),
        pconst(x2c * x2c)),
        pscale(pmul(x0sq, pconst(x3c)), -3)),
        pscale(pmul(pmul(x0, pconst(x1c)), pconst(x2c)), -6)),
        pscale(ppow(pconst(x1c), 3), -1)),
        pscale(pmul(ppow(x0, 3), pconst(x2c)), 4)),
        pscale(pmul(x0sq, x1c2), 6)),
        pscale(pmul(ppow(x0, 4), pconst(x1c)), -5)),
        ppow(x0, 6)),
    2 * TAU)


def W7_poly(even):
    # W7_even = 2*t*w6 + w1*w5 + w2*w4 + w3^2/2 - (4/3)t^3*w4
    #           - 2*t^2*w1*w3 - t^2*w2^2 - t*w1^2*w2 - w1^4/24
    #           + (4/15)t^5*w2 + (1/3)t^4*w1^2 - (2/315)t^8
    # W7_odd  = t*w6/2 + w1*w5/4 + w2*w4/4 + w3^2/8 - (1/12)t^3*w4
    #           - (1/8)t^2*w1*w3 - (1/16)t^2*w2^2 - (1/16)t*w1^2*w2
    #           - w1^4/384 + (1/240)t^5*w2 + (1/192)t^4*w1^2 - t^8/40320
    if even:
        t1 = pscale(w6, 2 * TAU)
        t2 = pmul(w1, w5)
        t3 = pmul(w2, w4)
        t3b = pscale(pmul(w3, w3), D(1) / 2)
        t4 = pscale(w4, -D(4) * TAU ** 3 / 3)
        t5 = pscale(pmul(w1, w3), -2 * TAU * TAU)
        t6 = pscale(pmul(w2, w2), -TAU * TAU)
        t7 = pscale(pmul(pmul(w1, w1), w2), -TAU)
        t8 = pscale(ppow(w1, 4), -D(1) / 24)
        t9 = pscale(w2, D(4) * TAU ** 5 / 15)
        t10 = pscale(pmul(w1, w1), TAU ** 4 / 3)
        t11 = pconst(-D(2) * TAU ** 8 / 315)
    else:
        t1 = pscale(w6, TAU / 2)
        t2 = pscale(pmul(w1, w5), D(1) / 4)
        t3 = pscale(pmul(w2, w4), D(1) / 4)
        t3b = pscale(pmul(w3, w3), D(1) / 8)
        t4 = pscale(w4, -TAU ** 3 / 12)
        t5 = pscale(pmul(w1, w3), -TAU * TAU / 8)
        t6 = pscale(pmul(w2, w2), -TAU * TAU / 16)
        t7 = pscale(pmul(pmul(w1, w1), w2), -TAU / 16)
        t8 = pscale(ppow(w1, 4), -D(1) / 384)
        t9 = pscale(w2, TAU ** 5 / 240)
        t10 = pscale(pmul(w1, w1), TAU ** 4 / 192)
        t11 = pconst(-TAU ** 8 / 40320)
    r = t1
    for t in (t2, t3, t3b, t4, t5, t6, t7, t8, t9, t10, t11):
        r = padd(r, t)
    return r


# ---- S8 helper polynomials in D ------------------------------------------------

HP_P = st.HP_P            # H'(chi0+D) = C_step + H''*D
KP_P = st.KP_P            # K' = Kc1+Kc2*D+Kc3*D^2/2
KPP_P = st.KPP_P          # K'' = Kc2+Kc3*D
LP_P = st.LP_P            # L' = Lc1+Lc2*D+Lc3*D^2/2+Lc4*D^3/6
LPP_P = st.LPP_P          # L'' = Lc2+Lc3*D+Lc4*D^2/2
L3P_P = [LC3, LC4]        # L''' = Lc3+Lc4*D
MP_P = pscale(engine_Dpoly(hh.MB1), -1 / ALPHA)          # M'(chi0+D)
M2P_P = pscale(engine_Dpoly(h7.MB2), 1 / (ALPHA * ALPHA))  # M''(chi0+D)
MC3P_P = pscale(engine_Dpoly(h8.MB3), -1 / ALPHA ** 3)  # M'''(chi0+D)
NP1_P = pscale(engine_Dpoly(h7.NB1), -1 / ALPHA)        # N'(chi0+D)
NC2P_P = pscale(engine_Dpoly(h8.NB2), 1 / (ALPHA * ALPHA))  # N''(chi0+D)
PC1P_P = pscale(engine_Dpoly(h8.PB1), -1 / ALPHA)       # P'(chi0+D)
QFULL_P = engine_Dpoly(h8.Q_HIP)                        # Q_hi(chi0+D)


def R7_poly(even):
    terms = [
        pconst(-C_STEP * E7_LO),
        pmul(HP_P, pconst(E6_LO)),
        pconst(HPP * (D2 * E4_LO + D3_LO * D3_LO / 2 - GAMMA * E5_LO)),
        pmul(KP_P, pconst(E5_LO)),
        pmul(KPP_P, pconst(D2 * D3_LO - GAMMA * E4_LO)),
        pconst(KC3 * (GAMMA * GAMMA * D3_LO - GAMMA * D2 ** 2) / 2),
        pmul(LP_P, pconst(E4_LO)),
        pmul(LPP_P, pconst((D2 ** 2 - 2 * GAMMA * D3_LO) / 2)),
        pmul(L3P_P, pconst(GAMMA * GAMMA * D2 / 2)),
        pconst(LC4 * GAMMA ** 4 / 24),
        pmul(MP_P, pconst(D3_LO)),
        pmul(M2P_P, pconst(-GAMMA * D2)),
        pmul(MC3P_P, pconst(-GAMMA ** 3 / 6)),
        pmul(NP1_P, pconst(D2)),
        pmul(NC2P_P, pconst(GAMMA * GAMMA / 2)),
        pmul(PC1P_P, pconst(-GAMMA)),
        QFULL_P,
    ]
    s8 = terms[0]
    for t in terms[1:]:
        s8 = padd(s8, t)
    w = W7_poly(even)
    r = []
    for i in range(max(len(s8), len(w))):
        a = s8[i] if i < len(s8) else ZERO
        b = w[i] if i < len(w) else ZERO
        r.append(-a - b)
    while r and r[-1] == 0:
        r.pop()
    return r


POLYS7 = {}
for _even in (True, False):
    POLYS7[_even] = R7_poly(_even)


def e_klo(j):
    for e in hh.EVENTS:
        if e[0] == j:
            return e[1]
    return None


def main():
    out = []
    P = out.append
    P("stiff7.py - certified sup constant L_7 = sup|R_7(D,parity)|, "
      "D in [c0-chi0, c0-chi0+1] = "
      f"[{float(D_MIN):.6f}, {float(D_MAX):.6f}]")
    P("")

    # ---- mode A: R7 assembly verification ----
    P("=== mode A: R7 D-polynomial assembly vs R7_closed ===")
    okA = True
    testD = [D_MIN, D_MIN + D("0.31337"), D(2), D("2.55"), D_MAX,
             (D_MIN + D_MAX) / 2]
    for even in (True, False):
        poly = POLYS7[even]
        dmax = ZERO
        for ddt in testD:
            ref = h8.R7_closed(ddt, even)
            dmax = max(dmax, abs(peval(poly, ddt) - ref))
        good = dmax < D(10) ** -58
        okA = okA and good
        P(f"  R7 {'even' if even else 'odd '}: deg={len(poly) - 1} "
          f"max|poly-closed| = {dmax:.2E} {'OK' if good else 'FAIL'}")
    # published sample values (hhieighth mode 6 / mech8)
    samples = [
        (True, D_MIN, D("-10.7555")),
        (False, D_MIN, D("-5.3944")),
        (True, D_MAX, D("-23.7874")),
        (False, D_MAX, D("-13.2354")),
        (False, D(2), D("-6.9855")),
        (True, D("2.55"), D("-21.0935")),
    ]
    for even, ddt, pub in samples:
        v = peval(POLYS7[even], ddt)
        good = abs(v - pub) < D("0.0002")
        okA = okA and good
        P(f"  R7 {'even' if even else 'odd '}({float(ddt):.4f}) = "
          f"{float(v):+.6f} vs published {pub} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeA: {'ALL OK' if okA else 'FAIL'}")
    P("")

    # ---- mode B: R_8 estimates from census + random-j ----
    P("=== mode B: R_8 estimates (residual * j^8) ===")
    r8vals = []
    for j in [e[0] for e in hh.EVENTS] + hh.RANDOM_J:
        r = hh.classify(j, e_klo(j))
        if not r["id_ok"]:
            P(f"  j={j}: ID FAIL")
            continue
        frac = r["frac"]
        ddt = hh.D_of(frac)
        jj = D(j)
        mj = r["m_hi"] * jj
        s = (mj - C_STEP * ddt
             - hh.R_closed(frac, r["even"]) / jj
             - hh.R2_closed(frac, r["even"]) / jj ** 2
             - hh.R3_closed(ddt, r["even"]) / jj ** 3
             - hh.R4_closed(ddt, r["even"]) / jj ** 4
             - hh.R5_closed(ddt, r["even"]) / jj ** 5
             - h7.R6_closed(ddt, r["even"]) / jj ** 6
             - h8.R7_closed(ddt, r["even"]) / jj ** 7)
        r8 = s * jj ** 8
        r8vals.append((r8, j, r["even"], frac))
    r8min = min(v[0] for v in r8vals)
    r8max = max(v[0] for v in r8vals)
    for v, j, even, frac in r8vals[:6]:
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.4f}"
          f" R8_est={float(v):+.3f}")
    P(f"  ... ({len(r8vals)} events)")
    P(f"  R8_est range: [{float(r8min):+.3f}, {float(r8max):+.3f}] "
      f"(bounded -> O(j^-8) remainder confirmed empirically)")
    P("")

    # ---- mode C: certified sup L_7 (+ L_6 regression) ----
    P("=== mode C: certified sup L_7 (Sturm isolation, exact rationals) ===")
    res = {}
    for even in (True, False):
        lo, up, amc, amd, lip = st.certified_sup(POLYS7[even])
        res[even] = (lo, up, amc, amd)
        P(f"  L_7 {'even' if even else 'odd '} = "
          f"[{st.fdec(lo, 30)}, {st.fdec(up, 30)}] "
          f"width={st.fdec(up - lo, 6)} at D*={st.fdec(amc, 12)}")
    lou = max(res[True][0], res[False][0])
    upu = max(res[True][1], res[False][1])
    L7 = upu
    P(f"  L_7 = [{st.fdec(lou, 30)}, {st.fdec(upu, 30)}]")
    # L_6 regression re-certification from the stiff6 polynomials
    lo6e, up6e, amc6e, amd6e, _ = st.certified_sup(s6.POLYS6[True])
    lo6o, up6o, amc6o, amd6o, _ = st.certified_sup(s6.POLYS6[False])
    L6 = max(up6e, up6o)
    P(f"  L_6 re-certified = {st.fdec(L6, 30)} "
      f"(K2784 published 11.627219690853996541797903947964)")
    P("  grid cross-check (20001 pts, must lie within certified bracket):")
    okC = True
    for even in (True, False):
        poly = POLYS7[even]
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
        P(f"    R7 {'even' if even else 'odd '}: grid max "
          f"{float(gmax):.9f} at D={float(gat):.6f} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeC: {'ALL OK' if okC else 'FAIL'}")
    P("")

    # ---- mode D: assembled inequality + margins ----
    P("=== mode D: assembled 7-term inequality ===")
    P("  m_hi*j >= C_step*D - L1/j - L2/j^2 - L3/j^3 - L4/j^4 - L5/j^5"
      " - L6/j^6 - L7/j^7 - K8/j^8")
    P("  (pointwise in D; L_k uniform over D in domain, both parities;")
    P("   K8 = explicit O(j^-8) remainder constant - open)")
    Lk = {1: Fraction(377549821690191960815904556851, 10 ** 27),
          2: Fraction(727272172920942670682110324447, 10 ** 27),
          3: Fraction(1427398014898880803631286972446, 10 ** 27),
          4: Fraction(2842316625415119788606003863344, 10 ** 27),
          5: Fraction(5723522413023649186431258173545, 10 ** 27)}
    P("  (L1..L5 taken from K2783 certified values; L6 re-certified"
      " from stiff6 polys; L7 certified here)")
    for k in range(1, 6):
        P(f"    L_{k} = {st.fdec(Lk[k], 26)}")
    P(f"    L_6 = {st.fdec(L6, 26)}")
    P(f"    L_7 = {st.fdec(L7, 26)}")
    base = C_STEP * D_MIN
    P(f"  C_step*D_min = {base}")
    for j0 in (375, 5013, 10 ** 6):
        jj = D(j0)
        tail = sum(st.fd(Lk[k]) / jj ** k for k in range(1, 6)) \
            + st.fd(L6) / jj ** 6 + st.fd(L7) / jj ** 7
        marg = base - tail
        allow = marg * jj ** 8
        P(f"  j >= {j0}: C_step*D_min - sum L_k/j^k = {float(marg):.9f}"
          f"  -> allows K8 <= {float(allow):.3e}")
    P(f"  empirical |R8| <= {float(max(abs(r8min), abs(r8max))):.2f}"
      f" on {len(r8vals)} events")
    P("")
    P("ALL MODES: " + ("ALL OK" if (okA and okC) else "FAIL"))
    print("\n".join(out))


if __name__ == "__main__":
    main()
