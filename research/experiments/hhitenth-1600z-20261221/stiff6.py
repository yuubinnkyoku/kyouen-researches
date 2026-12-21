#!/usr/bin/env python3
# stiff6.py - certified sup constant L_6 = sup|R_6(D, parity)| for the
# h_hi stiffness inequality 6-term evaluation (K2783 next-task 2 /
# K2763 next-task 1 second half).
#
# R_6 closed form per hhiseventh.py (this kit) is assembled here as an
# EXACT Decimal-coefficient polynomial in D (degree 7), on top of the
# stiff.py machinery (K2783): engine polys at b = -1-D/alpha*, w_i
# polynomial in x0, exact rational (Fraction) Sturm isolation for the
# certified sup. The 6-term assembly
#   m_hi*j >= C_step*D - L1/j - ... - L6/j^6 - K7/j^7
# with L_6 certified closes the sup ladder R_1..R_6; K_7 (explicit
# O(j^-7) remainder constant) remains open, with the margin analysis
# giving its allowance at j >= 375 / 5013 and the empirical R_7 range.
#
# Modes (deterministic):
#  (A) R6 D-polynomial assembly vs hhiseventh.R6_closed + published
#      sample values (this kit mode 6)
#  (B) census 18 + random-j 12: R_7 estimates (residual * j^7) -
#      boundedness of the next-order coefficient
#  (C) certified sup L_6 (both parities), argmax, grid cross-check
#  (D) assembled 6-term inequality + margin analysis at j = 375 / 5013
import sys
import os
from decimal import Decimal as D, getcontext
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import hhiseventh as h7
import stiff as st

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
CHI0 = hh.CHI0
C0 = hh.C0
D_MIN = C0 - CHI0
D_MAX = C0 - CHI0 + 1

padd, psub, pmul, pscale, ppow = st.padd, st.psub, st.pmul, st.pscale, st.ppow
peval, pconst, engine_Dpoly = st.peval, st.pconst, st.engine_Dpoly

# ---- w5 and W polynomials -----------------------------------------------------

x0 = st.x0
x1c = -GAMMA / ALPHA
x2c = D2 / ALPHA
x3c = D3_LO / ALPHA
x4c = E4_LO / ALPHA
w1, w2, w3, w4 = st.w1, st.w2, st.w3, st.w4
x0sq = pmul(x0, x0)

# w5 = 2*tau*(-x4 + 2*x0*x3 + 2*x1*x2 - 3*x0^2*x2 - 3*x0*x1^2
#             + 4*x0^3*x1 - x0^5)
w5 = pscale(
    padd(padd(padd(padd(padd(padd(
        pconst(-x4c),
        pscale(pmul(x0, pconst(x3c)), 2)),
        pscale(pconst(x1c * x2c), 2)),
        pscale(pmul(x0sq, pconst(x2c)), -3)),
        pscale(pmul(x0, pmul(pconst(x1c), pconst(x1c))), -3)),
        pscale(pmul(ppow(x0, 3), pconst(x1c)), 4)),
        pscale(ppow(x0, 5), -1)),
    2 * TAU)


def W_poly(even):
    # W_even = 2*t*w5 + w1*w4 + w2*w3 - (4/3)t^3*w3 - 2*t^2*w1*w2
    #          - (1/3)t*w1^3 + (4/15)t^5*w1
    # W_odd  = t*w5/2 + w1*w4/4 + w2*w3/4 - (1/12)t^3*w3
    #          - (1/8)t^2*w1*w2 - (1/48)t*w1^3 + (1/240)t^5*w1
    if even:
        t1 = pscale(w5, 2 * TAU)
        t2 = pmul(w1, w4)
        t3 = pmul(w2, w3)
        t4 = pscale(w3, -D(4) * TAU ** 3 / 3)
        t5 = pscale(pmul(w1, w2), -2 * TAU * TAU)
        t6 = pscale(ppow(w1, 3), -TAU / 3)
        t7 = pscale(w1, D(4) * TAU ** 5 / 15)
    else:
        t1 = pscale(w5, TAU / 2)
        t2 = pscale(pmul(w1, w4), D(1) / 4)
        t3 = pscale(pmul(w2, w3), D(1) / 4)
        t4 = pscale(w3, -TAU ** 3 / 12)
        t5 = pscale(pmul(w1, w2), -TAU * TAU / 8)
        t6 = pscale(ppow(w1, 3), -TAU / 48)
        t7 = pscale(w1, TAU ** 5 / 240)
    return padd(padd(padd(padd(padd(padd(t1, t2), t3), t4), t5), t6), t7)


