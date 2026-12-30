#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""caps-slope-20261230: universal slope theorem lim_{d->oo} t_d(d)/d = 2(e-1).

Derivation + lemma proofs (exact, sympy) + finite cross-checks (mpmath/table/int).
Companion verifier: slope_universal.py (stdlib-only, own Sturm chains).

Chain summary (all exact):
  I_d(t,d) = C(n,t-1)*f_d(t),  f_d(t) = 2B(R-1) - (t-1) - eps,
  B = (d-2)(t-1)/t, R = C(N,t)/C(n,t) = prod_{m=A0}^{Bm}(1+(d-1)/m) = e^L,
  A0 = (d-2)(t-1), Bm = (d-1)(t-1), n = (d-1)(t-1), N = t(d-1).
  Upper (t = ceil((a+eps)d)):  L <= Su_max(d)  => f_d < 0 via
      log(1+u) <= u-u^2/2+u^3/3, midpoint rule (convex 1/x), B <= d-2,
      e^delta <= 1/(1-delta).
  Lower (t = floor((a-eps)d)):  L >= Sl_min(d)  => f_d >= 0 via
      log(1+u) >= u-u^2/2, integral rule (decreasing), B >= (d-2)(1-1/t),
      e^x >= 1+x, eps <= 1.
  Kei-T (K8098, universal): {t>=3: I_d<0} upward closed in t.
