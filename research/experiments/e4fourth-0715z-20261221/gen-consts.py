#!/usr/bin/env python3
# gen-consts.py - emit alpha*, c0 (and pi, tau) as 60-digit decimals and as
# double-double (hi, lo) pairs for the JS candidate recurrence.
from decimal import Decimal, getcontext

getcontext().prec = 62
D = Decimal
TOL = D(10) ** -56


def atan_taylor(x, tol):
    x = +x
    term = x
    s = D(0)
    n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        nxt = x ** (2 * n + 1) / D(2 * n + 1)
        if nxt < tol:
            return s, nxt
        term = nxt


a1_, e1_ = atan_taylor(D(1) / 5, TOL / 40)
a2_, e2_ = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1_ - 4 * a2_
PI4 = PI / 4
SQ2 = D(2).sqrt()
S = (2 * SQ2 - 2).sqrt()
Cv = SQ2 - 1
ph_v, _ = atan_taylor(Cv / S, TOL / 40)
PHI = PI / 2 - ph_v
TAU = (PHI - PI4) / 2
ALPHA = PI / (4 * TAU)
B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0


def dd_split(x):
    """Split a 60-digit Decimal into (hi, lo) doubles (both correctly rounded).
    NB: Decimal(float) is the EXACT binary value of the double (repr is not)."""
    hi = float(x)                      # nearest double
    rem = x - Decimal(hi)              # exact remainder (Decimal(hi) is exact)
    lo = float(rem)                    # nearest double to the remainder
    return hi, lo


for name, v in (("PI", PI), ("TAU", TAU), ("ALPHA", ALPHA), ("C0", C0)):
    hi, lo = dd_split(v)
    print(f"{name}_DEC = {str(v)[:58]}")
    print(f"{name}_HI  = {hi!r}")
    print(f"{name}_LO  = {lo!r}")
    # residual check: |hi+lo - v| in units of ulp(hi)
    back = Decimal(hi) + Decimal(lo)
    print(f"{name}_resid = {abs(back - v):.2E}")
