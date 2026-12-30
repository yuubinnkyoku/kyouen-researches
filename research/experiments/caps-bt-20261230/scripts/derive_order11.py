#!/usr/bin/env python3
# order-11 derivation: nu (the d^-9 coefficient of T(d)) — extends derive_order10.py.
#
# T(d) = al*d + ta + ga/d + de/d^2 + ep/d^3 + ze/d^4 + th/d^5 + ka/d^6
#        + lm/d^7 + mu/d^8 + nu/d^9 + O(d^-10)
# Threshold condition 2B(e^L - 1) = t - 1 + eps with x = 1/d, B = (d-2)(t-1)/t,
# L = log R.  gc[k] = [x^k](Q*(e^L - 1) - x*(t-1)), Q = 2x*A0/t.
#
# L EM model extended to x^10 with 5 new pieces (contribution start O(d^-10)):
#   u^11 (log series k=11, sign +), S7 B2 +(d-1)^7/12 D8,
#   S9 boundary +(d-1)^9/18 D9, S11 integral +(d-1)^11/110 D10
#   (pattern extensions of the three S_k families), and the THIRD H
#   (Stirling) sub-order: -(d-1)^3/36 D6 [j=3 m=2].
# The j=3 m=2 coefficient 1/36 is EM-predicted exactly (binomial (1+u)^-3
# third term 10/360), continuing the sub-order series 1/120, 1/60, 1/36
# established at x^8/x^9.
#
# THE x^10 LITMUS TEST (resolved: NO correction needed): the j=3 m=0 piece
# is written in Bm/(A0-1) form; if the true EM term were in Bp/A0 form, a
# correction +(d-1)/30*D5 would first appear at x^10. Trial channels:
#   none      -> Lc[10] = 92.50562, nu = -2.83896
#   two-sided -> Lc[10] = 92.50597, nu = -2.83707
#   one-sided -> Lc[10] = 92.50669, nu = -2.83316
# Observations: Lc[10] ~ 92.5056 + Lc[11]/d fits all four 10-term mismatch
# constants (92.68/92.59/92.54/92.51 at d = 1e3..2e4, Lc[11] ~ 174), and
# nu fits (R9*d^8 - mu)*d = -2.8412/-2.8401/-2.8395 at d = 1e3/2e3/5e3
# as nu + omega/d with omega ~ -2.26 (the d=2e3 point alone rules out both
# corrections at ~6 sigma of its noise floor). CONCLUSION: the Bm/(A0-1)
# form of the m=0 piece is exact; the m>=1 sub-orders are Bp/A0 form.
#
# Structural identity B11 = d gc[10]/d nu = -1 EXACTLY (fifth instance,
# after theta/kappa/lambda/mu), as predicted by the general form.
#
# Usage:
#   python derive_order11.py            full chain alpha..nu + regressions
#   python derive_order11.py --lcheck   additionally: L-model checks against
#                                      exact L and the T_grid residual fit
#                                      (R10*d^9 - nu ~ omega/d, the omega
#                                      d^-10 coefficient observation).
import sympy as sp
import time, sys, os
import sympy as sp
import time, sys, os

T0 = time.time()
def log(msg): print(msg, flush=True)

x = sp.Symbol('x', positive=True)
al, ta, ga, de, ep, ze, th, ka, lm, mu, nu = sp.symbols(
    'al ta ga de ep ze th ka lm mu nu')
E = sp.E
d = 1/x
t = (al/x + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4 + th*x**5 + ka*x**6
     + lm*x**7 + mu*x**8 + nu*x**9)
A0 = (d-2)*(t-1); A0m1 = A0 - 1; Bm = (d-1)*(t-1); Bp = Bm + 1
u = t/A0m1

