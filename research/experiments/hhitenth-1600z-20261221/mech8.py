#!/usr/bin/env python3
# mech8.py - mechanical series reversion of the crossings and mechanical
# R7, as an independent check of the hand-derived closed forms in
# hhieighth.py. Everything is exact Decimal series algebra on the engine8
# polynomials; no hand-derived crossing equations are used. Extension of
# the K2784 mech7.py to eighth order: a7 (crossing j^-8 coefficient) is
# now solvable, and the mechanical R7 uses the x^8 coefficients.
import sys
import os
from decimal import Decimal as D, getcontext

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
getcontext().prec = 72
import hhieighth as h8
import hhiseventh as h7
import hhisixth as hh
from engine8 import pdiff_B

FACT = [D(1), D(1), D(2), D(6), D(24), D(120), D(720), D(5040), D(40320)]
POLY_HI = [h8.G_HIP, h8.H_HIP, h8.K_HIP, h8.L_HIP, h8.M_HIP, h8.N_HIP,
           h8.P_HIP, h8.Q_HIP]
POLY_LO = [h8.G_LOP, h8.H_LOP, h8.K_LOP, h8.L_LOP, h8.M_LOP, h8.N_LOP,
           h8.P_LOP, h8.Q_LOP]


def smul(a, b, n=None):
    if n is None:
        n = len(a) + len(b) - 1
    r = [D(0)] * n
    for i, ai in enumerate(a):
        if ai and i < n:
            for j, bj in enumerate(b):
                if bj and i + j < n:
                    r[i + j] += ai * bj
    return r


def spow(u, m, n=None):
    r = [D(1)] + [D(0)] * ((n - 1) if n else 0)
    for _ in range(m):
        r = smul(r, u, n)
    return r


def taylor_coeffs(poly, bstar):
    """F^{(m)}(b*)/m! in b-units, m = 0..8."""
    out = []
    d = poly
    for m in range(9):
        if m > 0:
            d = pdiff_B(d)
        out.append(hh.peval(d, bstar) / FACT[m])
    return out


def xcoeff(TF, u, p):
    """Coefficient of x^p in sum_{ord>=1} x^ord * sum_m TF[ord][m] * u^m."""
    tot = D(0)
    for mo in range(1, 9):
        if mo > p:
            continue
        q = p - mo
        for m in range(9):
            um = spow(u, m, q + 1)
            tot += TF[mo - 1][m] * um[q]
    return tot


def revert(bstar, polys):
    """Solve T(j, a*j + c* + eps) = 1 as a formal series; return a[1..8]
    with eps = sum a[n] x^n, x = 1/j. The base c* kills the j^-1 term
    (G(c*) = 0), so a_p is determined by the x^{p+1} coefficient. a8
    would need the 9th-order engine term; it stays 0 here."""
    TF = [taylor_coeffs(P, bstar) for P in polys]
    a = [D(0)] * 10
    for p in range(1, 8):
        def xc(ap):
            u = [D(0)] * 10
            for n in range(1, 10):
                an = ap if n == p else a[n]
                u[n] = -an / hh.ALPHA
            return xcoeff(TF, u, p + 1)
        B = xc(D(0))
        A = xc(D(1)) - B
        a[p] = -B / A
    return a[1:9]


def inv_series(b, n):
    """Inverse of the series b (b[0] == 1) to x^{n-1}, Newton-Schulz."""
    v = [D(1)] + [D(0)] * (n - 1)
    for _ in range(5):
        t = smul(b, v, n)
        two = [D(2) - t[0]] + [-x for x in t[1:]]
        v = smul(v, two, n)
    return v


def cos_minus_1_x8(w):
    """x^8 coefficient of cos(w)-1 for w series with w[0] == 0."""
    w2 = smul(w, w, 9)
    w4 = smul(w2, w2, 9)
    w6 = smul(w2, w4, 9)
    w8 = smul(w4, w4, 9)
    return (-(w2[8] / 2) + (w4[8] / 24) - (w6[8] / 720)
            + (w8[8] / 40320))


def cos_minus_1_x7(w):
    """x^7 coefficient of cos(w)-1 for w series with w[0] == 0."""
    w2 = smul(w, w, 8)
    w4 = smul(w2, w2, 8)
    w6 = smul(w2, w4, 8)
    return -(w2[7] / 2) + (w4[7] / 24) - (w6[7] / 720)


