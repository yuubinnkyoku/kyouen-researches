#!/usr/bin/env python3
# mech10.py - mechanical series reversion of the crossings and mechanical
# R9, as an independent check of the hand-derived closed forms in
# hhitenth.py. Everything is exact Decimal series algebra on the engine10
# polynomials; no hand-derived crossing equations are used. Extension of
# the K2786 mech9.py to tenth order: a9 (crossing j^-10 coefficient, the
# e9 of hhitenth) is now solvable (needs the V term), and the mechanical
# R9 uses the x^10 coefficients. Also re-checks R8 mechanically
# (regression vs mech9). If mech a9 != hand e9 or mech R9 != R9_closed,
# the diff isolates the hand-algebra error block by block (mode X below).
import sys
import os
from decimal import Decimal as D, getcontext

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
getcontext().prec = 72
import hhitenth as h10
import hhininth as h9
import hhieighth as h8
import hhiseventh as h7
import hhisixth as hh
from engine10 import pdiff_B

FACT = [D(1), D(1), D(2), D(6), D(24), D(120), D(720), D(5040), D(40320),
        D(362880), D(3628800)]
POLY_HI = [h10.G_HIP, h10.H_HIP, h10.K_HIP, h10.L_HIP, h10.M_HIP,
           h10.N_HIP, h10.P_HIP, h10.Q_HIP, h10.U_HIP, h10.V_HIP]
POLY_LO = [h10.G_LOP, h10.H_LOP, h10.K_LOP, h10.L_LOP, h10.M_LOP,
           h10.N_LOP, h10.P_LOP, h10.Q_LOP, h10.U_LOP, h10.V_LOP]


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
    """F^{(m)}(b*)/m! in b-units, m = 0..10."""
    out = []
    d = poly
    for m in range(11):
        if m > 0:
            d = pdiff_B(d)
        out.append(hh.peval(d, bstar) / FACT[m])
    return out


def xcoeff(TF, u, p):
    """Coefficient of x^p in sum_{ord>=1} x^ord * sum_m TF[ord][m] * u^m."""
    tot = D(0)
    for mo in range(1, 11):
        if mo > p:
            continue
        q = p - mo
        for m in range(11):
            if m > q:
                continue
            um = spow(u, m, q + 1)
            tot += TF[mo - 1][m] * um[q]
    return tot


def revert(bstar, polys):
    """Solve T(j, a*j + c* + eps) = 1 as a formal series; return a[1..9]
    with eps = sum a[n] x^n, x = 1/j. The base c* kills the j^-1 term
    (G(c*) = 0), so a_p is determined by the x^{p+1} coefficient; a9
    needs the 10th-order engine term V and is now solvable."""
    TF = [taylor_coeffs(P, bstar) for P in polys]
    a = [D(0)] * 11
    for p in range(1, 10):
        def xc(ap):
            u = [D(0)] * 11
            for n in range(1, 11):
                an = ap if n == p else a[n]
                u[n] = -an / hh.ALPHA
            return xcoeff(TF, u, p + 1)
        B = xc(D(0))
        A = xc(D(1)) - B
        a[p] = -B / A
    return a[1:10]


def inv_series(b, n):
    """Inverse of the series b (b[0] == 1) to x^{n-1}, Newton-Schulz."""
    v = [D(1)] + [D(0)] * (n - 1)
    for _ in range(5):
        t = smul(b, v, n)
        two = [D(2) - t[0]] + [-x for x in t[1:]]
        v = smul(v, two, n)
    return v


def cos_minus_1_x10(w):
    """x^10 coefficient of cos(w)-1 for w series with w[0] == 0."""
    w2 = smul(w, w, 11)
    w4 = smul(w2, w2, 11)
    w6 = smul(w2, w4, 11)
    w8 = smul(w4, w4, 11)
    w10 = smul(w8, w2, 11)
    return (-(w2[10] / 2) + (w4[10] / 24) - (w6[10] / 720)
            + (w8[10] / 40320) - (w10[10] / 3628800))


def cos_minus_1_x9(w):
    """x^9 coefficient of cos(w)-1 for w series with w[0] == 0."""
    w2 = smul(w, w, 10)
    w4 = smul(w2, w2, 10)
    w6 = smul(w2, w4, 10)
    w8 = smul(w4, w4, 10)
    return (-(w2[9] / 2) + (w4[9] / 24) - (w6[9] / 720)
            + (w8[9] / 40320))