pieces = [
  (d-1)*(u - u**2/2 + u**3/3 - u**4/4 + u**5/5 - u**6/6 + u**7/7 - u**8/8
         + u**9/9 - u**10/10 + u**11/11),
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
  +(d-1)**3/12*(1/A0**4 - 1/Bp**4),
  +(d-1)**5/10*(1/A0**5 - 1/Bp**5),
  +(d-1)**7/42*(1/A0**6 - 1/Bp**6),
  -(d-1)**4/12*(1/A0**5 - 1/Bp**5),
  -(d-1)**6/12*(1/A0**6 - 1/Bp**6),
  -(d-1)**8/56*(1/A0**7 - 1/Bp**7),
  +(d-1)**5/12*(1/A0**6 - 1/Bp**6),
  +(d-1)**7/14*(1/A0**7 - 1/Bp**7),
  +(d-1)**9/72*(1/A0**8 - 1/Bp**8),
  sp.Rational(1,120)*(d-1)*(1/Bm**4 - 1/A0m1**4),
  -(d-1)**6/12*(1/A0**7 - 1/Bp**7),   # S6 B2        (x^9)
  -(d-1)**8/16*(1/A0**8 - 1/Bp**8),   # S8 boundary  (x^9)
  -(d-1)**10/90*(1/A0**9 - 1/Bp**9),  # S10 integral (x^9)
  sp.Rational(1,60)*(d-1)**2*(1/A0**5 - 1/Bp**5),  # j=3 m=1 (x^9)
  +(d-1)**7/12*(1/A0**8 - 1/Bp**8),   # S7 B2        (x^10)
  +(d-1)**9/18*(1/A0**9 - 1/Bp**9),   # S9 boundary  (x^10)
  +(d-1)**11/110*(1/A0**10 - 1/Bp**10),  # S11 integral (x^10)
  -(d-1)**3/36*(1/A0**6 - 1/Bp**6),  # j=3 m=2      (x^10)
]

NEED = 10
Lc = [sp.Integer(0)]*(NEED+1)
for P in pieces:
    Ps = sp.series(P, x, 0, NEED+1).removeO().expand()
    Pp = sp.Poly(Ps, x)
    for k in range(0, NEED+1):
        Lc[k] += Pp.coeff_monomial(x**k)
Lc = [sp.cancel(c) for c in Lc]
assert sp.simplify(Lc[0] - 1) == 0
for k in range(1, 11):
    assert sp.simplify(sp.diff(Lc[k], nu)) == 0, f"Lc[{k}] not nu-free"
log(f"L pieces OK, Lc[0..10] nu-free ({time.time()-T0:.0f}s)")

Q = 2*x*(A0/t)
Qs = sp.series(Q, x, 0, NEED+1).removeO().expand()
Qp = sp.Poly(Qs, x)
q = [sp.cancel(Qp.coeff_monomial(x**k)) for k in range(0, NEED+1)]
for k in range(0, 11):
    assert sp.simplify(sp.diff(q[k], nu)) == 0, f"q[{k}] not nu-free"
log(f"Q series OK ({time.time()-T0:.0f}s)")

f = [sp.Integer(1)]
for n in range(1, 11):
    acc = sp.Integer(0)
    for k in range(1, min(n, 10)+1):
        acc += k * Lc[k] * f[n-k]
    f.append(sp.cancel(acc/n))
eL = [(E-1)] + [E*fm for fm in f[1:]]   # eL[0..10]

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
LM = (-279718579851744*E**12 - 24069114534400*E**14 - 761255921351280*E**10
      - 233512806656*E**16 - 365473064677873*E**8 - 55864891424993*E**7
      - 256906710755685*E**5 - 42434978210787*E**3 - 628979079751*E
      + 7760302317097*E**2 + 133351694107565*E**4 + 280161692211627*E**6
      + 712666463103120*E**9 + 3502692099840*E**15 + 549045787470880*E**11
      + 100094786250240*E**13)/(
    -81155063808000*E**12 - 535623421132800*E**10 - 1147764473856000*E**8
    - 2675441664000*E**14 - 892705701888000*E**6 - 243465191424000*E**4
    - 18728091648000*E**2 - 178362777600 + 2675441664000*E
    + 81155063808000*E**3 + 535623421132800*E**5 + 178362777600*E**15
    + 1147764473856000*E**7 + 892705701888000*E**9 + 18728091648000*E**13
    + 243465191424000*E**11)
subs6 = {al: AL, ta: TA, ga: GA, de: DE, ep: EP, ze: ZE}
subs8 = {**subs6, th: TH, ka: KA}
subs9 = {**subs8, lm: LM}

tcoeff = [al, ta-1, ga, de, ep, ze, th, ka, lm, mu, nu]
gc = []
for k in range(0, 11):
    acc = sp.Integer(0)
    for n in range(0, k+1):
        acc += q[n] * eL[k-n]
    gc.append(sp.expand(acc - tcoeff[k]))

log("\nregression gc[0..8] (mu-free part) + gc[9] check:")
for k in range(0, 9):
    subsk = subs6 if k <= 5 else (subs8 if k <= 7 else subs9)
    val = sp.N(gc[k].subs(subsk), 25)
    assert abs(val) < 1e-18, f"gc[{k}] = {val} FAIL"
log("  gc[0..8] = 0 OK")