"""
import json, math, os, time
from fractions import Fraction
import sympy as sp
from sympy import Rational as R

T0 = time.time()
FAILS = []

def gate(name, cond, detail=""):
    print("[%s] %s %s" % ("PASS" if cond else "FAIL", name, detail))
    if not cond:
        FAILS.append(name)
    return cond

def rat(f):
    return sp.Rational(f.numerator, f.denominator)

def to_frac(r):
    return Fraction(int(r.p), int(r.q))

# ================= Part 1: exact e bounds =================
K = 100
S = sum(Fraction(1, math.factorial(k)) for k in range(K + 1))
tail = Fraction(1, math.factorial(K + 1)) * Fraction(K + 2, K + 1)
E_LO = S
E_HI = S + tail
A_LO = 2 * E_LO - 2
A_HI = 2 * E_HI - 2
DALPHA = A_HI - A_LO
gate("e-bounds", E_LO < E_HI and DALPHA < Fraction(1, 10**150),
     "e_hi-e_lo=%.3e" % float(E_HI - E_LO))

# ================= Part 2: window constants =================
C1U = Fraction(17, 5)      # 3.4   t >= (a+eps)d >= a_lo d
C2U = Fraction(111, 25)    # 4.44  t-1 <= (a_hi+1)d <= c2u d
C1L = Fraction(243, 100)   # 2.43  t-1 >= (a_lo-1)d-1 >= c1l d-2
C2L = Fraction(86, 25)     # 3.44  t <= a_hi d
gate("win-u-lo", A_LO >= C1U)
gate("win-u-hi", A_HI + 1 <= C2U)
gate("win-l-hi", A_HI <= C2L)
gate("win-l-lo", A_LO - 1 >= C1L)

# ================= Part 3: lemma expressions =================
d = sp.Symbol('d', positive=True)

def build_Su_max():
    Zu = rat(C1U) * d / ((d - 2) * (rat(C1U) * d - 1) - R(1, 2))
    g = Zu - Zu**2 / 2 + Zu**3 / 3
    L2 = rat(C1U) * d / ((d - 2) * rat(C2U) * d * ((d - 1) * rat(C2U) * d + 1))
    U3 = 1 / (2 * ((d - 2) * (rat(C1U) * d - 1) - R(1, 2))**2)
    return (d - 1) * g - (d - 1)**2 / 2 * L2 + (d - 1)**3 / 3 * U3

def build_Sl_min():
    Zl = rat(C2L) * d / ((d - 2) * (rat(C2L) * d - 1))
    # S2 upper bound via midpoint rule at the window's smallest t (t-1 = C1L*d-2);
    # diff(t) = 1/(a-1/2) - 1/(b+1/2) is decreasing in t because
    # (d-1)A^2 < (d-2)B^2  <=>  1/4 < (d-1)(d-2)q(q+2)  (q = t-1 >= 1), true for d>=3.
    U2 = (1 / ((d - 2) * (rat(C1L) * d - 2) - R(1, 2))
          - 1 / ((d - 1) * (rat(C1L) * d - 2) + R(1, 2)))
    return (d - 1) * (Zl - Zl**2 / 2) - (d - 1)**2 / 2 * U2

SU_MAX = build_Su_max()
SL_MIN = build_Sl_min()

x = sp.Symbol('x')
su_ser = sp.expand(SU_MAX.subs(d, 1 / x).series(x, 0, 4).removeO())
sl_ser = sp.expand(SL_MIN.subs(d, 1 / x).series(x, 0, 4).removeO())
su_s1 = to_frac(sp.expand(su_ser).coeff(x, 1))
su_s2 = to_frac(sp.expand(su_ser).coeff(x, 2))
sl_s1 = to_frac(sp.expand(sl_ser).coeff(x, 1))
print("series: Su_max = 1 + %s/d + %s/d^2 + ..., Sl_min = 1 + %s/d + ..." %
      (float(su_s1), float(su_s2), float(sl_s1)))

# positive multipliers (verified positive on d>=28 below)
M_A = (d**2 * (d - 2) * (2 * (d - 2) * (rat(C1U) * d - 1) - 1)**3
       * rat(C2U) * d * ((d - 1) * rat(C2U) * d + 1))
M_B = (d * ((d - 2) * (rat(C2L) * d - 1))**2
       * (2 * (d - 2) * (rat(C1L) * d - 2) - 1)
       * (2 * (d - 1) * (rat(C1L) * d - 2) + 1))

def factor_positivity_gates():
    dd = 28
    f1 = (dd - 2) > 0
    q2 = 2 * (dd - 2) * (C1U * dd - 1) - 1          # increasing in d (linear coeff > 0)
    f2 = q2 > 0
    f3 = C2U * dd > 0
    q4 = (dd - 1) * C2U * dd + 1
    f4 = q4 > 0
    q5 = (dd - 2) * (C2L * dd - 1)
    f5 = q5 > 0
    q6 = 2 * (dd - 2) * (C1L * dd - 2) - 1
    f6 = q6 > 0
    q7 = 2 * (dd - 1) * (C1L * dd - 2) + 1
    f7 = q7 > 0
    # monotonicity: each factor is a polynomial with positive derivative on d>=28
    mon = all([
        1 > 0,                       # d^2, d-2 trivially increasing & positive
        4 * C1U * 28 - 6 > 0,        # deriv of 2(d-2)(c1u d -1)-1 = 4 c1u d - 4 c1u - 2 > 0
        C2U > 0,
        2 * C2U * 28 + (C2U - 1) > 0,
        C2L * 56 - C2L - 2 > 0,
        4 * C1L * 28 - 4 * C1L - 4 > 0,
        4 * C1L * 28 - 2 * C1L - 4 > 0,
    ])
    gate("M-factors-positive", all([f1, f2, f3, f4, f5, f6, f7]) and mon)

    # zl <= 1 on the lower window for d >= 28:
    #   (d-2)(C1L*d-2) - (C1L*d-1) >= 0  (quadratic, increasing for d >= 28)
    qz = (28 - 2) * (C1L * 28 - 2) - (C1L * 28 - 1)
    dz = 2 * C1L * 28 - (3 * C1L + 2)   # derivative at 28 (increasing after)
    gate("zl<=1-guard", qz > 0 and dz > 0, "q(28)=%s" % qz)

    # diff(t) decreasing in t on the lower window: 1/4 < (d-1)(d-2)q(q+2),
    # minimal at d=28, q=C1L*28-2; all four factors increase with d and q.
    qdm = (28 - 1) * (28 - 2) * (C1L * 28 - 2) * (C1L * 28 - 2 + 2)
    gate("diff-monotone", qdm > Fraction(1, 4), "qdm=%s" % qdm)

factor_positivity_gates()

def verify_ineq_nonneg(M, expr, dmin=28):
    """M>0 on [dmin,inf); prove M*expr >= 0 there. Returns (ok, P28, roots)."""
    cand = sp.cancel(sp.expand(M * expr))
    num, den = sp.fraction(cand)
    if not (den.is_number and den > 0):
        return False, None, "den=%s" % str(den)[:80]
    Pc = sp.Poly(sp.expand(num), d)
    dens = [to_frac(c).denominator for c in Pc.all_coeffs()]
    L = 1
    for dd_ in dens:
        L = L * dd_ // math.gcd(L, dd_)
    coeffs_int = [int(to_frac(c) * L) for c in Pc.all_coeffs()]
    Pint = sp.Poly(coeffs_int, d)
    p28 = Pint.eval(dmin)
    if p28 <= 0:
        return False, p28, "P(%d)=%d" % (dmin, p28)
    roots = sp.real_roots(Pint)
    bad = [r for r in roots if not (r < dmin)]
    return (len(bad) == 0), p28, [str(r) for r in roots]

# ---- Lemma A: Su_max(d) <= 1 + lam_u/d + K_u/d^2 for all d >= 28 ----
LAM_U, K_U, K_L = None, None, None
lam_cand = su_s1 + Fraction(1, 50)
Ku_cand = su_s2 + Fraction(1, 20)
okA = False
for attempt in range(12):
    exprA = 1 + rat(lam_cand) / d + rat(Ku_cand) / d**2 - SU_MAX
    try:
        okA, p28A, rootsA = verify_ineq_nonneg(M_A, exprA)
    except Exception as ex:
        okA = False; rootsA = str(ex)
    if okA:
        LAM_U, K_U = lam_cand, Ku_cand
        break
    Ku_cand = Ku_cand * 2 if attempt >= 4 else Ku_cand + Fraction(1, 10)
    if attempt == 7:
        lam_cand = lam_cand + Fraction(1, 50)
gate("lemma-A", okA, "lam_u=%.6f K_u=%.6f roots=%s" %
     (float(lam_cand), float(Ku_cand), str(rootsA)[:80]))

# ---- Lemma B: Sl_min(d) >= 1 - K_l/d for all d >= 28 ----
Kl_cand = Fraction(1, 20)
okB = False
for attempt in range(10):
    exprB = SL_MIN - 1 + rat(Kl_cand) / d
    try:
        okB, p28B, rootsB = verify_ineq_nonneg(M_B, exprB)
    except Exception as ex:
        okB = False; rootsB = str(ex)
    if okB:
        K_L = Kl_cand
        break
    Kl_cand = Kl_cand * 2
gate("lemma-B", okB, "K_l=%.6f roots=%s" % (float(Kl_cand), str(rootsB)[:80]))

# ================= Part 4: final constants =================
D0 = 28
delta28 = LAM_U / D0 + K_U / D0**2
gate("delta28<1", delta28 < 1, "delta28=%.4f" % float(delta28))
H28 = 2 * E_HI * (LAM_U + K_U / D0) / (1 - delta28)
CU = 1 - 2 * A_HI + H28
CL = 2 * A_LO + A_HI / C1L + 2 * E_HI * K_L
W = (E_LO - 1) - E_HI * K_L / D0
gate("W>0", W > 0, "W=%.4f" % float(W))
gate("Cu<0", CU < 0, "Cu=%.4f (upper side free)" % float(CU))
gate("Cl>0", CL > 0, "Cl=%.6f" % float(CL))

# eps = (2d+t-3)/C(n,t-1) <= 1 on the lower window for d >= 28 (exact, via C(n,5)):
#   t-1 >= C1L*d-2, t <= C2L*d  =>  n >= 27*(C1L*28-2) =: n0 and 2d+t-3 <= (2+C2L)*d.
#   C(n,t-1) >= C(n,5) >= ((n0-4)/n0)^5 * n^5 / 120 >= ((n0-4)/n0)^5 * Xn^5 * d^10/120,
#   with n >= Xn*d^2, Xn = 27*C1L*(1651/1701)*(27/28)  [C1L*d-2 >= C1L*d*1651/1701,
#   d-1 >= 27d/28 for d >= 28].  Suffices: 28^9 >= 120*(2+C2L)*(n0/(n0-4))^5 / Xn^5.
N0 = 27 * (C1L * 28 - 2)
XN = 27 * C1L * Fraction(1651, 1701) * Fraction(27, 28)
lhs = Fraction(28)**9 * ((N0 - 4) / N0)**5 * XN**5
rhs = 120 * (2 + C2L)
gate("eps<=1-lower-window", lhs >= rhs, "margin=%.3e" % float(lhs / rhs))

EPS_LIST = [1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.003]

def d0_of(eps):
    e = Fraction(eps) if not isinstance(eps, Fraction) else eps
    den = e - DALPHA
    # tight: d > CL/den  <=>  d >= floor(CL/den)+1  (works for divisible case too)
    need = max(28, int(CL / den) + 1)
    if CU >= 0:
        need = max(need, int(CU / den) + 2)
    return need

print("d0(eps) table:")
D0_TABLE = {}
for eps in EPS_LIST:
    v = d0_of(Fraction(eps))
    D0_TABLE[str(eps)] = v
    print("  eps=%-6s d0=%d" % (eps, v))

# ================= Part 5: cross-checks =================
# (a) exact I_d anchors
def I_d(dv, tv):
    N = tv * (dv - 1); n = (dv - 1) * (tv - 1)
    return (2 * (math.comb(N, tv) - math.comb(n, tv))
            - (tv - 1) * math.comb(n, tv - 1) - 2 * dv - tv + 3)
gate("anchor-10", I_d(10, 30) >= 0 and I_d(10, 31) < 0)
gate("anchor-1000", I_d(1000, 3433) >= 0 and I_d(1000, 3434) < 0)

# (b) Fraction mirrors of the lemma expressions + equivalence + scan
def Su_max_f(dv):
    Zu = C1U * dv / ((dv - 2) * (C1U * dv - 1) - Fraction(1, 2))
    g = Zu - Zu**2 / 2 + Zu**3 / 3
    L2 = C1U * dv / ((dv - 2) * C2U * dv * ((dv - 1) * C2U * dv + 1))
    U3 = Fraction(1) / (2 * ((dv - 2) * (C1U * dv - 1) - Fraction(1, 2))**2)
    return (dv - 1) * g - (dv - 1)**2 * L2 / 2 + (dv - 1)**3 * U3 / 3

def Sl_min_f(dv):
    Zl = C2L * dv / ((dv - 2) * (C2L * dv - 1))
    U2 = (Fraction(1) / ((dv - 2) * (C1L * dv - 2) - Fraction(1, 2))
          - Fraction(1) / ((dv - 1) * (C1L * dv - 2) + Fraction(1, 2)))
    return (dv - 1) * (Zl - Zl**2 / 2) - (dv - 1)**2 * U2 / 2

eq_ok = True
for dv_ in [28, 29, 100, 1000]:
    sa = to_frac(SU_MAX.subs(d, dv_))
    sb = to_frac(SL_MIN.subs(d, dv_))
    if sa != Su_max_f(dv_) or sb != Sl_min_f(dv_):
        eq_ok = False
gate("fraction-mirror-eq", eq_ok)

scan_ok = True
worst_u = None; worst_l = None
for dv_ in range(28, 3001):
    su = Su_max_f(dv_); sl = Sl_min_f(dv_)
    bu = (1 + LAM_U / dv_ + K_U / dv_**2) - su
    bl = sl - (1 - K_L / dv_)
    if worst_u is None or bu < worst_u[0]: worst_u = (bu, dv_)
    if worst_l is None or bl < worst_l[0]: worst_l = (bl, dv_)
    if bu < 0 or bl < 0:
        scan_ok = False
        print("  scan fail at d=%d bu=%s bl=%s" % (dv_, float(bu), float(bl)))
        break
gate("lemma-scan-28-3000", scan_ok,
     "worst margins: A %.2e @%d, B %.2e @%d" %
     (float(worst_u[0]), worst_u[1], float(worst_l[0]), worst_l[1]))

# (c) mpmath: L in [Sl_min, Su_max], f_d signs, table window check
from mpmath import mp, mpf, loggamma, exp as mexp, floor as mfloor, ceil as mceil
mp.dps = 60
ALPHA_M = 2 * mp.e - 2

def L_exact(dv, tv):
    dv = mpf(dv); tv = mpf(tv)
    A0 = (dv - 2) * (tv - 1); Bm = (dv - 1) * (tv - 1)
    s = mpf(0)
    for m in range(int(A0), int(Bm) + 1):
        s += mp.log1p((dv - 1) / mpf(m))
    return s

chain_ok = True
for (dv_, tv_) in [(28, 96), (100, 344), (1000, 3437)]:
    Lv = L_exact(dv_, tv_)
    slo = float(Sl_min_f(dv_)); sup = float(Su_max_f(dv_))
    if not (slo <= float(Lv) <= sup):
        chain_ok = False
        print("  chain fail d=%d: %.6f <= %.6f <= %.6f" % (dv_, slo, float(Lv), sup))
gate("L-in-[Sl,Su]", chain_ok)

def f_d(dv, tv):
    dv = mpf(dv); tv = mpf(tv)
    N = tv * (dv - 1); n = (dv - 1) * (tv - 1)
    B = (n - tv + 1) / tv
    logR = (loggamma(N + 1) - loggamma(N - tv + 1)
            - loggamma(n + 1) + loggamma(n - tv + 1))
    R = mexp(logR)
    epsv = (2 * dv + tv - 3) / mexp(loggamma(n + 1) - loggamma(n - tv + 1) - loggamma(tv + 1))
    return 2 * B * (R - 1) - (tv - 1) - epsv

_here = os.path.dirname(os.path.abspath(__file__))
_outdir = os.path.join(_here, "..", "output")   # repo layout: scripts/ -> ../output
if not os.path.isdir(_outdir):
    _outdir = os.path.join(_here, "output")     # flat layout (workdir)
_td_path = os.path.join(_outdir, "td_d601_3000.json")
TD = json.load(open(_td_path))
TD = {int(k): v for k, v in TD.items()}

win_ok = True; win_n = 0
for eps in EPS_LIST:
    d0v = D0_TABLE[str(eps)]
    epm = mpf(str(eps))
    lo_d = max(d0v, 601)
    for dv_ in range(lo_d, 3001):
        tdv = TD[dv_]
        if not (int(mfloor((ALPHA_M - epm) * dv_)) < tdv <= int(mceil((ALPHA_M + epm) * dv_))):
            win_ok = False
            print("  table window fail: eps=%s d=%d td=%d" % (eps, dv_, tdv))
            break
        win_n += 1
    if d0v <= 600:
        pts = sorted(set(list(range(d0v, min(600, d0v + 40))) +
                        [600] + list(range(d0v, 600, max(1, (600 - d0v) // 25)))))
        for dv_ in pts:
            if dv_ > 600 or dv_ < d0v: continue
            t0_ = int(mfloor((ALPHA_M - epm) * dv_))
            t1_ = int(mceil((ALPHA_M + epm) * dv_))
            f0 = f_d(dv_, t0_); f1 = f_d(dv_, t1_)
            if not (f0 > 0 and f1 < 0 and abs(f0) > mpf('1e-6') and abs(f1) > mpf('1e-6')):
                win_ok = False
                print("  mpmath window fail: eps=%s d=%d f0=%s f1=%s" % (eps, dv_, f0, f1))
                break
        win_n += len(pts)
    if not win_ok:
        break
gate("theorem-window-finite", win_ok, "checked %d (d,eps) points" % win_n)

# (d) exact integer spot checks of the window claim
spot_ok = True
for (dv_, eps_) in [(28, 1), (28, 0.5), (100, 1), (100, 0.1), (600, 0.1), (600, 0.01)]:
    epm = mpf(str(eps_))
    t0_ = int(mfloor((ALPHA_M - epm) * dv_))
    t1_ = int(mceil((ALPHA_M + epm) * dv_))
    v0 = I_d(dv_, t0_); v1 = I_d(dv_, t1_)
    if not (v0 >= 0 and v1 < 0):
        spot_ok = False
        print("  spot fail d=%d eps=%s: I(t0)=%d I(t1)=%d" % (dv_, eps_, v0, v1))
gate("exact-spot-checks", spot_ok)

# ================= report =================
print("\n=== constants ===")
print("lam_u = %s\nK_u   = %s\nK_l   = %s" % (LAM_U, K_U, K_L))
print("H28   = %.6f\nCu    = %.6f\nCl    = %.6f\ndalpha~%.3e" %
      (float(H28), float(CU), float(CL), float(DALPHA)))
print("elapsed %.1fs" % (time.time() - T0))

if FAILS:
    print("\nFAILS:", FAILS)
else:
    out = {
        "lam_u": [LAM_U.numerator, LAM_U.denominator],
        "K_u": [K_U.numerator, K_U.denominator],
        "K_l": [K_L.numerator, K_L.denominator],
        "e_lo": [E_LO.numerator, E_LO.denominator],
        "e_hi": [E_HI.numerator, E_HI.denominator],
        "H28": [H28.numerator, H28.denominator],
        "Cu": [CU.numerator, CU.denominator],
        "Cl": [CL.numerator, CL.denominator],
        "d0_table": D0_TABLE,
    }
    with open(os.path.join(_outdir, "constants.json"), "w") as f:
        json.dump(out, f)
    print("\nALL PASS -> constants.json written")
