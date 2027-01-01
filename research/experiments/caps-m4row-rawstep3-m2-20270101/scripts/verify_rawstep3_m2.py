#!/usr/bin/env python3
"""verify_rawstep3_m2.py - Theorem RAW-STEP-3-M2 (K8382 kit, 0245z fast lane).
Closes the M=2 slice of conjecture RAW-STEP-3 (K8380 census form) and
gives a SHARP ATTAINED uniform constant.

THEOREM RAW-STEP-3-M2 (proved by this kit):
  For every M = 2 board on the framework domain with v >= 3, i.e.
  for every v >= 3 and every c in [0, v] (a = 3v-c+3 in
  [2v+3, 3v+3], r = v-c), with s_u = NumL_a(a, M+1+u, v) =
  NumL_a(a, 3+u, v):
      s3 > 6*s2,
  and moreover the uniform bound holds with a SHARP constant that
  is ATTAINED (uniquely) at (v,c) = (3,3):
      margin := s3/(6*s2) >= 3129836/2506595     (~ 1.2486),
  i.e. s3/s2 >= 18779016/2506595, with equality iff (v,c) = (3,3).
  The M=2 boundary is fully characterized: the M=2 slice contains
  NO boards with a < 7 (min a = 2v+3 >= 7 for v >= 2); within the
  slice the inequality s3 > 6*s2 fails at EXACTLY the two v=2
  boards (v,c,a) = (2,2,7) and (2,1,8) (margins 10234/15705 and
  16478/16525, both genuine with s2,s3 > 0), while the remaining
  v=2 board (2,0,9) passes with margin 19679/13248 > 3129836/
  2506595.  Equivalently: every M=2 board with a >= 9 satisfies
  s3 > 6*s2 and the uniform bound (the a >= 9 threshold is sharp).
  With K8380 (M=0) and K8381 (M=1), this resolves RAW-STEP-3
  for M in {0,1,2}.

PROOF STRUCTURE (all steps machine-verified, exact Fractions):
  (A) Closed forms (G2), all exact identities on the domain
      (both verified against the raw engine on v in [2,40] all c
      plus spots, 0 mismatches):
        s2 = (5v)!/(2v+c+2)! * Psi2,
             Psi2 = (5v+1)*Br2 - (2v+c-1)(2v+c)(2v+c+1)(2v+c+2)
                              * (4v+2c+16),
             Br2 = 4(5v)(5v-1)(5v-2)(5v-3)
                 + 40(5v)(5v-1)(5v-2)
                 + 5(v-c-2)(5v+4)(5v+3)(5v+2),
        s3 = (6v)!/(3v+c+3)! * Psi3,
             Psi3 = (6v+1)(6v+2)*Br3
                  - (3v+c-1)(3v+c)(3v+c+1)(3v+c+2)(3v+c+3)
                    * (6v+2c+26),
             Br3 = 4(6v)(6v-1)(6v-2)(6v-3)
                 + 60(6v)(6v-1)(6v-2)
                 + 6(v-c-3)(6v+5)(6v+4)(6v+3).
      (Both have NO extra denominator beyond the factorial ratio;
      the M=2 w = v-c-u convention of the TAIL-5TERM/geom
      decomposition gives the (v-c-2)/(v-c-3) corrections.)
  (B) margin(v,c) = s3/(6*s2)
        = (6v)!*(2v+c+2)!*Psi3(v,c)
          / (6*(5v)!*(3v+c+3)!*Psi2(v,c))          (exact identity).
  (C) Positivity (G3): Psi2 > 0 and Psi3 > 0 on the whole v >= 3
      domain, each by ONE quadrant 2D Newton certificate in
      coordinates v = c+2+e (covers c <= v-2; Psi3: total degree 6,
      ALL 28 nonzero b >= 0, b00 = 18033120; Psi2: total degree 5,
      ALL 21 nonzero b >= 0, b00 = 529920; reconstructions exact)
      plus TWO strips c = v-k, k in {0,1} (1D Newton at v0 = 3;
      degrees 6 and 5; ALL b >= 0; b0 pinned), covering
      c in {v-1, v}.  Coverage is exhaustive on v >= 3 (machine-
      checked), so division by Psi2, Psi3 is justified everywhere.
  (D) R-MONO (G4): with all factors positive,
        margin(v,c+1) <= margin(v,c)  iff
        Delta(v,c) := (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
                      - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c)  >= 0
      (same shape as M=1; the F-ratio (2v+c+3)/(3v+c+4) is the
      only c-step of the factorial prefactors).  Delta > 0 on the
      whole step domain c in [0, v-1], v >= 3, by the quadrant
      certificate (v = c+2+e; total degree 12; ALL 91 nonzero
      b >= 0; b00 = 23509110643200; recon exact) covering steps
      c <= v-2 plus ONE strip c = v-1 (1D Newton at v0 = 3,
      degree 12, ALL b >= 0, b0 = 1784669153817600).  Every
      covered step point has Delta >= b00 (resp. b0) > 0, so
      R-MONO is STRICT: margin(v,c) > margin(v,c+1).
  (E) V-MONO (G5): margin(v+1,v+1) >= margin(v,v) iff
        NUM_X >= DEN_X, where (exact cross-multiplied comparison)
        NUM_X = (6v+1)(6v+2)(6v+3)(6v+4)(6v+5)(6v+6)(3v+3)(3v+4)
                *(3v+5)*Psi3(v+1,v+1)*Psi2(v,v),
        DEN_X = (5v+1)(5v+2)(5v+3)(5v+4)(5v+5)(4v+4)(4v+5)(4v+6)
                *(4v+7)*Psi3(v,v)*Psi2(v+1,v+1).
      D_exact := NUM_X - DEN_X has a 1D Newton certificate at
      v0 = 3 (degree 20, ALL 21 coefficients >= 0,
      b0 = 171963879399028033486848000), so V-MONO holds STRICTLY
      for all v >= 3 (corners from (3,3) upward).
  (F) FINAL (G6): for v >= 3, c in [0,v]:
        margin(v,c) > margin(v,v)  (c < v; strict R-MONO chain)
        margin(v,v) >= margin(3,3) = 3129836/2506595 > 1
        (strict V-MONO induction, equality only at v=3),
      with margin = 3129836/2506595 exactly at (3,3) and nowhere
      else.  QED.
  Consequences (G7): exact v=2 boundary margins and genuineness
      (the a >= 9 threshold is sharp); OBSERVATIONS (finite
      censuses, NOT theorems): d6(0) = s3-6*s2+15*s1-20*s0 > 0
      and 3*s1 > 4*s0 on v in [3,60] all c + spots.  Note
      d6(0) = (s3-6*s2) + 5*(3*s1-4*s0): with 3*s1 > 4*s0 the
      theorem would give d6(0) > 0 outright (conditional tie to
      the K8365 ROW-0-DOMINANCE row-0 chain, n=3, M=2 form).

Gates: G1-REG / G2-CF / G3-POS / G4-RMONO / G5-VMONO / G6-FINAL /
G7-CONSEQ.  Standard library only, exact Fractions, deterministic.
"""
import json, sys, time
from fractions import Fraction
from math import comb, factorial