def w_series(a_lo, ddt, n=11):
    """w = 2*tau*x * bracket^-1 to x^{n-1},
    bracket = 1 + x*(chi0+ddt-1)/a + x^2*a1/a + ... + x^10*a9/a."""
    br = [D(1), (hh.CHI0 + ddt - 1) / hh.ALPHA]
    for k in range(1, n - 1):
        br.append(a_lo[k - 1] / hh.ALPHA)
    v = inv_series(br, n)
    return smul([D(0), 2 * hh.TAU], v, n)


def main():
    out = []
    P = out.append
    AL = hh.ALPHA
    P("=== mechanical reversion: T_hi crossing (base chi0, b*=-1) ===")
    a_hi = revert(D(-1), POLY_HI)
    names = ["a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "a9"]
    ref = [-hh.GAMMA_HI, hh.GAMMA_HI, hh.D3_HI, hh.E4_HI, hh.E5_HI,
           h7.E6_HI, h8.E7_HI, h9.E8_HI, h10.E9_HI]
    for i, nm in enumerate(names):
        P(f"  {nm} = {str(a_hi[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_hi[i] - ref[i]):+.2E}")
    P("  (K2786 Newton 6-point fit for a9: -22.556)")
    P("")
    P("=== mechanical reversion: T_lo crossing (base c0, b*=B0) ===")
    a_lo = revert(hh.B0, POLY_LO)
    ref = [-hh.GAMMA, hh.D2, hh.D3_LO, hh.E4_LO, hh.E5_LO,
           h7.E6_LO, h8.E7_LO, h9.E8_LO, h10.E9_LO]
    for i, nm in enumerate(names):
        P(f"  {nm} = {str(a_lo[i])[:56]} ref={float(ref[i]):+.6f}"
          f"  d={float(a_lo[i] - ref[i]):+.2E}")
    P("  (K2786 Newton 6-point fit for a9: -61.938)")
    P("")
    P("=== mechanical R9 vs R9_closed (hand) ===")
    for ddt, even in ((hh.C0 - hh.CHI0 + 1, True),
                      (hh.C0 - hh.CHI0 + 1, False),
                      (D(2), False), (hh.C0 - hh.CHI0 + 2, False),
                      (D("2.55"), True), (hh.C0 - hh.CHI0, True),
                      (hh.C0 - hh.CHI0, False)):
        b_of = -hh.ONE - ddt / AL
        TF = [taylor_coeffs(p, b_of) for p in POLY_HI]
        u = [D(0)] + [-x / AL for x in a_lo[:9]]
        s10_mech = xcoeff(TF, u, 10)
        w = w_series(a_lo, ddt)
        if even:
            c10 = cos_minus_1_x10(w)
        else:
            wh = [x / 2 for x in w]
            c10 = cos_minus_1_x10(wh)
        r9_mech = c10 - s10_mech
        r9_cl = h10.R9_closed(ddt, even)
        P(f"  D={float(ddt):.4f} {'even' if even else 'odd '}: "
          f"R9_mech={float(r9_mech):+.6f} R9_closed={float(r9_cl):+.6f} "
          f"diff={float(r9_mech - r9_cl):+.6f}")
        P(f"    c10_mech={float(c10):+.6f}  s10_mech={float(s10_mech):+.6f}")
    P("")
    P("=== mechanical R8 re-check (regression vs K2786 mech9) ===")
    for ddt, even in ((hh.C0 - hh.CHI0 + 1, True), (D(2), False),
                      (D("2.55"), True)):
        b_of = -hh.ONE - ddt / AL
        TF = [taylor_coeffs(p, b_of) for p in POLY_HI]
        u = [D(0)] + [-x / AL for x in a_lo[:9]]
        s9_mech = xcoeff(TF, u, 9)
        w = w_series(a_lo, ddt, 10)
        if even:
            c9 = cos_minus_1_x9(w)
        else:
            wh = [x / 2 for x in w]
            c9 = cos_minus_1_x9(wh)
        r8_mech = c9 - s9_mech
        r8_cl = h9.R8_closed(ddt, even)
        P(f"  D={float(ddt):.4f} {'even' if even else 'odd '}: "
          f"R8_mech={float(r8_mech):+.6f} R8_closed={float(r8_cl):+.6f} "
          f"diff={float(r8_mech - r8_cl):+.6f}")
    P("")
    P("=== hand closed form vs mech reversion (final check) ===")
    P(f"  E9_HI - mech a9_hi: {float(h10.E9_HI - a_hi[8]):+.6E}")
    P(f"  E9_LO - mech a9_lo: {float(h10.E9_LO - a_lo[8]):+.6E}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
