#!/usr/bin/env python3
# verify375.py - PROVED-grade high-precision verification of the j=375 c-exceed counterexample
# to K2756 CROSSING-REDUCTION c_max(j) = ceil(K_lo'/2)-1.
# All trig evaluated with 60 significant digits via decimal + Taylor series with
# rigorous alternating-series remainder bounds (|error| <= first omitted term).
# pi via Machin: pi = 16 atan(1/5) - 4 atan(1/239), atan Taylor with remainder bound.
from decimal import Decimal, getcontext

getcontext().prec = 60  # significant digits

D = Decimal
ZERO, ONE = D(0), D(1)

def atan_taylor(x, tol):
    # atan(x) = x - x^3/3 + x^5/5 - ... for |x|<1; alternating with decreasing terms
    # => rigorous error <= first omitted term
    x = +x
    term = x
    s = ZERO
    n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        # next term: x^(2n+1)/(2n+1) with sign
        nxt = (term * x * x / D(2 * n + 1) * D(2 * n - 1)) if n >= 1 else x
        # simpler: recompute magnitude directly
        nxt = x ** (2 * n + 1) / D(2 * n + 1)
        if nxt < tol:
            return s, nxt  # value, rigorous error bound
        term = nxt

def cos_sin(x, tol):
    # cos(x), sin(x) via Taylor; terms alternate in pairs and eventually decrease;
    # for our ranges (|x| <= pi) terms decrease monotonically in magnitude after n > |x|,
    # and the series is enveloping => |error| <= first omitted term once terms are decreasing.
    x = +x
    # reduce: cos/sin periodic; our arguments are in [-pi, pi] already except 2ru-pi/4 etc. small.
    # compute both with enough terms that the next pair is below tol AND terms are decreasing
    t = ONE
    s_cos = ZERO
    n = 0
    xx = x * x
    while True:
        s_cos += t
        n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < tol and n > 3:
            # terms are decreasing in magnitude for n >= 1 when |x| < 2n-1; ensure:
            if abs(x) < D(2 * n - 3):
                break
    # sin
    t = x
    s_sin = ZERO
    n = 0
    while True:
        s_sin += t
        n += 1
        t = -t * xx / (D(2 * n) * D(2 * n + 1))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 2):
                break
    return s_cos, s_sin, abs(t)  # error bound (first omitted term)

TOL = D(10) ** -56

# pi via Machin with rigorous bound
a1, e1 = atan_taylor(D(1) / 5, TOL / 40)
a2, e2 = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1 - 4 * a2
PI_ERR = 16 * e1 + 4 * e2
# atan(1/5) < 1/5 so series error bounded by next term (decreasing); ok
print("pi        =", str(PI)[:55], " err<=", PI_ERR)

def cosr(x):
    c, s, e = cos_sin(x, TOL / 8)
    return c, e

PI4 = PI / 4
PI_ERR4 = PI_ERR / 4

def tLo(j, k):
    u = PI / D(4 * k - 3)
    c1, e1_ = cosr(2 * u - PI4)
    s1, e2_ = cos_sin((D(j + 2) * u + PI4), TOL / 16)[1], 0
    # sin((j+2)u+pi/4)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = e1_ + PI_ERR4 + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * PI_ERR4 * (abs(sv1) + abs(sv2)) + 2 * PI_ERR4
    return val, err + D(10) ** -50

def tHi(j, k):
    w = PI / D(2 * k - 2)
    c1, e1_ = cosr(w - PI4)
    _, sv1, es1 = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(j) * w / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = e1_ + PI_ERR4 + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * PI_ERR4 * (abs(sv1) + abs(sv2)) + 2 * PI_ERR4
    return val, err + D(10) ** -50

def cosr2(x):
    c, s, e = cos_sin(x, TOL / 8)
    return c, e

j, k, r = 375, 1651, 826
u = PI / D(4 * k - 3)
w = PI / D(2 * k - 2)

print()
print("=== j=375 counterexample verification (60-digit, rigorous interval bounds) ===")
TL, TLe = tLo(j, k)
TH, THe = tHi(j, k)
print(f"T_lo(375,1651) = {str(TL)[:52]}  (err <= {TLe:.1E})")
print(f"T_hi(375,1651) = {str(TH)[:52]}  (err <= {THe:.1E})")

# 1) K_lo'(375) = 1650: T_lo(375,1650) > 1 and T_lo(375,1651) <= 1
TL0, TL0e = tLo(j, 1650)
print(f"\nT_lo(375,1650) - 1 = {(TL0-1):.6E}  (err <= {TL0e:.1E})  => >0: {TL0 - 1 > TL0e}")
print(f"1 - T_lo(375,1651) = {(1-TL):.6E}  (err <= {TLe:.1E})  => >=0: {1 - TL > -TLe}")
print(f"=> K_lo'(375) = 1650 (even)")

# 2) BAD_c h_lo side: T_lo(375,1651) > cos(7u/4)
c7, c7e = cosr2(7 * u / 4)
print(f"\ncos(7u/4)        = {str(c7)[:52]}  (err <= {c7e:.1E})")
print(f"T_lo - cos(7u/4)  = {(TL - c7):.6E}  rigorous > 0: {TL - c7 > TLe + c7e}")
print(f"  [BAD_c h_lo side: {'FIRES' if TL - c7 > TLe + c7e else 'does not fire'}]")

# 3) BAD_c h_hi side: T_hi(375,1651) < cos(w)
cw, cwe = cosr2(w)
print(f"\ncos(w)           = {str(cw)[:52]}  (err <= {cwe:.1E})")
print(f"cos(w) - T_hi     = {(cw - TH):.6E}  rigorous > 0: {cw - TH > cwe + THe}")
print(f"  [BAD_c h_hi side: {'FIRES' if cw - TH > cwe + THe else 'does not fire'}]")

# 4) witness membership: h_lo(826) < 0 and h_hi(826) > 0
# phase identities: 2*r*u - pi/4 == 7u/4 (exact rational), r*w - pi/4 == w (exact rational)
print(f"\nphase id h_lo: 2*826*u - pi/4 - 7u/4 = {(2*D(r)*u - PI4 - 7*u/4):.2E} (should be 0)")
print(f"phase id h_hi: 826*w - pi/4 - w      = {(D(r)*w - PI4 - w):.2E} (should be 0)")
print(f"h_lo(826) = cos(7u/4) - T_lo = {(c7 - TL):.6E}  rigorous < 0: {c7 - TL < -(TLe + c7e)}")
print(f"h_hi(826) = cos(w) - T_hi     = {(cw - TH):.6E}  rigorous > 0: {cw - TH > cwe + THe}")

# 5) validity
print(f"\nvalidity: r=826 >= j+2=377: {r >= 377}; r <= k-j-3=1273: {r <= 1273}; r != k-j-2=1274: {r != 1274}; r > k/2=825.5: {r > 825.5}")

# 6) the exceed
print(f"\nc = k - r = {k - r};  cForm = ceil(K_lo'/2)-1 = ceil(1650/2)-1 = {825 - 1}")
print(f"c - cForm = {k - r - 824}  => COUNTEREXAMPLE to c_max(375) = ceil(K_lo'/2)-1")

# 7) K_hi(375) for completeness
for kk in range(1645, 1655):
    THk, THke = tHi(j, kk)
    print(f"T_hi(375,{kk}) - 1 = {(THk - 1):+.4E} (err <= {THke:.0E})")
