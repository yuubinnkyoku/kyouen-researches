#!/usr/bin/env python3
# mech7.py - mechanical series reversion of the crossings and mechanical
# R6, as an independent check of the hand-derived closed forms in
# hhiseventh.py. Everything is exact Decimal series algebra on the engine7
# polynomials; no hand-derived crossing equations are used. Extension of
# the K2782 mech.py to seventh order: a6 (crossing j^-7 coefficient) is
# now solvable, and the mechanical R6 uses the x^7 coefficients.
import sys
import os
from decimal import Decimal as D, getcontext

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
getcontext().prec = 72
import hhiseventh as h7
import hhisixth as hh
from engine7 import pdiff_B

FACT = [D(1), D(1), D(2), D(6), D(24), D(120), D(720), D(5040)]
POLY_HI = [h7.G_HIP, h7.H_HIP, h7.K_HIP, h7.L_HIP, h7.M_HIP, h7.N_HIP, h7.P_HIP]
POLY_LO = [h7.G_LOP, h7.H_LOP, h7.K_LOP, h7.L_LOP, h7.M_LOP, h7.N_LOP, h7.P_LOP]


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
    """F^{(m)}(b*)/m! in b-units, m = 0..7."""
    out = []
    d = poly
    for m in range(8):
        if m > 0:
            d = pdiff_B(d)
        out.append(hh.peval(d, bstar) / FACT[m])
    return out


def xcoeff(TF, u, p):
    """Coefficient of x^p in sum_{ord>=1} x^ord * sum_m TF[ord][m] * u^m."""
    tot = D(0)
    for mo in range(1, 8):
        if mo > p:
            continue
        q = p - mo
        for m in range(8):
            um = spow(u, m, q + 1)
            tot += TF[mo - 1][m] * um[q]
    return tot


def revert(bstar, polys):
    """Solve T(j, a*j + c* + eps) = 1 as a formal series; return a[1..7]
    with eps = sum a[n] x^n, x = 1/j. The base c* kills the j^-1 term
    (G(c*) = 0), so a_p is determined by the x^{p+1} coefficient. a7
    would need the 8th-order engine term; it stays 0 here."""
    TF = [taylor_coeffs(P, bstar) for P in polys]
    a = [D(0)] * 9
    for p in range(1, 7):
        def xc(ap):
            u = [D(0)] * 9
            for n in range(1, 9):
                an = ap if n == p else a[n]
                u[n] = -an / hh.ALPHA
            return xcoeff(TF, u, p + 1)
        B = xc(D(0))
        A = xc(D(1)) - B
        a[p] = -B / A
    return a[1:8]


def inv_series(b, n):
    """Inverse of the series b (b[0] == 1) to x^{n-1}, Newton-Schulz."""
    v = [D(1)] + [D(0)] * (n - 1)
    for _ in range(5):
        t = smul(b, v, n)
        two = [D(2) - t[0]] + [-x for x in t[1:]]
        v = smul(v, two, n)
    return v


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
    names = ["a1", "a2", "a3", "a4", "a5", "a6", "a7"]
    ref = [-hh.GAMMA_HI, hh.GAMMA_HI, hh.D3_HI, hh.E4_HI, hh.E5_HI, h7.E6_HI, None]
    for i, nm in enumerate(names):
        if ref[i] is None:
            P(f"  {nm} = {str(a_hi[i])[:56]} (not solvable at 7th order)")
            continue
        P(f"  {nm} = {str(a_hi[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_hi[i] - ref[i]):+.2E}")
    P("  (K2782 Newton observation for a6: +4.948)")
    P("")
    P("=== mechanical reversion: T_lo crossing (base c0, b*=B0) ===")
    a_lo = revert(hh.B0, POLY_LO)
    ref = [-hh.GAMMA, hh.D2, hh.D3_LO, hh.E4_LO, hh.E5_LO, h7.E6_LO, None]
    for i, nm in enumerate(names):
        if ref[i] is None:
            P(f"  {nm} = {str(a_lo[i])[:56]} (not solvable at 7th order)")
            continue
        P(f"  {nm} = {str(a_lo[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_lo[i] - ref[i]):+.2E}")
    P("  (K2782 Newton observation for a6: +9.472)")
    P("")
    P("=== mechanical R6 vs R6_closed ===")
    for ddt, even in ((hh.C0 - hh.CHI0 + 1, True), (hh.C0 - hh.CHI0 + 1, False),
                      (D(2), False), (hh.C0 - hh.CHI0 + 2, False),
                      (D("2.55"), True), (hh.C0 - hh.CHI0, True),
                      (hh.C0 - hh.CHI0, False)):
        b_of = -hh.ONE - ddt / AL
        TF = [taylor_coeffs(p, b_of) for p in POLY_HI]
        u = [D(0)] + [-x / AL for x in a_lo[:7]]
        s7_mech = xcoeff(TF, u, 7)
        # w = 2*tau*x * bracket^-1, bracket = 1 + x*(chi0+ddt-1)/a
        #   + x^2*a1/a + ... + x^8*a7/a
        br = [D(1), (hh.CHI0 + ddt - 1) / AL]
        for n in range(1, 8):
            br.append(a_lo[n - 1] / AL)
        v = inv_series(br, 9)
        w = smul([D(0), 2 * hh.TAU], v, 9)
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
    P("=== mechanical R5 re-check (regression vs K2782 mech) ===")
    for ddt, even in ((hh.C0 - hh.CHI0 + 1, True), (D(2), False),
                      (D("2.55"), True)):
        b_of = -hh.ONE - ddt / AL
        TF = [taylor_coeffs(p, b_of) for p in POLY_HI]
        u = [D(0)] + [-x / AL for x in a_lo[:7]]
        s6_mech = xcoeff(TF, u, 6)
        br = [D(1), (hh.CHI0 + ddt - 1) / AL]
        for n in range(1, 8):
            br.append(a_lo[n - 1] / AL)
        v = inv_series(br, 9)
        w = smul([D(0), 2 * hh.TAU], v, 9)
        w2 = smul(w, w, 7)
        w4 = smul(w2, w2, 7)
        w6 = smul(w2, w4, 7)
        if even:
            c6 = -(w2[6] / 2) + (w4[6] / 24) - (w6[6] / 720)
        else:
            wh = [x / 2 for x in w]
            wh2 = smul(wh, wh, 7)
            wh4 = smul(wh2, wh2, 7)
            wh6 = smul(wh2, wh4, 7)
            c6 = -(wh2[6] / 2) + (wh4[6] / 24) - (wh6[6] / 720)
        r5_mech = c6 - s6_mech
        r5_cl = hh.R5_closed(ddt, even)
        P(f"  D={float(ddt):.4f} {'even' if even else 'odd '}: "
          f"R5_mech={float(r5_mech):+.6f} R5_closed={float(r5_cl):+.6f} "
          f"diff={float(r5_mech - r5_cl):+.6f}")
    P("")
    P("=== hand closed form vs mech reversion (final check) ===")
    P(f"  E6_HI - mech a6_hi: {float(h7.E6_HI - a_hi[5]):+.2E}")
    P(f"  E6_LO - mech a6_lo: {float(h7.E6_LO - a_lo[5]):+.2E}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