MU = sp.cancel(sp.simplify(gc[9].subs(mu, 0).subs(subs9)))
log(f"  mu rebuilt = {sp.N(MU, 20)} ({time.time()-T0:.0f}s)")
assert abs(float(sp.N(MU, 25)) + 2.55004063345470054648) < 1e-15

# B11 = d gc[10]/d nu
assert sp.simplify(sp.diff(sp.diff(gc[10], nu), nu)) == 0
B11 = sp.cancel(sp.diff(gc[10], nu))
assert sp.simplify(B11 + 1) == 0, "B11 != -1"
log("  B11 = d g_9 / d nu = -1 EXACTLY (fifth instance)")

# nu at h6 = 0
NU0 = sp.cancel(sp.simplify(gc[10].subs(nu, 0).subs(subs9).subs(mu, MU)))
Lc10_0 = sp.cancel(sp.simplify(Lc[10].subs(subs9).subs(mu, MU)))
log(f"\nbaseline (no correction): Lc[10] = {sp.N(Lc10_0, 16)}")
log(f"                            nu     = {sp.N(NU0, 16)}")
log(f"  observations: Lc[10] ~ 92.50 +- 0.02, nu ~ -2.840 +- 0.005")

# summary at the fixed baseline
log(f"\nLc[10] = {sp.N(Lc10_0, 16)} (observed 10-term mismatch constants "
    f"92.68/92.59/92.54/92.51 = Lc[10] + Lc[11]/d, Lc[11] ~ 174)")
log(f"nu = {sp.N(NU0, 45)}")
log(f"  observed (R9*d^8 - mu)*d: -2.8412/-2.8401/-2.8395 at d=1e3/2e3/5e3")
log(f"  = nu + omega/d with omega ~ -2.26")

if "--lcheck" in sys.argv:
    import mpmath as mp
    import json
    mp.mp.dps = 60
    log("\nL-model check (mpmath, real-t gamma form):")
    def mm(expr):
        return mp.mpf(str(sp.N(expr, 55)))
    alv, tav, gav, dev = mm(AL), mm(TA), mm(GA), mm(DE)
    epv, zev, thv, kav, lmv = mm(EP), mm(ZE), mm(TH), mm(KA), mm(LM)
    muv, nuv = mm(MU), mm(NU0)
    LcN = [mm(sp.cancel(sp.simplify(Lc[k].subs(subs9).subs(mu, MU))))
           for k in range(0, 11)]

    def L_gamma(dd, tt):
        N = (dd-1)*tt; n = (dd-1)*(tt-1)
        return (mp.loggamma(N+1) - mp.loggamma(N-tt+1)
                - mp.loggamma(n+1) + mp.loggamma(n-tt+1))

    for dval in [1000, 2000, 5000, 20000]:
        dd = mp.mpf(dval)
        xv = 1/dd
        t10 = alv*dd + tav + gav*xv + dev*xv**2 + epv*xv**3 + zev*xv**4 \
            + thv*xv**5 + kav*xv**6 + lmv*xv**7 + muv*xv**8
        t11 = t10 + nuv*xv**9
        L_m10 = 1 + sum(LcN[k]*xv**k for k in range(1, 10))
        L_m11 = 1 + sum(LcN[k]*xv**k for k in range(1, 11))
        D10 = (L_gamma(dd, t10) - L_m10)*dd**10
        D11 = (L_gamma(dd, t11) - L_m11)*dd**11
        log(f"  d={dval}: 10-term mismatch*D^10 = {float(D10):+.4f} (-> Lc[10] "
            f"= 92.5056), 11-term mismatch*D^11 = {float(D11):+.2f} "
            f"(-> Lc[11] ~ 174)")

    # T_grid residual fit: R10*d^9 - nu ~ omega/d (omega = d^-10 coeff)
    HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(HERE, "output", "T_grid.json")) as fh:
        TG = json.load(fh)
    log("\nT_grid residual fit (R10 = T - m10; omega observation):")
    for ks in ["1000", "2000", "5000"]:
        dd = mp.mpf(ks)
        Tv = mp.mpf(str(TG[ks]))
        m10 = alv*dd + tav + gav/dd + dev/dd**2 + epv/dd**3 + zev/dd**4 \
            + thv/dd**5 + kav/dd**6 + lmv/dd**7 + muv/dd**8
        R10 = (Tv - m10)*dd**9 - nuv
        log(f"  d={ks:>6}: (R10*d^9 - nu)*d = {float(R10*dd):+.4f} "
            f"(omega ~ -2.26; d=5e3 noise ~0.001)")

log(f"\nALL OK ({time.time()-T0:.0f}s)")
