#!/usr/bin/env python3
# order-12 derivation: om (the d^-10 coefficient of T(d)) — extends derive_order11.py.
#
# T(d) = al*d + ta + ga/d + de/d^2 + ep/d^3 + ze/d^4 + th/d^5 + ka/d^6
#        + lm/d^7 + mu/d^8 + nu/d^9 + om/d^10 + O(d^-11)
# Threshold condition 2B(e^L - 1) = t - 1 + eps with x = 1/d, B = (d-2)(t-1)/t,
# L = log R.  gc[k] = [x^k](Q*(e^L - 1) - x*(t-1)), Q = 2x*A0/t.
#
# L EM model extended to x^11 with 5 new pieces (contribution start O(d^-11)):
#   u^12 (log series k=12, sign -), S8 B2 -(d-1)^8/12 D9,
#   S10 boundary -(d-1)^10/20 D10, S12 integral -(d-1)^12/132 D11
#   (pattern extensions of the three S_k families: integral (d-1)^k/(k(k-1)),
#   boundary (d-1)^k/(2k), B2 +-1/12 with sign (-1)^(k+1)), and the FOURTH H
#   (Stirling) sub-order: +(d-1)^4/24 D7 [j=3 m=3].
# The j=3 m=3 coefficient 1/24 is EM-predicted exactly (binomial (1+u)^-3
# fourth term 15/360 = 1/24), continuing the sub-order series
# 1/120, -1/60, 1/36, -1/24 established at x^8..x^10.
#
# THE u^12 x^11 COEFFICIENT IS EXACTLY -1/12 (theory note): u = x(1+c1x+...)
# with c1 = (1+2al)/al, so u^12 = x^12(1+...) and (d-1)*(-u^12/12) =
# (1/x - 1)*(-x^12/12)(1 + O(x)) contributes exactly -1/12 to [x^11] (c1 only
# affects x^12+ of the piece).  Hence the 30-piece sum (u truncated at u^11,
# no NEW4) has [x^11] = Lc[11] + 1/12 - dN4 (dN4 = NEW4 x^11 sum ~ 4e-5),
# verified both by direct piece evaluation vs exact L (V7b1: D11p ->
# -(1/12 - dN4)) and by the piece/series x^11 consistency (V7c) in
# verify_omega.py.
#
# Structural identity B12 = d gc[11]/d om = -1 EXACTLY (sixth instance,
# after theta/kappa/lambda/mu/nu), as predicted by the general form.
# Moreover gc[11] depends on Lc[11] linearly with slope exactly 2E
# (eL[11] = E*f[11], f[11] = ... + Lc[11]*f[0], q[0] = 2), so the
# sensitivity channels are EXACT: removing the m=3 piece shifts
# Lc[11] by -Lc11_m3 and om by -2E*Lc11_m3; flipping its sign by -4E*Lc11_m3.
#
# Usage:
#   python derive_order12.py            full chain alpha..om + regressions
#   python derive_order12.py --lcheck   additionally: L-model checks against
#                                      exact L (10/11/12-term mismatch
#                                      constants) and the T_grid80 residual
#                                      fit (noise-aware 12-term gate,
#                                      Richardson omega_obs, psi).
import sympy as sp
import time, sys, os, json

T0 = time.time()
def log(msg): print(msg, flush=True)

x = sp.Symbol('x', positive=True)
al, ta, ga, de, ep, ze, th, ka, lm, mu, nu, om = sp.symbols(
    'al ta ga de ep ze th ka lm mu nu om')
E = sp.E
d = 1/x
t = (al/x + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4 + th*x**5 + ka*x**6
     + lm*x**7 + mu*x**8 + nu*x**9 + om*x**10)
A0 = (d-2)*(t-1); A0m1 = A0 - 1; Bm = (d-1)*(t-1); Bp = Bm + 1
u = t/A0m1

