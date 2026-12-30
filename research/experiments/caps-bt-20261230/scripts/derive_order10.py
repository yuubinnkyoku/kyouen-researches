#!/usr/bin/env python3
# order-10 derivation: mu (the d^-8 coefficient of T(d)) — extends derive_order9.py.
#
# T(d) = al*d + ta + ga/d + de/d^2 + ep/d^3 + ze/d^4 + th/d^5 + ka/d^6
#        + lm/d^7 + mu/d^8 + O(d^-9)
# Threshold condition 2B(e^L - 1) = t - 1 + eps with x = 1/d, B = (d-2)(t-1)/t,
# L = log R.  gc[k] = [x^k](Q*(e^L - 1) - x*(t-1)), Q = 2x*A0/t.
#
# L EM model extended to x^9 with 5 new pieces (contribution start O(d^-9)):
#   u^10 (log series k=10, sign -), S6 B2 -(d-1)^6/12 D7,
#   S8 boundary -(d-1)^8/16 D8, S10 integral -(d-1)^10/90 D9
#   (pattern extensions of the families fixed at x^6..x^8), and the SECOND
#   H (Stirling) piece of the ladder:
#   +(1/60)(d-1)^2*(1/A0^5 - 1/Bp^5)   [T3 m=1].
# The T3 m=1 coefficient 1/60 is NOT a trial: the j=3 Euler-Maclaurin term
#   T3 = -(1/360)[(N+1)^-3 - (N-t+1)^-3 - (n+1)^-3 + (n-t+1)^-3]
# with N+1 = Bp+(d-1), n+1 = Bp (and A0 for the shifted pair) expands by the
# binomial (1+u)^-3 = 1 - 3u + 6u^2 - ... into sub-orders
#   T3 = (d-1)(1/120)(Bp^-4 - A0^-4) - (d-1)^2(1/60)(Bp^-5 - A0^-5)
#        + (d-1)^3(1/36)(Bp^-6 - A0^-6) - ...
# The first sub-order is the x^8 piece h=1/120 (established at order 9);
# the second is exactly the new x^9 piece with coefficient +1/60 (in
# 1/A0^5 - 1/Bp^5 orientation).  It is confirmed by two independent
# observations:
#   (i)  the 9-term L-mismatch constants converge to the series coefficient
#        Lc[9] = 50.1289446 with a 1/d tail (Lc[10] ~ 94.7), and
#   (ii) the 10-term T-model residual gives mu = -2.55004063, matching the
#        observed R9*d^8 tail (-2.5529/-2.5515/-2.5506/-2.5503 at
#        d = 1e3/2e3/5e3/1e4) as mu + nu/d with nu ~ -2.86.
# Note: without the piece (h4 = 0) mu = -2.55099 and Lc[9] = 50.12884,
# both ~1e-3 off the observations; with the EM-predicted 1/60 both match.
#
# Structural identity B10 = d gc[9]/d mu = -1 EXACTLY (fourth instance,
# after theta B = -1, kappa B8 = -1, lambda B9 = -1): mu enters gc[9] only
# through the explicit -mu term.  Also observed: the "S_k B2" family pieces
# (k = 2..6, coefficient +-1/12, sign (-1)^(k+1)) coincide with the binomial
# sub-orders m = k-1 of the j=1 EM term -(d-1)/12*sum_m (-1)^m (d-1)^m
# (Bp^-(m+2) - A0^-(m+2)); whether that is their provenance or a coincidence
# of the S_k EM structure is left open (the x^10 order will test it).
#
# Usage:
#   python derive_order10.py            full chain alpha..mu + regressions
#   python derive_order10.py --lcheck   additionally: L-model checks against
#                                      exact L and the T_grid residual fit
#                                      (R9*d^8 - mu ~ nu/d, the nu d^-9
#                                      coefficient observation).
import sympy as sp
import time, sys, os

T0 = time.time()
def log(msg): print(msg, flush=True)

x = sp.Symbol('x', positive=True)
al, ta, ga, de, ep, ze, th, ka, lm, mu = sp.symbols(
    'al ta ga de ep ze th ka lm mu')