CHECKS = 0
FAILS = []
GATES = []

def chk(cond, gate, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(f"{gate}: {label}")

# ------------------------------------------------------------- engine (K8377)
def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def NumL_a(a, t, v):
    N = t*(v+1); tv = t*v
    t1 = prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,4))
    t2 = (t-1)*t*prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,3))
    t3 = tv*prodr(N-j for j in range(1,a))
    t4 = (t-a)*t*prodr(N-j for j in range(1,a))
    t5 = prodr(tv-i for i in range(0,a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0,a-1))
    return 4*t1+2*t2-2*t3-t4-2*t5-t6

def numl_terms(a, t, v):
    N = t*(v+1); tv = t*v
    t1 = prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,4))
    t2 = (t-1)*t*prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,3))
    t3 = tv*prodr(N-j for j in range(1,a))
    t4 = (t-a)*t*prodr(N-j for j in range(1,a))
    t5 = prodr(tv-i for i in range(0,a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0,a-1))
    return t1,t2,t3,t4,t5,t6

def geom(a, u, v):
    M = (a-1)//(v+1); r = (a-1)-M*(v+1); t = M+1+u
    N = t*(v+1); tv = t*v
    P = prodr(N-j for j in range(4,a))
    R3 = prodr(N-j for j in range(1,4))
    Q3 = prodr(tv-i for i in range(0,4))
    Q2 = prodr(tv-i for i in range(0,3))
    w = (M-2)*v+r-u
    Br = 4*Q3 + 2*(t-1)*t*Q2 + t*R3*w
    return dict(M=M,r=r,t=t,N=N,tv=tv,P=P,R3=R3,Q3=Q3,Q2=Q2,w=w,Br=Br)

def a_of(v, c):                       # M = 2 board label
    return 3*v - c + 3
def domain(v):                        # M = 2, all v >= 2
    return range(0, v + 1)
def steps(v):                         # c -> c+1 both in [0, v]
    return range(0, v)

# ---------------------------------------------------- polynomial machinery
def padd(*ps):
    r = {}
    for p in ps:
        for k, x in p.items(): r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x != 0}
def pmul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            r[(i+k, j+l)] = r.get((i+k, j+l), 0) + a*b
    return {k: x for k, x in r.items() if x != 0}
def pcon(c, p): return {(i,j): c*a for (i,j),a in p.items()}
def K(n): return {(0,0): n}
V = {(1,0): 1}; C = {(0,1): 1}
def pev2(p, v, c): return sum(a*(v**i)*(c**j) for (i,j),a in p.items())
def subst(p, vexpr, cexpr):
    r = {}
    for (i, j), a in p.items():
        t = {(0,0): a}
        for _ in range(i): t = pmul(t, vexpr)
        for _ in range(j): t = pmul(t, cexpr)
        for k, x in t.items(): r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x != 0}
def to1d(p):
    r = {}
    for (i,j), a in p.items():
        assert j == 0, ("stray c-degree", i, j)
        r[(i,)] = r.get((i,), 0) + a
    return {k: x for k, x in r.items() if x != 0}
def mul1(*ps):
    r = {(0,): 1}
    for p in ps:
        t = {}
        for (i,), a in r.items():
            for (k,), b in p.items():
                t[(i+k,)] = t.get((i+k,), 0) + a*b
        r = {k: x for k, x in t.items() if x != 0}
    return r
def lin1(c, k): return {(0,): c, (1,): k}
def ev1(p, v): return sum(a*(v**i) for (i,),a in p.items())
def newton2d(p, N):
    tab = {}
    for i in range(N):
        for j in range(N):
            s = 0
            for m in range(i+1):
                for n in range(j+1):
                    s += (-1)**(i-m+j-n)*comb(i,m)*comb(j,n)*pev2(p, m, n)
            tab[(i,j)] = s
    return tab
def recon2d(tab, x, y):
    return sum(b*comb(x,i)*comb(y,j) for (i,j),b in tab.items())
def newton1d(p, v0):
    d = max(i for (i,) in p)
    vals = [ev1(p, v0+m) for m in range(d+1)]
    b = []
    for i in range(d+1):
        s = 0
        for m in range(i+1):
            s += (-1)**(i-m)*comb(i,m)*vals[m]
        b.append(s)
    return b, d
