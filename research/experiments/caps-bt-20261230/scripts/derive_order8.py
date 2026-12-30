#!/usr/bin/env python3
# order-8 audit: kappa (the d^-6 coefficient of T(d)) — extends derive_order7.py.
#
# T(d) = al*d + ta + ga/d + de/d^2 + ep/d^3 + ze/d^4 + th/d^5 + ka/d^6 + O(d^-7)
# Threshold condition 2B(e^L - 1) = t - 1 + eps with x = 1/d, B = (d-2)(t-1)/t,
# L = log R.  gc[k] = [x^k](Q*(e^L - 1) - x*(t-1)), Q = 2x*A0/t.
#
# L EM model extended to x^7 with 4 new pieces (contribution start O(d^-7)):
#   u^8 (log series k=8, sign -), S4 B2 term -(d-1)^4/12 D5,
#   S6 boundary -(d-1)^6/12 D6, S8 integral -(d-1)^8/56 D7,
# with the general piece pattern (validated at orders 6,7):
#   S_k integral:  (-1)^(k+1) (d-1)^k/(k(k-1)) D_{k-1}
#   S_k boundary:  (-1)^(k+1) (d-1)^k/(2k)     D_k
#   S_k B2 term:   (-1)^(k+1) (d-1)^k/12       D_{k+1}
#   D_j = 1/A0^j - 1/(Bm+1)^j,  u = t/(A0-1).
# Pieces NOT needed at x^7 (leading order): S2 B4 x^9, S3 B4 x^10, S5 B2 x^8,
# S7 boundary x^8, S9 integral x^8, H 1/(120n^4) x^8, u^9 x^8, S6 B2 x^9.
#
# Structural identity B8 = d gc[7]/d ka = -1 EXACTLY (same mechanism as theta):
# ka enters gc[7] only through the explicit -ka term (x(t-1) x^7 coefficient);
# delta((d-1)u) = O(x^8) so Lc[7] is ka-free, and ka reaches 1/t only at x^8.
#
# Usage:
#   python derive_order8.py            full chain alpha..kappa + regressions
#   python derive_order8.py --lcheck   additionally check the L series model
#                                      against exact L (real-t loggamma):
#                                      7-term mismatch -> Lc[7] (obs 15.10),
#                                      8-term mismatch O(d^-8).
import sympy as sp
import time, sys

T0 = time.time()
def log(msg): print(msg, flush=True)

x = sp.Symbol('x', positive=True)
al, ta, ga, de, ep, ze, th, ka = sp.symbols('al ta ga de ep ze th ka')
E = sp.E
d = 1/x
t = al/x + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4 + th*x**5 + ka*x**6
A0 = (d-2)*(t-1); A0m1 = A0 - 1; Bm = (d-1)*(t-1); Bp = Bm + 1
u = t/A0m1

pieces = [
  (d-1)*(u - u**2/2 + u**3/3 - u**4/4 + u**5/5 - u**6/6 + u**7/7 - u**8/8),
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
  -(d-1)**4/12*(1/A0**5 - 1/Bp**5),   # S4 B2        (x^7)
  -(d-1)**6/12*(1/A0**6 - 1/Bp**6),   # S6 boundary  (x^7)
  -(d-1)**8/56*(1/A0**7 - 1/Bp**7),   # S8 integral  (x^7)
]

NEED = 7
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
    assert sp.simplify(sp.diff(Lc[k], ka)) == 0
assert sp.simplify(sp.diff(Lc[7], ka)) == 0
log("L pieces OK (Lc[1..6] theta- and kappa-free; Lc[7] kappa-free)")
log(f"  ({time.time()-T0:.0f}s)")

Q = 2*x*(A0/t)
Qs = sp.series(Q, x, 0, NEED+1).removeO().expand()
Qp = sp.Poly(Qs, x)
q = [sp.cancel(Qp.coeff_monomial(x**k)) for k in range(0, NEED+1)]
for k in range(0, 7):
    assert sp.simplify(sp.diff(q[k], th)) == 0
    assert sp.simplify(sp.diff(q[k], ka)) == 0
assert sp.simplify(sp.diff(q[7], ka)) == 0
log("Q series OK (q[0..6] theta- and kappa-free; q[7] kappa-free)")
log(f"  ({time.time()-T0:.0f}s)")

f = [sp.Integer(1)]
for n in range(1, 8):
    acc = sp.Integer(0)
    for k in range(1, min(n, 7)+1):
        acc += k * Lc[k] * f[n-k]
    f.append(sp.cancel(acc/n))
eL = [(E-1)] + [E*fm for fm in f[1:]]   # eL[0..7]

