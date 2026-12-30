#!/usr/bin/env python3
# AUDIT script (requires sympy; NOT part of the fail-closed gates).
# Order-7 re-derivation of the closed-form asymptotic expansion of the
# diagonal threshold T(d), i.e. alpha..theta, by formal series matching
# with L = log R expanded by Euler-Maclaurin.
#
# This is the fast successor of derive_closed_forms.py (which re-derives
# alpha..zeta at orders 3..6 with sympy's generic series and needs ~290 s
# at order 6; its whole-expression series does not finish at order 7).
# Speed comes from two changes:
#   1. per-piece series: each EM piece is series-expanded individually
#      with plain symbols (fast), instead of one giant series of L;
#   2. manual exp() power-series recurrence (ODE form)
#         f_0 = 1,  f_n = (1/n) * sum_{k=1}^{n} k*Lc[k]*f_{n-k}
#      instead of sp.series(exp(...)), for e^L - 1.
# Total runtime ~10 s for the full alpha..theta chain.
#
# EM pieces of L = sum_{m=A0}^{Bm} log(1+(d-1)/m), A0 = (d-2)(t-1), Bm = (d-1)(t-1):
#   (d-1)[u - u^2/2 + ... - u^6/6 + u^7/7]     u = t/(A0-1)   (log series; u^7 new)
#   (d-1)[1/(2Bm) - 1/(2(A0-1))]                               (H boundary)
#   -(d-1)[1/(12Bm^2) - 1/(12(A0-1)^2)]                        (H B2)
#   -(d-1)^2/2 D1, -(d-1)^2/4 D2, +(d-1)^3/6 D2, +(d-1)^3/6 D3,
#   -(d-1)^4/12 D3, +(d-1)^5/20 D4, -(d-1)^2/12 D3, -(d-1)^4/8 D4,
#   -(d-1)^6/30 D5                                            (as in order 6)
#   +(d-1)^3/12 D4, +(d-1)^5/10 D5, +(d-1)^7/42 D6             (x^6 pieces, new)
# with D_j = 1/A0^j - 1/(Bm+1)^j.  The last four pieces only contribute at
# O(d^-6) and above, so orders 3-6 are unaffected (regression-checked below).
#
# Usage:
#   python derive_order7.py            full chain alpha..theta + regressions
#   python derive_order7.py --lcheck   additionally check the L model against
#                                      L_exact (real-t loggamma form); the
#                                      x^6 pieces must push the mismatch to
#                                      O(d^-7)
import sympy as sp
import time, sys

T0 = time.time()
def log(msg): print(msg, flush=True)

x = sp.Symbol('x', positive=True)
al, ta, ga, de, ep, ze, th = sp.symbols('al ta ga de ep ze th')
E = sp.E
d = 1/x
t = al/x + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4 + th*x**5
A0 = (d-2)*(t-1); A0m1 = A0 - 1; Bm = (d-1)*(t-1); Bp = Bm + 1
u = t/A0m1

pieces = [
  (d-1)*(u - u**2/2 + u**3/3 - u**4/4 + u**5/5 - u**6/6 + u**7/7),
  (d-1)*(sp.Rational(1,2)/Bm - sp.Rational(1,2)/A0m1),
  -(d-1)*(sp.Rational(1,12)/Bm**2 - sp.Rational(1,12)/A0m1**2),
  -(d-1)**2/2*(1/A0 - 1/Bp),
  -(d-1)**2/4*(1/A0**2 - 1/Bp**2),
  +(d-1)**3/6*(1/A0**2 - 1/Bp**2),
  +(d-1)**3/6*(1/A0**3 - 1/Bp**3),
  -(d-1)**4/12*(1/A0**3 - 1/Bp**3),
  +(d-1)**5/20*(1/A0**4 - 1/Bp**4),
  -(d-1)**2/12*(1/A0**3 - 1/Bp**3),
  -(d-1)**4/8*(1/A0**4 - 1/Bp**4),
  -(d-1)**6/30*(1/A0**5 - 1/Bp**5),
  +(d-1)**3/12*(1/A0**4 - 1/Bp**4),   # S3 B2        (x^6)
  +(d-1)**5/10*(1/A0**5 - 1/Bp**5),   # S5 boundary  (x^6)
  +(d-1)**7/42*(1/A0**6 - 1/Bp**6),   # S7 integral  (x^6)
]