def recon1d(b, v0, v):
    return sum(bi*comb(v-v0,i) for i,bi in enumerate(b))

# --------------------------------------------- Psi2, Psi3 (new, M=2), Delta
T5 = pcon(5, V)
f2 = pmul(pmul(pmul(T5, padd(T5, K(-1))), padd(T5, K(-2))), padd(T5, K(-3)))
g2 = pmul(pmul(T5, padd(T5, K(-1))), padd(T5, K(-2)))
r3f2 = pmul(pmul(padd(T5, K(4)), padd(T5, K(3))), padd(T5, K(2)))   # (N-1)(N-2)(N-3), N=5v+5
BR2 = padd(pcon(4, f2), pcon(40, g2),
           pcon(5, pmul(r3f2, padd(padd(V, pcon(-1, C)), K(-2)))))
Tc = padd(pcon(2,V), C)
D2S = pmul(pmul(pmul(padd(Tc, K(-1)), Tc), padd(Tc, K(1))), padd(Tc, K(2)))
PSI2 = padd(pmul(padd(T5, K(1)), BR2),
            pcon(-1, pmul(D2S, padd(pcon(4,V), pcon(2,C), K(16)))))
T6 = pcon(6, V)
f3 = pmul(pmul(pmul(T6, padd(T6, K(-1))), padd(T6, K(-2))), padd(T6, K(-3)))
g3 = pmul(pmul(T6, padd(T6, K(-1))), padd(T6, K(-2)))
r3f3 = pmul(pmul(padd(T6, K(5)), padd(T6, K(4))), padd(T6, K(3)))   # (N-1)(N-2)(N-3), N=6v+6
BR3 = padd(pcon(4, f3), pcon(60, g3),
           pcon(6, pmul(r3f3, padd(padd(V, pcon(-1, C)), K(-3)))))
S3 = padd(pcon(3,V), C)
D5P = pmul(pmul(pmul(pmul(padd(S3, K(-1)), S3), padd(S3, K(1))), padd(S3, K(2))), padd(S3, K(3)))
PSI3 = padd(pmul(pmul(padd(T6, K(1)), padd(T6, K(2))), BR3),
            pcon(-1, pmul(D5P, padd(pcon(6,V), pcon(2,C), K(26)))))
Cp = padd(C, K(1))
DELTA = padd(
    pmul(pmul(padd(pcon(3,V), C, K(4)), PSI3), subst(PSI2, V, Cp)),
    pcon(-1, pmul(pmul(padd(pcon(2,V), C, K(3)), subst(PSI3, V, Cp)), PSI2)),
)
# quadrant coordinates v = c+2+e (new c in the v slot, new e in the
# c slot -- the K8380/K8381 convention; re-using the old c slot
# would certify the WRONG region v = 3c+2+e)
NWC = {(1,0): 1}; NWE = {(0,1): 1}
VQ = padd(NWC, K(2), NWE)
PSI3_Q = subst(PSI3, VQ, NWC)
PSI2_Q = subst(PSI2, VQ, NWC)
DELTA_Q = subst(DELTA, VQ, NWC)
# V-MONO exact comparison polynomials
Vp = padd(V, K(1))
P21 = to1d(subst(PSI2, Vp, Vp)); P31 = to1d(subst(PSI3, Vp, Vp))
P20 = to1d(subst(PSI2, V, V));   P30 = to1d(subst(PSI3, V, V))
FAC_NUM = mul1(lin1(1,6), lin1(2,6), lin1(3,6), lin1(4,6), lin1(5,6),
               lin1(6,6), lin1(3,3), lin1(4,3), lin1(5,3))
FAC_DEN = mul1(lin1(1,5), lin1(2,5), lin1(3,5), lin1(4,5), lin1(5,5),
               lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4))
NUM_X = mul1(FAC_NUM, P31, P20)
DEN_X = mul1(FAC_DEN, P30, P21)
DEX = {}
for (i,), x in NUM_X.items(): DEX[(i,)] = DEX.get((i,), 0) + x
for (i,), x in DEN_X.items(): DEX[(i,)] = DEX.get((i,), 0) - x
DEX = {k: x for k, x in DEX.items() if x != 0}

# ------------------------------------------------- pinned certificate constants
PSI3_Q_B = {(0,0):18033120,(0,1):201042720,(0,2):784045440,(0,3):1496335680,
            (0,4):1520227440,(0,5):792043920,(0,6):166911840,(1,0):173892960,
            (1,1):716453280,(1,2):1401580800,(1,3):1444003200,(1,4):759093120,
            (1,5):160963200,(2,0):645257520,(2,1):1303085520,(2,2):1365456960,
            (2,3):725345280,(2,4):154897920,(3,0):1199124000,(3,1):1283643360,
            (3,2):690508800,(3,3):148677120,(4,0):1197239040,(4,1):654186240,
            (4,2):142248960,(5,0):615836160,(5,1):135544320,(6,0):128471040}
PSI2_Q_B = {(0,0):529920,(0,1):3732000,(0,2):9908160,(0,3):12598680,
            (0,4):7761600,(0,5):1867320,(1,0):3223200,(1,1):9033840,
            (1,2):11781600,(1,3):7364520,(1,4):1788480,(2,0):8109120,
            (2,1):10930440,(2,2):6954960,(2,3):1707720,(3,0):10023600,
            (3,1):6525960,(3,2):1624080,(4,0):6066720,(4,1):1536120,
            (5,0):1441680}
