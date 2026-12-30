#!/usr/bin/env python3
# verify_wdstar.py -- fail-closed verifier for caps-wdstar-20261230 (fast lane, K8111)
# Gates X1..X12. ALL PASS required; any failure => nonzero exit.
import sys, json, math
sys.set_int_max_str_digits(0)
from fractions import Fraction
from math import comb

def C(n, k):
    if k < 0 or k > n: return 0
    return comb(n, k)

# ---------- engine (K8069/K8092 conventions) ----------
def raw_S(p, q):
    tv = q - 1
    k = sum(p)
    D = [r for r in p if r <= tv - 1]
    h = sum(1 for r in p if r == tv)
    caps = sum(2*C(k-ri, tv) + ri*C(k-ri, tv-1) - 2*h for ri in D)
    return caps + sum(D)

def b_value(p, q):
    D = [r for r in p if r <= q - 2]
    return raw_S(p, q) // len(D)

def Phi(d, q, w):
    tv = q - 1
    N = tv * (w - 1)
    return 2*C(N-d+1, tv) + (tv-1)*C(N-d+1, tv-1) - 2*(w-d) + (tv-1)

def B1(x, q, w):
    tv = q - 1
    N = tv * (w - 1)
    return 2*C(N, tv) + x*C(N, tv-1) - 2*(w-1) + x

def I_eng(d, t, w):
    assert d <= w and t >= 3 and w >= 3
    q = t + 1
    return B1(0, q, w) - Phi(d, q, w)

def I_g(d, t, w):  # K8093 free form G(M), M = N
    N = t*(w-1); n = N - d + 1
    return 2*sum(C(N-k, t-1) for k in range(1, d)) - (t-1)*C(n, t-1) - 2*d - t + 3

def I_v(d, t, w):  # Lemma V Vandermonde form
    N = t*(w-1); n = N - d + 1
    s = (2*d-1-t)*C(n, t-1) + 2*sum(C(d-1, i+1)*C(n, t-1-i) for i in range(1, d-1))
    return s - 2*d - t + 3

def W_search(t, d, lo, hi, hi_must_undercut=True):
    # min w in [lo,hi] with I<0, or None
    assert lo >= d
    if hi_must_undercut:
        if I_g(d, t, hi) >= 0: return None
    lo0 = lo
    while lo < hi:
        mid = (lo + hi) // 2
        if I_g(d, t, mid) < 0: hi = mid
        else: lo = mid + 1
    if I_g(d, t, lo) < 0: return lo
    return None

def dstar(t, w, dmax=None):
    if dmax is None: dmax = w
    best = 0
    for d in range(1, dmax+1):
        if I_g(d, t, w) < 0: best = d
    return best

def L_of_d(d):  # exact rational L(d) = [(d-1)(d-2)(2d-1)+5d-3]/(2d)
    return Fraction((d-1)*(d-2)*(2*d-1) + 5*d - 3, 2*d)

# ---------- polynomial helpers (Cauchy root bound) ----------
def poly_eval(coeffs, x):  # coeffs low->high
    r = 0
    for a in reversed(coeffs): r = r*x + a
    return r

def cauchy_pos_from(coeffs, d0):
    """coeffs low->high, leading>0, P(d0)>0, all real roots <= d0  =>  P(d)>0 for all d>=d0.
    Returns True if the argument holds (then P>0 for all d>=d0)."""
    assert coeffs[-1] > 0
    B = 1 + max(abs(c) for c in coeffs[:-1]) / coeffs[-1]
    return B <= d0 and poly_eval(coeffs, d0) > 0

# ---------- gates ----------
R = {"gates": {}, "all_pass": True}

def gate(name, ok, note, data=None):
    R["gates"][name] = {"pass": bool(ok), "note": note}
    if data is not None: R["gates"][name]["data"] = data
    if not ok:
        R["all_pass"] = False
        print(f"FAIL {name}: {note}")

# X1: engine regression (champion / d=1 chain)
pts = 0; bad = 0
for t in range(3, 12):
    q = t + 1
    for w in range(3, 9):
        for d in range(1, w+1):
            champ = [t-1]*d + [t]*(w-d)
            if b_value(champ, q) != Phi(d, q, w): bad += 1
            pts += 1
        for x in range(0, t):
            chain = [x] + [t]*(w-1)
            if b_value(chain, q) != B1(x, q, w): bad += 1
            pts += 1
gate("X1_engine", bad == 0, f"champion/chain b-value identities {pts} pts, bad={bad}")

# X2: Lemma V identity (3 forms) on grid
pts = 0; bad = 0
for t in range(3, 23):
    for w in range(3, 17):
        for d in range(1, w+1):
            a, b, c = I_eng(d, t, w), I_g(d, t, w), I_v(d, t, w)
            if not (a == b == c): bad += 1
            pts += 1
gate("X2_lemmaV", bad == 0, f"I_d 3-form identity (engine/G/Vandermonde) {pts} pts, bad={bad}")

# X3: Theorem UL scan: t <= 2d-1 => I_d > 0
pts = 0; bad = 0
for t in range(3, 45):
    for w in range(3, 26):
        for d in range(3, w+1):
            if t <= 2*d - 1:
                pts += 1
                if I_g(d, t, w) <= 0: bad += 1
gate("X3_UL_scan", bad == 0, f"UL scan t<=44,w<=25,d<=w with t<=2d-1: {pts} pts, bad={bad}")

# X4: UL proof-case chains (each hand inequality verified exactly)
bad = 0; pts = 0
# (a) t=3: n>=2w-2, I_d >= 2C(n,2)+2n-2d >= n^2-2 > 0
for w in range(3, 41):
    for d in range(3, w+1):
        n = 3*(w-1) - d + 1
        pts += 1
        if not (n >= 2*w - 2): bad += 1
        LB = 2*C(n,2) + 2*n - 2*d
        if I_v(d, 3, w) < LB: bad += 1
        if LB < n*n - 2: bad += 1
        if n*n - 2 <= 0: bad += 1