E = sp.E
d = 1/x
t = (al/x + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4 + th*x**5 + ka*x**6
     + lm*x**7 + mu*x**8)
A0 = (d-2)*(t-1); A0m1 = A0 - 1; Bm = (d-1)*(t-1); Bp = Bm + 1
u = t/A0m1

pieces = [
  (d-1)*(u - u**2/2 + u**3/3 - u**4/4 + u**5/5 - u**6/6 + u**7/7 - u**8/8
         + u**9/9 - u**10/10),
  (d-1)*(sp.Rational(1,2)/Bm - sp.Rational(1,2)/A0m1),
  -(d-1)*(sp.Rational(1,12)/Bm**2 - sp.Rational(1,12)/A0m1**2),
  -(d-1)**2/2*(1/A0 - 1/Bp),
  -(d-1)**2/4*(1/A0**2 - 1/Bp**2),
  +(d-1)**3/6*(1/A0**2 - 1/Bp**2),
  +(d-1)**3/6*(1/A0**3 - 1/Bp**3),
  -(d-1)**4/12*(1/A0**3 - 1/Bp**3),
  +(d-1)**5/20*(1/A0**4 - 1/Bp**4),
  -(d-1)**2/12*(1/A0**3 - 1/Bp**3),   # S2 B2        (x^5)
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
  sp.Rational(1,120)*(d-1)*(1/Bm**4 - 1/A0m1**4),  # H j=3 m=0 (x^8)
  -(d-1)**6/12*(1/A0**7 - 1/Bp**7),   # S6 B2        (x^9)
  -(d-1)**8/16*(1/A0**8 - 1/Bp**8),   # S8 boundary  (x^9)
  -(d-1)**10/90*(1/A0**9 - 1/Bp**9),  # S10 integral (x^9)
  sp.Rational(1,60)*(d-1)**2*(1/A0**5 - 1/Bp**5),  # H j=3 m=1 (x^9)
]

NEED = 9
Lc = [sp.Integer(0)]*(NEED+1)
for P in pieces:
    Ps = sp.series(P, x, 0, NEED+1).removeO().expand()
    Pp = sp.Poly(Ps, x)
    for k in range(0, NEED+1):
        Lc[k] += Pp.coeff_monomial(x**k)
Lc = [sp.cancel(c) for c in Lc]
assert sp.simplify(Lc[0] - 1) == 0
for k in range(1, 10):
    assert sp.simplify(sp.diff(Lc[k], mu)) == 0, f"Lc[{k}] not mu-free"
log(f"L pieces OK, Lc[0..9] mu-free ({time.time()-T0:.0f}s)")

Q = 2*x*(A0/t)
Qs = sp.series(Q, x, 0, NEED+1).removeO().expand()
Qp = sp.Poly(Qs, x)
q = [sp.cancel(Qp.coeff_monomial(x**k)) for k in range(0, NEED+1)]
for k in range(0, 10):
    assert sp.simplify(sp.diff(q[k], mu)) == 0, f"q[{k}] not mu-free"
log(f"Q series OK, q[0..9] mu-free ({time.time()-T0:.0f}s)")

f = [sp.Integer(1)]
for n in range(1, 10):
    acc = sp.Integer(0)
    for k in range(1, min(n, 9)+1):
        acc += k * Lc[k] * f[n-k]
    f.append(sp.cancel(acc/n))
eL = [(E-1)] + [E*fm for fm in f[1:]]   # eL[0..9]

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

tcoeff = [al, ta-1, ga, de, ep, ze, th, ka, lm, mu]
gc = []
for k in range(0, 10):
    acc = sp.Integer(0)
    for n in range(0, k+1):
        acc += q[n] * eL[k-n]
    gc.append(sp.expand(acc - tcoeff[k]))

log("\nregression: gc[0..8] must vanish at closed forms (mu-free):")
for k in range(0, 9):
    subsk = subs6 if k <= 5 else (subs8 if k <= 7 else subs9)
    val = sp.N(gc[k].subs(subsk), 25)
    assert abs(val) < 1e-18, f"gc[{k}] = {val} FAIL"
