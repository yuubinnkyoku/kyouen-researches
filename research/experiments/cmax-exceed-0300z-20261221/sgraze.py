#!/usr/bin/env python3
# sgraze.py - PROVED-grade extended-precision (40-digit rigorous interval) scan of the
# BAD_c/BAD_s exceed events, window-cover (K2756 (1)(a)) margins, and eta/s1 ratios.
# Upgrades the double-precision badscan.js results (reliable to j ~ 1.2e6 s-side /
# 2e6 c-side) to rigorous intervals: every sign decision (fire / no-fire / cover) is
# made only when the margin exceeds the rigorous error bound; otherwise counted
# ambiguous (and printed to stderr).
# Method per j: double-precision seed for K_hi/K_lo' (T_hi/T_lo strictly decreasing,
# PROVED), rigorous Decimal verification of the boundary values (seed adjusted +-3),
# then rigorous event/cover margins. Deterministic: no time, no randomness.
# Usage: python3 sgraze.py J0 J1 [detail]
#   detail: after the scan, print full values at the chunk's sLo argmin.
from decimal import Decimal, getcontext
import math, sys, json

getcontext().prec = 40
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -32

def atan_taylor(x, tol):
    x = +x; term = x; s = ZERO; n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        nxt = x ** (2 * n + 1) / D(2 * n + 1)
        if nxt < tol:
            return s, nxt
        term = nxt

def cos_sin(x, tol):
    # cos/sin Taylor, enveloping once terms decrease (|args| <= ~2 here);
    # |error| <= first omitted term
    x = +x; t = ONE; s_cos = ZERO; n = 0; xx = x * x
    while True:
        s_cos += t; n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < tol and n > 3 and abs(x) < D(2 * n - 3):
            break
    t = x; s_sin = ZERO; n = 0
    while True:
        s_sin += t; n += 1
        t = -t * xx / (D(2 * n) * D(2 * n + 1))
        if abs(t) < tol and n > 3 and abs(x) < D(2 * n - 2):
            break
    return s_cos, s_sin, abs(t)

a1, e1 = atan_taylor(D(1) / 5, TOL / 40)
a2, e2 = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1 - 4 * a2
PI_ERR = 16 * e1 + 4 * e2
PI4 = PI / 4
PI_ERR4 = PI_ERR / 4

def tLo(j, k):
    u = PI / D(4 * k - 3)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    c1, _, ec1 = cos_sin(2 * u - PI4, TOL / 8)
    val = c1 + 2 * sv1 * sv2
    err = ec1 + PI_ERR4 + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * PI_ERR4 * (abs(sv1) + abs(sv2)) + 2 * PI_ERR4
    return val, err + D(10) ** -28

def tHi(j, k):
    w = PI / D(2 * k - 2)
    _, sv1, es1 = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(j) * w / 2, TOL / 16)
    c1, _, ec1 = cos_sin(w - PI4, TOL / 8)
    val = c1 + 2 * sv1 * sv2
    err = ec1 + PI_ERR4 + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * PI_ERR4 * (abs(sv1) + abs(sv2)) + 2 * PI_ERR4
    return val, err + D(10) ** -28

def cosr(x):
    c, s, e = cos_sin(x, TOL / 8)
    return c, e + PI_ERR4

# ---- double-precision seeds (replica of badscan.js) ----
def tLo_d(j, k):
    u = math.pi / (4 * k - 3)
    return math.cos(2 * u - math.pi / 4) + 2 * math.sin((j + 2) * u + math.pi / 4) * math.sin((2 * j + 1) * u / 2)

def tHi_d(j, k):
    w = math.pi / (2 * k - 2)
    return math.cos(w - math.pi / 4) + 2 * math.sin((j + 2) * w / 2 + math.pi / 4) * math.sin(j * w / 2)

def khi_d(j):
    lo, hi = 2 * j + 5, math.ceil(4.5 * j + 40)
    while lo < hi:
        mid = (lo + hi) >> 1
        if tHi_d(j, mid) < 1: hi = mid
        else: lo = mid + 1
    return lo