DELTA_Q_B = {(0,0):23509110643200,(0,1):3303561415564800,
             (0,2):93163368120076800,(0,3):1079596024242278400,
             (0,4):6711917752365235200,(0,5):25454025536833756800,
             (0,6):63026327307649939200,(0,7):105446820767961859200,
             (0,8):120439549707656256000,(0,9):92746652661376761600,
             (0,10):46130048728859289600,(0,11):13398573612393446400,
             (0,12):1727941817829427200,(1,0):2493863873625600,
             (1,1):78269910363993600,(1,2):952130277350899200,
             (1,3):6084160220051942400,(1,4):23482679609397024000,
             (1,5):58859611104981686400,(1,6):99363113724369254400,
             (1,7):114272930339559734400,(1,8):88476667143740467200,
             (1,9):44200066791704544000,(1,10):12884718467286489600,
             (1,11):1666752350722905600,(2,0):64157042552486400,
             (2,1):829131727098672000,(2,2):5473041761634451200,
             (2,3):21553770838753612800,(2,4):54769102788352089600,
             (2,5):93376860175570809600,(2,6):108194710728875328000,
             (2,7):84262335721768713600,(2,8):42293234119491532800,
             (2,9):12376589184855705600,(2,10):1606201111662336000,
             (3,0):710563542552403200,(3,1):4877805228432451200,
             (3,2):19664569656020966400,(3,3):50749231986959443200,
             (3,4):87480622960869772800,(3,5):102198133205180985600,
             (3,6):80099491739894208000,(3,7):40407875254028016000,
             (3,8):11873788196102784000,(3,9):1546245779615308800,
             (4,0):4298316605954496000,(4,1):17813277932144025600,
             (4,2):46795403292564902400,(4,3):81667667479444934400,
             (4,4):96276768919670419200,(4,5):75984052144511491200,
             (4,6):38542316572438156800,(4,7):11375913149154892800,
             (4,8):1486843128236390400,(5,0):15999579843379084800,
             (5,1):42904642136546419200,(5,2):75932520961020019200,
             (5,3):90424871601054508800,(5,4):71912176557040512000,
             (5,5):36694934490584016000,(5,6):10882565739141292800,
             (5,7):1427949764781523200,(6,0):39076440266655532800,
             (6,1):70271694393936336000,(6,2):84637829518982784000,
             (6,3):67880469005957203200,(6,4):34864216281743616000,
             (6,5):10393362813325478400,(6,6):1369523057969894400,
             (7,0):64684615683314188800,(7,1):78912742179790512000,
             (7,2):63886232807466451200,(7,3):33048836353945036800,
             (7,4):9907950224793600000,(7,5):1311522291317145600,
             (8,0):73249157768132505600,(8,1):59927792635539763200,
             (8,2):31247751739173580800,(8,3):9426020051008512000,
             (8,4):1253910088876032000,(9,0):56004902512428441600,
             (9,1):29460321742434508800,(9,2):8947331980180070400,
             (9,3):1196654173824614400,(10,0):27686458253338214400,
             (10,1):8471739910201344000,(10,2):1139729537750630400,
             (11,0):7999225115457945600,(11,1):1083121120766361600,
             (12,0):1026827130883276800}
PSI3_STRIPS = {
    0: (3, [132557760, 666678960, 1626119280, 2218209120, 1735269120, 730160640, 128471040]),
    1: (3, [163271520, 744822720, 1737108000, 2308207680, 1774356480, 737233920, 128471040]),
}
PSI2_STRIPS = {
    0: (3, [2644320, 9357600, 16239120, 15152400, 7319520, 1441680]),
    1: (3, [3217440, 10368480, 17199960, 15624600, 7413960, 1441680]),
}
DELTA_STRIPS = {
    1: (3, [1784669153817600, 53276818898304000, 659987000577590400,
            4441665376056412800, 18510110940970713600, 51285108822401606400,
            98210885602809744000, 132294970286138620800,
            125341971943220121600, 81920258332815974400,
            35213483001153945600, 8969758256458137600,
            1026827130883276800]),
}
DEX_B = [171963879399028033486848000, 23842332786063957309591552000,
         1174193198173723380136501248000, 28563105289210048057690828800000,
         409105866875925600104428486656000, 3831379970200976680018291372032000,
         25096871153475722744964909785088000, 120320596681950155635396203098112000,
         435653687750084415029018153484288000, 1217506068757430866761285383811072000,
         2664978964955913938413932850470912000, 4610140666508550426482943222018048000,
         6328349254514823164310771557056512000, 6888166939350552308175441684725760000,
         5909935385945264590323159229661184000, 3948262873662350820878352558194688000,
         2011245558315669091048847522660352000, 754650529566756268243659352178688000,
         196606181884006514814259153600512000, 31766110724920181804927903858688000,
         2397567419269321928475295088640000]
ANCHOR = Fraction(3129836, 2506595)
S_RATIO = Fraction(18779016, 2506595)     # = 6*ANCHOR, reduced
BOUNDARY = {(2,2): Fraction(10234,15705), (2,1): Fraction(16478,16525),
            (2,0): Fraction(19679,13248)}

# ------------------------------------------------------------- closed forms
def s2_cf(v, c):
    return Fraction(factorial(5*v), factorial(2*v+c+2)) * pev2(PSI2, v, c)
def s3_cf(v, c):
    return Fraction(factorial(6*v), factorial(3*v+c+3)) * pev2(PSI3, v, c)
def margin(v, c):
    a = a_of(v, c)
    return Fraction(NumL_a(a, 6, v), 6*NumL_a(a, 5, v))
def margin_cf(v, c):
    return Fraction(factorial(6*v)*factorial(2*v+c+2)*pev2(PSI3, v, c),
                    6*factorial(5*v)*factorial(3*v+c+3)*pev2(PSI2, v, c))