NEED = 6
Lc = [sp.Integer(0)]*(NEED+1)
for P in pieces:
    Ps = sp.series(P, x, 0, NEED+1).removeO().expand()
    Pp = sp.Poly(Ps, x)
    for k in range(0, NEED+1):
        Lc[k] += Pp.coeff_monomial(x**k)
Lc = [sp.cancel(c) for c in Lc]
assert sp.simplify(Lc[0] - 1) == 0
for k in range(1, 7):
    assert sp.simplify(sp.diff(Lc[k], th)) == 0
log("L pieces OK (Lc[1..6] theta-free: du=O(x^8), all other pieces O(x^7)+)")

Q = 2*x*(A0/t)
Qs = sp.series(Q, x, 0, NEED+1).removeO().expand()
Qp = sp.Poly(Qs, x)
q = [sp.cancel(Qp.coeff_monomial(x**k)) for k in range(0, NEED+1)]
for k in range(0, 7):
    assert sp.simplify(sp.diff(q[k], th)) == 0
log("Q series OK (q[0..6] theta-free: th enters 1/t only at x^7)")

f = [sp.Integer(1)]
for n in range(1, 7):
    acc = sp.Integer(0)
    for k in range(1, min(n, 6)+1):
        acc += k * Lc[k] * f[n-k]
    f.append(sp.cancel(acc/n))
eL = [(E-1)] + [E*fm for fm in f[1:]]   # eL[0..6]

# published closed forms alpha..zeta (K8118) — asserted below, then theta solved
AL = 2*(E-1)
TA = (-6*E**2 + 15*E - 8)/(2*(E-1))
GA = E*(-4*E**3 + 12*E**2 - 19*E + 5)/(48*(E-1)**3)
DE = E*(-278*E**3 - 24*E**5 - 167*E + 27 + 334*E**2 + 120*E**4)/(
    192*(-5*E**4 - 10*E**2 - 1 + 5*E + E**5 + 10*E**3))
EP = E*(-196408*E**5 - 8848*E**7 - 389773*E**3 - 66615*E + 6961 + 230747*E**2
        + 360200*E**4 + 61936*E**6)/(
    46080*(-7*E**6 - 35*E**4 - 21*E**2 - 1 + 7*E + 35*E**3 + E**7 + 21*E**5))
ZE = E*(-2035936*E**7 - 7630290*E**5 - 55584*E**9 - 4741637*E**3 - 284261*E
        + 13069 + 1676925*E**2 + 7648098*E**4 + 500256*E**8 + 4914400*E**6)/(
    184320*(-84*E**6 - 9*E**8 - 126*E**4 - 36*E**2 - 1 + 9*E + 84*E**3
            + E**9 + 126*E**5 + 36*E**7))
subs6 = {al: AL, ta: TA, ga: GA, de: DE, ep: EP, ze: ZE}

# gc[k] = [x^k](Q*eLm1 - x(t-1)); regression gc[0..5] then theta from gc[6]
tcoeff = [al, ta-1, ga, de, ep, ze, th]
gc = []
for k in range(0, 7):
    acc = sp.Integer(0)
    for n in range(0, k+1):
        acc += q[n] * eL[k-n]
    gc.append(sp.expand(acc - tcoeff[k]))

log("\nregression: gc[0..5] at published closed forms (must vanish):")
for k in range(0, 6):
    val = sp.N(gc[k].subs(subs6), 25)
    assert abs(val) < 1e-18, f"gc[{k}] = {val} FAIL"
    log(f"  gc[{k}] = {val} OK")

# theta: gc[6] = A + B*th
g6 = gc[6]
assert sp.simplify(sp.diff(sp.diff(g6, th), th)) == 0
A = sp.cancel(sp.expand(g6).subs(th, 0))
B = sp.cancel(sp.diff(g6, th))
log(f"\nB (d g_5 / d theta, symbolic) = {B}")
log(f"B at closed forms = {sp.N(B.subs(subs6), 25)}  (structural identity: -1)")
Bs = sp.cancel(sp.simplify(B.subs(subs6)))
assert sp.simplify(Bs + 1) == 0, "B != -1"
log("B == -1 exactly OK")
theta = sp.cancel(sp.simplify(-(A/B).subs(subs6)))
log("\nTHETA closed form:")
log(sp.sstr(theta))
log("\nTHETA numeric = " + str(sp.N(theta, 45)))