pieces = [
  (d-1)*(u - u**2/2 + u**3/3 - u**4/4 + u**5/5 - u**6/6 + u**7/7 - u**8/8
         + u**9/9 - u**10/10 + u**11/11 - u**12/12),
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
  -(d-1)**8/12*(1/A0**9 - 1/Bp**9),   # S8 B2        (x^11)
  -(d-1)**10/20*(1/A0**10 - 1/Bp**10),  # S10 boundary (x^11)
  -(d-1)**12/132*(1/A0**11 - 1/Bp**11),  # S12 integral (x^11)
  +(d-1)**4/24*(1/A0**7 - 1/Bp**7),   # j=3 m=3      (x^11)
]
assert len(pieces) == 34

NEED = 11
Lc = [sp.Integer(0)]*(NEED+1)
for P in pieces:
    Ps = sp.series(P, x, 0, NEED+1).removeO().expand()
    Pp = sp.Poly(Ps, x)
    for k in range(0, NEED+1):
        Lc[k] += Pp.coeff_monomial(x**k)
Lc = [sp.cancel(c) for c in Lc]
assert sp.simplify(Lc[0] - 1) == 0
for k in range(1, 12):
    assert sp.simplify(sp.diff(Lc[k], om)) == 0, f"Lc[{k}] not om-free"
log(f"L pieces OK, Lc[0..11] om-free ({time.time()-T0:.0f}s)")

Q = 2*x*(A0/t)
Qs = sp.series(Q, x, 0, NEED+1).removeO().expand()
Qp = sp.Poly(Qs, x)
q = [sp.cancel(Qp.coeff_monomial(x**k)) for k in range(0, NEED+1)]
for k in range(0, 12):
    assert sp.simplify(sp.diff(q[k], om)) == 0, f"q[{k}] not om-free"
assert sp.simplify(q[0] - 2) == 0
log(f"Q series OK ({time.time()-T0:.0f}s)")

f = [sp.Integer(1)]
for n in range(1, 12):
    acc = sp.Integer(0)
    for k in range(1, min(n, 11)+1):
        acc += k * Lc[k] * f[n-k]
    f.append(sp.cancel(acc/n))
eL = [(E-1)] + [E*fm for fm in f[1:]]   # eL[0..11]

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

tcoeff = [al, ta-1, ga, de, ep, ze, th, ka, lm, mu, nu, om]
gc = []
for k in range(0, 12):
    acc = sp.Integer(0)
    for n in range(0, k+1):
        acc += q[n] * eL[k-n]
    gc.append(sp.expand(acc - tcoeff[k]))

log("\nregression gc[0..8] (with closed forms) + mu/nu rebuild:")
for k in range(0, 9):
    subsk = subs6 if k <= 5 else (subs8 if k <= 7 else subs9)
    val = sp.N(gc[k].subs(subsk), 25)
    assert abs(val) < 1e-18, f"gc[{k}] = {val} FAIL"
log("  gc[0..8] = 0 OK")

MU = sp.cancel(sp.simplify(gc[9].subs(mu, 0).subs(subs9)))
log(f"  mu rebuilt = {sp.N(MU, 20)} ({time.time()-T0:.0f}s)")
assert abs(float(sp.N(MU, 25)) + 2.55004063345470054648) < 1e-15

NU = sp.cancel(sp.simplify(gc[10].subs(nu, 0).subs(subs9).subs(mu, MU)))
log(f"  nu rebuilt = {sp.N(NU, 20)} ({time.time()-T0:.0f}s)")
assert abs(float(sp.N(NU, 25)) + 2.83896328494047554108) < 1e-15

subs11 = {**subs9, mu: MU, nu: NU}

# Lc[10] baseline unchanged
Lc10v = sp.N(sp.cancel(sp.simplify(Lc[10].subs(subs11))), 35)
log(f"  Lc[10] baseline = {Lc10v}")
assert abs(sp.N(Lc[10].subs(subs11), 32) - sp.Float(
    "92.50562489513138152172795378315", 32)) < sp.Float("1e-27"), \
    "Lc[10] baseline FAIL"

# B12 = d gc[11]/d om
assert sp.simplify(sp.diff(sp.diff(gc[11], om), om)) == 0
B12 = sp.cancel(sp.diff(gc[11], om))
assert sp.simplify(B12 + 1) == 0, "B12 != -1"
log("  B12 = d g_10 / d om = -1 EXACTLY (sixth instance)")
log(f"  gc[11] Lc[11]-dependence: slope q[0]*E = 2E (q[0] = 2 asserted)")