def klo_d(j, kh):
    lo, hi = kh, math.ceil(4.5 * j + 40)
    if tLo_d(j, lo) <= 1: return lo - 1
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if tLo_d(j, mid) > 1: lo = mid
        else: hi = mid - 1
    return lo

def klo_rig(j, k0):
    for dk in (0, 1, -1, 2, -2, 3, -3):
        k = k0 + dk
        if k < 2 * j + 5: continue
        TL, TLe = tLo(j, k); TL1, TL1e = tLo(j, k + 1)
        if TL - 1 > TLe and 1 - TL1 > TL1e:
            return k, TL - 1, TLe, 1 - TL1, TL1e
    return None

def khi_rig(j, k0):
    for dk in (0, 1, -1, 2, -2, 3, -3):
        k = k0 + dk
        if k < 2 * j + 5: continue
        TH, THe = tHi(j, k)
        if 1 - TH > THe:
            if k == 2 * j + 5:
                return k, None, ZERO, 1 - TH, THe
            THm, THme = tHi(j, k - 1)
            if THm - 1 > THme:
                return k, THm - 1, THme, 1 - TH, THe
    return None

J0 = int(sys.argv[1]); J1 = int(sys.argv[2])
DETAIL = len(sys.argv) > 3 and sys.argv[3] == "detail"

nEven = nOdd = ambig = coverFails = 0
sLoMin, sLoMinJ = None, 0
cLoMin, cLoMinJ = None, 0
cHiMin = sHiMin = None
coverMin, coverMinJ = None, 0
etaS1Max, etaS1MaxJ = ZERO, 0
minEta, minEtaJ = None, 0
minS1, minS1J = None, 0
minKhi, minKhiJ = None, 0
cFires, sFires = [], []

def dstr(x):  # 25 significant digits, JSON-safe
    return format(x, ".25e") if isinstance(x, Decimal) else x

for j in range(J0, J1 + 1):
    kh0 = khi_d(j); kl0 = klo_d(j, kh0)
    kh = khi_rig(j, kh0)
    if kh is None:
        ambig += 1; print(f"AMBIGUOUS Khi at j={j} (seed {kh0})", file=sys.stderr); continue
    Khi, _, _, hiM, hiMe = kh
    kl = klo_rig(j, kl0)
    if kl is None:
        ambig += 1; print(f"AMBIGUOUS Klo at j={j} (seed {kl0})", file=sys.stderr); continue
    Klo, eta, etaE, s1m, s1e = kl
    if minEta is None or eta - etaE < minEta: minEta, minEtaJ = eta - etaE, j
    if minS1 is None or s1m - s1e < minS1: minS1, minS1J = s1m - s1e, j
    if minKhi is None or hiM - hiMe < minKhi: minKhi, minKhiJ = hiM - hiMe, j
    k1 = Klo + 1
    u1 = PI / D(4 * k1 - 3); w1 = PI / (2 * k1 - 2)
    TL, TLe = tLo(j, k1); TH, THe = tHi(j, k1)
    # eta/s1 ratio (no extra evals): s1 = T_lo(Klo) - T_lo(k1) = eta - (TL - 1)
    s1v = eta - (TL - 1)
    if s1v > 0:
        ratio = eta / s1v
        if ratio > etaS1Max: etaS1Max, etaS1MaxJ = ratio, j
    if Klo % 2 == 0:
        nEven += 1
        c7, c7e = cosr(7 * u1 / 4); cw, cwe = cosr(w1)
        mLo = c7 - TL; mHi = cw - TH
        if cLoMin is None or mLo < cLoMin: cLoMin, cLoMinJ = mLo, j
        if cHiMin is None or mHi < cHiMin: cHiMin = mHi
        if abs(mLo) <= TLe + c7e or abs(mHi) <= THe + cwe:
            ambig += 1; print(f"AMBIGUOUS c-event margin at j={j}", file=sys.stderr)
        elif mLo < 0 and mHi > 0: cFires.append(j)
        # window-cover at k=Klo' (even): T_hi(Klo) < cos(3wL/2)
        wL = PI / (2 * Klo - 2)
        cvv, cvvE = cosr(3 * wL / 2); THL, THLe = tHi(j, Klo)
        cv = cvv - THL; cve = cvvE + THLe
        if abs(cv) <= cve:
            ambig += 1; print(f"AMBIGUOUS cover margin at j={j}", file=sys.stderr)
        else:
            if coverMin is None or cv < coverMin: coverMin, coverMinJ = cv, j
            if cv < 0: coverFails += 1
    else:
        nOdd += 1
        c3, c3e = cosr(3 * u1 / 4); cw, cwe = cosr(w1 / 2)
        mLo = c3 - TL; mHi = cw - TH
        if sLoMin is None or mLo < sLoMin: sLoMin, sLoMinJ = mLo, j
        if sHiMin is None or mHi < sHiMin: sHiMin = mHi
        if abs(mLo) <= TLe + c3e or abs(mHi) <= THe + cwe:
            ambig += 1; print(f"AMBIGUOUS s-event margin at j={j}", file=sys.stderr)
        elif mLo < 0 and mHi > 0: sFires.append(j)
        wL = PI / (2 * Klo - 2)
        cvv, cvvE = cosr(wL); THL, THLe = tHi(j, Klo)
        cv = cvv - THL; cve = cvvE + THLe
        if abs(cv) <= cve:
            ambig += 1; print(f"AMBIGUOUS cover margin at j={j}", file=sys.stderr)
        else:
            if coverMin is None or cv < coverMin: coverMin, coverMinJ = cv, j
            if cv < 0: coverFails += 1