# published theta (transcribed independently in verify_bt.py X12) must match
TH_PUB = (-2465087504*E**10 - 14564858268*E**8 - 44899136*E**12 - 18072925859*E**6
          - 3722150894*E**4 - 23754167*E + 72490141*E**2 + 507017074*E**3
          + 10758364321*E**5 + 19692333108*E**7 + 493890496*E**11 + 7367675568*E**9)/(
    -15328051200*E**8 - 1021870080*E**10 - 42918543360*E**6 - 30656102400*E**4
    - 5109350400*E**2 - 92897280 + 1021870080*E + 15328051200*E**3
    + 92897280*E**11 + 42918543360*E**5 + 30656102400*E**7 + 5109350400*E**9)
assert sp.simplify(theta - TH_PUB) == 0, "theta != published form"
log("\ntheta == published closed form (verify_bt X12 transcription) OK")

# g_5 must vanish at the full closed forms including theta
val = sp.N(gc[6].subs({**subs6, th: theta}), 30)
assert abs(val) < 1e-20
log(f"g_5 at closed forms = {val} OK")
log(f"\nALL OK ({time.time()-T0:.0f}s)")

if "--lcheck" in sys.argv:
    # L(d,t) = log[C((d-1)t, t)/C((d-1)(t-1), t)] evaluated on REAL t via
    # loggamma (the integer-sum form Σ_{m=A0}^{Bm} log(1+(d-1)/m) is only
    # valid at integer t; at the real model-t the analytic continuation is
    #   L = logΓ(N+1) - logΓ(N-t+1) - logΓ(n+1) + logΓ(n-t+1),
    # N=(d-1)t, n=(d-1)(t-1).  dL/dt = O(d^-2), but rounding t to an
    # integer still injects ~1e-9 error, far above the d^-7 target, so the
    # real-t gamma form is mandatory.
    import mpmath as mp
    mp.mp.dps = 50
    log("\nL-model check (mpmath, real-t gamma form):")
    log("x^5 model (t through zeta, L through Lc[5]) mismatch ~ O(d^-6),")
    log("x^6 model (t through theta, L through Lc[6]) mismatch ~ O(d^-7)")
    def mm(expr):
        return mp.mpf(str(sp.N(expr, 45)))
    alv, tav, gav, dev = mm(AL), mm(TA), mm(GA), mm(DE)
    epv, zev, thv = mm(EP), mm(ZE), mm(theta)
    Lc_num = [mm(Lc[k].subs(subs6)) for k in range(1, 7)]  # Lc[6] th-free
    log(f"  Lc[6] (series) = {float(Lc_num[5]):.6f}  "
        f"(the x^6 mismatch constant below must equal it)")

    def L_gamma(d, t):
        N = (d-1)*t; n = (d-1)*(t-1)
        return (mp.loggamma(N+1) - mp.loggamma(N-t+1)
                - mp.loggamma(n+1) + mp.loggamma(n-t+1))

    for dval in [2000, 5000, 20000]:
        dd = mp.mpf(dval)
        xval = 1/dd
        t6 = alv*dd + tav + gav*xval + dev*xval**2 + epv*xval**3 + zev*xval**4
        t7 = t6 + thv*xval**5
        L_ex6 = L_gamma(dd, t6)   # exact L at the 6-term model t
        L_ex7 = L_gamma(dd, t7)   # exact L at the 7-term model t
        L_m5 = 1 + sum(Lc_num[k-1]*xval**k for k in range(1, 6))
        L_m6 = 1 + sum(Lc_num[k-1]*xval**k for k in range(1, 7))
        log(f"  d={dval}: (L_ex6-L_m5)*d^6 = {float((L_ex6-L_m5)*dd**6):+.4f}, "
            f"(L_ex7-L_m6)*d^7 = {float((L_ex7-L_m6)*dd**7):+.4f}")