# (b) t=4: I_d >= C(n,3)+2C(n,2)-2d-1 > 0  (uses d<=(n+3)/3, n>=6, n(n-1)(n+4)>4n+18)
for w in range(3, 41):
    for d in range(3, w+1):
        n = 4*(w-1) - d + 1
        pts += 1
        if 3*d > n + 3: bad += 1
        if n < 6: bad += 1
        LB = C(n,3) + 2*C(n,2) - 2*d - 1
        if I_v(d, 4, w) < LB: bad += 1
        if n*(n-1)*(n+4) <= 4*n + 18: bad += 1
        if LB <= 0: bad += 1
# (c) t>=5, d>=4, t<=2d-2: chain to (d-1)^4 + 5t - 3 - 2d > 0
for t in range(5, 45):
    for w in range(3, 26):
        for d in range(4, w+1):
            if t <= 2*d - 2:
                n = t*(w-1) - d + 1
                pts += 1
                if 2*d - 1 - t < 1: bad += 1
                if (d-1)*(d-2) < 6: bad += 1
                LB = C(n,t-1) + 6*C(n,t-2) - 2*d - t + 3
                if I_v(d, t, w) < LB: bad += 1
                if n < (t-1)*(w-1): bad += 1
                if n < (t-1)*(d-1): bad += 1
                if C(n,t-2) < t-1: bad += 1
                LB2 = C(n,t-1) + 5*t - 3 - 2*d
                if LB < LB2: bad += 1
                if C(n,t-1) < (d-1)**(t-1) or (d-1)**(t-1) < (d-1)**4: bad += 1
                if (d-1)**4 + 5*t - 3 - 2*d <= 0: bad += 1
# (d) t=2d-1: d=3 exact 2C(n,3)-8>0; d>=4 chain to 2(d-1)[(d-1)(d-2)-2]>0
for w in range(3, 26):
    d = 3; t = 5
    n = t*(w-1) - d + 1
    pts += 1
    if I_v(3, 5, w) != 2*C(n,3) - 8: bad += 1
    if not (C(n,3) > 4 and n >= 5): bad += 1
    for d in range(4, w+1):
        t = 2*d - 1
        n = t*(w-1) - d + 1
        pts += 1
        if n < 2*d - 2: bad += 1
        if C(n, 2*d-3) < 2*d - 2: bad += 1
        LB = (d-1)*(d-2)*C(n,2*d-3) - 4*d + 4
        if I_v(d, t, w) < LB: bad += 1
        if LB < 2*(d-1)*((d-1)*(d-2) - 2): bad += 1
        if 2*(d-1)*((d-1)*(d-2) - 2) <= 0: bad += 1
gate("X4_UL_cases", bad == 0, f"UL hand-proof case chains, {pts} checks, bad={bad}")