# published closed forms alpha..zeta (K8118), theta (addendum3)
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
TH = (-2465087504*E**10 - 14564858268*E**8 - 44899136*E**12 - 18072925859*E**6
       - 3722150894*E**4 - 23754167*E + 72490141*E**2 + 507017074*E**3
       + 10758364321*E**5 + 19692333108*E**7 + 493890496*E**11 + 7367675568*E**9)/(
    -15328051200*E**8 - 1021870080*E**10 - 42918543360*E**6 - 30656102400*E**4
    - 5109350400*E**2 - 92897280 + 1021870080*E + 15328051200*E**3
    + 92897280*E**11 + 42918543360*E**5 + 30656102400*E**7 + 5109350400*E**9)
subs6 = {al: AL, ta: TA, ga: GA, de: DE, ep: EP, ze: ZE}
subs7 = {**subs6, th: TH}

# gc[k] = [x^k](Q*eLm1 - x(t-1))
tcoeff = [al, ta-1, ga, de, ep, ze, th, ka]
gc = []
for k in range(0, 8):
    acc = sp.Integer(0)
    for n in range(0, k+1):
        acc += q[n] * eL[k-n]
    gc.append(sp.expand(acc - tcoeff[k]))

log("\nregression: gc[0..5] at published closed forms (must vanish):")
for k in range(0, 6):
    val = sp.N(gc[k].subs(subs6), 25)
    assert abs(val) < 1e-18, f"gc[{k}] = {val} FAIL"
    log(f"  gc[{k}] = {val} OK")
log("regression: gc[6] at closed forms incl. published theta (must vanish):")
val = sp.N(gc[6].subs(subs7), 25)
assert abs(val) < 1e-18, f"gc[6] = {val} FAIL"
log(f"  gc[6] = {val} OK")
log(f"  ({time.time()-T0:.0f}s)")

# kappa: gc[7] = A - ka, B8 = dgc[7]/dka = -1 exactly
g7 = gc[7]
assert sp.simplify(sp.diff(sp.diff(g7, ka), ka)) == 0
B8 = sp.cancel(sp.diff(g7, ka))
log(f"\nB8 (d g_6 / d kappa, symbolic) = {B8}")
assert sp.simplify(B8 + 1) == 0, "B8 != -1"
log("B8 == -1 exactly OK (structural identity, same mechanism as theta)")
kappa = sp.cancel(sp.simplify(g7.subs(ka, 0).subs(subs7)))
log("\nKAPPA closed form:")
log(sp.sstr(kappa))
log("\nKAPPA numeric = " + str(sp.N(kappa, 45)))
knum = sp.N(kappa, 30)
assert abs(knum + 1.5524) < 0.001, "kappa != observed -1.5524"
log("kappa matches observed R7*d^6 -> -1.5524 (d <= 1e5) OK")
log(f"\nALL OK ({time.time()-T0:.0f}s)")

# Lc[7] at closed forms must match the observed x^7 L-mismatch constant 15.10
Lc7_num = sp.N(Lc[7].subs(subs7), 30)
log(f"\nLc[7] at closed forms = {Lc7_num}")
assert abs(Lc7_num - 15.10) < 0.05, "Lc[7] != observed 15.10"
log("Lc[7] matches observed 7-term L-mismatch constant 15.10 OK")

if "--lcheck" in sys.argv:
    # exact L on real t via loggamma; series model with Lc[1..7].
    # 7-term model (t through theta): mismatch = Lc[7]/d^7 + O(d^-8)
    # 8-term model (t through kappa):  mismatch O(d^-8)
    import mpmath as mp
    mp.mp.dps = 50
    log("\nL-model check (mpmath, real-t gamma form):")
    def mm(expr):
        return mp.mpf(str(sp.N(expr, 45)))
    alv, tav, gav, dev = mm(AL), mm(TA), mm(GA), mm(DE)
    epv, zev, thv, kav = mm(EP), mm(ZE), mm(TH), mm(kappa)
    Lc_num = [mm(Lc[k].subs(subs7)) for k in range(1, 8)]  # Lc[7] th-dep

    def L_gamma(d, t):
        N = (d-1)*t; n = (d-1)*(t-1)
        return (mp.loggamma(N+1) - mp.loggamma(N-t+1)
                - mp.loggamma(n+1) + mp.loggamma(n-t+1))

    for dval in [2000, 5000, 20000]:
        dd = mp.mpf(dval)
        xval = 1/dd
        t7 = (alv*dd + tav + gav*xval + dev*xval**2 + epv*xval**3
              + zev*xval**4 + thv*xval**5)
        t8 = t7 + kav*xval**6
        L_ex7 = L_gamma(dd, t7)
        L_ex8 = L_gamma(dd, t8)
        L_m7 = 1 + sum(Lc_num[k-1]*xval**k for k in range(1, 8))
        L_m6 = 1 + sum(Lc_num[k-1]*xval**k for k in range(1, 7))
        log(f"  d={dval}: (L_ex7-L_m6)*d^7 = {float((L_ex7-L_m6)*dd**7):+.4f} "
            f"(-> Lc[7]), (L_ex8-L_m7)*d^8 = {float((L_ex8-L_m7)*dd**8):+.4f}")
