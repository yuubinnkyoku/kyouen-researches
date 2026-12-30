#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""diag_pieces.py — locate the O(1/d) excess in the constructed Lbar: piece-by-piece at d=1000."""
import math
from fractions import Fraction as Fr
from mpmath import mp, mpf, log as mplog, workprec
mp.dps = 50

KF = 100
E_LOr = sum(Fr(1, math.factorial(k)) for k in range(KF+1))
E_HIr = E_LOr + Fr(102, 101*math.factorial(101))
A_HIr = 2*E_HIr - 2
B_HIr = (-6*E_LOr*E_LOr + 15*E_LOr - 8)/(2*(E_LOr-1))

def I_d(t, dd):
    N = t*(dd-1); n = (dd-1)*(t-1)
    return 2*(math.comb(N,t)-math.comb(n,t)) - (t-1)*math.comb(n,t-1) - 2*dd - t + 3

dd = 1000
c = dd-1
x_hi = A_HIr*dd + B_HIr
tp = math.ceil(x_hi)
print("d=%d x+=%.6f t+=%d  t+_d-x=%.6f" % (dd, float(x_hi), tp, tp-float(x_hi)))

# 1) true log R(t+)
N = tp*(dd-1); n = (dd-1)*(tp-1)
R = Fr(math.comb(N,tp), math.comb(n,tp))
with workprec(160):
    LR_true = mplog(mpf(R.numerator)/mpf(R.denominator))

# 2) center decomposition, u = x+ - 1  (code's U0/W)
u = x_hi - 1
a0 = (dd-2)*u - Fr(1,2)
b0 = c*u + Fr(1,2)
with workprec(160):
    A0 = mpf(a0.numerator)/mpf(a0.denominator)
    B0 = mpf(b0.numerator)/mpf(b0.denominator)
    U = mpf(u.numerator)/mpf(u.denominator)
    C = mpf(c)
    def Phi(m): return (m+C)*mplog(1+C/m) - C
    clogba = C*mplog(B0/A0)
    center_val = clogba + Phi(B0) - Phi(A0)
print("true logR(t+)      = %.15f" % LR_true)
print("center decomp     = %.15f   diff=%.3e" % (center_val, center_val-LR_true))
print("  c*log(b0/a0)     = %.15f" % clogba)
print("  Phi(b0)-Phi(a0)  = %.15f" % (Phi(B0)-Phi(A0)))

# true endpoints at t+ (u_t = t+ - 1)
ut = Fr(tp-1)
a_t = (dd-2)*ut - Fr(1,2)
b_t = c*ut + Fr(1,2)
with workprec(160):
    At = mpf(a_t.numerator)/mpf(a_t.denominator)
    Bt = mpf(b_t.numerator)/mpf(b_t.denominator)
    true_decomp = C*mplog(Bt/At) + Phi(Bt) - Phi(At)
print("t+-endpoint decomp = %.15f   diff-vs-true=%.3e" % (true_decomp, true_decomp-LR_true))

# 3) constructed pieces (beta_eval formulas) at center
S4 = Fr(12*c**3 + 6*c**2 + 4*c + 3, 12*c**4)
xtail = Fr(1, 5*c**4*(dd-2))
Slog_hi = S4 + xtail
P1 = 2*c*u
P2 = 2*(dd-2)*u
log1p_hi = Fr(6*P1**2 - 3*P1 + 2, 6*P1**3)
logm1_hi = Fr(2*P2 - 1, 2*P2*(P2-1))
pA_hi = c*(Slog_hi + log1p_hi + logm1_hi)
def Phi_hi(m): return Fr(30*c**2*m**4 - 10*c**3*m**3 + 5*c**4*m**2 + 3*c**5*m + 12*c**6, 60*m**5)
def Phi_lo(m): return Fr(30*c**2*m**4 - 10*c**3*m**3 + 5*c**4*m**2 - 15*c**5*m, 60*m**5)
pB_hi = Phi_hi(b0) - Phi_lo(a0)
T1 = x_hi + 1
VdtB = (dd-2)*T1*c**2/a0**3 + c**2/(2*b0**2)
Emax = T1*c*(2*a0+c)/(24*a0**3)
Lbar = pA_hi + pB_hi + 2*VdtB + Emax
print("pA_hi  = %.15f   (vs c*log(b0/a0)=%.15f  slack=%.3e)" % (float(pA_hi), clogba, float(pA_hi)-clogba))
print("pB_hi  = %.15f   (vs Phi(b0)-Phi(a0)=%.15f  slack=%.3e)" % (float(pB_hi), Phi(B0)-Phi(A0), float(pB_hi)-(Phi(B0)-Phi(A0))))
print("2VdtB+Emax = %.3e" % float(2*VdtB+Emax))
print("Lbar   = %.15f   diff-vs-true=%.3e   d*diff=%.6f" % (float(Lbar), float(Lbar)-LR_true, dd*(float(Lbar)-LR_true)))
print("target: d*(logR-1)=%.6f  d*(Lbar-1)=%.6f  1/(4*alpha)=%.8f" % (dd*(LR_true-1), dd*(float(Lbar)-1), 0.25/float(A_HIr)))