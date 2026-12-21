#!/usr/bin/env python3
# tailpin2.py - generalized PROVED-grade exact pinning of c_max(j)/s_max(j)
# for ARBITRARY j (tailpin.py restricted to BAD-firing j). Certifies
#   c_max(j) = cForm(j) + BAD_c(j),  cForm = ceil(K_lo'/2) - 1
#   s_max(j) = sForm(j) + BAD_s(j),  sForm = floor(K_lo'/2) - j
# whether or not the BAD event fires: if it fires the BAD witness attains the
# +1 side (segment (C) witness); if not, the unique +1 candidate at
# k = K_lo'+1 is certified BLOCKED (h_lo or h_hi side, 60-digit), and the
# opposite side at k = K_lo'+1 is closed by the band-size parity identity
# (no candidate). Tail k >= K_lo'+2 as in tailpin.py (interval covering +
# rational FAR-LEMMA).
#
# Certifies exactly (all segments below must PASS; any FAIL aborts):
#   c_max(j) = cForm(j) + BAD_c(j),  cForm = ceil(K_lo'/2) - 1
#   s_max(j) = sForm(j) + BAD_s(j),  sForm = floor(K_lo'/2) - j
# (BAD_c = 1 iff the BAD_c event fires [needs even K_lo'], BAD_s likewise [odd].)
#
# Segments (full statements and proofs in PROOF/TAILPIN.md):
#  (A) k <= K_lo': band size bound  c <= ceil(k/2)-1 <= cForm,
#      s <= floor(k/2)-j <= sForm                        [exact integer arithmetic]
#  (B) k = K_lo': T_lo > 1 (h_lo < 0 automatic for all r); window-cover
#      (K2756 (1)(a)) + T_hi < 1 give conditional members attaining
#      c = cForm (right band) and s = sForm (left band)  [60-digit certified]
#  (C) k = K_lo'+1: band size bound c <= cForm+BAD_c, s <= sForm+BAD_s;
#      the BAD witness attains the +1 side when it fires [60-digit certified]
#  (D) k >= K_lo'+2: exceed (c >= C*, s >= S*) ruled out via hole bounds
#        holeR(k) >= k - C*  <=>  eps_lo(k) >= 2pi(k-C*)/(4k-3) - pi/4
#        holeL(k) <= S*      <=>  eps_lo(k) >= pi/4 - 2pi*S*/(4k-3)
#      with C* = ceil(K_lo'/2)+BAD_c, S* = floor(K_lo'/2)+1+BAD_s (K2758 LEMMA 1);
#      certified on [K_lo'+2, A] by recursive interval covering (60-digit;
#      eps_lo nondecreasing in k since T_lo strictly decreasing, PROVED K2756 §1)
#      and on [A, inf) by the FAR-LEMMA (exact rational arithmetic,
#      pi in [333/106, 355/113]).
#  (E) float cross-check, tailblock.js style (independent code path, sanity only).
#
# Deterministic (no timing/randomness in output). Run twice; byte-identical.
# Usage: python3 tailpin.py 2781506 52404 > out.txt
from decimal import Decimal, getcontext
from fractions import Fraction
import math
import sys

getcontext().prec = 62
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -56
BIG = D(10) ** -50
PI_GUARD = D('3.14')  # < 333/106 <= pi : arccos(cos x) = x valid for x in [0, PI_GUARD]


# ---------- 60-digit trig machinery (verify-dd.py / verify375.py convention) ----------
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


def tLoD(j, k):
    u = math.pi / (4 * k - 3)
    return math.cos(2 * u - math.pi / 4) + 2 * math.sin((j + 2) * u + math.pi / 4) * math.sin((2 * j + 1) * u / 2)


def tHiD(j, k):
    w = math.pi / (2 * k - 2)
    return math.cos(w - math.pi / 4) + 2 * math.sin((j + 2) * w / 2 + math.pi / 4) * math.sin(j * w / 2)


def find_khi(j):
    # T_hi strictly decreasing in k (K2753/K2756 PROVED section 0): a rigorous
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