# om at gc[11] = 0
OM = sp.cancel(sp.simplify(gc[11].subs(om, 0).subs(subs11)))
OMs = sp.N(OM, 65)
log(f"\nom = {OMs}")
assert abs(sp.N(OM, 50) + sp.Float(
    "2.27346277876599696652632998538783162015381293226813", 50)) < \
    sp.Float("1e-45"), "om != published value"
log(f"  observed (order-12 target): omega = -2.27346277869 "
    f"(Richardson d=1e6/2e6, spread 9e-11)")
log(f"  |om - omega_obs| = {abs(float(sp.N(OM, 30)) + 2.2734627786927):.2e}")

# Lc[11]
Lc11v = sp.N(sp.cancel(sp.simplify(Lc[11].subs(subs11))), 55)
log(f"\nLc[11] = {Lc11v}")
assert abs(sp.N(Lc[11].subs(subs11), 60) - sp.Float(
    "171.8380837978622181473467636512333254804807054936551631", 60)) < \
    sp.Float("1e-50"), \
    "Lc[11] FAIL"
log("  observed 11-term mismatch constants 172.160/171.999/171.902/171.854"
    " (d = 1e3..2e4) = Lc[11] + Lc[12]/d, Lc[12] ~ 321")

# sensitivity channels (exact, via the 2E linear structure)
Pm3 = pieces[33]
Pm3s = sp.series(Pm3, x, 0, 12).removeO().expand()
Lc11_m3 = sp.cancel(sp.simplify(
    sp.Poly(Pm3s, x).coeff_monomial(x**11).subs(subs11)))
Lc11_m3v = sp.N(Lc11_m3, 40)
log(f"\nj=3 m=3 piece x^11 coefficient Lc11_m3 = {Lc11_m3v}")
assert abs(sp.N(Lc11_m3, 45) - sp.Float(
    "5.152476832789433196133790679420822158203e-5", 45)) < sp.Float("1e-43"), \
    "Lc11_m3 FAIL"
OM_nom3 = sp.cancel(sp.simplify(OM - 2*E*Lc11_m3))
OM_flip = sp.cancel(sp.simplify(OM - 4*E*Lc11_m3))
log(f"omega without m=3 piece  = {sp.N(OM_nom3, 32)}")
log(f"omega with m=3 sign flip = {sp.N(OM_flip, 32)}")
assert abs(sp.N(OM_nom3, 30) + sp.Float(
    "2.27374289644891952114128731933", 30)) < sp.Float("1e-26")
assert abs(sp.N(OM_flip, 30) + sp.Float(
    "2.27402301413184207575624465327", 30)) < sp.Float("1e-26")
log("  observation (precision ~9e-11) excludes both channels "
    "(ratios ~3.8e6 / 7.6e6)")

# fraction structure
num, den = sp.fraction(OM)
nump = sp.Poly(num, E)
denp = sp.Poly(den, E)
K = 753404372582400
assert sp.simplify(den - K*(E-1)**21) == 0, "den != K*(E-1)^21"
assert sp.factorint(K) == {2: 29, 3: 6, 5: 2, 7: 1, 11: 1}
numc = [int(c) for c in nump.all_coeffs()]
assert len(numc) == 23 and numc[-1] == 0, "num shape FAIL"
assert nump.content() == 1, "num not primitive"
assert denp.degree() == 21
log(f"\nden = {K}*(E-1)^21 (K = 2^29*3^6*5^2*7*11, binomial structure "
    "C(21,k)(-1)^k exact)")
log(f"num: degree {nump.degree()}, {len(numc)} coeffs, constant term 0 "
    "(factor E), content 1")