# ---- c-derivative helper polynomials in D -------------------------------------

HP_P = st.HP_P            # H'(chi0+D) = C_step + H''*D
KP_P = st.KP_P            # K' = Kc1+Kc2*D+Kc3*D^2/2
KPP_P = st.KPP_P          # K'' = Kc2+Kc3*D
LP_P = st.LP_P            # L' = Lc1+Lc2*D+Lc3*D^2/2+Lc4*D^3/6
LPP_P = st.LPP_P          # L'' = Lc2+Lc3*D+Lc4*D^2/2
L3P_P = [LC3, LC4]        # L''' = Lc3+Lc4*D
MP_P = pscale(engine_Dpoly(hh.MB1), -1 / ALPHA)     # M'(chi0+D)
M2P_P = pscale(engine_Dpoly(h7.MB2), 1 / (ALPHA * ALPHA))  # M''(chi0+D)
NP1_P = pscale(engine_Dpoly(h7.NB1), -1 / ALPHA)   # N'(chi0+D)
PFULL_P = engine_Dpoly(h7.P_HIP)                    # P_hi(chi0+D)


def R6_poly(even):
    s7 = padd(padd(padd(padd(padd(padd(padd(padd(padd(padd(padd(padd(
        pconst(-C_STEP * E6_LO),
        pmul(HP_P, pconst(E5_LO))),
        pconst(HPP * (D2 * D3_LO - GAMMA * E4_LO))),
        pmul(KP_P, pconst(E4_LO))),
        pmul(KPP_P, pconst((D2 ** 2 - 2 * GAMMA * D3_LO) / 2))),
        pconst(KC3 * GAMMA * GAMMA * D2 / 2)),
        pmul(LP_P, pconst(D3_LO))),
        pmul(LPP_P, pconst(-GAMMA * D2))),
        pmul(L3P_P, pconst(-GAMMA ** 3 / 6))),
        pmul(MP_P, pconst(D2))),
        pmul(M2P_P, pconst(GAMMA * GAMMA / 2))),
        pmul(NP1_P, pconst(-GAMMA))),
        PFULL_P)
    w = W_poly(even)
    r = []
    for i in range(max(len(s7), len(w))):
        a = s7[i] if i < len(s7) else ZERO
        b = w[i] if i < len(w) else ZERO
        r.append(-a - b)
    while r and r[-1] == 0:
        r.pop()
    return r


POLYS6 = {}
for _even in (True, False):
    POLYS6[_even] = R6_poly(_even)


def e_klo(j):
    for e in hh.EVENTS:
        if e[0] == j:
            return e[1]
    return None