# ============================================================== G1-REG
t0 = time.time()
for v in range(2, 26):
    for c in domain(v):
        a = a_of(v, c)
        g = geom(a, 0, v)
        chk(g['M'] == 2 and g['r'] == v-c, "G1", f"M/r v={v} c={c}")
        chk(2*v+3 <= a <= 3*v+3, "G1", f"a range v={v} c={c}")
        chk(a >= 7, "G1", f"M=2 slice has a>=7 v={v} c={c}")
        for u in (0, 1, 2, 3):
            t = 3+u
            s = NumL_a(a, t, v)
            gg = geom(a, u, v)
            chk(gg['t'] == t, "G1", f"t convention v={v} c={c} u={u}")
            chk(gg['w'] == v-c-u, "G1", f"w convention v={v} c={c} u={u}")
            t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
            chk(s == gg['P']*gg['Br'] - (2*t5+t6), "G1", f"TAIL-5TERM v={v} c={c} u={u}")
# cross-M anchors: the same engine + decomposition serves other slices
for (v, M, r) in [(2,1,2),(3,1,0),(2,3,0),(3,4,0),(2,7,0)]:
    a = M*(v+1)+r+1
    for u in (1, 2, 3):
        t = M+1+u
        s = NumL_a(a, t, v)
        g = geom(a, u, v)
        t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
        chk(s == g['P']*g['Br'] - (2*t5+t6), "G1", f"anchor M={M} v={v} r={r} u={u}")
