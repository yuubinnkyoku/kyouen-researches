#!/usr/bin/env python3
# mech.py - mechanical series reversion of the crossings and mechanical
# R5, as an independent check of the hand-derived closed forms in
# hhisixth.py. Everything is exact Decimal series algebra on the engine6
# polynomials; no hand-derived crossing equations are used.
import sys
import os
from decimal import Decimal as D, getcontext

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
getcontext().prec = 72
import hhisixth as hh
from engine6 import pdiff_B

FACT = [D(1), D(1), D(2), D(6), D(24), D(120), D(720)]
POLY_HI = [hh.G_HIP, hh.H_HIP, hh.K_HIP, hh.L_HIP, hh.M_HIP, hh.N_HIP]
POLY_LO = [hh.G_LOP, hh.H_LOP, hh.K_LOP, hh.L_LOP, hh.M_LOP, hh.N_LOP]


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
    """F^{(m)}(b*)/m! in b-units, m = 0..6."""
    out = []
    d = poly
    for m in range(7):
        if m > 0:
            d = pdiff_B(d)
        out.append(hh.peval(d, bstar) / FACT[m])
    return out


def xcoeff(TF, u, p):
    """Coefficient of x^p in sum_{ord>=1} x^ord * sum_m TF[ord][m] * u^m."""
    tot = D(0)
    for mo in range(1, 7):
        if mo > p:
            continue
        q = p - mo
        for m in range(7):
            um = spow(u, m, q + 1)
            tot += TF[mo - 1][m] * um[q]
    return tot


def revert(bstar, polys):
    """Solve T(j, a*j + c* + eps) = 1 as a formal series; return a[1..6]
    with eps = sum a[n] x^n, x = 1/j. The base c* kills the j^-1 term
    (G(c*) = 0), so a_p is determined by the x^{p+1} coefficient. a6
    would need the 7th-order engine term; it stays 0 here."""
    TF = [taylor_coeffs(P, bstar) for P in polys]
    a = [D(0)] * 8
    for p in range(1, 6):
        def xc(ap):
            u = [D(0)] * 8
            for n in range(1, 8):
                an = ap if n == p else a[n]
                u[n] = -an / hh.ALPHA
            return xcoeff(TF, u, p + 1)
        B = xc(D(0))
        A = xc(D(1)) - B
        a[p] = -B / A
    return a[1:7]


def inv_series(b, n):
    """Inverse of the series b (b[0] == 1) to x^{n-1}, Newton-Schulz."""
    v = [D(1)] + [D(0)] * (n - 1)
    for _ in range(4):
        t = smul(b, v, n)
        two = [D(2) - t[0]] + [-x for x in t[1:]]
        v = smul(v, two, n)
    return v


def cos_minus_1_x6(w):
    """x^6 coefficient of cos(w)-1 for w series with w[0] == 0."""
    w2 = smul(w, w, 7)
    w4 = smul(w2, w2, 7)
    w6 = smul(w2, w4, 7)
    return -(w2[6] / 2) + (w4[6] / 24) - (w6[6] / 720)


def main():
    out = []
    P = out.append
    AL = hh.ALPHA
    P("=== mechanical reversion: T_hi crossing (base chi0, b*=-1) ===")
    a_hi = revert(D(-1), POLY_HI)
    names = ["a1", "a2", "a3", "a4", "a5", "a6"]
    ref = [-hh.GAMMA_HI, hh.GAMMA_HI, hh.D3_HI, hh.E4_HI, hh.E5_HI, None]
    for i, nm in enumerate(names):
        if ref[i] is None:
            P(f"  {nm} = {str(a_hi[i])[:56]} (not solvable at 6th order)")
            continue
        P(f"  {nm} = {str(a_hi[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_hi[i] - ref[i]):+.2E}")
    P("  (K2781 Newton observation for a5: -3.162)")
    P("")
    P("=== mechanical reversion: T_lo crossing (base c0, b*=B0) ===")
    a_lo = revert(hh.B0, POLY_LO)
    ref = [-hh.GAMMA, hh.D2, hh.D3_LO, hh.E4_LO, hh.E5_LO, None]
    for i, nm in enumerate(names):
        if ref[i] is None:
            P(f"  {nm} = {str(a_lo[i])[:56]} (not solvable at 6th order)")
            continue
        P(f"  {nm} = {str(a_lo[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_lo[i] - ref[i]):+.2E}")
    P("  (K2781 Newton observation for a5: -5.338)")
    P("")
    P("=== mechanical R5 vs R5_closed ===")
    TF_hi_of = None
    for ddt, even in ((hh.C0 - hh.CHI0 + 1, True), (hh.C0 - hh.CHI0 + 1, False),
                      (D(2), False), (hh.C0 - hh.CHI0 + 2, False),
                      (D("2.55"), True)):
        b_of = -hh.ONE - ddt / AL
        TF = [taylor_coeffs(p, b_of) for p in POLY_HI]
        u = [D(0)] + [-x / AL for x in a_lo]
        s6_mech = xcoeff(TF, u, 6)
        # w = 2*tau*x * bracket^-1, bracket = 1 + x*(chi0+ddt-1)/a
        #   + x^2*a1/a + ... + x^7*a6/a
        br = [D(1), (hh.CHI0 + ddt - 1) / AL]
        for n in range(1, 7):
            br.append(a_lo[n - 1] / AL)
        v = inv_series(br, 8)
        w = smul([D(0), 2 * hh.TAU], v, 8)
        if even:
            c6 = cos_minus_1_x6(w)
        else:
            wh = [x / 2 for x in w]
            c6 = cos_minus_1_x6(wh)
        r5_mech = c6 - s6_mech
        r5_cl = hh.R5_closed(ddt, even)
        P(f"  D={float(ddt):.4f} {'even' if even else 'odd '}: "
          f"R5_mech={float(r5_mech):+.6f} R5_closed={float(r5_cl):+.6f} "
          f"diff={float(r5_mech - r5_cl):+.6f}")
    P("")
    P("=== hand closed form vs mech reversion (final check) ===")
    P(f"  E5_HI - mech a5_hi: {float(hh.E5_HI - a_hi[4]):+.2E}")
    P(f"  E5_LO - mech a5_lo: {float(hh.E5_LO - a_lo[4]):+.2E}")
    P("  (residual of the pre-fix hand formula with +2*G*e was:")
    P("   X_hi = -0.13611816, X_lo = -0.13357720; the eps^2 x^4 coefficient")
    P("   is d^2 - 2*G*e since a1 = -G, not d^2 + 2*G*e)")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
