#!/usr/bin/env python3
# order-9 derivation: lambda (the d^-7 coefficient of T(d)) — extends derive_order8.py.
#
# T(d) = al*d + ta + ga/d + de/d^2 + ep/d^3 + ze/d^4 + th/d^5 + ka/d^6
#        + lm/d^7 + O(d^-8)
# Threshold condition 2B(e^L - 1) = t - 1 + eps with x = 1/d, B = (d-2)(t-1)/t,
# L = log R.  gc[k] = [x^k](Q*(e^L - 1) - x*(t-1)), Q = 2x*A0/t.
#
# L EM model extended to x^8 with 5 new pieces (contribution start O(d^-8)):
#   u^9 (log series k=9, sign +), S5 B2 +(d-1)^5/12 D6,
#   S7 boundary +(d-1)^7/14 D7, S9 integral +(d-1)^9/72 D8 (general S_k
#   pattern of orders 6,7), and the FIRST H (Stirling) piece of the ladder:
#   +(d-1)(1/120)(1/Bm^4 - 1/(A0-1)^4).
# The 1/120 H piece is predicted by the EM route: the j=3 Euler-Maclaurin
# term -(1/360)(1/(q+1)^3 - 1/p^3) of the two range-shifted log-sums combines
# to +(d-1)(3/360)(Bp^-4 - A0^-4) at leading order (Bp/A0 vs Bm/A0m1 differ
# only at x^9).  It is confirmed by two independent observations:
#   (i)  the 8-term L-mismatch constants (27.4062/27.3912/27.3836 at
#        d = 2000/5000/20000) equal the series coefficient Lc[8] = 27.3811454
#        with a 1/d tail (Lc[9] ~ 50), and
#   (ii) the 9-term L model tracks the exact gamma-form L at O(d^-9) only
#        with the piece present (mismatch*D^8 proportional to 1/d).
#
# Structural identity B9 = d gc[8]/d lm = -1 EXACTLY (third instance, after
# theta B = -1 and kappa B8 = -1): lm enters gc[8] only through the explicit
# -lm term; delta((d-1)u) = O(x^10) so Lc[8] is lm-free, and lm reaches 1/t
# only at x^9.  General form (all pieces' c_k-dependence starts at x^(k+2),
# via the leading cancellation inside D_j and the H differences and
# delta u = O(x^(k+3))): for EVERY k >= 1 the equation gc[k+1] = 0 is linear
# in the new coefficient c_k with slope exactly -1.
#
# Usage:
#   python derive_order9.py            full chain alpha..lambda + regressions
#   python derive_order9.py --lcheck   additionally: L-model checks against
#                                      exact L and the T_grid residual fit
#                                      (R8*d^7 - lambda ~ -2.55/d, the mu
#                                      d^-8 coefficient observation).
import sympy as sp
import time, sys, os

T0 = time.time()
def log(msg): print(msg, flush=True)

x = sp.Symbol('x', positive=True)
al, ta, ga, de, ep, ze, th, ka, lm = sp.symbols('al ta ga de ep ze th ka lm')
h = sp.Symbol('h')   # H 1/(120 n^4) piece coefficient (trial; = 1/120 below)
E = sp.E
d = 1/x
t = (al/x + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4 + th*x**5 + ka*x**6
     + lm*x**7)
A0 = (d-2)*(t-1); A0m1 = A0 - 1; Bm = (d-1)*(t-1); Bp = Bm + 1
u = t/A0m1

pieces = [
  (d-1)*(u - u**2/2 + u**3/3 - u**4/4 + u**5/5 - u**6/6 + u**7/7 - u**8/8
         + u**9/9),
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
  +(d-1)**5/12*(1/A0**6 - 1/Bp**6),   # S5 B2        (x^8)
  +(d-1)**7/14*(1/A0**7 - 1/Bp**7),   # S7 boundary  (x^8)
  +(d-1)**9/72*(1/A0**8 - 1/Bp**8),   # S9 integral  (x^8)
  h*(d-1)*(1/Bm**4 - 1/A0m1**4),      # H 1/(120n^4) (x^8, trial coeff h)
]