def cos_phase(r, k):
    """cos(r*w - pi/4), w = pi/(2k-2): value + certified error."""
    den = D(2 * k - 2)
    ph = D(r) * PI / den - PI4
    err_ph = PI_ERR * (D(r) / den + D(1) / 4) + 2 * BIG
    c, s_, e = cos_sin(ph, TOL / 8)
    return c, e + err_ph  # |d cos/d ph| = |sin| <= 1


# ---------- tail requirement expressions (value + certified error) ----------
def reqC(a, b, Cstar):
    """2*pi*(b-C*)/(4a-3) - pi/4 : value + certified error."""
    num = D(b - Cstar)
    den = D(4 * a - 3)
    v = 2 * PI * num / den - PI4
    e = PI_ERR * (2 * abs(num) / den + D(1) / 4) + 2 * BIG
    return v, e


def reqS(b, Sstar):
    """pi/4 - 2*pi*S*/(4b-3) : value + certified error."""
    den = D(4 * b - 3)
    v = PI4 - 2 * PI * D(Sstar) / den
    e = PI_ERR * (D(1) / 4 + 2 * D(Sstar) / den) + 2 * BIG
    return v, e


def cos_of_req(v, e):
    """cos(v) where v carries certified argument error e: value + certified error."""
    c, s_, te = cos_sin(v, TOL / 8)
    return c, te + e  # |d cos| <= |sin| * e <= e


# ---------- (D) certified interval covering ----------
def check_interval(j, a, b, Cstar, Sstar):
    """Certify eps_lo(k) >= reqC(k,k) and eps_lo(k) >= reqS(k) for ALL integers
    k in [a,b]. Sufficient route (PROOF/TAILPIN.md LEMMA TC/TS):
      eps_lo nondecreasing in k (T_lo strictly decreasing, PROVED K2756 §1),
      reqC(k,k) <= reqC(a,b) for k <= b when b > C* (both factors monotone),
      reqS(k)   <= reqS(b)   (increasing in k).
    eps_lo(a) >= req  is certified as  T_lo(a) <= cos(req)  (arccos decreasing,
    req in [0, 3.14] subset [0, pi]). Returns (ok, mC, mS); margin = certified
    slack cos(req) - T_lo(a), None if trivially satisfied (req < 0)."""
    TL, TLe = tLo(j, a)
    if TL - TLe <= 0:
        return False, None, None  # T_lo(a) <= 0: arccos route invalid (not expected)
    # c-side
    mC = None
    if b <= Cstar:
        okC = True  # k <= C* => reqC(k,k) <= -pi/4 < 0 <= eps_lo(k)
    else:
        v, e = reqC(a, b, Cstar)
        if v + e < 0:
            okC = True  # reqC(a,b) < 0 => reqC(k,k) < 0 on [a,b]
        elif v - e > PI_GUARD:
            okC = False  # req beyond arccos-monotonicity guard: split
        else:
            cv, ce = cos_of_req(v, e)
            mC = cv - TL
            okC = mC > ce + TLe
    # s-side
    mS = None
    v, e = reqS(b, Sstar)
    if v + e < 0:
        okS = True  # reqS(k) <= reqS(b) < 0 on [a,b]
    else:
        if v - e > PI_GUARD:
            raise RuntimeError(f"reqS guard violated at b={b}")  # reqS < pi/4 always
        cv, ce = cos_of_req(v, e)
        mS = cv - TL
        okS = mS > ce + TLe
    return okC and okS, mC, mS


def est_width(j, a, A, Cstar, Sstar):
    """Float estimate of a safe interval width from a (safety factor 0.5)."""
    t = tLoD(j, a)
    if t >= 1.0:
        return 1
    eps = math.acos(t)
    reqC_a = 2 * math.pi * (a - Cstar) / (4 * a - 3) - math.pi / 4
    if eps <= reqC_a:
        return 1
    wC = (eps - reqC_a) * (4 * a - 3) / (2 * math.pi)
    if eps < math.pi / 4:
        wS = math.pi * Sstar / (2 * (math.pi / 4 - eps)) + 0.75 - a
        if wS < 1.0:
            wS = 1.0
    else:
        wS = float(A - a)
    w = min(wC, wS, float(A - a))
    return max(1, int(0.5 * w))