def main():
    out = []
    P = out.append
    P("stiff6.py - certified sup constant L_6 = sup|R_6(D,parity)|, "
      "D in [c0-chi0, c0-chi0+1] = "
      f"[{float(D_MIN):.6f}, {float(D_MAX):.6f}]")
    P("")

    # ---- mode A: R6 assembly verification ----
    P("=== mode A: R6 D-polynomial assembly vs R6_closed ===")
    okA = True
    testD = [D_MIN, D_MIN + D("0.31337"), D(2), D("2.55"), D_MAX,
             (D_MIN + D_MAX) / 2]
    for even in (True, False):
        poly = POLYS6[even]
        dmax = ZERO
        for ddt in testD:
            ref = h7.R6_closed(ddt, even)
            dmax = max(dmax, abs(peval(poly, ddt) - ref))
        good = dmax < D(10) ** -58
        okA = okA and good
        P(f"  R6 {'even' if even else 'odd '}: deg={len(poly) - 1} "
          f"max|poly-closed| = {dmax:.2E} {'OK' if good else 'FAIL'}")
    # published sample values (hhiseventh mode 6 / mech7)
    samples = [
        (True, D_MIN, D("5.4270")),
        (False, D_MIN, D("2.8040")),
        (True, D_MAX, D("11.6272")),
        (False, D_MAX, D("6.8615")),
        (False, D(2), D("3.6523")),
        (True, D("2.55"), D("10.3752")),
    ]
    for even, ddt, pub in samples:
        v = peval(POLYS6[even], ddt)
        good = abs(v - pub) < D("0.0002")
        okA = okA and good
        P(f"  R6 {'even' if even else 'odd '}({float(ddt):.4f}) = "
          f"{float(v):+.6f} vs published {pub} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeA: {'ALL OK' if okA else 'FAIL'}")
    P("")

    # ---- mode B: R_7 estimates from census + random-j ----
    P("=== mode B: R_7 estimates (residual * j^7) ===")
    r7vals = []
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
             - h7.R6_closed(ddt, r["even"]) / jj ** 6)
        r7 = s * jj ** 7
        r7vals.append((r7, j, r["even"], frac))
    r7min = min(v[0] for v in r7vals)
    r7max = max(v[0] for v in r7vals)
    for v, j, even, frac in r7vals[:6]:
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.4f}"
          f" R7_est={float(v):+.3f}")
    P(f"  ... ({len(r7vals)} events)")
    P(f"  R7_est range: [{float(r7min):+.3f}, {float(r7max):+.3f}] "
      f"(bounded -> O(j^-7) remainder confirmed empirically)")
    P("")

    # ---- mode C: certified sup L_6 ----
    P("=== mode C: certified sup L_6 (Sturm isolation, exact rationals) ===")
    res = {}
    for even in (True, False):
        lo, up, amc, amd, lip = st.certified_sup(POLYS6[even])
        res[even] = (lo, up, amc, amd)
        P(f"  L_6 {'even' if even else 'odd '} = "
          f"[{st.fdec(lo, 30)}, {st.fdec(up, 30)}] "
          f"width={st.fdec(up - lo, 6)} at D*={st.fdec(amc, 12)}")
    lou = max(res[True][0], res[False][0])
    upu = max(res[True][1], res[False][1])
    L6 = upu
    P(f"  L_6 = [{st.fdec(lou, 30)}, {st.fdec(upu, 30)}]")
    P("  grid cross-check (20001 pts, must lie within certified bracket):")
    okC = True
    for even in (True, False):
        poly = POLYS6[even]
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
        P(f"    R6 {'even' if even else 'odd '}: grid max "
          f"{float(gmax):.9f} at D={float(gat):.6f} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeC: {'ALL OK' if okC else 'FAIL'}")
    P("")

    # ---- mode D: assembled inequality + margins ----
    P("=== mode D: assembled 6-term inequality ===")
    P("  m_hi*j >= C_step*D - L1/j - L2/j^2 - L3/j^3 - L4/j^4 - L5/j^5"
      " - L6/j^6 - K7/j^7")
    P("  (pointwise in D; L_k uniform over D in domain, both parities;")
    P("   K7 = explicit O(j^-7) remainder constant - open)")
    Lk = {1: Fraction(377549821690191960815904556851, 10 ** 27),
          2: Fraction(727272172920942670682110324447, 10 ** 27),
          3: Fraction(1427398014898880803631286972446, 10 ** 27),
          4: Fraction(2842316625415119788606003863344, 10 ** 27),
          5: Fraction(5723522413023649186431258173545, 10 ** 27)}
    P("  (L1..L5 taken from K2783 certified values; L6 certified here)")
    for k in range(1, 6):
        P(f"    L_{k} = {st.fdec(Lk[k], 26)}")
    P(f"    L_6 = {st.fdec(L6, 26)}")
    base = C_STEP * D_MIN
    P(f"  C_step*D_min = {base}")
    for j0 in (375, 5013, 10 ** 6):
        jj = D(j0)
        tail = sum(st.fd(Lk[k]) / jj ** k for k in range(1, 6)) \
            + st.fd(L6) / jj ** 6
        marg = base - tail
        allow = marg * jj ** 7
        P(f"  j >= {j0}: C_step*D_min - sum L_k/j^k = {float(marg):.9f}"
          f"  -> allows K7 <= {float(allow):.3e}")
    P(f"  empirical |R7| <= {float(max(abs(r7min), abs(r7max))):.2f}"
      f" on {len(r7vals)} events")
    P("")
    P("ALL MODES: " + ("ALL OK" if (okA and okC) else "FAIL"))
    print("\n".join(out))


if __name__ == "__main__":
    main()