EXPECTED_NUM = [-4887127005124608, 102629667107616768, -999824399104220672,
                5967093758867256832, -24179821873856211456,
                69137847130546962944, -137560676937884465088,
                166161529417195688640, -11817260278680421656,
                -468890329419147449096, 1249367140919833385466,
                -2040200181787699908674, 2442781856235280239345,
                -2257965249686605810101, 1639584069263771955688,
                -937144096675442223792, 418047736077495567630,
                -142783172734828021998, 36104586168901991030,
                -6374908160684857446, 702297473157840385,
                -36370997236634941, 0]
assert numc == EXPECTED_NUM, f"num coeffs differ from published list!\n{numc}"
log("num coeffs == published list (23 ints) OK")

# machine-generated data
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = {
  "omega": str(sp.N(OM, 60)),
  "num": numc,
  "den_K": K,
  "den_structure": "K*(e-1)^21, binomial C(21,k)(-1)^k",
  "Lc11": str(sp.N(sp.cancel(sp.simplify(Lc[11].subs(subs11))), 60)),
  "Lc10": str(Lc10v),
  "Lc11_m3": str(Lc11_m3v),
  "omega_no_m3": str(sp.N(OM_nom3, 40)),
  "omega_m3_flip": str(sp.N(OM_flip, 40)),
  "omega_obs_target": "-2.27346277869",
  "mu": str(sp.N(MU, 45)),
  "nu": str(sp.N(NU, 45)),
  "B12": -1,
  "gc11_Lc11_slope": "2*E (q[0] = 2)",
}
with open(os.path.join(HERE, "output", "omega_derivation.json"), "w") as fh:
    json.dump(out, fh, indent=1)
log(f"\nomega_derivation.json written")