log("  gc[0..8] = 0 OK (alpha..lambda regressions)")

# structural identity at order 10: B10 = d gc[9]/d mu
assert sp.simplify(sp.diff(sp.diff(gc[9], mu), mu)) == 0
B10 = sp.cancel(sp.diff(gc[9], mu))
assert sp.simplify(B10 + 1) == 0, "B10 != -1"
log("  B10 = d g_8 / d mu = -1 EXACTLY (fourth instance)")

# gc[9] = G8 - mu; mu = G8 at the closed forms
MU = sp.cancel(sp.simplify(gc[9].subs(mu, 0).subs(subs9)))
log(f"\nmu (d^-8 coefficient) = {sp.N(MU, 45)}")
assert abs(float(sp.N(MU, 30)) + 2.5500) < 0.0002, "mu != observed -2.5500"
log("mu matches observed R9*d^8 -> -2.5500 (d = 1e3..1e4) OK")

# Lc[9] prediction vs the observed 9-term L-mismatch constants
Lc9 = sp.cancel(sp.simplify(Lc[9].subs(subs9)))
log(f"\nLc[9] = {sp.N(Lc9, 12)}")
log("  observed 9-term mismatch*D^9 -> 50.13 (1/d tail Lc[10] ~ 94.7)")

if "--lcheck" in sys.argv:
    import mpmath as mp
    import json
    mp.mp.dps = 60
    log("\nL-model check (mpmath, real-t gamma form):")
    def mm(expr):
        return mp.mpf(str(sp.N(expr, 55)))
    alv, tav, gav, dev = mm(AL), mm(TA), mm(GA), mm(DE)
    epv, zev, thv, kav, lmv, muv = (mm(EP), mm(ZE), mm(TH), mm(KA),
                                    mm(LM), mm(MU))
    LcN = [mm(sp.cancel(sp.simplify(Lc[k].subs(subs9)))) for k in range(0, 10)]

    def L_gamma(dd, tt):
        N = (dd-1)*tt; n = (dd-1)*(tt-1)
        return (mp.loggamma(N+1) - mp.loggamma(N-tt+1)
                - mp.loggamma(n+1) + mp.loggamma(n-tt+1))

    for dval in [1000, 2000, 5000, 20000]:
        dd = mp.mpf(dval)
        xv = 1/dd
        t9 = alv*dd + tav + gav*xv + dev*xv**2 + epv*xv**3 + zev*xv**4 \
            + thv*xv**5 + kav*xv**6 + lmv*xv**7
        t10 = t9 + muv*xv**8
        L_m9 = 1 + sum(LcN[k]*xv**k for k in range(1, 9))
        L_m10 = 1 + sum(LcN[k]*xv**k for k in range(1, 10))
        D9 = (L_gamma(dd, t9) - L_m9)*dd**9
        D10 = (L_gamma(dd, t10) - L_m10)*dd**10
        log(f"  d={dval}: 9-term mismatch*D^9 = {float(D9):+.4f} (-> Lc[9] "
            f"= 50.1289), 10-term mismatch*D^10 = {float(D10):+.2f} "
            f"(-> Lc[10] ~ 94.7)")

    # T_grid residual fit: R9*d^8 - mu ~ nu/d (nu = d^-9 coefficient)
    HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(HERE, "output", "T_grid.json")) as fh:
        TG = json.load(fh)
    log("\nT_grid residual fit (R9 = T - m9; nu observation):")
    for ks in ["1000", "2000", "5000", "10000"]:
        dd = mp.mpf(ks)
        Tv = mp.mpf(str(TG[ks]))
        m9 = alv*dd + tav + gav/dd + dev/dd**2 + epv/dd**3 + zev/dd**4 \
            + thv/dd**5 + kav/dd**6 + lmv/dd**7
        R9 = (Tv - m9)*dd**8 - muv
        log(f"  d={ks:>6}: (R9*d^8 - mu)*d = {float(R9*dd):+.4f} (nu ~ -2.86)")

log(f"\nALL OK ({time.time()-T0:.0f}s)")
