#!/usr/bin/env python3
"""Numeric asymptotics of BETA's R+ and delta (mpmath, 60 digits) at v = e_hi-1."""
import mpmath as mp
mp.mp.dps = 60

KF = 100
import math
from fractions import Fraction as Fr
e_lo = Fr(0)
for k in range(KF + 1):
    e_lo += Fr(1, math.factorial(k))
e_hi = e_lo + Fr(KF + 2, (KF + 1) * math.factorial(KF))
A_HI = 2 * e_hi - 2
B_HI = (-6 * e_hi * e_hi + 15 * e_hi - 8) / (2 * (e_hi - 1))
K = Fr(18, 25)
kap = 14 * K / (28 - K)

E_HI = mp.mpf(e_lo.numerator) / e_lo.denominator + mp.mpf((e_hi - e_lo).numerator) / (e_hi - e_lo).denominator
A = 2 * E_HI - 2
B = (-6 * E_HI**2 + 15 * E_HI - 8) / (2 * (E_HI - 1))
KAP = mp.mpf(kap.numerator) / kap.denominator

def pieces(dv, x):
    c = dv - 1
    a0 = (dv - 2) * x - mp.mpf('0.5')
    b0 = c * x + mp.mpf('0.5')
    P1 = 2 * c * x
    P2 = 2 * (dv - 2) * x
    S4 = sum(1 / (k * c**k) for k in range(1, 5))
    xtail = (1 / c) ** 5 / (5 * (1 - 1 / c))
    log1p_hi = (6 * P1**2 - 3 * P1 + 2) / (6 * P1**3)
    logm1_hi = (2 * P2 - 1) / (2 * P2 * (P2 - 1))
    pA = c * (S4 + xtail + log1p_hi + logm1_hi)
    def Phi_hi(m):
        return (30 * c**2 * m**4 - 10 * c**3 * m**3 + 5 * c**4 * m**2 + 3 * c**5 * m + 12 * c**6) / (60 * m**5)
    def Phi_lo(m):
        return (30 * c**2 * m**4 - 10 * c**3 * m**3 + 5 * c**4 * m**2 - mp.mpf(15) / 2 * c**5 * m) / (60 * m**5)
    pB = Phi_hi(b0) - Phi_lo(a0)
    VdtA = c * (2 * dv - 3) / (2 * a0 * b0)
    VdtB = (dv - 2) * (2 * x + 1) * c**2 / a0**3 + c**2 / (2 * b0**2)
    Emax = (x + 2) * c * (2 * a0 + c) / (24 * a0**3)
    Lbar = pA + pB + VdtA + VdtB + Emax
    return Lbar

print("d      delta*d      R+          d*R+        R-(d)      -d*R-")
for dv in [28, 56, 100, 300, 1000, 10000, 100000, 1000000]:
    x = A * dv + B
    Lbar = pieces(dv, x)
    delta = Lbar - 1
    Bbar = (dv - 2) * (x + 1) / (x + 2)
    inner = (E_HI - 1) + E_HI * (1 + KAP / dv) * delta
    Rplus = 2 * Bbar * inner - (x - 1)
    # lower side
    u1 = x - 2
    a1 = (dv - 2) * u1 - mp.mpf('0.5')
    b1 = (dv - 1) * u1 + mp.mpf('0.5')
    Q1 = 2 * (dv - 1) * u1
    Q2 = 2 * (dv - 2) * u1
    c = dv - 1
    S4 = sum(1 / (k * c**k) for k in range(1, 5))
    log1p_lo = (2 * Q1 - 1) / (2 * Q1**2)
    inv_Q2 = 1 / Q2
    pA_lo = c * (S4 + log1p_lo + inv_Q2)
    def Phi_hi(m):
        return (30 * c**2 * m**4 - 10 * c**3 * m**3 + 5 * c**4 * m**2 + 3 * c**5 * m + 12 * c**6) / (60 * m**5)
    def Phi_lo(m):
        return (30 * c**2 * m**4 - 10 * c**3 * m**3 + 5 * c**4 * m**2 - mp.mpf(15) / 2 * c**5 * m) / (60 * m**5)
    pB_lo = Phi_lo(b1) - Phi_hi(a1)
    VdtA_l = c * (2 * dv - 3) / (2 * a1 * b1)
    VdtB_l = (dv - 2) * (2 * u1 + 1) * c**2 / a1**3 + c**2 / (2 * b1**2)
    Emax_l = x * c * (2 * a1 + c) / (24 * a1**3)
    Llow = pA_lo + pB_lo - VdtA_l - VdtB_l - Emax_l
    e_lo_f = mp.mpf(e_lo.numerator) / e_lo.denominator
    inner_l = (e_lo_f - 1) + e_lo_f * (Llow - 1)
    Blo = (dv - 2) * (x - 3) / (x - 2)
    Rminus = 2 * Blo * inner_l - (x - 1)
    print("%7d %.9f %12.6f %12.4f %12.6f %10.4f" %
          (dv, delta * dv, Rplus, Rplus * dv, Rminus, -Rminus * dv))