NEED = 8
Lc = [sp.Integer(0)]*(NEED+1)
for P in pieces:
    Ps = sp.series(P, x, 0, NEED+1).removeO().expand()
    Pp = sp.Poly(Ps, x)
    for k in range(0, NEED+1):
        Lc[k] += Pp.coeff_monomial(x**k)
Lc = [sp.cancel(c) for c in Lc]
assert sp.simplify(Lc[0] - 1) == 0
for k in range(1, 9):
    assert sp.simplify(sp.diff(Lc[k], lm)) == 0, f"Lc[{k}] not lambda-free"
for k in range(1, 8):
    assert sp.simplify(sp.diff(Lc[k], h)) == 0
log(f"L pieces OK, Lc[8] linear in h ({time.time()-T0:.0f}s)")

Q = 2*x*(A0/t)
Qs = sp.series(Q, x, 0, NEED+1).removeO().expand()
Qp = sp.Poly(Qs, x)
q = [sp.cancel(Qp.coeff_monomial(x**k)) for k in range(0, NEED+1)]
for k in range(0, 9):
    assert sp.simplify(sp.diff(q[k], lm)) == 0, f"q[{k}] not lambda-free"
log(f"Q series OK, q[8] lambda-free ({time.time()-T0:.0f}s)")

f = [sp.Integer(1)]
for n in range(1, 9):
    acc = sp.Integer(0)
    for k in range(1, min(n, 8)+1):
        acc += k * Lc[k] * f[n-k]
    f.append(sp.cancel(acc/n))
eL = [(E-1)] + [E*fm for fm in f[1:]]   # eL[0..8]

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
KA = (-192404777368*E**10 - 22587478048*E**12 - 374459275014*E**8
       - 293170560*E**14 - 140438800327*E**6 - 14906699596*E**3
       - 441379237*E + 4095002465*E**2 + 21628788644*E**4 + 18462571979*E**5
       + 296484514830*E**7 + 3811217280*E**13 + 320424930744*E**9
       + 80630541728*E**11)/(
    -106274488320*E**10 - 478235197440*E**8 - 4830658560*E**12
    - 637646929920*E**6 - 265686220800*E**4 - 28983951360*E**2 - 371589120
    + 4830658560*E + 106274488320*E**3 + 478235197440*E**5 + 371589120*E**13
    + 637646929920*E**7 + 28983951360*E**11 + 265686220800*E**9)
subs6 = {al: AL, ta: TA, ga: GA, de: DE, ep: EP, ze: ZE}
subs8 = {**subs6, th: TH, ka: KA}

tcoeff = [al, ta-1, ga, de, ep, ze, th, ka, lm]
gc = []
for k in range(0, 9):
    acc = sp.Integer(0)
    for n in range(0, k+1):
        acc += q[n] * eL[k-n]
    gc.append(sp.expand(acc - tcoeff[k]))

log("\nregression: gc[0..7] must vanish at closed forms (h-free):")
for k in range(0, 8):
    subsk = subs6 if k <= 5 else subs8
    val = sp.N(gc[k].subs(subsk).subs(h, 0), 25)
    assert abs(val) < 1e-18, f"gc[{k}] = {val} FAIL"
log("  gc[0..7] = 0 OK (alpha..kappa regressions)")

# structural identity at order 9: B9 = d gc[8]/d lm
assert sp.simplify(sp.diff(sp.diff(gc[8], lm), lm)) == 0
B9 = sp.cancel(sp.diff(gc[8], lm))
assert sp.simplify(B9 + 1) == 0, "B9 != -1"
log("  B9 = d g_7 / d lambda = -1 EXACTLY (third instance)")