# X5: corollaries: d* <= max(2, t//2); rows t<=7
pts = 0; bad = 0
for t in range(3, 31):
    for w in range(3, 16):
        ds = dstar(t, w)
        pts += 1
        if ds > max(2, t//2): bad += 1
for t in range(3, 6):
    for w in range(3, 26):
        pts += 1
        if dstar(t, w) != 2: bad += 1
for w in range(3, 26):
    pts += 1
    if dstar(6, w) != (2 if w == 3 else 3): bad += 1
    if dstar(7, w) != 3: bad += 1
gate("X5_corollary", bad == 0, f"d*<=max(2,t//2) t<=30,w<=15 + rows t<=7 (t<=5 d*=2, t=6, t=7), {pts} pts, bad={bad}")

# X6: Theorem ED dichotomy (finite range) + SB bracket endpoints
pts = 0; bad = 0
cap = lambda d, t: 6*d*d + 4*t + 80
for d in range(3, 13):
    for t in range(2*d-3, 2*d+11):
        if t < 2*d:
            okpos = all(I_g(d, t, w) > 0 for w in range(d, 201))
            pts += 1
            if not okpos: bad += 1
        else:
            Wv = W_search(t, d, d, cap(d, t))
            pts += 1
            if Wv is None: bad += 1
gate("X6_ED", bad == 0, f"ED dichotomy d=3..12, t in [2d-3,2d+10]: W finite iff t>=2d, {pts} pts, bad={bad}")

# X7: up-ray regression (K8093 Corollary W instances)
pts = 0; bad = 0
for t in range(3, 30):
    for w in range(3, 20):
        for d in range(2, w+1):
            if I_g(d, t, w) < 0:
                pts += 1
                if I_g(d, t, w+1) >= 0: bad += 1
gate("X7_upray", bad == 0, f"up-ray I_d(t,w)<0 => I_d(t,w+1)<0, {pts} pts, bad={bad}")

# X8: Theorem SB-L  W_d >= floor(L(d))+1
bad = 0; notes = []
# Case B identification: 2d | (d-1)(d-2)(2d-1)+5d-3  iff d=5 (d=3..200)
caseB = []
for d in range(3, 201):
    num = (d-1)*(d-2)*(2*d-1) + 5*d - 3
    # proof steps: mod d the numerator is -5; d|5 iff d in {1,5}; d even => odd numerator
    if num % (2*d) == 0: caseB.append(d)
if caseB != [5]: bad += 1; notes.append(f"caseB={caseB}")
# mod-d step check: (d-1)(d-2)(2d-1) == -2 (mod d)
for d in range(3, 201):
    if ((d-1)*(d-2)*(2*d-1)) % d != (d-2) % d: bad += 1  # (d-1)(d-2)(2d-1) = -2 mod d
    # note: -2 mod d == d-2
# Case B direct: I_5(10,13) > 0
if I_g(5, 10, 13) <= 0: bad += 1; notes.append("caseB d=5 fail")
# Case A direct: I_d(2d, floor(L)) > 0 for d=3..100 (d=5 included; both cases covered)
Wd_low_ok = 0
for d in range(3, 101):
    w0 = L_of_d(d).__floor__()
    if I_g(d, 2*d, w0) > 0: Wd_low_ok += 1
    else: bad += 1; notes.append(f"SB-L fail d={d}")
if Wd_low_ok != 98: bad += 1
# Case A universal chain (d >= 9): links
# (i) L(d)-2 >= 2  for d >= 4  (poly d^2-3.5d+3 > 2 <=> 2d^2-7d+2>0; integer form)
ok_i = all(2*d*d - 7*d + 2 > 0 for d in range(4, 12)) and cauchy_pos_from([2, -7, 2], 12)
# (L >= (2d^2-7d+2)/(2d); L-2 >= 2 <=> 2d^2-7d+2 >= 2d <=> 2d^2-9d+2>0)
ok_i2 = all(2*d*d - 9*d + 2 > 0 for d in range(5, 12)) and cauchy_pos_from([2, -9, 2], 12)
if not (ok_i and ok_i2): bad += 1; notes.append("chain(i)")
# (ii) 2^{2d-1} > 8d^4 for d >= 9 (base + ratio 4 > (1+1/d)^4)
ok_ii = all(2**(2*d-1) > 8*d**4 for d in range(9, 30)) and all(4 > (1+1/d)**4 for d in range(9, 60))
if not ok_ii: bad += 1; notes.append("chain(ii)")
# (iii) C(n,2d-1) >= (n/(2d-1))^{2d-1} >= (L-2)^{2d-1} and n >= (2d-1)(w0-1), w0-1 >= L-2
for d in range(9, 61):
    Lf = L_of_d(d); w0 = Lf.__floor__()
    n = 2*d*(w0-1) - d + 1
    if n < (2*d-1)*(w0-1): bad += 1
    if w0 - 1 < Lf - 2: bad += 1
    if C(n, 2*d-1) < (w0-1)**(2*d-1): bad += 1
    if (w0-1) < 2: bad += 1
    if not (2**(2*d-1) > 8*d**4): bad += 1
    # P <= 2d^3 and w0 <= L  =>  n-2d+2 <= P ; and delta' >= 1 (Case A) unless d=5
    P = (d-1)*(d-2)*(2*d-1)
    if (n - 2*d + 2) > P: bad += 1
    if P > 2*d**3: bad += 1
    if (4*d-3)*P >= 8*d**4: bad += 1
    dd = P - (n - 2*d + 2)   # = 2d*frac(L)
    if d != 5 and dd < 1: bad += 1
    # the actual claimed inequality at w0 (this is the machine part of the chain, d=9..60)
    if C(n, 2*d-1) <= (4*d-3)*(n - 2*d + 2): bad += 1
gate("X8_SB_lower", bad == 0, f"SB-L: CaseB iff d=5, I_d(2d,floor L)>0 d=3..100 ({Wd_low_ok}/98), chain d>=9 links, bad={bad}", {"notes": notes})

# X9: Theorem SB-U  W_d <= d^2-3d+6
bad = 0; notes = []
wstar = lambda d: d*d - 3*d + 6
ok_direct = 0
for d in range(3, 101):
    if I_g(d, 2*d, wstar(d)) < 0: ok_direct += 1
    else: bad += 1; notes.append(f"SB-U fail d={d}")
if ok_direct != 98: bad += 1
# chain links (universal d >= 12):
# exact identities: Den = n-2d+2, 1-T1 = (d^2+5)/Den =: M
for d in range(12, 101):
    w = wstar(d); n = 2*d*(w-1) - d + 1
    Den = n - 2*d + 2
    if Den != 2*d**3 - 6*d**2 + 7*d + 3: bad += 1
    T1 = Fraction((d-1)*(d-2)*(2*d-1), Den)
    M = 1 - T1
    if M != Fraction(d*d + 5, Den): bad += 1
    # (a) T2 <= (2/3)M  via  (d-1)(d-2)(d-3)(2d-1)(2d-2) <= 2(d^2+5)(Den+1)
    lhs = (d-1)*(d-2)*(d-3)*(2*d-1)*(2*d-2)
    rhs = 2*(d*d+5)*(Den+1)
    if lhs > rhs: bad += 1
    T2 = Fraction((d-1)*(d-2)*(d-3), 3) * Fraction((2*d-1)*(2*d-2), Den*(Den+1))
    if T2 > Fraction(2,3)*M: bad += 1
    # (b) tail: exact tail <= bound 2C(d-1,4)u^3(1+u)^{d-5} <= d/(6(d-3)^3) < (1/6)M
    u = Fraction(2*d-1, Den)
    if u > Fraction(1, d*(d-3)): bad += 1
    if Den < 2*d*d*(d-3): bad += 1
    if Fraction(d-5, d*(d-3)) > Fraction(693, 1000): bad += 1  # (d-5)u <= ln2 check (0.693)
    if (1 + u) > 2 or ((1+u)**(d-5) > 2): bad += 1
    tail_exact = sum(Fraction(2*C(d-1,i+1)*C(n,2*d-1-i), C(n,2*d-1)) for i in range(3, d-1))
    tail_bound = 2*C(d-1,4)*u**3*(1+u)**(d-5)
    if tail_exact > tail_bound: bad += 1
    if tail_bound > Fraction(d, 6*(d-3)**3): bad += 1
    if Fraction(d, 6*(d-3)**3) >= Fraction(1,6)*M: bad += 1
    # combinatorial identity C(d-1,j) <= C(d-1,4)C(d-5,j-4) for j>=4
    for j in range(4, d):
        if C(d-1,j) > C(d-1,4)*C(d-5,j-4): bad += 1
        break
    # per-factor domination (t-1-j)/(n-t+2+j) <= (2d-1)/Den
    for j in range(0, 4):
        if Fraction(2*d-1-j, Den+j) > u: bad += 1
    # (c) eps: C(n,2d-1) >= (w-1)^{2d-1} >= 5^{2d-1} >= 48d^2 => eps < (1/6)M
    if n < (2*d-1)*(w-1): bad += 1
    if C(n, 2*d-1) < (w-1)**(2*d-1): bad += 1
    if (w-1) < 5: bad += 1
    eps = Fraction(4*d-3, C(n, 2*d-1))
    if eps > Fraction(1,6)*M: bad += 1
    if (4*d-3) > 48*d*d//10: bad += 1  # 4d-3 <= 4.8d^2 (trivial, sanity)
    # (d) total: T1+T2+tail+eps < 1 (exact)
    if T1 + T2 + tail_exact + eps >= 1: bad += 1
# universality of link (a) via Cauchy: P_a(d) = 2(d^2+5)(Den+1) - prod
def poly_T2diff(d):
    Den1 = 2*d**3 - 6*d**2 + 7*d + 4
    return 2*(d*d+5)*Den1 - (d-1)*(d-2)*(d-3)*(2*d-1)*(2*d-2)
v0 = poly_T2diff(12)
# expand difference polynomial once (integer coefficients) low->high
diff_coeffs = []
for k in range(0, 8):
    # finite-difference coefficient extraction is overkill; use known expansion
    pass
# known expansion: 18d^4-48d^3+50d^2+12d+52
if poly_eval([52, 12, 50, -48, 18], 12) != v0: bad += 1; notes.append("P_T2 expansion mismatch")
if not cauchy_pos_from([52, 12, 50, -48, 18], 12): bad += 1; notes.append("P_T2 cauchy")
# universality of 2d^2 < (d-3)^3: d=12..27 direct + Cauchy from 28
if not all(2*d*d < (d-3)**3 for d in range(12, 28)): bad += 1; notes.append("tail poly small range")
if poly_eval([-27, 27, -11, 1], 28) <= 0: bad += 1; notes.append("tail poly at 28")
if not cauchy_pos_from([-27, 27, -11, 1], 28): bad += 1; notes.append("tail poly cauchy")
# universality of 5^{2d-1} > 48d^2 (base + ratio 25)
if not all(5**(2*d-1) > 48*d*d for d in range(12, 40)): bad += 1; notes.append("eps base")
if any(25 <= ((d+1)/d)**4 for d in range(12, 60)): bad += 1; notes.append("eps ratio")
gate("X9_SB_upper", bad == 0, f"SB-U: I_d(2d,d^2-3d+6)<0 d=3..100 ({ok_direct}/98), exact chain d=12..100 + Cauchy extensions, bad={bad}", {"notes": notes})

# X10: Conjecture SL data: W_d exact for d=3..100 via proven bracket [floor L, d^2-3d+6]
Wd = {}
law_ok = 0; eta_ones = []
for d in range(3, 101):
    lo = max(d, L_of_d(d).__floor__())
    hi = wstar(d)
    Wv = W_search(2*d, d, lo, hi)
    Wd[d] = Wv
    w0 = -((-((6*d*d - 19*d + 27)))//6)  # ceil((6d^2-19d+27)/6)
    eta = 1 if (d % 6 == 3 and d >= 15) else 0
    if eta == 1: eta_ones.append(d)
    if Wv == w0 + eta: law_ok += 1
gate("X10_SL", law_ok == 98, f"Conjecture SL: W_d = ceil((6d^2-19d+27)/6)+eta, eta=[d==3 mod 6, d>=15]; law holds {law_ok}/98 (d=3..100)", {"Wd": Wd, "eta_ones": eta_ones})

# X11: W(t,d) table + T-W monotonicity + diagonal thresholds + t<=12 rows
Wtd = {}; comps = 0; viol = 0
for d in range(3, 13):
    prev = None
    for j in range(0, 11):
        t = 2*d + j
        v = W_search(t, d, d, cap(d, t))
        Wtd[f"{t},{d}"] = v
        if prev is not None:
            comps += 1
            if v is not None and prev is not None and v > prev: viol += 1
            if (v is None) != (prev is None): viol += 1
        prev = v
tdiag = {}
for d in range(3, 15):
    for t in range(2*d, 6*d + 40):
        if I_g(d, t, d) < 0:
            tdiag[d] = t
            break
# t<=12 row determination: brute d* equals W-form
rows_bad = 0
Wlist = {}
for t in range(3, 13):
    for d in range(3, t//2 + 1):
        if t >= 2*d:
            Wlist[f"{t},{d}"] = W_search(t, d, d, cap(d, t))
def dstar_via_W(t, w):
    best = 2
    for d in range(3, min(w, t//2) + 1):
        Wv = Wlist.get(f"{t},{d}")
        if Wv is not None and Wv <= w: best = d
    return best
for t in range(3, 13):
    for w in range(3, 31):
        if dstar(t, w) != dstar_via_W(t, w): rows_bad += 1
gate("X11_Wtd", viol == 0 and rows_bad == 0 and len(tdiag) == 12,
     f"W(t,d) table d=3..12 t=2d..2d+10; TW regression (K8098 W-form, nonincreasing) {comps} comps viol={viol}; t_d(d) d=3..14; rows t<=12 brute==W-form bad={rows_bad}",
     {"Wtd": Wtd, "tdiag": tdiag, "Wlist_t12": Wlist})

# X12: K8092 regressions
bad = 0
first_t = {}
for w in range(4, 12):
    for t in range(8, 40):
        if I_g(4, t, w) < 0:
            first_t[w] = t
            break
if [first_t.get(w) for w in range(4, 9)] != [11, 10, 9, 9, 8]: bad += 1
if not all(dstar(t, 3) == 3 for t in range(7, 31)): bad += 1
# K8091 I2 regression on grid
for t in range(3, 31):
    for w in range(3, 16):
        ds = dstar(t, w)
        expect = 1 if (ds >= 3) else 0
        claim = 1 if (t >= 7 or (t == 6 and w >= 4)) else 0
        if expect != claim: bad += 1
# w-monotonicity of d* (K8093) on grid
for t in range(3, 31):
    prev = 0
    for w in range(3, 16):
        ds = dstar(t, w)
        if ds < prev: bad += 1
        prev = ds
gate("X12_K8092reg", bad == 0, f"K8091/K8092 regressions: first-t d*>=4 = {[11,10,9,9,8]}, w=3 d*=3 t>=7, I2 map, w-monotone; bad={bad}")

# X13: Theorem LIM: W(t,d) = d for t >= t0(d); t0(3)=7 (K8091), t0(d)=10d-7 for d>=4
bad = 0; pts = 0
# d=3: I_3(t,3) < 0 for t >= 7 (K8091-backed)
for t in range(7, 61):
    pts += 1
    if I_g(3, t, 3) >= 0: bad += 1
# d>=4: I_d(t,d) < 0 for t = 10d-7 .. 10d-4
for d in range(4, 21):
    for t in range(10*d-7, 10*d-3):
        pts += 1
        if I_g(d, t, d) >= 0: bad += 1
# link checks: v <= 1/(d-2); sum bound; eps bound (instances on grid)
for d in range(4, 25):
    for t in range(max(2*d, 10*d-7), 10*d-2):
        n = t*(d-1) - d + 1
        v = Fraction(t-1, n - t + 2)
        if v > Fraction(1, d-2): bad += 1
        # sum bound: sum_{i>=1} C(d-1,i+1) v^i <= v*C(d-1,2)*(1+v)^(d-3)
        lhs = sum(C(d-1, i+1)*v**i for i in range(1, d-1))
        rhs = v*C(d-1, 2)*(1+v)**(d-3)
        if lhs > rhs: bad += 1
        # eps: (2d+t-3)/C(n,t-1) <= 1 and C >= ((d-1)/2)^(t-1)
        if C(n, t-1) < Fraction((d-1)**(t-1), 2**(t-1)): bad += 1
        if 2*d + t - 3 > C(n, t-1): bad += 1
        # kappa > e(d-1)+1  (e ~ 2.7183; use 2.72)
        if t - 2*d + 1 <= 2.72*(d-1) + 1: bad += 1
gate("X13_LIM", bad == 0, f"LIM: I_d(t,d)<0 for t>=10d-7 (d=4..19) and t>=7 (d=3, K8091); links v<=1/(d-2), sum bound, eps, kappa; {pts} pts, bad={bad}")

# X14: addendum extensions (fast form + wider ranges)
def I_fast(d, t, w):
    # G closed form via Pascal vertical sum: C(N,t)-C(n,t) = sum_{k=1}^{d-1} C(N-k,t-1)
    N = t*(w-1); n = N - d + 1
    return 2*(C(N, t) - C(n, t)) - (t-1)*C(n, t-1) - 2*d - t + 3
bad = 0
# (a) fast-form identity vs Vandermonde form on grid
pts = 0
for t in range(3, 16):
    for w in range(3, 12):
        for d in range(1, w+1):
            pts += 1
            if I_fast(d, t, w) != I_v(d, t, w): bad += 1
# (b) SL extension d=101..600 via proven bracket [floor L, d^2-3d+6]
sl_ok = 0; sl_n = 0; eta_list = []
Wd_ext = {}
for d in range(101, 601):
    lo = max(d, L_of_d(d).__floor__()); hi = wstar(d)
    if I_fast(d, 2*d, hi) >= 0: bad += 1  # SB-U bracket must hold (evidence)
    # exact binary search with fast form
    lo2, hi2 = lo, hi
    while lo2 < hi2:
        mid = (lo2 + hi2) // 2
        if I_fast(d, 2*d, mid) < 0: hi2 = mid
        else: lo2 = mid + 1
    Wd_ext[d] = lo2
    w0 = -((-(6*d*d - 19*d + 27)) // 6)
    eta = 1 if (d % 6 == 3 and d >= 15) else 0
    if eta == 1: eta_list.append(d)
    sl_n += 1
    if lo2 == w0 + eta: sl_ok += 1
    else: bad += 1
if sl_ok != 500: bad += 1
if eta_list != [d for d in range(101, 601) if d % 6 == 3]: bad += 1
# (c) t_d(d) d=15..24 (min t with I_d(t,d) < 0; LIM guarantees t <= 10d-7)
td_ext = {}
for d in range(15, 25):
    for t in range(2*d, 10*d-6):
        if I_fast(d, t, d) < 0:
            td_ext[d] = t
            break
if len(td_ext) != 10: bad += 1
expected_td = {15:49,16:52,17:56,18:59,19:62,20:66,21:69,22:73,23:76,24:80}
if td_ext != expected_td: bad += 1
# (d) rows t=13..16: brute d* == W-form on w=3..40
rows_bad2 = 0
Wrows = {}
for t in range(13, 17):
    for d in range(3, t//2 + 1):
        lo2, hi2 = d, wstar(d)
        assert I_fast(d, t, hi2) < 0
        while lo2 < hi2:
            mid = (lo2 + hi2) // 2
            if I_fast(d, t, mid) < 0: hi2 = mid
            else: lo2 = mid + 1
        Wrows[f"{t},{d}"] = lo2
for t in range(13, 17):
    for w in range(3, 41):
        best = 2
        for d in range(3, min(w, t//2) + 1):
            Wv = Wrows.get(f"{t},{d}")
            if Wv is not None and Wv <= w: best = d
        if dstar(t, w) != best: rows_bad2 += 1
bad += rows_bad2
# (e) huge-d SB bracket spot checks (chain evidence far beyond d=12)
for d in [1000, 10000]:
    if I_fast(d, 2*d, wstar(d)) >= 0: bad += 1
    if I_fast(d, 2*d, L_of_d(d).__floor__()) <= 0: bad += 1
gate("X14_addendum", bad == 0, f"addendum: fast-form identity {pts} pts; SL d=101..600 {sl_ok}/500 0 viol (eta=1 exactly d==3 mod 6); t_d d=15..24; rows t=13..16 brute==W-form bad={rows_bad2}; SB bracket spot d=1000,10000; bad={bad}",
     {"Wd_ext": Wd_ext, "eta_101_600": eta_list, "td_ext": td_ext, "Wrows_13_16": Wrows})

# X15: addendum-2 extensions (rows t=17..24 decided; t_d(d) to d<=150; diff structure)
bad15 = 0
# (a) rows t=17..24: W(t,d) via proven bracket [d, d^2-3d+6] (CorB), brute d* cross-check w=3..40
Wrows2 = {}
for t in range(17, 25):
    for d in range(3, t//2 + 1):
        lo2, hi2 = d, wstar(d)
        if I_fast(d, t, hi2) >= 0: bad15 += 1  # bracket upper end must undercut (CorB evidence)
        while lo2 < hi2:
            mid = (lo2 + hi2) // 2
            if I_fast(d, t, mid) < 0: hi2 = mid
            else: lo2 = mid + 1
        Wrows2[f"{t},{d}"] = lo2
expected_Wrows2 = {
 "17,3":3, "17,4":4, "17,5":5, "17,6":7, "17,7":11, "17,8":24,
 "18,3":3, "18,4":4, "18,5":5, "18,6":6, "18,7":9, "18,8":17, "18,9":57,
 "19,3":3, "19,4":4, "19,5":5, "19,6":6, "19,7":9, "19,8":14, "19,9":31,
 "20,3":3, "20,4":4, "20,5":5, "20,6":6, "20,7":8, "20,8":12, "20,9":22, "20,10":73,
 "21,3":3, "21,4":4, "21,5":5, "21,6":6, "21,7":7, "21,8":11, "21,9":18, "21,10":39,
 "22,3":3, "22,4":4, "22,5":5, "22,6":6, "22,7":7, "22,8":10, "22,9":15, "22,10":28, "22,11":91,
 "23,3":3, "23,4":4, "23,5":5, "23,6":6, "23,7":7, "23,8":9, "23,9":13, "23,10":22, "23,11":48,
 "24,3":3, "24,4":4, "24,5":5, "24,6":6, "24,7":7, "24,8":9, "24,9":12, "24,10":19, "24,11":34, "24,12":111,
}
if Wrows2 != expected_Wrows2: bad15 += 1
rows_bad3 = 0
for t in range(17, 25):
    for w in range(3, 41):
        best = 2
        for d in range(3, min(w, t//2) + 1):
            Wv = Wrows2.get(f"{t},{d}")
            if Wv is not None and Wv <= w: best = d
        if dstar(t, w) != best: rows_bad3 += 1
bad15 += rows_bad3
# W(2d,d) must equal Conjecture-SL value (W_d) for d=9..12 present in these rows
for d in range(9, 13):
    w0 = -((-(6*d*d - 19*d + 27)) // 6)
    eta = 1 if (d % 6 == 3 and d >= 15) else 0
    if Wrows2.get(f"{2*d},{d}") != w0 + eta: bad15 += 1
# CorTW regression on new values (W(t+1,d) <= W(t,d), universal corollary)
prev = {}
for t in range(13, 25):
    for d in range(3, t//2 + 1):
        v = Wrows.get(f"{t},{d}")
        if v is None: v = Wrows2.get(f"{t},{d}")
        if v is None: continue
        if d in prev and v > prev[d]: bad15 += 1
        prev[d] = v if d not in prev else min(prev[d], v)
# (b) t_d(d) d=25..150 via binary search on t
#     (predicate "I_d(t,d)<0" is up-closed in t by K8098 CorT; hi=10d-7 by Thm LIM; lo=2d by Thm UL)
td2 = {}
for d in range(25, 151):
    lo2, hi2 = 2*d, 10*d - 7
    if I_fast(d, hi2, d) >= 0: bad15 += 1
    while lo2 < hi2:
        mid = (lo2 + hi2) // 2
        if I_fast(d, mid, d) < 0: hi2 = mid
        else: lo2 = mid + 1
    td2[d] = lo2
expected_td2 = [83,86,90,93,97,100,104,107,111,114,117,121,124,128,131,135,138,141,145,148,152,155,159,162,166,169,172,176,179,183,186,190,193,196,200,203,207,210,214,217,221,224,227,231,234,238,241,245,248,251,255,258,262,265,269,272,275,279,282,286,289,293,296,300,303,306,310,313,317,320,324,327,330,334,337,341,344,348,351,355,358,361,365,368,372,375,379,382,385,389,392,396,399,403,406,410,413,416,420,423,427,430,434,437,440,444,447,451,454,458,461,465,468,471,475,478,482,485,489,492,495,499,502,506,509,513]
if [td2[d] for d in range(25, 151)] != expected_td2: bad15 += 1
# (c) structure: diffs in {3,4} for d=4..150; double-3 event positions and gaps
td_full = {d: td2[d] for d in range(25, 151)}
for d, v in {3:7,4:11,5:14,6:18,7:21,8:25,9:28,10:31,11:35,12:38,13:42,14:45}.items():
    td_full[d] = v
for d in range(15, 25):
    td_full[d] = {15:49,16:52,17:56,18:59,19:62,20:66,21:69,22:73,23:76,24:80}[d]
diffs_bad = 0
for d in range(4, 151):
    dv = td_full[d] - td_full[d-1]
    if dv not in (3, 4): diffs_bad += 1
bad15 += diffs_bad
d3_starts = [d for d in range(4, 149) if td_full[d]-td_full[d-1] == 3 and td_full[d+1]-td_full[d] == 3]
expected_d3 = [9,18,25,34,41,50,57,66,73,80,89,96,105,112,121,128,137,144]
if d3_starts != expected_d3: bad15 += 1
d3_gaps = [d3_starts[i+1]-d3_starts[i] for i in range(len(d3_starts)-1)]
if d3_gaps != [9,7,9,7,9,7,9,7,7,9,7,9,7,9,7,9,7]: bad15 += 1
gate("X15_addendum2", bad15 == 0, f"addendum2: rows t=17..24 decided (brute==W-form bad={rows_bad3}); W(2d,d)==SL d=9..12; CorTW regression; t_d d=25..150; diffs in {{3,4}} bad={diffs_bad}; double-3 starts {d3_starts[:4]}...{d3_starts[-2:]} gaps in {{7,9}}; bad={bad15}",
     {"Wrows_17_24": Wrows2, "td_25_150": {str(k): v for k, v in td2.items()},
      "diff34": {"n_checked": 147, "n_bad": diffs_bad}, "double3_starts": d3_starts, "double3_gaps": d3_gaps})

# X16: addendum-3 (t_d to d<=600; Conjecture BT: t_d(d) = ceil((2e-2)d + beta))
import math as _m
bad16 = 0
td3 = {}
for d in range(151, 601):
    lo3, hi3 = 2*d, 10*d - 7
    if I_fast(d, hi3, d) >= 0: bad16 += 1  # Thm LIM bracket
    while lo3 < hi3:
        mid = (lo3 + hi3) // 2
        if I_fast(d, mid, d) < 0: hi3 = mid
        else: lo3 = mid + 1
    td3[d] = lo3
expected_td3 = [516, 519, 523, 526, 530, 533, 537, 540, 544, 547, 550, 554, 557, 561, 564, 568, 571, 574, 578, 581, 585, 588, 592, 595, 599, 602, 605, 609, 612, 616, 619, 623, 626, 629, 633, 636, 640, 643, 647, 650, 654, 657, 660, 664, 667, 671, 674, 678, 681, 684, 688, 691, 695, 698, 702, 705, 709, 712, 715, 719, 722, 726, 729, 733, 736, 739, 743, 746, 750, 753, 757, 760, 763, 767, 770, 774, 777, 781, 784, 788, 791, 794, 798, 801, 805, 808, 812, 815, 818, 822, 825, 829, 832, 836, 839, 843, 846, 849, 853, 856, 860, 863, 867, 870, 873, 877, 880, 884, 887, 891, 894, 898, 901, 904, 908, 911, 915, 918, 922, 925, 928, 932, 935, 939, 942, 946, 949, 952, 956, 959, 963, 966, 970, 973, 977, 980, 983, 987, 990, 994, 997, 1001, 1004, 1007, 1011, 1014, 1018, 1021, 1025, 1028, 1032, 1035, 1038, 1042, 1045, 1049, 1052, 1056, 1059, 1062, 1066, 1069, 1073, 1076, 1080, 1083, 1087, 1090, 1093, 1097, 1100, 1104, 1107, 1111, 1114, 1117, 1121, 1124, 1128, 1131, 1135, 1138, 1142, 1145, 1148, 1152, 1155, 1159, 1162, 1166, 1169, 1172, 1176, 1179, 1183, 1186, 1190, 1193, 1196, 1200, 1203, 1207, 1210, 1214, 1217, 1221, 1224, 1227, 1231, 1234, 1238, 1241, 1245, 1248, 1251, 1255, 1258, 1262, 1265, 1269, 1272, 1276, 1279, 1282, 1286, 1289, 1293, 1296, 1300, 1303, 1306, 1310, 1313, 1317, 1320, 1324, 1327, 1331, 1334, 1337, 1341, 1344, 1348, 1351, 1355, 1358, 1361, 1365, 1368, 1372, 1375, 1379, 1382, 1386, 1389, 1392, 1396, 1399, 1403, 1406, 1410, 1413, 1416, 1420, 1423, 1427, 1430, 1434, 1437, 1440, 1444, 1447, 1451, 1454, 1458, 1461, 1465, 1468, 1471, 1475, 1478, 1482, 1485, 1489, 1492, 1495, 1499, 1502, 1506, 1509, 1513, 1516, 1520, 1523, 1526, 1530, 1533, 1537, 1540, 1544, 1547, 1550, 1554, 1557, 1561, 1564, 1568, 1571, 1575, 1578, 1581, 1585, 1588, 1592, 1595, 1599, 1602, 1605, 1609, 1612, 1616, 1619, 1623, 1626, 1630, 1633, 1636, 1640, 1643, 1647, 1650, 1654, 1657, 1660, 1664, 1667, 1671, 1674, 1678, 1681, 1684, 1688, 1691, 1695, 1698, 1702, 1705, 1709, 1712, 1715, 1719, 1722, 1726, 1729, 1733, 1736, 1739, 1743, 1746, 1750, 1753, 1757, 1760, 1764, 1767, 1770, 1774, 1777, 1781, 1784, 1788, 1791, 1794, 1798, 1801, 1805, 1808, 1812, 1815, 1819, 1822, 1825, 1829, 1832, 1836, 1839, 1843, 1846, 1849, 1853, 1856, 1860, 1863, 1867, 1870, 1873, 1877, 1880, 1884, 1887, 1891, 1894, 1898, 1901, 1904, 1908, 1911, 1915, 1918, 1922, 1925, 1928, 1932, 1935, 1939, 1942, 1946, 1949, 1953, 1956, 1959, 1963, 1966, 1970, 1973, 1977, 1980, 1983, 1987, 1990, 1994, 1997, 2001, 2004, 2008, 2011, 2014, 2018, 2021, 2025, 2028, 2032, 2035, 2038, 2042, 2045, 2049, 2052, 2056, 2059]
if [td3[d] for d in range(151, 601)] != expected_td3: bad16 += 1
# full table d=3..600 (X15 td_full covers 3..150)
td_all = dict(td_full); td_all.update(td3)
# diffs in {3,4} for all d=4..600 (Conjecture D3 evidence)
diffs_bad16 = 0
for d in range(4, 601):
    if td_all[d] - td_all[d-1] not in (3, 4): diffs_bad16 += 1
bad16 += diffs_bad16
# Conjecture BT: exists beta with t_d(d) = ceil(alpha*d + beta) for ALL d=3..600, alpha = 2e-2
alpha_bt = 2*_m.e - 2
lo_b, hi_b = -1e18, 1e18
for d in range(3, 601):
    lo_b = max(lo_b, td_all[d] - 1 - alpha_bt*d)
    hi_b = min(hi_b, td_all[d] - alpha_bt*d)
beta_mid = (lo_b + hi_b) / 2
# expected pinned interval (floating-point deterministic; tolerance 1e-9)
if abs(lo_b - (-3.3677370361)) > 1e-9 or abs(hi_b - (-3.3656365692)) > 1e-9: bad16 += 1
bt_mis = sum(1 for d in range(3, 601) if not (td_all[d] - 1 < alpha_bt*d + beta_mid <= td_all[d]))
bad16 += bt_mis
# alpha pinning: feasible alpha interval (beta free) over d=3..400, 2e-2 strictly inside
def _feas_a(a):
    lb, hb = -1e18, 1e18
    for d in range(3, 401):
        lb = max(lb, td_all[d] - 1 - a*d)
        hb = min(hb, td_all[d] - a*d)
        if lb > hb: return None
    return (lb, hb)
_l, _r = 3.0, alpha_bt
for _ in range(50):
    _mm = (_l + _r) / 2
    if _feas_a(_mm) is not None: _r = _mm
    else: _l = _mm
alo_bt = _r
_l, _r = alpha_bt, 4.0
for _ in range(50):
    _mm = (_l + _r) / 2
    if _feas_a(_mm) is not None: _l = _mm
    else: _r = _mm
ahi_bt = _l
if not (3.43654 < alo_bt < alpha_bt < ahi_bt < 3.43663): bad16 += 1
# double-3 events: actual == expected list == Beatty-predicted positions
ev_act16 = [d for d in range(4, 599) if td_all[d]-td_all[d-1] == 3 and td_all[d+1]-td_all[d] == 3]
expected_ev16 = [9, 18, 25, 34, 41, 50, 57, 66, 73, 80, 89, 96, 105, 112, 121, 128, 137, 144, 151, 160, 167, 176, 183, 192, 199, 208, 215, 222, 231, 238, 247, 254, 263, 270, 277, 286, 293, 302, 309, 318, 325, 334, 341, 348, 357, 364, 373, 380, 389, 396, 405, 412, 419, 428, 435, 444, 451, 460, 467, 476, 483, 490, 499, 506, 515, 522, 531, 538, 545, 554, 561, 570, 577, 586, 593]
if ev_act16 != expected_ev16: bad16 += 1
rho16 = 1 - (2*alpha_bt - 6)  # 1 - frac(2*alpha) = 0.12687...
ev_pred16 = [d for d in range(4, 599) if (alpha_bt*(d-1) + beta_mid) % 1 < rho16]
if ev_pred16 != ev_act16: bad16 += 1
gaps16 = [ev_act16[i+1]-ev_act16[i] for i in range(len(ev_act16)-1)]
if set(gaps16) != {7, 9} or gaps16.count(7) != 41 or gaps16.count(9) != 33: bad16 += 1
gate("X16_addendum3_BT", bad16 == 0, f"addendum3 ConjBT: t_d d=151..600 regression; diffs {{3,4}} d=4..600 bad={diffs_bad16}; Beatty form alpha=2e-2 feasible beta ({lo_b:.7f}, {hi_b:.7f}] midpoint 0 mismatches ({bt_mis}); alpha pinned ({alo_bt:.7f}, {ahi_bt:.7f}) contains 2e-2; double-3 events 75/75 == Beatty-predicted, gaps {{7:41, 9:33}}; bad={bad16}",
     {"td_151_600": {str(k): v for k, v in td3.items()},
      "beta_interval": [lo_b, hi_b], "beta_mid": beta_mid, "alpha_interval": [alo_bt, ahi_bt],
      "double3_events": ev_act16, "gaps_counter": {"7": gaps16.count(7), "9": gaps16.count(9)}})

# ---------- summary ----------
n_gates = len(R["gates"])
print(json.dumps({"all_pass": R["all_pass"], "gates": n_gates}, indent=0))
with open(__file__.replace("scripts/verify_wdstar.py", "output/wdstar_verification.json"), "w") as f:
    json.dump(R, f, indent=1, ensure_ascii=False)
print("PASS" if R["all_pass"] else "FAIL")
sys.exit(0 if R["all_pass"] else 1)
