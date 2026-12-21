#!/usr/bin/env python3
# verify-dd.py - PROVED-grade 60-digit interval verification for badscan-dd events.
# For each j in the given list: exact K_hi / K_lo' identification (rigorous interval
# bounds), parity, gap, BAD_c / BAD_s two-sided margins, window-cover margin (K2756
# (1)(a)), birth-cover margin (K2757, even K_hi), eta/s1, witness validity and c/s
# values. Trig via decimal + Taylor with rigorous alternating-series remainder
# (machinery follows verify375.py from cmax-exceed-0300z).
# Deterministic. Usage: python3 verify-dd.py j1 j2 ... > out.txt
from decimal import Decimal, getcontext

getcontext().prec = 62
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -56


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


a1, e1 = atan_taylor(D(1) / 5, TOL / 40)
a2, e2 = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1 - 4 * a2
PI_ERR = 16 * e1 + 4 * e2
PI4 = PI / 4
PI_ERR4 = PI_ERR / 4
BIG = D(10) ** -50  # blanket arithmetic slack (matches verify375.py convention)


def cosr(x):
    c, s, e = cos_sin(x, TOL / 8)
    return c, e + PI_ERR4  # x carries <= PI_ERR4 from pi


def tLo(j, k):
    u = PI / D(4 * k - 3)
    c1, e1_ = cosr(2 * u - PI4)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = e1_ + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * PI_ERR4 * (abs(sv1) + abs(sv2)) + 2 * PI_ERR4
    return val, err + BIG


def tHi(j, k):
    w = PI / D(2 * k - 2)
    c1, e1_ = cosr(w - PI4)
    _, sv1, es1 = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(j) * w / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = e1_ + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * PI_ERR4 * (abs(sv1) + abs(sv2)) + 2 * PI_ERR4
    return val, err + BIG


def tHiD(j, k):  # double pre-estimate (bracket only)
    import math
    w = math.pi / (2 * k - 2)
    return math.cos(w - math.pi / 4) + 2 * math.sin((j + 2) * w / 2 + math.pi / 4) * math.sin(j * w / 2)


def tLoD(j, k):
    import math
    u = math.pi / (4 * k - 3)
    return math.cos(2 * u - math.pi / 4) + 2 * math.sin((j + 2) * u + math.pi / 4) * math.sin((2 * j + 1) * u / 2)


def find_khi(j):
    # T_hi strictly decreasing in k (K2753/K2756 PROOF section 0): a rigorous
    # T_hi(k)<1 at k and T_hi(k-1)>1 pins K_hi=k exactly (k>=2j+5 checked).
    lo, hi = 2 * j + 5, 5 * j + 100
    while lo < hi:
        mid = (lo + hi) // 2
        if tHiD(j, mid) < 1:
            hi = mid
        else:
            lo = mid + 1
    k = lo
    for kk in range(max(2 * j + 5, k - 4), k + 5):
        v, e = tHi(j, kk)
        below = v - 1 < -e
        if below and kk >= 2 * j + 5:
            v2, e2 = tHi(j, kk - 1)
            if not (v2 - 1 > e2):
                raise RuntimeError(f"K_hi crossing not rigorous at j={j} k={kk}")
            return kk
    raise RuntimeError(f"K_hi not found for j={j}")


def find_klo(j, khi):
    # T_lo strictly decreasing in k: max k with T_lo>1 pinned by rigorous pair.
    lo, hi = khi, 5 * j + 100
    if tLoD(j, lo) <= 1:
        raise RuntimeError(f"K_lo' < K_hi for j={j}")
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if tLoD(j, mid) > 1:
            lo = mid
        else:
            hi = mid - 1
    k = lo
    best = None
    for kk in range(k - 4, k + 5):
        v, e = tLo(j, kk)
        if v - 1 > e:  # T_lo > 1 rigorously
            best = kk
        elif best is not None:
            if 1 - v > e:  # T_lo < 1 rigorously => crossing pinned between best and kk
                return best
            raise RuntimeError(f"K_lo' crossing not rigorous at j={j} k={kk}")
    raise RuntimeError(f"K_lo' not found for j={j}")