# published-value anchors (K8379 / K8380 / K8381)
chk(Fraction(NumL_a(6,4,2), 4*NumL_a(6,3,2)) == Fraction(343,165), "G1", "K8379 anchor (2,0,6)")
chk(Fraction(NumL_a(6,5,2), 5*NumL_a(6,4,2)) == Fraction(3645,5488), "G1", "K8380 M1 a=6 (2,0)")
chk(Fraction(NumL_a(7,5,5), 5*NumL_a(7,4,5)) == Fraction(149990,133437), "G1", "K8381 M1 anchor (5,5,7)")
chk(margin(2,2) == Fraction(10234,15705), "G1", "K8380 M2 counterexample (2,2,7)")
chk(margin(2,1) == Fraction(16478,16525), "G1", "K8380 M2 counterexample (2,1,8)")
chk(margin(2,0) == Fraction(19679,13248), "G1", "K8380 M2 boundary pass (2,0,9)")
GATES.append(("G1-REG", CHECKS, len(FAILS))); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G2-CF
for v in range(2, 41):
    for c in domain(v):
        a = a_of(v, c)
        chk(s2_cf(v,c) == NumL_a(a,5,v), "G2", f"s2 cf v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,6,v), "G2", f"s3 cf v={v} c={c}")
        if v >= 3:
            chk(s2_cf(v,c) > 0 and s3_cf(v,c) > 0, "G2", f"positivity v={v} c={c}")
for v in (60, 80, 100):
    for c in (0, v//2, v):
        a = a_of(v, c)
        chk(s2_cf(v,c) == NumL_a(a,5,v), "G2", f"s2 spot v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,6,v), "G2", f"s3 spot v={v} c={c}")
GATES.append(("G2-CF", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G3-POS
# Psi3 quadrant 2D Newton certificate (covers c <= v-2)
degQ = max(i+j for (i,j) in PSI3_Q)
tabQ = newton2d(PSI3_Q, degQ+2)
chk(degQ == 6, "G3", f"PSI3_Q degree {degQ}")
for (i,j), val in tabQ.items():
    chk(val >= 0, "G3", f"PSI3_Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ:
        chk(val == 0, "G3", f"PSI3_Q b({i},{j}) == 0 (degree)")
    if (i,j) in PSI3_Q_B:
        chk(val == PSI3_Q_B[(i,j)], "G3", f"PSI3_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G3", f"PSI3_Q b({i},{j}) zero pinned")
chk(len(PSI3_Q_B) == 28, "G3", f"PSI3_Q pinned count {len(PSI3_Q_B)}")
chk(tabQ[(0,0)] == 18033120, "G3", f"PSI3_Q b00 = {tabQ[(0,0)]}")
for c_ in range(0, 14):
    for e_ in range(0, 14):
        chk(recon2d(tabQ, c_, e_) == pev2(PSI3_Q, c_, e_), "G3", f"PSI3_Q recon c={c_} e={e_}")
# Psi2 quadrant 2D Newton certificate (covers c <= v-2)
degQ2 = max(i+j for (i,j) in PSI2_Q)
tabQ2 = newton2d(PSI2_Q, degQ2+2)
chk(degQ2 == 5, "G3", f"PSI2_Q degree {degQ2}")
for (i,j), val in tabQ2.items():
    chk(val >= 0, "G3", f"PSI2_Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ2:
        chk(val == 0, "G3", f"PSI2_Q b({i},{j}) == 0 (degree)")
    if (i,j) in PSI2_Q_B:
        chk(val == PSI2_Q_B[(i,j)], "G3", f"PSI2_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G3", f"PSI2_Q b({i},{j}) zero pinned")
chk(len(PSI2_Q_B) == 21, "G3", f"PSI2_Q pinned count {len(PSI2_Q_B)}")
chk(tabQ2[(0,0)] == 529920, "G3", f"PSI2_Q b00 = {tabQ2[(0,0)]}")
for c_ in range(0, 13):
    for e_ in range(0, 13):
        chk(recon2d(tabQ2, c_, e_) == pev2(PSI2_Q, c_, e_), "G3", f"PSI2_Q recon c={c_} e={e_}")
# strips c = v-k, k in {0,1} (both Psi2 and Psi3)
for name, P, STRIPS, dexp in [("PSI3", PSI3, PSI3_STRIPS, 6), ("PSI2", PSI2, PSI2_STRIPS, 5)]:
    for k, (v0, bexp) in STRIPS.items():
        Pk = to1d(subst(P, V, padd(V, K(-k))))
        b, d = newton1d(Pk, v0)
        chk(d == dexp, "G3", f"{name} strip k={k} degree {d}")
        chk(b == bexp, "G3", f"{name} strip k={k} b pinned")
        chk(all(x >= 0 for x in b) and b[0] > 0, "G3", f"{name} strip k={k} all b>=0")
        for vv in range(v0, v0+25):
            chk(recon1d(b, v0, vv) == ev1(Pk, vv), "G3", f"{name} strip k={k} recon v={vv}")
# coverage: every domain point v >= 3 is quadrant or a strip with v >= v0
for v in range(3, 61):
    for c in domain(v):
        cov = (c <= v-2) or any(c == v-k and v >= PSI3_STRIPS[k][0] for k in (0,1))
        chk(cov, "G3", f"coverage v={v} c={c}")
        chk(pev2(PSI3, v, c) > 0, "G3", f"PSI3>0 v={v} c={c}")
        chk(pev2(PSI2, v, c) > 0, "G3", f"PSI2>0 v={v} c={c}")
GATES.append(("G3-POS", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G4-RMONO
# exact margin identity
for v in range(3, 36):
    for c in domain(v):
        chk(margin(v,c) == margin_cf(v,c), "G4", f"margin identity v={v} c={c}")
# step ratio identity + equivalence iff + Delta > 0
for v in range(3, 46):
    for c in steps(v):
        rat = Fraction(margin(v,c+1), margin(v,c))
        rat_cf = Fraction((2*v+c+3)*pev2(PSI3,v,c+1)*pev2(PSI2,v,c),
                          (3*v+c+4)*pev2(PSI3,v,c)*pev2(PSI2,v,c+1))
        chk(rat == rat_cf, "G4", f"step ratio identity v={v} c={c}")
        mm = margin(v, c+1) <= margin(v, c)
        dd = pev2(DELTA, v, c) >= 0
        chk(mm == dd, "G4", f"equiv v={v} c={c}")
        chk(pev2(DELTA, v, c) > 0, "G4", f"Delta>0 v={v} c={c}")
        chk((3*v+c+4) > 0 and (2*v+c+3) > 0, "G4", f"linfac v={v} c={c}")
        chk(pev2(PSI2,v,c) > 0 and pev2(PSI2,v,c+1) > 0, "G4", f"PSI2 fac v={v} c={c}")
        chk(pev2(PSI3,v,c) > 0 and pev2(PSI3,v,c+1) > 0, "G4", f"PSI3 fac v={v} c={c}")
# Delta quadrant certificate (covers steps c <= v-2)
degD = max(i+j for (i,j) in DELTA_Q)
tabD = newton2d(DELTA_Q, degD+2)
chk(degD == 12, "G4", f"DELTA_Q degree {degD}")
for (i,j), val in tabD.items():
    chk(val >= 0, "G4", f"DELTA_Q b({i},{j}) >= 0 (={val})")
    if i+j > degD:
        chk(val == 0, "G4", f"DELTA_Q b({i},{j}) == 0 (degree)")
    if (i,j) in DELTA_Q_B:
        chk(val == DELTA_Q_B[(i,j)], "G4", f"DELTA_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G4", f"DELTA_Q b({i},{j}) zero pinned")
chk(len(DELTA_Q_B) == 91, "G4", f"DELTA_Q pinned count {len(DELTA_Q_B)}")
chk(tabD[(0,0)] == 23509110643200, "G4", f"DELTA_Q b00 = {tabD[(0,0)]}")
for c_ in range(0, 15):
    for e_ in range(0, 15):
        chk(recon2d(tabD, c_, e_) == pev2(DELTA_Q, c_, e_), "G4", f"DELTA_Q recon c={c_} e={e_}")
# Delta strip c = v-1
k, (v0, bexp) = 1, DELTA_STRIPS[1]
Pk = to1d(subst(DELTA, V, padd(V, K(-k))))
b, d = newton1d(Pk, v0)
chk(d == 12, "G4", f"DELTA strip k={k} degree {d}")
chk(b == bexp, "G4", f"DELTA strip k={k} b pinned")
chk(all(x >= 0 for x in b) and b[0] > 0, "G4", f"DELTA strip k={k} all b>=0")
for vv in range(v0, v0+20):
    chk(recon1d(b, v0, vv) == ev1(Pk, vv), "G4", f"DELTA strip k={k} recon v={vv}")
# coverage: every step point covered by quadrant (c <= v-2) or strip k=1
for v in range(3, 61):
    for c in steps(v):
        cov = (c <= v-2) or (c == v-1 and v >= DELTA_STRIPS[1][0])
        chk(cov, "G4", f"Delta coverage v={v} c={c}")
# direct strict c-monotonicity grid
for v in range(3, 61):
    for c in steps(v):
        chk(margin(v, c+1) < margin(v, c), "G4", f"margin c-decr v={v} c={c}")
GATES.append(("G4-RMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G5-VMONO
# exact corner ratio identity
for v in range(3, 41):
    rat = Fraction(margin(v+1, v+1), margin(v, v))
    rat_cf = Fraction(ev1(NUM_X, v), ev1(DEN_X, v))
    chk(rat == rat_cf, "G5", f"corner ratio identity v={v}")
    chk(ev1(DEN_X, v) > 0, "G5", f"DEN_X>0 v={v}")
    mm = margin(v+1, v+1) >= margin(v, v)
    dd = ev1(DEX, v) >= 0
    chk(mm == dd, "G5", f"equiv v={v}")
# D_exact 1D Newton certificate at v0=3
bE, dE = newton1d(DEX, 3)
chk(dE == 20, "G5", f"D_exact degree {dE}")
chk(len(bE) == 21, "G5", f"D_exact len {len(bE)}")
chk(bE == DEX_B, "G5", "D_exact b pinned")
chk(all(x >= 0 for x in bE) and bE[0] > 0, "G5", f"D_exact all b>=0, b0={bE[0]}")
for vv in range(3, 130):
    chk(recon1d(bE, 3, vv) == ev1(DEX, vv), "G5", f"D_exact recon v={vv}")
    chk(ev1(DEX, vv) > 0, "G5", f"D_exact>0 v={vv}")
# direct strict v-monotonicity on corners
for v in range(3, 61):
    chk(margin(v+1, v+1) > margin(v, v), "G5", f"corner v-incr v={v}")
GATES.append(("G5-VMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G6-FINAL
chk(margin(3,3) == ANCHOR, "G6", f"anchor margin(3,3) = {margin(3,3)}")
chk(ANCHOR > 1, "G6", "anchor > 1")
chk(S_RATIO == 6*ANCHOR and S_RATIO == Fraction(18779016,2506595), "G6", "s-ratio")
# assembly grid: chain margin(v,c) >= margin(v,v) >= anchor
for v in range(3, 81):
    chk(margin(v, v) >= ANCHOR, "G6", f"chain2 v={v}")
    for c in domain(v):
        m = margin(v, c)
        chk(m >= margin(v, v), "G6", f"chain1 v={v} c={c}")
        chk(m >= ANCHOR, "G6", f"uniform v={v} c={c}")
        if (v, c) != (3, 3):
            chk(m > ANCHOR, "G6", f"strict-uniform v={v} c={c}")
# boundary board (2,0,9) also satisfies the uniform bound (a >= 9 domain)
chk(margin(2,0) > ANCHOR, "G6", f"boundary (2,0) above anchor: {margin(2,0)}")
# uniform integer form: 2506595*s3 >= 18779016*s2 (equality iff (3,3))
for v in range(3, 61):
    for c in domain(v):
        a = a_of(v, c)
        s2 = NumL_a(a,5,v); s3 = NumL_a(a,6,v)
        chk(2506595*s3 >= 18779016*s2, "G6", f"uniform int v={v} c={c}")
        chk(s3 > 6*s2, "G6", f"direct s3>6s2 v={v} c={c}")
for v in (100, 150, 200):
    for c in (0, v//2, v):
        a = a_of(v, c)
        chk(NumL_a(a,6,v) > 6*NumL_a(a,5,v), "G6", f"direct spot v={v} c={c}")
        chk(2506595*NumL_a(a,6,v) >= 18779016*NumL_a(a,5,v), "G6", f"uniform spot v={v} c={c}")
# census worst point = anchor at (3,3)
worst = None
for v in range(3, 81):
    for c in domain(v):
        m = margin(v, c)
        if worst is None or m < worst[0]: worst = (m, v, c)
chk(worst[0] == ANCHOR and worst[1:] == (3,3), "G6", f"census worst {worst}")
GATES.append(("G6-FINAL", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G7-CONSEQ
# v=2 boundary: exactly three M=2 boards, all genuine (s2,s3 > 0)
b2 = [(2, c) for c in domain(2)]
chk(len(b2) == 3 and all(a_of(2,c) == 9-c for c in domain(2)), "G7", "v=2 boards")
chk(min(a_of(2,c) for c in domain(2)) == 7, "G7", "M=2 slice min a = 7 (no a<7 boards)")
for (v,c), mexp in BOUNDARY.items():
    m = margin(v, c)
    chk(m == mexp, "G7", f"boundary ({v},{c}) margin {m}")
    a = a_of(v, c)
    s2 = NumL_a(a,5,v); s3 = NumL_a(a,6,v)
    chk(s2 > 0 and s3 > 0, "G7", f"boundary ({v},{c}) genuine (s2,s3>0)")
chk(margin(2,2) < 1 and margin(2,1) < 1, "G7", "two v=2 failures")
chk(margin(2,0) > 1, "G7", "v=2 c=0 passes")
# OBSERVATIONS (finite censuses, NOT theorems): d6(0) > 0 and 3*s1 > 4*s0
d6viol = 0; s1viol = 0
for v in range(3, 61):
    for c in domain(v):
        a = a_of(v, c)
        s0 = NumL_a(a,3,v); s1 = NumL_a(a,4,v)
        s2 = NumL_a(a,5,v); s3 = NumL_a(a,6,v)
        d6 = s3 - 6*s2 + 15*s1 - 20*s0
        if d6 <= 0: d6viol += 1
        if 3*s1 - 4*s0 <= 0: s1viol += 1
chk(d6viol == 0, "G7", f"d6 census violations = {d6viol}")
chk(s1viol == 0, "G7", f"3s1>4s0 census violations = {s1viol}")
for v in (100, 150):
    for c in (0, v//2, v):
        a = a_of(v, c)
        s0 = NumL_a(a,3,v); s1 = NumL_a(a,4,v)
        s2 = NumL_a(a,5,v); s3 = NumL_a(a,6,v)
        chk(s3-6*s2+15*s1-20*s0 > 0, "G7", f"d6 spot v={v} c={c}")
        chk(3*s1 > 4*s0, "G7", f"3s1>4s0 spot v={v} c={c}")
# d6 split identity (definition-level check)
for v in range(3, 26):
    for c in domain(v):
        a = a_of(v, c)
        s0 = NumL_a(a,3,v); s1 = NumL_a(a,4,v)
        s2 = NumL_a(a,5,v); s3 = NumL_a(a,6,v)
        chk(s3-6*s2+15*s1-20*s0 == (s3-6*s2) + 5*(3*s1-4*s0), "G7", f"d6 split v={v} c={c}")
GATES.append(("G7-CONSEQ", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
result = {
    "theorem": "RAW-STEP-3-M2: s3 > 6*s2 for all M=2 boards v>=3 (c in [0,v], a=3v-c+3); uniform sharp attained bound margin = s3/(6*s2) >= 3129836/2506595 with equality iff (v,c)=(3,3); boundary fully characterized (2 genuine v=2 failures (2,2,7),(2,1,8); (2,0,9) passes above the anchor; sharp threshold a>=9)",
    "kit": "verify_rawstep3_m2.py",
    "lane": "0245z fast lane, K8382 (provisional)",
    "gates": [{"gate": g, "checks": n, "fails": f} for g, n, f in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "all_gates_pass": len(FAILS) == 0,
    "closed_forms": {
        "s2": "(5v)!/(2v+c+2)! * Psi2; Psi2=(5v+1)*Br2-(2v+c-1)(2v+c)(2v+c+1)(2v+c+2)(4v+2c+16), Br2=4(5v)(5v-1)(5v-2)(5v-3)+40(5v)(5v-1)(5v-2)+5(v-c-2)(5v+4)(5v+3)(5v+2)",
        "s3": "(6v)!/(3v+c+3)! * Psi3; Psi3=(6v+1)(6v+2)*Br3-(3v+c-1)(3v+c)(3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+26), Br3=4(6v)(6v-1)(6v-2)(6v-3)+60(6v)(6v-1)(6v-2)+6(v-c-3)(6v+5)(6v+4)(6v+3)",
        "margin": "(6v)!*(2v+c+2)!*Psi3 / (6*(5v)!*(3v+c+3)!*Psi2)",
    },
    "certificates": {
        "psi3_quadrant_2d": {"coords": "v=c+2+e covers c<=v-2", "degree": 6,
                              "b00": tabQ[(0,0)], "all_nonneg": True,
                              "nonzero_count": len(PSI3_Q_B)},
        "psi2_quadrant_2d": {"coords": "v=c+2+e covers c<=v-2", "degree": 5,
                             "b00": tabQ2[(0,0)], "all_nonneg": True,
                             "nonzero_count": len(PSI2_Q_B)},
        "psi_strips_1d": {f"{nm}_c=v-{k}": {"v0": bb[0], "degree": d,
                          "b0": bb[1][0]} for nm, S, d in
                          [("psi3", PSI3_STRIPS, 6), ("psi2", PSI2_STRIPS, 5)]
                          for k, bb in S.items()},
        "delta_quadrant_2d": {"coords": "v=c+2+e covers steps c<=v-2", "degree": 12,
                              "b00": tabD[(0,0)], "all_nonneg": True,
                              "nonzero_count": len(DELTA_Q_B)},
        "delta_strips_1d": {"c=v-1": {"v0": 3, "degree": 12,
                            "b0": DELTA_STRIPS[1][1][0]}},
        "vmono_d_exact_1d": {"form": "NUM_X-DEN_X, NUM_X=(6v+1..6v+6)(3v+3)(3v+4)(3v+5)Psi3(v+1,v+1)Psi2(v,v), DEN_X=(5v+1..5v+5)(4v+4)(4v+5)(4v+6)(4v+7)Psi3(v,v)Psi2(v+1,v+1)",
                              "degree": 20, "v0": 3, "b0": bE[0], "all_nonneg": True},
    },
    "uniform_constant": {"margin_bound": "3129836/2506595",
                          "s3_over_s2_bound": "18779016/2506595",
                          "sharp": True, "attained": True,
                          "attained_at": "(v,c)=(3,3)",
                          "note": "strict R-MONO (Delta>0 everywhere via all-nonneg Newton certificates with positive b00/b0) and strict V-MONO (D_exact>0) give unique attainment; the boundary board (2,0,9) also exceeds the anchor, so the uniform bound holds on the full a>=9 M=2 domain"},
    "boundary": {"v2_failures": {"(2,2,a=7)": "10234/15705", "(2,1,a=8)": "16478/16525"},
                  "v2_pass": {"(2,0,a=9)": "19679/13248"},
                  "genuine": "all three v=2 boards have s2>0 and s3>0",
                  "no_a_below_7": "min a in the M=2 slice is 2v+3 >= 7",
                  "sharp_threshold": "a >= 9"},
    "consequences": {
        "d6_observation": "d6(0)=s3-6s2+15s1-20s0 = (s3-6s2)+5(3s1-4s0) > 0 on v in [3,60] all c + spots (CENSUS, not theorem); 3s1>4s0 census-clean; with 3s1>4s0 the theorem gives d6(0) > 0 (conditional tie to the K8365 ROW-0-DOMINANCE row-0 chain, n=3, M=2 form)",
    },
    "rawstep3_status": "M=0 PROVED (K8380, uniform sharp 4096/729); M=1 PROVED (K8381, uniform sharp attained margin 149990/133437, s3/s2 749950/133437); M=2 PROVED (this, uniform sharp attained margin 3129836/2506595, s3/s2 18779016/2506595, sharp threshold a>=9, boundary fully characterized); M>=3 census-only (K8380: M=3 v in [2,25] clean, M=4 v in [2,12], M=7 v in [2,8] clean)",
    "deterministic": True,
    "elapsed_seconds": round(elapsed, 2),
}
if FAILS:
    result["fail_samples"] = FAILS[:20]
print(json.dumps(result, indent=1))
if FAILS:
    print("FAILURES:", *FAILS[:20], sep="\n  ")
    sys.exit(1)