if "--lcheck" in sys.argv:
    import mpmath as mp
    mp.mp.dps = 120
    PREC = 115
    log("\nL-model check (mpmath dps 120, coefficients at 115 digits):")
    def mm(expr):
        return mp.mpf(str(sp.N(expr, PREC)))
    alv, tav, gav, dev = mm(AL), mm(TA), mm(GA), mm(DE)
    epv, zev, thv, kav, lmv = mm(EP), mm(ZE), mm(TH), mm(KA), mm(LM)
    muv, nuv, omv = mm(MU), mm(NU), mm(OM)
    fsubs = {al: sp.Float(str(alv), PREC), ta: sp.Float(str(tav), PREC),
             ga: sp.Float(str(gav), PREC), de: sp.Float(str(dev), PREC),
             ep: sp.Float(str(epv), PREC), ze: sp.Float(str(zev), PREC),
             th: sp.Float(str(thv), PREC), ka: sp.Float(str(kav), PREC),
             lm: sp.Float(str(lmv), PREC), mu: sp.Float(str(muv), PREC),
             nu: sp.Float(str(nuv), PREC)}
    LcN = [mp.mpf(str(sp.N(Lc[k].subs(fsubs), PREC))) for k in range(0, 12)]
    assert abs(LcN[0] - 1) < mp.mpf('1e-100')

    def L_gamma(dd, tt):
        N = (dd-1)*tt; n = (dd-1)*(tt-1)
        return (mp.loggamma(N+1) - mp.loggamma(N-tt+1)
                - mp.loggamma(n+1) + mp.loggamma(n-tt+1))

    log("  10/11/12-term mismatch constants (vs exact L, real-t gamma):")
    D10s, D11s, D12s = [], [], []
    for dval in [1000, 2000, 5000, 20000]:
        dd = mp.mpf(dval); xv = 1/dd
        m10 = alv*dd + tav + gav*xv + dev*xv**2 + epv*xv**3 + zev*xv**4 \
            + thv*xv**5 + kav*xv**6 + lmv*xv**7 + muv*xv**8
        m11 = m10 + nuv*xv**9
        m12 = m11 + omv*xv**10
        Ls10 = 1 + sum(LcN[k]*xv**k for k in range(1, 10))
        Ls11 = 1 + sum(LcN[k]*xv**k for k in range(1, 11))
        Ls12 = 1 + sum(LcN[k]*xv**k for k in range(1, 12))
        D10 = (L_gamma(dd, m10) - Ls10)*dd**10
        D11 = (L_gamma(dd, m11) - Ls11)*dd**11
        D12 = (L_gamma(dd, m12) - Ls12)*dd**12
        D10s.append(D10); D11s.append(D11); D12s.append(D12)
        log(f"  d={dval}: D10 = {float(D10):+.4f} (-> Lc[10] = 92.5056), "
            f"D11 = {float(D11):+.3f} (-> Lc[11] = 171.838), "
            f"D12 = {float(D12):+.2f} (-> Lc[12] ~ 321)")
    for v in D10s:
        assert abs(v - LcN[10]) < 0.5, f"D10 gate FAIL {v}"
    for v in D11s:
        assert abs(v - LcN[11]) < 0.5, f"D11 gate FAIL {v}"
    for v in D12s:
        assert 315 < float(v) < 330, f"D12 gate FAIL {v}"
    assert float(max(D12s) - min(D12s)) < 1.0, "D12 spread FAIL"
    log("  D10/D11 gates (0.5) + D12 bounded [315,330] spread < 1 OK")

    # T_grid80 residual fit (noise-aware)
    with open(os.path.join(HERE, "output", "T_grid80.json")) as fh:
        TG = json.load(fh)
    log("\nT_grid80 residual fit (13 points, 80-significant-digit grid):")
    worst12, worst11 = mp.mpf(0), mp.mpf(0)
    vv = {}
    rr = {}
    for ks, s in TG.items():
        dd = mp.mpf(ks); xv = 1/dd
        Tv = mp.mpf(s)
        nfrac = len(s.split(".")[1])
        ulp = mp.mpf(10)**(-nfrac)   # storage quantum of the 80-digit grid
        m11 = alv*dd + tav + gav*xv + dev*xv**2 + epv*xv**3 + zev*xv**4 \
            + thv*xv**5 + kav*xv**6 + lmv*xv**7 + muv*xv**8 + nuv*xv**9
        m12 = m11 + omv*xv**10
        R12 = (Tv - m12)*dd**11
        R11 = (Tv - m11)*dd**10
        assert abs(R12) <= 3 + 2*ulp*dd**11, f"R12 gate FAIL d={ks}"
        assert abs(R11 - omv) <= 3/dd + 2*ulp*dd**10, f"R11 gate FAIL d={ks}"
        worst12 = max(worst12, abs(R12) - 2*ulp*dd**11)
        worst11 = max(worst11, abs(R11 - omv) - 2*ulp*dd**10)
        if dd in (mp.mpf(10)**5, mp.mpf(10)**6, mp.mpf(2)*mp.mpf(10)**6):
            vv[dd] = (R11 - omv)*dd
            rr[dd] = R11
    log(f"  |R12|*d^11 <= 3 + 2ulp ALL 13 POINTS OK "
        f"(worst tight part {float(worst12):.4f})")
    log(f"  |R11*d^10 - om| <= 3/d + 2ulp ALL 13 POINTS OK "
        f"(worst tight part {float(worst11):.4f})")
    v1, v2, v4 = mp.mpf(10)**5, mp.mpf(10)**6, mp.mpf(2)*mp.mpf(10)**6
    # Richardson on R11 = om + psi/d + chi/d^2 itself:
    # 2*R11(2e6) - R11(1e6) = om + O(d^-2).  (The vv channel is
    # vv = psi + chi/d and extrapolates psi, NOT om.)
    omega_obs = 2*rr[v4] - rr[v2]
    log(f"  Richardson omega_obs (d=1e6/2e6) = {mp.nstr(omega_obs, 12)}")
    assert abs(omega_obs - omv) < mp.mpf('1e-9'), "omega_obs gate FAIL"
    for dd in (v1, v2, v4):
        psi = vv[dd]
        log(f"  psi(d={mp.nstr(dd, 3)}) = {mp.nstr(psi, 6)}")
        assert 0.60 < psi < 0.68, f"psi gate FAIL d={dd}"
    psi_obs = 2*vv[v4] - vv[v2]
    log(f"  Richardson psi_obs (d=1e6/2e6)  = {mp.nstr(psi_obs, 8)}")
    log("  omega_obs gate (1e-9) + psi window [0.60, 0.68] OK")

log(f"\nALL OK ({time.time()-T0:.0f}s)")