def verify(j):
    print(f"=== j={j} ===")
    khi = find_khi(j)
    klo = find_klo(j, khi)
    gap = klo - khi
    print(f"K_hi={khi} K_lo'={klo} gap={gap} parity(K_lo')={'even' if klo % 2 == 0 else 'odd'}")
    k1 = klo + 1
    u1 = PI / D(4 * k1 - 3)
    w1 = PI / D(2 * k1 - 2)
    TL, TLe = tLo(j, k1)
    TH, THe = tHi(j, k1)
    TL0, TL0e = tLo(j, klo)
    eta = TL0 - 1
    s1 = TL0 - TL
    print(f"eta={eta:.10E} s1={s1:.10E} eta/s1={eta / s1:.10f}")
    if klo % 2 == 0:
        c7, c7e = cosr(7 * u1 / 4)
        cw, cwe = cosr(w1)
        mLo = c7 - TL  # fire iff < 0
        mHi = cw - TH  # fire iff > 0
        print(f"BAD_c h_lo: T_lo-cos(7u/4)={-mLo:+.10E}  rigorous fire: {mLo < -(TLe + c7e)}")
        print(f"BAD_c h_hi: cos(w)-T_hi={mHi:+.10E}  rigorous fire: {mHi > cwe + THe}")
        fired = (mLo < -(TLe + c7e)) and (mHi > cwe + THe)
        print(f"BAD_c FIRES: {fired}")
        if fired:
            r = (k1 + 1) // 2
            c = k1 - r
            cform = (klo + 1) // 2 - 1
            print(f"witness k={k1} r={r} c={c} cForm={cform} exceed={c - cform}")
            print(f"validity: r>=j+2: {r >= j + 2}; r<=k-j-3: {r <= k1 - j - 3}; r!=k-j-2: {r != k1 - j - 2}; r>k/2: {2 * r > k1}")
        # window-cover at k=K_lo' (even): T_hi(K_lo') < cos(3w/2)
        wL = PI / D(2 * klo - 2)
        c3, c3e = cosr(3 * wL / 2)
        THl, THle = tHi(j, klo)
        cv = c3 - THl
        print(f"window-cover: cos(3w/2)-T_hi(K_lo')={cv:+.10E}  holds: {cv > c3e + THle}")
    else:
        c3, c3e = cosr(3 * u1 / 4)
        ch, che = cosr(w1 / 2)
        mLo = c3 - TL
        mHi = ch - TH
        print(f"BAD_s h_lo: T_lo-cos(3u/4)={-mLo:+.10E}  rigorous fire: {mLo < -(TLe + c3e)}")
        print(f"BAD_s h_hi: cos(w/2)-T_hi={mHi:+.10E}  rigorous fire: {mHi > che + THe}")
        fired = (mLo < -(TLe + c3e)) and (mHi > che + THe)
        print(f"BAD_s FIRES: {fired}")
        if fired:
            r = k1 // 2
            s = r - j
            sform = klo // 2 - j
            print(f"witness k={k1} r={r} s={s} sForm={sform} exceed={s - sform}")
            print(f"validity: r>=floor(K_lo'/2)+1: {r >= klo // 2 + 1}; r<=min(floor(k/2),k-j-3): {r <= min(k1 // 2, k1 - j - 3)}")
        # window-cover at k=K_lo' (odd): T_hi(K_lo') < cos(w)
        wL = PI / D(2 * klo - 2)
        cw, cwe = cosr(wL)
        THl, THle = tHi(j, klo)
        cv = cw - THl
        print(f"window-cover: cos(w)-T_hi(K_lo')={cv:+.10E}  holds: {cv > cwe + THle}")
    # birth-cover at k=K_hi (even only)
    if khi % 2 == 0:
        wH = PI / D(2 * khi - 2)
        ch, che = cosr(wH / 2)
        THh, THhe = tHi(j, khi)
        bc = ch - THh
        print(f"birth-cover (even K_hi): cos(w/2)-T_hi(K_hi)={bc:+.10E}  holds: {bc > che + THhe}")
    else:
        print("birth-cover: n/a (odd K_hi -> unconditional member, K2757)")
    print()


if __name__ == "__main__":
    import sys
    print(f"pi = {str(PI)[:50]} err<={PI_ERR:.1E}")
    for a in sys.argv[1:]:
        verify(int(a))