out = {
    "J0": J0, "J1": J1, "nEven": nEven, "nOdd": nOdd, "ambig": ambig,
    "cFires": cFires, "sFires": sFires,
    "cLoMin": dstr(cLoMin), "cLoMinJ": cLoMinJ,
    "sLoMin": dstr(sLoMin), "sLoMinJ": sLoMinJ,
    "cHiMin": dstr(cHiMin), "sHiMin": dstr(sHiMin),
    "coverMin": dstr(coverMin), "coverMinJ": coverMinJ, "coverFails": coverFails,
    "etaS1Max": dstr(etaS1Max), "etaS1MaxJ": etaS1MaxJ,
    "minEta": dstr(minEta), "minEtaJ": minEtaJ,
    "minS1": dstr(minS1), "minS1J": minS1J,
    "minKhi": dstr(minKhi), "minKhiJ": minKhiJ,
}
print("SGRAZE_JSON " + json.dumps(out))

if DETAIL and sLoMinJ:
    j = sLoMinJ
    kh0 = khi_d(j); kl0 = klo_d(j, kh0)
    Klo = klo_rig(j, kl0)[0]
    k1 = Klo + 1
    u1 = PI / D(4 * k1 - 3); w1 = PI / (2 * k1 - 2)
    TL, TLe = tLo(j, k1); TH, THe = tHi(j, k1)
    c3, c3e = cosr(3 * u1 / 4); cw, cwe = cosr(w1 / 2)
    mLo = c3 - TL; mHi = cw - TH
    print(f"\ndetail at sLo argmin j={j}: Klo={Klo} (odd), k1={k1}")
    print(f"  T_lo(k1)   = {str(TL)[:38]}  err<={TLe:.1E}")
    print(f"  cos(3u/4)  = {str(c3)[:38]}  err<={c3e:.1E}")
    sg = "NEGATIVE (h_lo fires)" if mLo < -(TLe + c3e) else ("POSITIVE (no fire)" if mLo > TLe + c3e else "AMBIGUOUS")
    print(f"  sLo margin = {str(mLo)[:14]}  rigorous sign: {sg}")
    print(f"  h_hi side: cos(w/2)-T_hi = {mHi:.6E}  rigorous >0 (fires): {mHi > cwe + THe}")
