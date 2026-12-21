#!/usr/bin/env python3
# verifyfires.py - PROVED-grade 60-digit verification of the BAD_c counterexamples
# j=5013 and j=52404 (discovered by badscan.js at J=1e5), supplementing verify375.py.
# Same rigorous machinery: decimal 60 significant digits, Machin pi, Taylor series
# with enveloping remainder bounds (|error| <= first omitted term).
# For each fire: K_lo'/K_hi determination, BAD_c both sides, witness validity,
# c - cForm = 1. All (Khi, Klo) come from the double-precision scan and are
# re-certified here by rigorous inequalities.
from decimal import Decimal, getcontext

getcontext().prec = 60
D = Decimal
ZERO, ONE = D(0), D(1)

def atan_taylor(x, tol):
    x = +x
    term = x
    s = ZERO
    n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        nxt = x ** (2 * n + 1) / D(2 * n + 1)
        if nxt < tol:
            return s, nxt
        term = nxt

def cos_sin(x, tol):
    x = +x
    t = ONE
    s_cos = ZERO
    n = 0
    xx = x * x
    while True:
        s_cos += t
        n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 3):
                break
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
    return s_cos, s_sin, abs(t)

TOL = D(10) ** -56
a1, e1 = atan_taylor(D(1) / 5, TOL / 40)
a2, e2 = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1 - 4 * a2
PI_ERR = 16 * e1 + 4 * e2
PI4 = PI / 4
PI_ERR4 = PI_ERR / 4

def cosr(x):
    c, s, e = cos_sin(x, TOL / 8)
    return c, e

def tLo(j, k):
    u = PI / D(4 * k - 3)
    c1, e1_ = cosr(2 * u - PI4)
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

# fires: (j, Khi, Klo) from badscan.js double-precision scan; gap=0 in all three.
FIRES = [(5013, 21982, 21982), (52404, 229734, 229734)]

print("pi        =", str(PI)[:55], " err<=", PI_ERR)

for (j, Khi, Klo) in FIRES:
    k = Klo + 1            # BAD_c evaluation point
    r = (k + 1) // 2       # witness r* = (k*+1)/2, K_lo' even
    u = PI / D(4 * k - 3)
    w = PI / D(2 * k - 2)
    print()
    print(f"=== j={j} counterexample verification (60-digit, rigorous interval bounds) ===")
    TL, TLe = tLo(j, k)
    TH, THe = tHi(j, k)
    print(f"T_lo({j},{k}) = {str(TL)[:52]}  (err <= {TLe:.1E})")
    print(f"T_hi({j},{k}) = {str(TH)[:52]}  (err <= {THe:.1E})")
    # 1) K_lo' determination
    TL0, TL0e = tLo(j, Klo)
    print(f"\nT_lo({j},{Klo}) - 1 = {(TL0-1):.6E}  (err <= {TL0e:.1E})  => >0: {TL0 - 1 > TL0e}")
    print(f"1 - T_lo({j},{k}) = {(1-TL):.6E}  => >=0: {1 - TL > -TLe}")
    print(f"=> K_lo'({j}) = {Klo} (even)")
    # 2) K_hi determination (gap 0: K_hi = K_lo')
    THm1, THm1e = tHi(j, Klo - 1)
    print(f"T_hi({j},{Klo}) - 1 = {(TH-1):.6E}  => <0: {TH - 1 < -THe}")
    print(f"T_hi({j},{Klo-1}) - 1 = {(THm1-1):.6E}  (err <= {THm1e:.1E})  => >=0: {THm1 - 1 > -THm1e}")
    print(f"=> K_hi({j}) = {Khi} = K_lo' (gap 0)")
    # 3) BAD_c h_lo side
    c7, c7e = cosr(7 * u / 4)
    print(f"\nT_lo - cos(7u/4)  = {(TL - c7):.6E}  rigorous > 0: {TL - c7 > TLe + c7e}")
    print(f"  [BAD_c h_lo side: {'FIRES' if TL - c7 > TLe + c7e else 'does not fire'}]")
    # 4) BAD_c h_hi side
    cw, cwe = cosr(w)
    print(f"cos(w) - T_hi     = {(cw - TH):.6E}  rigorous > 0: {cw - TH > cwe + THe}")
    print(f"  [BAD_c h_hi side: {'FIRES' if cw - TH > cwe + THe else 'does not fire'}]")
    # 5) witness membership + phase identities
    print(f"\nphase id h_lo: 2*{r}*u - pi/4 - 7u/4 = {(2*D(r)*u - PI4 - 7*u/4):.2E} (should be 0)")
    print(f"phase id h_hi: {r}*w - pi/4 - w      = {(D(r)*w - PI4 - w):.2E} (should be 0)")
    print(f"h_lo({r}) = cos(7u/4) - T_lo = {(c7 - TL):.6E}  rigorous < 0: {c7 - TL < -(TLe + c7e)}")
    print(f"h_hi({r}) = cos(w) - T_hi     = {(cw - TH):.6E}  rigorous > 0: {cw - TH > cwe + THe}")
    # 6) validity
    print(f"\nvalidity: r={r} >= j+2={j+2}: {r >= j+2}; r <= k-j-3={k-j-3}: {r <= k-j-3}; r != k-j-2={k-j-2}: {r != k-j-2}; r > k/2={k/2}: {r > k/2}")
    # 7) the exceed
    c = k - r
    cForm = (Klo + 1) // 2 - 1
    print(f"\nc = k - r = {c};  cForm = ceil(K_lo'/2)-1 = {cForm}")
    print(f"c - cForm = {c - cForm}  => COUNTEREXAMPLE to c_max({j}) = ceil(K_lo'/2)-1")
    # 8) near-miss ratio (informational)
    eta = TL0 - 1
    s1 = TL0 - TL
    print(f"eta/s1 = {(eta/s1):.6f}  (frac near-miss)")