def main():
    out = []
    P = out.append
    AL = hh.ALPHA
    P("=== mechanical reversion: T_hi crossing (base chi0, b*=-1) ===")
    a_hi = revert(D(-1), POLY_HI)
    names = ["a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"]
    ref = [-hh.GAMMA_HI, hh.GAMMA_HI, hh.D3_HI, hh.E4_HI, hh.E5_HI,
           h7.E6_HI, h8.E7_HI, None]
    for i, nm in enumerate(names):
        if ref[i] is None:
            P(f"  {nm} = {str(a_hi[i])[:56]} (not solvable at 8th order)")
            continue
        P(f"  {nm} = {str(a_hi[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_hi[i] - ref[i]):+.2E}")
    P("  (K2784 Newton observation for a7: -8.011)")
    P("")
    P("=== mechanical reversion: T_lo crossing (base c0, b*=B0) ===")
    a_lo = revert(hh.B0, POLY_LO)
    ref = [-hh.GAMMA, hh.D2, hh.D3_LO, hh.E4_LO, hh.E5_LO,
           h7.E6_LO, h8.E7_LO, None]
    for i, nm in enumerate(names):
        if ref[i] is None:
            P(f"  {nm} = {str(a_lo[i])[:56]} (not solvable at 8th order)")
            continue
        P(f"  {nm} = {str(a_lo[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_lo[i] - ref[i]):+.2E}")
    P("  (K2784 Newton observation for a7: -17.326)")
    P("")
    P("=== mechanical R7 vs R7_closed ===")
    for ddt, even in ((hh.C0 - hh.CHI0 + 1, True), (hh.C0 - hh.CHI0 + 1, False),
                      (D(2), False), (hh.C0 - hh.CHI0 + 2, False),
                      (D("2.55"), True), (hh.C0 - hh.CHI0, True),
                      (hh.C0 - hh.CHI0, False)):
        b_of = -hh.ONE - ddt / AL
        TF = [taylor_coeffs(p, b_of) for p in POLY_HI]
        u = [D(0)] + [-x / AL for x in a_lo[:7]]
        s8_mech = xcoeff(TF, u, 8)
        # w = 2*tau*x * bracket^-1, bracket = 1 + x*(chi0+ddt-1)/a
        #   + x^2*a1/a + ... + x^9*a8/a
        br = [D(1), (hh.CHI0 + ddt - 1) / AL]
        for n in range(1, 9):
            br.append(a_lo[n - 1] / AL)
        v = inv_series(br, 10)
        w = smul([D(0), 2 * hh.TAU], v, 10)
        if even:
            c8 = cos_minus_1_x8(w)
        else:
            wh = [x / 2 for x in w]
            c8 = cos_minus_1_x8(wh)
        r7_mech = c8 - s8_mech
        r7_cl = h8.R7_closed(ddt, even)
        P(f"  D={float(ddt):.4f} {'even' if even else 'odd '}: "
          f"R7_mech={float(r7_mech):+.6f} R7_closed={float(r7_cl):+.6f} "
          f"diff={float(r7_mech - r7_cl):+.6f}")
    P("")
    P("=== mechanical R6 re-check (regression vs K2784 mech7) ===")
    for ddt, even in ((hh.C0 - hh.CHI0 + 1, True), (D(2), False),
                      (D("2.55"), True)):
        b_of = -hh.ONE - ddt / AL
        TF = [taylor_coeffs(p, b_of) for p in POLY_HI]
        u = [D(0)] + [-x / AL for x in a_lo[:7]]
        s7_mech = xcoeff(TF, u, 7)
        br = [D(1), (hh.CHI0 + ddt - 1) / AL]
        for n in range(1, 9):
            br.append(a_lo[n - 1] / AL)
        v = inv_series(br, 10)
        w = smul([D(0), 2 * hh.TAU], v, 10)
        if even:
            c7 = cos_minus_1_x7(w)
        else:
            wh = [x / 2 for x in w]
            c7 = cos_minus_1_x7(wh)
        r6_mech = c7 - s7_mech
        r6_cl = h7.R6_closed(ddt, even)
        P(f"  D={float(ddt):.4f} {'even' if even else 'odd '}: "
          f"R6_mech={float(r6_mech):+.6f} R6_closed={float(r6_cl):+.6f} "
          f"diff={float(r6_mech - r6_cl):+.6f}")
    P("")
    P("=== hand closed form vs mech reversion (final check) ===")
    P(f"  E7_HI - mech a7_hi: {float(h8.E7_HI - a_hi[6]):+.2E}")
    P(f"  E7_LO - mech a7_lo: {float(h8.E7_LO - a_lo[6]):+.2E}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