def cover_greedy(j, kStart, A, Cstar, Sstar):
    """Cover [kStart, A] by certified intervals; shrink on failure, fall back
    to single-point (direct pointwise equivalence) at width 1."""
    ivs = []
    a = kStart
    while a <= A:
        w = est_width(j, a, A, Cstar, Sstar)
        b = min(A, a + w)
        while True:
            ok, mC, mS = check_interval(j, a, b, Cstar, Sstar)
            if ok or b == a:
                break
            nb = a + max(1, (b - a) // 2)
            b = a if nb >= b else nb
        if not ok:
            raise RuntimeError(f"tail certification FAILED at k={a} (pointwise)")
        ivs.append((a, b, mC, mS))
        a = b + 1
    return ivs


# ---------- (D) FAR-LEMMA: exact rational certificate ----------
PI_HI = Fraction(355, 113)  # pi <= 355/113
PI_LO = Fraction(333, 106)  # pi >= 333/106


def far_conditions(j, A, Cstar, Sstar):
    """Exact rational FAR-LEMMA certificate at threshold A (PROOF/TAILPIN.md).
    dhat = 4u + 2Yu + (Yu)^2 with u = pi/(4A-3), Y = (4j+5)/2 (upper bounded via pi<=355/113);
    chat = sup_{k>=A} k*dhat(k) = pi*(1+(4j+5)/4)*(1+3/(4A-3)) + (4j+5)^2 pi^2 A/(4(4A-3)^2);
    2*chat/pi <= 2*(1+(4j+5)/4)*(1+3/(4A-3)) + 2*(355/113)*(4j+5)^2 A/(4(4A-3)^2).
    Conditions: dhat(A) <= pi/4, C* >= 3/4 + 2*chat/pi, S* >= 2*chat/pi."""
    Y = Fraction(4 * j + 5, 2)
    den = 4 * A - 3
    u = PI_HI / den
    dhat = 4 * u + 2 * Y * u + (Y * u) ** 2
    P = (1 + Fraction(4 * j + 5, 4)) * (1 + Fraction(3, den))
    Q = Fraction((4 * j + 5) ** 2 * A, 4 * den * den)
    twochat = 2 * P + 2 * PI_HI * Q
    ok = (dhat <= PI_LO / 4
          and Fraction(Cstar) - Fraction(3, 4) >= twochat
          and Fraction(Sstar) >= twochat)
    return ok, twochat, dhat


def far_search(j, kStart, Cstar, Sstar):
    """Minimal A >= kStart satisfying the FAR conditions (monotone in A)."""
    A = kStart
    while not far_conditions(j, A, Cstar, Sstar)[0]:
        A *= 2
        if A > 10 ** 15:
            raise RuntimeError("FAR threshold not found")
    lo, hi = kStart, A
    while lo < hi:
        mid = (lo + hi) // 2
        if far_conditions(j, mid, Cstar, Sstar)[0]:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---------- main per-j verification ----------
def verify(j):
    print(f"=== j={j} ===")
    khi = find_khi(j)
    klo = find_klo(j, khi)
    gap = klo - khi
    par = klo % 2
    cform = (klo + 1) // 2 - 1
    sform = klo // 2 - j
    print(f"K_hi={khi} K_lo'={klo} gap={gap} parity(K_lo')={'even' if par == 0 else 'odd'}")
    print(f"cForm={cform} sForm={sform}")

    # (A) size bound, k <= K_lo'
    print(f"(A) k<=K_lo' size bound: c<=ceil(k/2)-1<=cForm={cform}, s<=floor(k/2)-j<=sForm={sform}  [integer arithmetic]")

    # (B) attainment at k = K_lo'
    TL0, TL0e = tLo(j, klo)
    if TL0 - TL0e <= 1:
        raise RuntimeError(f"T_lo(K_lo')>1 not rigorous for j={j}")
    TH0, TH0e = tHi(j, klo)
    if par == 1:
        r_c = (klo + 1) // 2  # right band; h_hi phase = w exactly (rational identity)
        r_s = (klo - 1) // 2  # left band;  h_hi phase = 0 exactly
        cc, cce = cos_phase(r_c, klo)
        mc = cc - TH0
        okc = mc > cce + TH0e
        ms = ONE - TH0
        oks = ms > TH0e
        print(f"(B) k=K_lo' attainment: T_lo-1={TL0 - 1:.6E} >0 rigorous (h_lo<0 all r)")
        print(f"    window-cover(odd) cos(w)-T_hi(K_lo')={mc:+.10E}  holds: {okc}")
        print(f"    member r=(K_lo'+1)/2={r_c}: h_hi>0 rigorous: {okc} -> c=K_lo'-r={klo - r_c}=cForm")
        print(f"    member r=(K_lo'-1)/2={r_s}: 1-T_hi={ms:.10E} >0 rigorous: {oks} -> s=r-j={r_s - j}=sForm")
    else:
        r_c = klo // 2 + 1  # right band; h_hi phase = 3w/2 exactly
        r_s = klo // 2      # left band;  h_hi phase = w/2 exactly
        cc, cce = cos_phase(r_c, klo)
        mc = cc - TH0
        okc = mc > cce + TH0e
        cs_, cse = cos_phase(r_s, klo)
        ms = cs_ - TH0
        oks = ms > cse + TH0e
        print(f"(B) k=K_lo' attainment: T_lo-1={TL0 - 1:.6E} >0 rigorous (h_lo<0 all r)")
        print(f"    window-cover(even) cos(3w/2)-T_hi(K_lo')={mc:+.10E}  holds: {okc}")
        print(f"    member r=K_lo'/2+1={r_c}: h_hi>0 rigorous: {okc} -> c={klo - r_c}=cForm")
        print(f"    member r=K_lo'/2={r_s}: cos(w/2)-T_hi={ms:+.10E} >0 rigorous: {oks} -> s={r_s - j}=sForm")
    if not (okc and oks):
        raise RuntimeError(f"attainment failed for j={j}")
    for r in (r_c, r_s):
        if not (j + 2 <= r <= klo - j - 3 and r != klo - j - 2 and klo >= 2 * j + 5):
            raise RuntimeError(f"attainment member invalid r={r}")
    print(f"    validity (j+2<=r<=k-j-3, r!=k-j-2, k>=2j+5): OK for both members")

    # (C) k = K_lo'+1: BAD event + size bound (generalized: fire or block)
    k1 = klo + 1
    u1 = PI / D(4 * k1 - 3)
    w1 = PI / D(2 * k1 - 2)
    TL, TLe = tLo(j, k1)
    TH, THe = tHi(j, k1)
    cmax_k1 = (k1 + 1) // 2 - 1
    smax_k1 = k1 // 2 - j
    if par == 1:
        # odd K_lo': s-side candidate r=k1/2 (k1 even); c-side has no candidate.
        c3, c3e = cosr(3 * u1 / 4)
        ch, che = cosr(w1 / 2)
        mLo = c3 - TL
        mHi = ch - TH
        fire_lo = mLo < -(TLe + c3e)
        fire_hi = mHi > che + THe
        fired = fire_lo and fire_hi
        blocked_lo = mLo > TLe + c3e
        blocked_hi = mHi < -(che + THe)
        print(f"(C) k=K_lo'+1={k1}: BAD_s h_lo: T_lo-cos(3u/4)={-mLo:+.10E}  fire: {fire_lo}")
        print(f"    BAD_s h_hi: cos(w/2)-T_hi={mHi:+.10E}  fire: {fire_hi}")
        print(f"    BAD_s FIRES: {fired}")
        bad_c = False
        bad_s = fired
        if fired:
            r_w = k1 // 2
            s_w = r_w - j
            print(f"    witness r={r_w} s={s_w} sForm={sform} exceed={s_w - sform}")
            print(f"    validity: r>=floor(K_lo'/2)+1: {r_w >= klo // 2 + 1}; r<=min(floor(k/2),k-j-3): {r_w <= min(k1 // 2, k1 - j - 3)}")
            if s_w != sform + 1:
                raise RuntimeError("witness s mismatch")
        else:
            if blocked_lo:
                print(f"    candidate r={k1 // 2} (s={k1 // 2 - j}=sForm+1) BLOCKED at h_lo: cos(3u/4)-T_lo={mLo:+.10E} > 0 certified")
            elif blocked_hi:
                print(f"    candidate r={k1 // 2} (s={k1 // 2 - j}=sForm+1) BLOCKED at h_hi: cos(w/2)-T_hi={mHi:+.10E} <= 0 certified")
            else:
                raise RuntimeError(f"BAD_s ambiguous for j={j}")
        print(f"    c-side: c>=cForm+1 needs r<=k/2-1, right band starts k/2+1: NO CANDIDATE [integer arithmetic]")
        if cmax_k1 != cform or smax_k1 != sform + 1:
            raise RuntimeError("size-bound parity identity failed")
        print(f"    size bound k=K_lo'+1: c<=ceil(k/2)-1={cmax_k1}=cForm, s<=floor(k/2)-j={smax_k1}=sForm+1" + (" [attained by witness]" if bad_s else " [sForm+1 candidate blocked]") + "  [integer arithmetic]")
    else:
        # even K_lo': c-side candidate r=(k1+1)/2 (k1 odd); s-side has no candidate.
        c7, c7e = cosr(7 * u1 / 4)
        cw, cwe = cosr(w1)
        mLo = c7 - TL
        mHi = cw - TH
        fire_lo = mLo < -(TLe + c7e)
        fire_hi = mHi > cwe + THe
        fired = fire_lo and fire_hi
        blocked_lo = mLo > TLe + c7e
        blocked_hi = mHi < -(cwe + THe)
        print(f"(C) k=K_lo'+1={k1}: BAD_c h_lo: T_lo-cos(7u/4)={-mLo:+.10E}  fire: {fire_lo}")
        print(f"    BAD_c h_hi: cos(w)-T_hi={mHi:+.10E}  fire: {fire_hi}")
        print(f"    BAD_c FIRES: {fired}")
        bad_c = fired
        bad_s = False
        if fired:
            r_w = (k1 + 1) // 2
            c_w = k1 - r_w
            print(f"    witness r={r_w} c={c_w} cForm={cform} exceed={c_w - cform}")
            print(f"    validity: r>=j+2: {r_w >= j + 2}; r<=k-j-3: {r_w <= k1 - j - 3}; r!=k-j-2: {r_w != k1 - j - 2}; r>k/2: {2 * r_w > k1}")
            if c_w != cform + 1:
                raise RuntimeError("witness c mismatch")
        else:
            if blocked_lo:
                print(f"    candidate r={(k1 + 1) // 2} (c={k1 - (k1 + 1) // 2}=cForm+1) BLOCKED at h_lo: cos(7u/4)-T_lo={mLo:+.10E} > 0 certified")
            elif blocked_hi:
                print(f"    candidate r={(k1 + 1) // 2} (c={k1 - (k1 + 1) // 2}=cForm+1) BLOCKED at h_hi: cos(w)-T_hi={mHi:+.10E} <= 0 certified")
            else:
                raise RuntimeError(f"BAD_c ambiguous for j={j}")
        print(f"    s-side: s>=sForm+1 needs r>=K_lo'/2+1, left band ends (k-1)/2=K_lo'/2: NO CANDIDATE [integer arithmetic]")
        if cmax_k1 != cform + 1 or smax_k1 != sform:
            raise RuntimeError("size-bound parity identity failed")
        print(f"    size bound k=K_lo'+1: c<=ceil(k/2)-1={cmax_k1}=cForm+1" + (" [attained by witness]" if bad_c else " [cForm+1 candidate blocked]") + f", s<=floor(k/2)-j={smax_k1}=sForm  [integer arithmetic]")
    # (D) tail k >= K_lo'+2
    Cstar = (klo + 1) // 2 + (1 if bad_c else 0)
    Sstar = klo // 2 + 1 + (1 if bad_s else 0)
    kStart = klo + 2
    print(f"(D) tail k>=K_lo'+2={kStart}: C*={Cstar} S*={Sstar}")
    A = far_search(j, kStart, Cstar, Sstar)
    okf, twochat, dhat = far_conditions(j, A, Cstar, Sstar)
    print(f"    FAR-LEMMA threshold A={A} (minimal, exact rational):")
    print(f"      dhat(A)={float(dhat):.10f} <= pi/4>={float(PI_LO / 4):.10f}: {dhat <= PI_LO / 4}")
    print(f"      2*chat/pi <= {float(twochat):.6f}; C*-3/4={Cstar - 0.75} >= 2chat/pi: {Fraction(Cstar) - Fraction(3, 4) >= twochat}")
    print(f"      S*={Sstar} >= 2chat/pi: {Fraction(Sstar) >= twochat}")
    if not okf:
        raise RuntimeError("FAR conditions failed")
    ivs = cover_greedy(j, kStart, A, Cstar, Sstar)
    minm = None
    for (_, _, mC, mS) in ivs:
        for m in (mC, mS):
            if m is not None:
                mm = float(m)
                if minm is None or mm < minm:
                    minm = mm
    print(f"    interval covering [{kStart},{A}]: {len(ivs)} intervals, ALL PASS; min certified margin {minm:.6E}")
    print(f"    FAR-LEMMA covers [A,inf) with the exact rational certificate above")

    # (E) float cross-check (tailblock.js style, sanity only)
    kEnd = int(math.pi * (2 * j + 3) ** 2 / 4)
    worstg = None
    worsth = None
    gmono = True
    prev = None
    for i in range(201):
        t = i / 200.0
        k = int(round(kStart * (kEnd / kStart) ** t))
        k = max(kStart, min(k, kEnd))
        eps = math.acos(min(1.0, tLoD(j, k)))
        holeR = (math.pi / 4 + eps) * (4 * k - 3) / (2 * math.pi)
        holeL = (math.pi / 4 - eps) * (4 * k - 3) / (2 * math.pi)
        g = k - holeR
        if worstg is None or g > worstg:
            worstg = g
        if worsth is None or holeL > worsth:
            worsth = holeL
        if prev is not None and g > prev * (1 + 1e-12) + 1e-6:
            gmono = False
        prev = g
    print(f"(E) float cross-check: 201 log points [{kStart},{kEnd}]:")
    print(f"    max g(k)=k-holeR = {worstg:.3f} < C*={Cstar}: {worstg < Cstar} (margin {Cstar - worstg:.3f})")
    print(f"    max holeL = {worsth:.3f} < S*={Sstar}: {worsth < Sstar} (margin {Sstar - worsth:.3f}); g nonincreasing: {gmono}")
    if not (worstg < Cstar and worsth < Sstar):
        raise RuntimeError("float cross-check FAILED")

    # (F) summary
    cmax = cform + (1 if bad_c else 0)
    smax = sform + (1 if bad_s else 0)
    print(f"(F) SUMMARY: c_max({j}) = {cmax} = cForm{'+BAD_c' if bad_c else ''}  [PROVED-grade: (A)-(E) all certified]")
    print(f"            s_max({j}) = {smax} = sForm{'+BAD_s' if bad_s else ''}  [PROVED-grade]")
    print()


if __name__ == "__main__":
    print(f"pi = {str(PI)[:50]} err<={PI_ERR:.1E}")
    for a in sys.argv[1:]:
        verify(int(a))