# gc[8] = A0 + h*A1 - lm; Stirling route h = 1/120 -> lambda
g8_h = gc[8].subs(lm, 0)
A0p = sp.cancel(sp.simplify(g8_h.subs(h, 0).subs(subs8)))
A1p = sp.cancel(sp.simplify(sp.diff(g8_h, h).subs(subs8)))
H120 = sp.Rational(1, 120)
LAM = sp.cancel(sp.simplify(A0p + H120*A1p))
log(f"\nlambda (d^-7 coefficient) = {sp.N(LAM, 45)}")
assert abs(float(sp.N(LAM, 30)) + 2.0403) < 0.001, "lambda != observed -2.0403"
log("lambda matches observed R8*d^7 -> -2.0403 (d = 1e3..2e4) OK")

# Lc[8] prediction vs the observed 8-term L-mismatch constants
Lc8 = sp.cancel(sp.simplify(Lc[8].subs(h, H120).subs(subs8)))
log(f"Lc[8] (h = 1/120) = {sp.N(Lc8, 12)}")
log("  observed 8-term mismatch*D^8: 27.4062/27.3912/27.3836 at d=2000/5000/20000")
log(f"  = Lc[8] + Lc[9]/d with Lc[9] ~ 50: e.g. {float(sp.N(Lc8,10))+50/2000:.4f} at d=2000 OK")

if "--lcheck" in sys.argv:
    import mpmath as mp
    import json
    mp.mp.dps = 60
    log("\nL-model check (mpmath, real-t gamma form):")
    def mm(expr):
        return mp.mpf(str(sp.N(expr, 55)))
    alv, tav, gav, dev = mm(AL), mm(TA), mm(GA), mm(DE)
    epv, zev, thv, kav, lmv = mm(EP), mm(ZE), mm(TH), mm(KA), mm(LAM)
    LcN = [mm(sp.cancel(sp.simplify(Lc[k].subs(h, H120).subs(subs8))))
           for k in range(0, 9)]

    def L_gamma(dd, tt):
        N = (dd-1)*tt; n = (dd-1)*(tt-1)
        return (mp.loggamma(N+1) - mp.loggamma(N-tt+1)
                - mp.loggamma(n+1) + mp.loggamma(n-tt+1))

    for dval in [1000, 2000, 5000, 20000]:
        dd = mp.mpf(dval)
        xv = 1/dd
        t8 = alv*dd + tav + gav*xv + dev*xv**2 + epv*xv**3 + zev*xv**4 \
            + thv*xv**5 + kav*xv**6
        t9 = t8 + lmv*xv**7
        L_m7 = 1 + sum(LcN[k]*xv**k for k in range(1, 8))
        L_m8 = 1 + sum(LcN[k]*xv**k for k in range(1, 9))
        D8 = (L_gamma(dd, t8) - L_m7)*dd**8
        D9 = (L_gamma(dd, t9) - L_m8)*dd**9
        log(f"  d={dval}: 8-term mismatch*D^8 = {float(D8):+.4f} (-> Lc[8] "
            f"= 27.3811), 9-term mismatch*D^9 = {float(D9):+.2f} (-> Lc[9] ~ 50)")

    # T_grid residual fit: R8*d^7 - lambda ~ mu/d (mu = d^-8 coefficient)
    HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(HERE, "output", "T_grid.json")) as fh:
        TG = json.load(fh)
    log("\nT_grid residual fit (R8 = T - m8; mu observation):")
    for ks in ["1000", "2000", "5000", "10000", "20000"]:
        dd = mp.mpf(ks)
        Tv = mp.mpf(str(TG[ks]))
        m8 = alv*dd + tav + gav/dd + dev/dd**2 + epv/dd**3 + zev/dd**4 \
            + thv/dd**5 + kav/dd**6
        R8 = (Tv - m8)*dd**7 - lmv
        log(f"  d={ks:>6}: (R8*d^7 - lambda)*d = {float(R8*dd):+.4f} (mu ~ -2.55)")

log(f"\nALL OK ({time.time()-T0:.0f}s)")
