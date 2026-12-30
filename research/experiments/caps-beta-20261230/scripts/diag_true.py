#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""diag_true.py — exact diagnostics: true log R at the window, true f_d, true t_d vs lines."""
import math
from fractions import Fraction as Fr
from mpmath import mp, mpf, log as mplog, workprec
mp.dps = 60

KF = 100
E_LOr = sum(Fr(1, math.factorial(k)) for k in range(KF+1))
E_HIr = E_LOr + Fr(102, 101*math.factorial(101))
A_LOr, A_HIr = 2*E_LOr - 2, 2*E_HIr - 2
beta_of = lambda e: (-6*e*e + 15*e - 8)/(2*(e-1))
B_HIr, B_LOr = beta_of(E_LOr), beta_of(E_HIr)

def I_d(t, dd):
    N = t*(dd-1); n = (dd-1)*(t-1)
    return 2*(math.comb(N,t)-math.comb(n,t)) - (t-1)*math.comb(n,t-1) - 2*dd - t + 3

def t_d(dd):
    # bisect on I_d<0 upward-closed in t (t>=3)
    lo, hi = 3, max(3, 4*dd)  # t_d ~ 3.44d so 4d is above
    while I_d(hi, dd) >= 0: hi *= 2
    while lo < hi:
        mid = (lo+hi)//2
        if I_d(mid, dd) < 0: hi = mid
        else: lo = mid+1
    return lo

for dd in [200, 1000, 4000]:
    td = t_d(dd)
    x_hi = A_HIr*dd + B_HIr
    x_lo = A_LOr*dd + B_LOr
    tp = math.ceil(x_hi)   # t+ = ceil(x+)
    N = tp*(dd-1); n = (dd-1)*(tp-1)
    R = Fr(math.comb(N,tp), math.comb(n,tp))
    with workprec(200):
        LR = mplog(mpf(R.numerator)/mpf(R.denominator))
        lam = dd*(LR-1)
    # true f_d at tp (normalized): f = I_d / C(n,t-1)
    f = Fr(I_d(tp, dd), math.comb(n, tp-1))
    print("d=%5d t_d=%6d  t_d-x_hi=%.6f  t_d-x_lo=%.6f" % (dd, td, td-float(x_hi), td-float(x_lo)))
    print("        t+=%6d  d*(logR-1)=%.8f  (l1=0.645490?)  d*f_d(t+)=%.6f  f_d(t+)=%.3e"
          % (tp, float(lam), float(dd*f), float(f)))
print()
# identity check: 2e*l1 = 2*alpha+beta with alpha=2(e-1)
with workprec(60):
    e = mpf(1)
    for k in range(1, 120): e += mpf(1)/math.factorial(k)
    alpha = 2*(e-1)
    beta = (-6*e*e+15*e-8)/(2*(e-1))
    l1 = mpf(1)/2 + 1/(2*alpha)
    print("alpha=%.10f beta=%.10f  2e*l1=%.12f  2a+b=%.12f  l1=%.10f" % (alpha, beta, 2*e*l1, 2*alpha+beta, l1))