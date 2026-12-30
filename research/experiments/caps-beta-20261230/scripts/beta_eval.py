#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""beta_eval.py — numeric scan of the *constructed* bounds (same formulas as beta_derive.py)
to size the constants K (=sup d*delta) and C_u (=sup d*R+ with inflated inner).

NOTE: this is the v1 construction (upper center x+ - 1, 2*VdtB_l). The v2 kit
(beta_derive.py) uses center x+ with the eps-uniform window; values from this
script are historical reference only and are NOT used by the v2 proof."""
import math, sys
from fractions import Fraction as Fr

KF = 100
E_LOr = sum(Fr(1, math.factorial(k)) for k in range(KF+1))
E_HIr = E_LOr + Fr(102, 101*math.factorial(101))
A_LOr, A_HIr = 2*E_LOr - 2, 2*E_HIr - 2
beta_of = lambda e: (-6*e*e + 15*e - 8)/(2*(e-1))
B_HIr, B_LOr = beta_of(E_LOr), beta_of(E_HIr)

def bounds(dd):
    c = Fr(dd-1)
    # upper
    U0 = A_HIr*dd + B_HIr - 1          # T0-1
    a0 = (dd-2)*U0 - Fr(1,2)
    b0 = (dd-1)*U0 + Fr(1,2)
    T1 = A_HIr*dd + B_HIr + 1          # t+ <= T1 (window width 2)
    P1 = 2*(dd-1)*U0
    P2 = 2*(dd-2)*U0
    S4 = Fr(12*c**3 + 6*c**2 + 4*c + 3, 12*c**4)
    xtail = Fr(1, 5*c**4*(dd-2))
    Slog_hi = S4 + xtail
    log1p_hi = Fr(6*P1**2 - 3*P1 + 2, 6*P1**3) if isinstance(P1, Fr) else Fr((6*P1**2 - 3*P1 + 2), 6*P1**3)
    logm1_hi = Fr(2*P2 - 1, 2*P2*(P2-1))
    pA_hi = c*(Slog_hi + log1p_hi + logm1_hi)
    def Phi_hi(m): return Fr(30*c**2*m**4 - 10*c**3*m**3 + 5*c**4*m**2 + 3*c**5*m + 12*c**6, 60*m**5)
    def Phi_lo(m): return Fr(30*c**2*m**4 - 10*c**3*m**3 + 5*c**4*m**2 - 15*c**5*m, 60*m**5)
    pB_hi = Phi_hi(b0) - Phi_lo(a0)
    VdtB = (dd-2)*T1*c**2/a0**3 + c**2/(2*b0**2)
    Emax = T1*c*(2*a0+c)/(24*a0**3)
    Lbar = pA_hi + pB_hi + 2*VdtB + Emax
    delta = Lbar - 1
    # lower
    U1 = A_LOr*dd + B_LOr - 1
    S1 = A_LOr*dd + B_LOr
    S0 = A_LOr*dd + B_LOr - 2
    V0 = S0 - 1
    a1 = (dd-2)*U1 - Fr(1,2)
    b1 = (dd-1)*U1 + Fr(1,2)
    a0l = (dd-2)*V0 - Fr(1,2)
    b0l = (dd-1)*V0 + Fr(1,2)
    Q1 = 2*(dd-1)*U1
    Q2 = 2*(dd-2)*U1
    log1p_lo = Fr(2*Q1 - 1, 2*Q1**2)
    pA_lo = c*(S4 + log1p_lo + Fr(1, Q2))
    pB_lo = Phi_lo(b1) - Phi_hi(a1)
    VdtB_l = (dd-2)*S1*c**2/a0l**3 + c**2/(2*b0l**2)
    Emax_l = S1*c*(2*a0l+c)/(24*a0l**3)
    Llow = pA_lo + pB_lo - 2*VdtB_l - Emax_l
    Blo = (dd-2)*(S0-1)/S0
    inner_l = (E_LOr-1) + E_LOr*(Llow-1)
    Rminus = 2*Blo*inner_l - (A_LOr*dd + B_LOr - 1)
    return delta, Rminus

def Rplus(dd, kappa):
    delta, _ = bounds(dd)
    c = Fr(dd-1)
    U0 = A_HIr*dd + B_HIr - 1
    T1 = A_HIr*dd + B_HIr + 1
    Bbar = (dd-2)*(T1-1)/T1
    inner = (E_HIr-1) + E_HIr*(1 + kappa/dd)*delta
    return 2*Bbar*inner - (A_HIr*dd + B_HIr - 1)

# scan integer d for sup d*delta and sup -d*Rminus
sup_ddelta = -1; arg_dd = None
sup_dRm = -1; arg_rm = None
for dd in range(28, 3001):
    delta, Rm = bounds(dd)
    v = dd*delta
    if v > sup_ddelta: sup_ddelta, arg_dd = v, dd
    v2 = -dd*Rm
    if v2 > sup_dRm: sup_dRm, arg_rm = v2, dd
    if dd <= 40 or dd % 250 == 0:
        print("d=%4d  d*delta=%.6f  -d*R-=%.6f" % (dd, float(v), float(v2)), flush=True)
print("sup d*delta = %.8f at d=%d" % (float(sup_ddelta), arg_dd))
print("sup -d*R-   = %.8f at d=%s  (C_l=3.81)" % (float(sup_dRm), arg_rm))

# tail behavior at large d
for dd in [5000, 20000, 100000]:
    delta, Rm = bounds(dd)
    print("d=%6d  d*delta=%.8f  -d*R-=%.8f" % (dd, float(dd*delta), float(-dd*Rm)))

# choose K above sup d*delta (with margin), compute kappa = 14K/(28-K)
K = Fr(77,100)
kappa = 14*K/(28-K)
print("K=%s  kappa=%s = %.6f" % (K, kappa, float(kappa)))

sup_dRp = -1; arg_rp = None
for dd in range(28, 3001):
    Rp = Rplus(dd, kappa)
    v = dd*Rp
    if v > sup_dRp: sup_dRp, arg_rp = v, dd
print("sup d*R+ (kappa-inflated) = %.8f at d=%d" % (float(sup_dRp), arg_rp))
for dd in [5000, 20000, 100000]:
    Rp = Rplus(dd, kappa)
    print("d=%6d  d*R+=%.8f" % (dd, float(dd*Rp)))