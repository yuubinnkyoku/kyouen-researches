#!/usr/bin/env python3
"""verify_rawstep3_m3.py - Theorem RAW-STEP-3-M3 (K8383 kit, 0245z fast lane).
Closes the M=3 slice of conjecture RAW-STEP-3 (K8380 census form) and
gives a SHARP ATTAINED uniform constant.  This slice has NO boundary
exceptions: the inequality holds on the ENTIRE M=3 slice.

THEOREM RAW-STEP-3-M3 (proved by this kit):
  For every M = 3 board on the framework domain, i.e. for every
  v >= 2 and every c in [0, v] (a = 4v-c+4 in [3v+4, 4v+4],
  r = v-c), with s_u = NumL_a(a, M+1+u, v) = NumL_a(a, 4+u, v):
      s3 > 7*s2,
  and moreover the uniform bound holds with a SHARP constant that
  is ATTAINED (uniquely) at (v,c) = (2,2) (the board a = 10):
      margin := s3/(7*s2) >= 149591/140085     (~ 1.06786),
  i.e. s3/s2 >= 1047137/140085, with equality iff (v,c) = (2,2).
  Unlike M = 1 (three a=6 failures) and M = 2 (two v=2 failures),
  the M = 3 slice is clean everywhere; the K8380 census worst
  point (v,r,a) = (2,0,10) IS the anchor.  With K8380 (M=0),
  K8381 (M=1) and K8382 (M=2), this resolves RAW-STEP-3 for
  M in {0,1,2,3}.

PROOF STRUCTURE (all steps machine-verified, exact Fractions):
  (A) Closed forms (G2), all exact identities on the domain
      (verified against the raw engine on v in [2,40] all c plus
      spots, 0 mismatches; NO extra denominator beyond the
      factorial ratio in either):
        s2 = (6v)!/(2v+c+2)! * Psi2,
             Psi2 = (6v+1)(6v+2)*Br2 - (2v+c-2)(2v+c-1)(2v+c)
                              *(2v+c+1)(2v+c+2)*(4v+2c+24),
             Br2 = 4(6v)(6v-1)(6v-2)(6v-3)
                 + 60(6v)(6v-1)(6v-2)
                 + 6(2v-c-2)(6v+5)(6v+4)(6v+3),
        s3 = (7v)!/(3v+c+3)! * Psi3,
             Psi3 = (7v+1)(7v+2)(7v+3)*Br3
                  - (3v+c-2)(3v+c-1)(3v+c)(3v+c+1)(3v+c+2)
                    *(3v+c+3)*(6v+2c+36),
             Br3 = 4(7v)(7v-1)(7v-2)(7v-3)
                 + 84(7v)(7v-1)(7v-2)
                 + 7(2v-c-3)(7v+6)(7v+5)(7v+4).
      (M = 3: t = 4+u, w = (M-2)v+r-u = 2v-c-u.)
  (B) margin(v,c) = s3/(7*s2)
        = (7v)!*(2v+c+2)!*Psi3(v,c)
          / (7*(6v)!*(3v+c+3)!*Psi2(v,c))          (exact identity).
  (C) Positivity (G3): Psi2 > 0 and Psi3 > 0 on the whole domain,
      each by ONE quadrant 2D Newton certificate in coordinates
      v = c+1+e (covers c <= v-1; Psi3: total degree 7, ALL 36
      nonzero b >= 0, b00 = 6441120; Psi2: total degree 6, ALL 28
      nonzero b >= 0, b00 = 483840; reconstructions exact) plus
      ONE strip c = v (1D Newton at v0 = 2; degrees 7 and 6;
      ALL b >= 0; b0 = 927924480 and 22821120).  Coverage is
      exhaustive on v >= 2 (machine-checked).
  (D) R-MONO (G4): with all factors positive,
        margin(v,c+1) <= margin(v,c)  iff
        Delta(v,c) := (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
                      - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c)  >= 0
      (same shape as M=1/M=2).  The single quadrant certificate
      v = c+1+e (total degree 14, ALL 120 nonzero b >= 0,
      b00 = 12458722752000, recon exact) covers EVERY step point
      c in [0, v-1], v >= 2 -- NO strips are needed for Delta.
      Every covered point has Delta >= b00 > 0, so R-MONO is
      STRICT: margin(v,c) > margin(v,c+1).
  (E) V-MONO (G5): margin(v+1,v+1) >= margin(v,v) iff
        NUM_X >= DEN_X, where (exact cross-multiplied comparison)
        NUM_X = (7v+1)(7v+2)(7v+3)(7v+4)(7v+5)(7v+6)(7v+7)
                *(3v+3)(3v+4)(3v+5)*Psi3(v+1,v+1)*Psi2(v,v),
        DEN_X = (6v+1)(6v+2)(6v+3)(6v+4)(6v+5)(6v+6)
                *(4v+4)(4v+5)(4v+6)(4v+7)
                *Psi3(v,v)*Psi2(v+1,v+1).
      D_exact := NUM_X - DEN_X has a 1D Newton certificate at
      v0 = 2 (degree 23, ALL 24 coefficients >= 0,
      b0 = 97696032434931564026265600000), so V-MONO holds
      STRICTLY for all v >= 2 (the corner chain starts at (2,2)).
  (F) FINAL (G6): for v >= 2, c in [0, v]:
        margin(v,c) > margin(v,v)  (c < v; strict R-MONO chain)
        margin(v,v) >= margin(2,2) = 149591/140085 > 1
        (strict V-MONO induction, equality only at v=2),
      with margin = 149591/140085 exactly at (2,2) and nowhere
      else.  QED.
  Consequences (G7): OBSERVATIONS (finite censuses, NOT theorems):
      d7(0) = s3-7*s2+21*s1-35*s0 > 0 and 3*s1 > 5*s0 on
      v in [2,60] all c + spots.  Note
      d7(0) = (s3-7*s2) + 7*(3*s1-5*s0): with 3*s1 > 5*s0 the
      theorem would give d7(0) > 0 outright (conditional tie to
      the K8365 ROW-0-DOMINANCE row-0 chain, n=3, M=3 form).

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

def a_of(v, c):                       # M = 3 board label
    return 4*v - c + 4
def domain(v):                        # M = 3, all v >= 2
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

# --------------------------------------------- Psi2, Psi3 (new, M=3), Delta
T6 = pcon(6, V)
f2 = pmul(pmul(pmul(T6, padd(T6, K(-1))), padd(T6, K(-2))), padd(T6, K(-3)))
g2 = pmul(pmul(T6, padd(T6, K(-1))), padd(T6, K(-2)))
r3f2 = pmul(pmul(padd(T6, K(5)), padd(T6, K(4))), padd(T6, K(3)))   # (N-1)(N-2)(N-3), N=6v+6
W2 = padd(pcon(2,V), pcon(-1,C), K(-2))                             # 2v-c-2
BR2 = padd(pcon(4, f2), pcon(60, g2), pcon(6, pmul(r3f2, W2)))
Tc = padd(pcon(2,V), C)
D2S = pmul(pmul(pmul(padd(Tc, K(-2)), padd(Tc, K(-1))), Tc),
           pmul(padd(Tc, K(1)), padd(Tc, K(2))))                     # (2v+c-2)..(2v+c+2)
PSI2 = padd(pmul(pmul(padd(T6, K(1)), padd(T6, K(2))), BR2),
            pcon(-1, pmul(D2S, padd(pcon(4,V), pcon(2,C), K(24)))))
T7 = pcon(6+1, V)
f3 = pmul(pmul(pmul(T7, padd(T7, K(-1))), padd(T7, K(-2))), padd(T7, K(-3)))
g3 = pmul(pmul(T7, padd(T7, K(-1))), padd(T7, K(-2)))
r3f3 = pmul(pmul(padd(T7, K(6)), padd(T7, K(5))), padd(T7, K(4)))   # (N-1)(N-2)(N-3), N=7v+7
W3 = padd(pcon(2,V), pcon(-1,C), K(-3))                             # 2v-c-3
BR3 = padd(pcon(4, f3), pcon(84, g3), pcon(7, pmul(r3f3, W3)))
S3 = padd(pcon(3,V), C)
D6P = pmul(pmul(pmul(pmul(padd(S3, K(-2)), padd(S3, K(-1))), S3), padd(S3, K(1))),
           pmul(padd(S3, K(2)), padd(S3, K(3))))                    # (3v+c-2)..(3v+c+3)
PSI3 = padd(pmul(pmul(pmul(padd(T7, K(1)), padd(T7, K(2))), padd(T7, K(3))), BR3),
            pcon(-1, pmul(D6P, padd(pcon(6,V), pcon(2,C), K(36)))))
Cp = padd(C, K(1))
DELTA = padd(
    pmul(pmul(padd(pcon(3,V), C, K(4)), PSI3), subst(PSI2, V, Cp)),
    pcon(-1, pmul(pmul(padd(pcon(2,V), C, K(3)), subst(PSI3, V, Cp)), PSI2)),
)
# quadrant coordinates v = c+1+e (new c in the v slot -- K8380/K8381/
# K8382 convention)
NWC = {(1,0): 1}; NWE = {(0,1): 1}
VQ = padd(NWC, K(1), NWE)
PSI3_Q = subst(PSI3, VQ, NWC)
PSI2_Q = subst(PSI2, VQ, NWC)
DELTA_Q = subst(DELTA, VQ, NWC)
# V-MONO exact comparison polynomials
Vp = padd(V, K(1))
P21 = to1d(subst(PSI2, Vp, Vp)); P31 = to1d(subst(PSI3, Vp, Vp))
P20 = to1d(subst(PSI2, V, V));   P30 = to1d(subst(PSI3, V, V))
FAC_NUM = mul1(*[lin1(k,7) for k in range(1,8)],
               lin1(3,3), lin1(4,3), lin1(5,3))
FAC_DEN = mul1(*[lin1(k,6) for k in range(1,7)],
               lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4))
NUM_X = mul1(FAC_NUM, P31, P20)
DEN_X = mul1(FAC_DEN, P30, P21)
DEX = {}
for (i,), x in NUM_X.items(): DEX[(i,)] = DEX.get((i,), 0) + x
for (i,), x in DEN_X.items(): DEX[(i,)] = DEX.get((i,), 0) - x
DEX = {k: x for k, x in DEX.items() if x != 0}

# ------------------------------------------------- pinned certificate constants
PSI3_Q_B = {(0,0):6441120,
            (0,1):1326578400,
            (0,2):16897970880,
            (0,3):76537782720,
            (0,4):166289044320,
            (0,5):188847015840,
            (0,6):108399800880,
            (0,7):24881895360,
            (1,0):1126571040,
            (1,1):15572823840,
            (1,2):72468506880,
            (1,3):159564303360,
            (1,4):182651474880,
            (1,5):105393405600,
            (1,6):24281596080,
            (2,0):14224724640,
            (2,1):68350635360,
            (2,2):152780806080,
            (2,3):176414837760,
            (2,4):102371497200,
            (2,5):23678847360,
            (3,0):64156649760,
            (3,1):145910550240,
            (3,2):170120079360,
            (3,3):99328360320,
            (3,4):23072832720,
            (4,0):138912681600,
            (4,1):163743269760,
            (4,2):96256193040,
            (4,3):22462463520,
            (5,0):157250822400,
            (5,1):93144350880,
            (5,2):21846288240,
            (6,0):89978318640,
            (6,1):21222371520,
            (7,0):20588132880}   # deg=7 count=36 b00=6441120
PSI2_Q_B = {(0,0):483840,
            (0,1):31466880,
            (0,2):256507200,
            (0,3):784084320,
            (0,4):1123706880,
            (0,5):766609920,
            (0,6):201461760,
            (1,0):26948880,
            (1,1):236465280,
            (1,2):742063680,
            (1,3):1077755040,
            (1,4):741173760,
            (1,5):195816960,
            (2,0):216120960,
            (2,1):699611040,
            (2,2):1031464800,
            (2,3):715599360,
            (2,4):190149120,
            (3,0):656391600,
            (3,1):984616560,
            (3,2):689808960,
            (3,3):184446720,
            (4,0):936852480,
            (4,1):663681600,
            (4,2):178692480,
            (5,0):637029360,
            (5,1):172860480,
            (6,0):166911840}   # deg=6 count=28 b00=483840
DELTA_Q_B = {(0,0):12458722752000,
            (0,1):112267173778905600,
            (0,2):22950350561934028800,
            (0,3):955981887654323174400,
            (0,4):15803824113418978828800,
            (0,5):136340671451547484454400,
            (0,6):705438108566375831136000,
            (0,7):2366289979111234746259200,
            (0,8):5376722853773551382323200,
            (0,9):8454163108857721055539200,
            (0,10):9223827649185968024371200,
            (0,11):6863644284949556729856000,
            (0,12):3326742886626233922355200,
            (0,13):947590450466707714867200,
            (0,14):120426316363027080806400,
            (1,0):80766272862374400,
            (1,1):19407497638721472000,
            (1,2):855056212149675110400,
            (1,3):14536367382612597580800,
            (1,4):127517628553914094272000,
            (1,5):667139884780876003123200,
            (1,6):2255552185770975219206400,
            (1,7):5155452433529116394054400,
            (1,8):8143495628760151833600000,
            (1,9):8917487612168818991616000,
            (1,10):6655595882310107731353600,
            (1,11):3233962476820975244083200,
            (1,12):923109229329058617753600,
            (1,13):117527509508258974924800,
            (2,0):16116808069139904000,
            (2,1):758843079580276185600,
            (2,2):13313455228412933529600,
            (2,3):118945152589168070323200,
            (2,4):629759133520069977849600,
            (2,5):2147117322577751720582400,
            (2,6):4938259288347852693004800,
            (2,7):7837978773037064643532800,
            (2,8):8615771928818748313804800,
            (2,9):6450434295303530291558400,
            (2,10):3142374643668253296844800,
            (2,11):898921394807050989158400,
            (2,12):114661269137080015257600,
            (3,0):667124975927056550400,
            (3,1):12133105069458805286400,
            (3,2):110613113167122220032000,
            (3,3):593262639482194102579200,
            (3,4):2040910811545568545094400,
            (3,5):4725024907992590415916800,
            (3,6):7537477521744102886732800,
            (3,7):8318570706516523183718400,
            (3,8):6248097023966627493888000,
            (3,9):3051955754260006328985600,
            (3,10):875021602371830374809600,
            (3,11):111827047744798422220800,
            (4,0):10993238385375685824000,
            (4,1):102510518820541009113600,
            (4,2):557613894045396843648000,
            (4,3):1936850293330309976371200,
            (4,4):4515618284736677637120000,
            (4,5):7241842732986297363916800,
            (4,6):8025762762009166765651200,
            (4,7):6048515292442995191097600,
            (4,8):2962679862536751716352000,
            (4,9):851403998248014545510400,
            (4,10):109024247065804613222400,
            (5,0):94625936925754273804800,
            (5,1):522773856665051353689600,
            (5,2):1834846595890222507084800,
            (5,3):4309896766633622280345600,
            (5,4):6950911633231845963801600,
            (5,5):7737215768996269376217600,
            (5,6):5851614038645582246188800,
            (5,7):2874518681449622658796800,
            (5,8):828062209448637688627200,
            (5,9):106252216797265343078400,
            (6,0):488702143111801282675200,
            (6,1):1734805322742099094502400,
            (6,2):4107707584215719860454400,
            (6,3):6664508854503854364864000,
            (6,4):7452786733090699659321600,
            (6,5):5657312044263155649004800,
            (6,6):2787441595913826519091200,
            (6,7):804989341014204069964800,
            (6,8):103510253906668888473600,
            (7,0):1636629225957624729600000,
            (7,1):3908890217102766298099200,
            (7,2):6382448146114977253363200,
            (7,3):7172322867377522904268800,
            (7,4):5465522235548113714886400,
            (7,5):2701415725217091701280000,
            (7,6):782177981966833060224000,
            (7,7):100797602645025657100800,
            (8,0):3713279814739079206272000,
            (8,1):6104534920676386304947200,
            (8,2):6895662958038586819852800,
            (8,3):5276152191338324689881600,
            (8,4):2616406045085596435660800,
            (8,5):759620221733893782528000,
            (8,6):98113455405483672268800,
            (9,0):5830569838877102015155200,
            (9,1):6622639331783010923520000,
            (9,2):5089104902870953226841600,
            (9,3):2532375581648645968704000,
            (9,4):737307679112733760819200,
            (9,5):95456954590144774502400,
            (10,0):6353080567321227429312000,
            (10,1):4904279840876954250585600,
            (10,2):2449285692251955117926400,
            (10,3):715231546263366747955200,
            (10,4):92827195677579067084800,
            (11,0):4721574400169232620044800,
            (11,1):2367096451670584892966400,
            (11,2):693382650760946716416000,
            (11,3):90223231722026046336000,
            (12,0):2285767167055757799321600,
            (12,1):671751539455490294169600,
            (12,2):87644079565241349427200,
            (13,0):650328588825210834739200,
            (13,1):85088728106856252979200,
            (14,0):82556149063355147980800}   # deg=14 count=120 b00=12458722752000
PSI3_STRIP_CV = [927924480, 13973682240, 74117151360, 195989693760, 289624608000, 244052786880, 109932212880, 20588132880]   # v0=2 deg=7
PSI2_STRIP_CV = [22821120, 222335280, 828662400, 1545032880, 1547112960, 797992560, 166911840]   # v0=2 deg=6
DEX_B = [97696032434931564026265600000, 154859465196223260219873165312000, 38173593509635459649328546840576000, 3092601272080792762178586565410816000, 116855314330521910143721656921882624000, 2495259321931480442869658812730572800000, 33835535074957750022725857795093516288000, 314354163263892919714275964515837333504000, 2107754460573365911751074191610841186304000, 10580434833623832798780529669565141729280000, 40822572366738321507389474987761498152960000, 123370460621324129988190110470885304459264000, 295921274174059982989491152192323365322752000, 568247002272506287727365630087241240297472000, 877584368183288270757741772693215904530432000, 1090847755519073427204461858970560435159040000, 1087822105637445156502834605863917746388992000, 863487698219834512220312275477093429149696000, 538112318410477585319081301426376232534016000, 257494803620961393843010939556443753021440000, 91305894217076238550769518955479471226880000, 22597520740023074070534076400840011284480000, 3484243867541785903410222104231510016000000, 251955403075073120183857070542503936000000]   # v0=2 deg=23 len=24

ANCHOR = Fraction(149591, 140085)
S_RATIO = Fraction(1047137, 140085)     # = 7*ANCHOR, reduced

# ------------------------------------------------------------- closed forms
def s2_cf(v, c):
    return Fraction(factorial(6*v), factorial(2*v+c+2)) * pev2(PSI2, v, c)
def s3_cf(v, c):
    return Fraction(factorial(7*v), factorial(3*v+c+3)) * pev2(PSI3, v, c)
def margin(v, c):
    a = a_of(v, c)
    return Fraction(NumL_a(a, 7, v), 7*NumL_a(a, 6, v))
def margin_cf(v, c):
    return Fraction(factorial(7*v)*factorial(2*v+c+2)*pev2(PSI3, v, c),
                    7*factorial(6*v)*factorial(3*v+c+3)*pev2(PSI2, v, c))

# ============================================================== G1-REG
t0 = time.time()
for v in range(2, 26):
    for c in domain(v):
        a = a_of(v, c)
        g = geom(a, 0, v)
        chk(g['M'] == 3 and g['r'] == v-c, "G1", f"M/r v={v} c={c}")
        chk(3*v+4 <= a <= 4*v+4, "G1", f"a range v={v} c={c}")
        chk(a >= 10, "G1", f"M=3 slice min a = 3v+4 >= 10 v={v} c={c}")
        for u in (0, 1, 2, 3):
            t = 4+u
            s = NumL_a(a, t, v)
            gg = geom(a, u, v)
            chk(gg['t'] == t, "G1", f"t convention v={v} c={c} u={u}")
            chk(gg['w'] == 2*v-c-u, "G1", f"w convention v={v} c={c} u={u}")
            t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
            chk(s == gg['P']*gg['Br'] - (2*t5+t6), "G1", f"TAIL-5TERM v={v} c={c} u={u}")
# cross-M anchors: the same engine + decomposition serves other slices
for (v, M, r) in [(2,1,2),(3,1,0),(2,2,0),(2,7,0)]:
    a = M*(v+1)+r+1
    for u in (1, 2, 3):
        t = M+1+u
        s = NumL_a(a, t, v)
        g = geom(a, u, v)
        t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
        chk(s == g['P']*g['Br'] - (2*t5+t6), "G1", f"anchor M={M} v={v} r={r} u={u}")
# published-value anchors (K8379 / K8380 / K8381 / K8382)
chk(Fraction(NumL_a(6,4,2), 4*NumL_a(6,3,2)) == Fraction(343,165), "G1", "K8379 anchor (2,0,6)")
chk(Fraction(NumL_a(6,5,2), 5*NumL_a(6,4,2)) == Fraction(3645,5488), "G1", "K8380 M1 a=6 (2,0)")
chk(Fraction(NumL_a(7,5,5), 5*NumL_a(7,4,5)) == Fraction(149990,133437), "G1", "K8381 M1 anchor (5,5,7)")
chk(Fraction(NumL_a(7,6,2), 6*NumL_a(7,5,2)) == Fraction(10234,15705), "G1", "K8380/K8382 M2 (2,2,7)")
chk(Fraction(NumL_a(8,6,2), 6*NumL_a(8,5,2)) == Fraction(16478,16525), "G1", "K8380/K8382 M2 (2,1,8)")
chk(Fraction(NumL_a(9,6,2), 6*NumL_a(9,5,2)) == Fraction(19679,13248), "G1", "K8380/K8382 M2 (2,0,9)")
chk(Fraction(NumL_a(9,6,3), 6*NumL_a(9,5,3)) == Fraction(3129836,2506595), "G1", "K8382 M2 anchor (3,3,9)")
chk(margin(2,2) == Fraction(149591,140085), "G1", "K8380 M3 census worst (2,2,10)")
GATES.append(("G1-REG", CHECKS, len(FAILS))); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G2-CF
for v in range(2, 41):
    for c in domain(v):
        a = a_of(v, c)
        chk(s2_cf(v,c) == NumL_a(a,6,v), "G2", f"s2 cf v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,7,v), "G2", f"s3 cf v={v} c={c}")
        chk(s2_cf(v,c) > 0 and s3_cf(v,c) > 0, "G2", f"positivity v={v} c={c}")
for v in (60, 80, 100):
    for c in (0, v//2, v):
        a = a_of(v, c)
        chk(s2_cf(v,c) == NumL_a(a,6,v), "G2", f"s2 spot v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,7,v), "G2", f"s3 spot v={v} c={c}")
GATES.append(("G2-CF", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G3-POS
# Psi3 quadrant 2D Newton certificate (covers c <= v-1)
degQ = max(i+j for (i,j) in PSI3_Q)
tabQ = newton2d(PSI3_Q, degQ+2)
chk(degQ == 7, "G3", f"PSI3_Q degree {degQ}")
for (i,j), val in tabQ.items():
    chk(val >= 0, "G3", f"PSI3_Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ:
        chk(val == 0, "G3", f"PSI3_Q b({i},{j}) == 0 (degree)")
    if (i,j) in PSI3_Q_B:
        chk(val == PSI3_Q_B[(i,j)], "G3", f"PSI3_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G3", f"PSI3_Q b({i},{j}) zero pinned")
chk(len(PSI3_Q_B) == 36, "G3", f"PSI3_Q pinned count {len(PSI3_Q_B)}")
chk(tabQ[(0,0)] == 6441120, "G3", f"PSI3_Q b00 = {tabQ[(0,0)]}")
for c_ in range(0, 15):
    for e_ in range(0, 15):
        chk(recon2d(tabQ, c_, e_) == pev2(PSI3_Q, c_, e_), "G3", f"PSI3_Q recon c={c_} e={e_}")
# Psi2 quadrant 2D Newton certificate (covers c <= v-1)
degQ2 = max(i+j for (i,j) in PSI2_Q)
tabQ2 = newton2d(PSI2_Q, degQ2+2)
chk(degQ2 == 6, "G3", f"PSI2_Q degree {degQ2}")
for (i,j), val in tabQ2.items():
    chk(val >= 0, "G3", f"PSI2_Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ2:
        chk(val == 0, "G3", f"PSI2_Q b({i},{j}) == 0 (degree)")
    if (i,j) in PSI2_Q_B:
        chk(val == PSI2_Q_B[(i,j)], "G3", f"PSI2_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G3", f"PSI2_Q b({i},{j}) zero pinned")
chk(len(PSI2_Q_B) == 28, "G3", f"PSI2_Q pinned count {len(PSI2_Q_B)}")
chk(tabQ2[(0,0)] == 483840, "G3", f"PSI2_Q b00 = {tabQ2[(0,0)]}")
for c_ in range(0, 14):
    for e_ in range(0, 14):
        chk(recon2d(tabQ2, c_, e_) == pev2(PSI2_Q, c_, e_), "G3", f"PSI2_Q recon c={c_} e={e_}")
# strips c = v (k = 0) at v0 = 2 (both Psi2 and Psi3)
for name, P, bexp, dexp in [("PSI3", PSI3, PSI3_STRIP_CV, 7), ("PSI2", PSI2, PSI2_STRIP_CV, 6)]:
    Pk = to1d(subst(P, V, V))
    b, d = newton1d(Pk, 2)
    chk(d == dexp, "G3", f"{name} strip c=v degree {d}")
    chk(b == bexp, "G3", f"{name} strip c=v b pinned")
    chk(all(x >= 0 for x in b) and b[0] > 0, "G3", f"{name} strip c=v all b>=0")
    for vv in range(2, 27):
        chk(recon1d(b, 2, vv) == ev1(Pk, vv), "G3", f"{name} strip c=v recon v={vv}")
# coverage: every domain point v >= 2 is quadrant (c <= v-1) or strip c=v
for v in range(2, 61):
    for c in domain(v):
        cov = (c <= v-1) or (c == v)
        chk(cov, "G3", f"coverage v={v} c={c}")
        chk(pev2(PSI3, v, c) > 0, "G3", f"PSI3>0 v={v} c={c}")
        chk(pev2(PSI2, v, c) > 0, "G3", f"PSI2>0 v={v} c={c}")
GATES.append(("G3-POS", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G4-RMONO
# exact margin identity
for v in range(2, 36):
    for c in domain(v):
        chk(margin(v,c) == margin_cf(v,c), "G4", f"margin identity v={v} c={c}")
# step ratio identity + equivalence iff + Delta > 0
for v in range(2, 46):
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
# Delta quadrant certificate (covers EVERY step point c <= v-1; no strips)
degD = max(i+j for (i,j) in DELTA_Q)
tabD = newton2d(DELTA_Q, degD+2)
chk(degD == 14, "G4", f"DELTA_Q degree {degD}")
for (i,j), val in tabD.items():
    chk(val >= 0, "G4", f"DELTA_Q b({i},{j}) >= 0 (={val})")
    if i+j > degD:
        chk(val == 0, "G4", f"DELTA_Q b({i},{j}) == 0 (degree)")
    if (i,j) in DELTA_Q_B:
        chk(val == DELTA_Q_B[(i,j)], "G4", f"DELTA_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G4", f"DELTA_Q b({i},{j}) zero pinned")
chk(len(DELTA_Q_B) == 120, "G4", f"DELTA_Q pinned count {len(DELTA_Q_B)}")
chk(tabD[(0,0)] == 12458722752000, "G4", f"DELTA_Q b00 = {tabD[(0,0)]}")
for c_ in range(0, 16):
    for e_ in range(0, 16):
        chk(recon2d(tabD, c_, e_) == pev2(DELTA_Q, c_, e_), "G4", f"DELTA_Q recon c={c_} e={e_}")
# coverage: every step point (c <= v-1) is inside the quadrant region
for v in range(2, 61):
    for c in steps(v):
        cov = (c <= v-1)
        chk(cov, "G4", f"Delta coverage v={v} c={c}")
# direct strict c-monotonicity grid
for v in range(2, 61):
    for c in steps(v):
        chk(margin(v, c+1) < margin(v, c), "G4", f"margin c-decr v={v} c={c}")
GATES.append(("G4-RMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G5-VMONO
# exact corner ratio identity
for v in range(2, 41):
    rat = Fraction(margin(v+1, v+1), margin(v, v))
    rat_cf = Fraction(ev1(NUM_X, v), ev1(DEN_X, v))
    chk(rat == rat_cf, "G5", f"corner ratio identity v={v}")
    chk(ev1(DEN_X, v) > 0, "G5", f"DEN_X>0 v={v}")
    mm = margin(v+1, v+1) >= margin(v, v)
    dd = ev1(DEX, v) >= 0
    chk(mm == dd, "G5", f"equiv v={v}")
# D_exact 1D Newton certificate at v0=2
bE, dE = newton1d(DEX, 2)
chk(dE == 23, "G5", f"D_exact degree {dE}")
chk(len(bE) == 24, "G5", f"D_exact len {len(bE)}")
chk(bE == DEX_B, "G5", "D_exact b pinned")
chk(all(x >= 0 for x in bE) and bE[0] > 0, "G5", f"D_exact all b>=0, b0={bE[0]}")
for vv in range(2, 130):
    chk(recon1d(bE, 2, vv) == ev1(DEX, vv), "G5", f"D_exact recon v={vv}")
    chk(ev1(DEX, vv) > 0, "G5", f"D_exact>0 v={vv}")
# direct strict v-monotonicity on corners
for v in range(2, 61):
    chk(margin(v+1, v+1) > margin(v, v), "G5", f"corner v-incr v={v}")
GATES.append(("G5-VMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G6-FINAL
chk(margin(2,2) == ANCHOR, "G6", f"anchor margin(2,2) = {margin(2,2)}")
chk(ANCHOR > 1, "G6", "anchor > 1")
chk(S_RATIO == 7*ANCHOR and S_RATIO == Fraction(1047137,140085), "G6", "s-ratio")
# assembly grid: chain margin(v,c) >= margin(v,v) >= anchor
for v in range(2, 81):
    chk(margin(v, v) >= ANCHOR, "G6", f"chain2 v={v}")
    for c in domain(v):
        m = margin(v, c)
        chk(m >= margin(v, v), "G6", f"chain1 v={v} c={c}")
        chk(m >= ANCHOR, "G6", f"uniform v={v} c={c}")
        if (v, c) != (2, 2):
            chk(m > ANCHOR, "G6", f"strict-uniform v={v} c={c}")
# uniform integer form: 140085*s3 >= 1047137*s2 (equality iff (2,2))
for v in range(2, 61):
    for c in domain(v):
        a = a_of(v, c)
        s2 = NumL_a(a,6,v); s3 = NumL_a(a,7,v)
        chk(140085*s3 >= 1047137*s2, "G6", f"uniform int v={v} c={c}")
        chk(s3 > 7*s2, "G6", f"direct s3>7s2 v={v} c={c}")
for v in (100, 150, 200):
    for c in (0, v//2, v):
        a = a_of(v, c)
        chk(NumL_a(a,7,v) > 7*NumL_a(a,6,v), "G6", f"direct spot v={v} c={c}")
        chk(140085*NumL_a(a,7,v) >= 1047137*NumL_a(a,6,v), "G6", f"uniform spot v={v} c={c}")
# census worst point = anchor at (2,2)
worst = None
for v in range(2, 81):
    for c in domain(v):
        m = margin(v, c)
        if worst is None or m < worst[0]: worst = (m, v, c)
chk(worst[0] == ANCHOR and worst[1:] == (2,2), "G6", f"census worst {worst}")
GATES.append(("G6-FINAL", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G7-CONSEQ
# the M=3 slice is CLEAN: no a-threshold and no boundary exceptions
chk(min(a_of(v,c) for v in range(2,26) for c in domain(v)) == 10, "G7", "M=3 min a = 10 at (2,2)")
chk(margin(2,2) == ANCHOR, "G7", "worst IS in-domain anchor (2,2,10)")
# OBSERVATIONS (finite censuses, NOT theorems): d7(0) > 0 and 3*s1 > 5*s0
d7viol = 0; s1viol = 0
for v in range(2, 61):
    for c in domain(v):
        a = a_of(v, c)
        s0 = NumL_a(a,4,v); s1 = NumL_a(a,5,v)
        s2 = NumL_a(a,6,v); s3 = NumL_a(a,7,v)
        d7 = s3 - 7*s2 + 21*s1 - 35*s0
        if d7 <= 0: d7viol += 1
        if 3*s1 - 5*s0 <= 0: s1viol += 1
chk(d7viol == 0, "G7", f"d7 census violations = {d7viol}")
chk(s1viol == 0, "G7", f"3s1>5s0 census violations = {s1viol}")
for v in (100, 150):
    for c in (0, v//2, v):
        a = a_of(v, c)
        s0 = NumL_a(a,4,v); s1 = NumL_a(a,5,v)
        s2 = NumL_a(a,6,v); s3 = NumL_a(a,7,v)
        chk(s3-7*s2+21*s1-35*s0 > 0, "G7", f"d7 spot v={v} c={c}")
        chk(3*s1 > 5*s0, "G7", f"3s1>5s0 spot v={v} c={c}")
# d7 split identity (definition-level check)
for v in range(2, 26):
    for c in domain(v):
        a = a_of(v, c)
        s0 = NumL_a(a,4,v); s1 = NumL_a(a,5,v)
        s2 = NumL_a(a,6,v); s3 = NumL_a(a,7,v)
        chk(s3-7*s2+21*s1-35*s0 == (s3-7*s2) + 7*(3*s1-5*s0), "G7", f"d7 split v={v} c={c}")
GATES.append(("G7-CONSEQ", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
result = {
    "theorem": "RAW-STEP-3-M3: s3 > 7*s2 for ALL M=3 boards v>=2 (c in [0,v], a=4v-c+4 in [3v+4,4v+4]); uniform sharp attained bound margin = s3/(7*s2) >= 149591/140085 with equality iff (v,c)=(2,2); the slice is clean everywhere (no boundary exceptions; the K8380 census worst (2,0,10) IS the anchor)",
    "kit": "verify_rawstep3_m3.py",
    "lane": "0245z fast lane, K8383 (provisional)",
    "gates": [{"gate": g, "checks": n, "fails": f} for g, n, f in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "all_gates_pass": len(FAILS) == 0,
    "closed_forms": {
        "s2": "(6v)!/(2v+c+2)! * Psi2; Psi2=(6v+1)(6v+2)*Br2-(2v+c-2)(2v+c-1)(2v+c)(2v+c+1)(2v+c+2)(4v+2c+24), Br2=4(6v)(6v-1)(6v-2)(6v-3)+60(6v)(6v-1)(6v-2)+6(2v-c-2)(6v+5)(6v+4)(6v+3)",
        "s3": "(7v)!/(3v+c+3)! * Psi3; Psi3=(7v+1)(7v+2)(7v+3)*Br3-(3v+c-2)(3v+c-1)(3v+c)(3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+36), Br3=4(7v)(7v-1)(7v-2)(7v-3)+84(7v)(7v-1)(7v-2)+7(2v-c-3)(7v+6)(7v+5)(7v+4)",
        "margin": "(7v)!*(2v+c+2)!*Psi3 / (7*(6v)!*(3v+c+3)!*Psi2)",
    },
    "certificates": {
        "psi3_quadrant_2d": {"coords": "v=c+1+e covers c<=v-1", "degree": 7,
                              "b00": tabQ[(0,0)], "all_nonneg": True,
                              "nonzero_count": len(PSI3_Q_B)},
        "psi2_quadrant_2d": {"coords": "v=c+1+e covers c<=v-1", "degree": 6,
                             "b00": tabQ2[(0,0)], "all_nonneg": True,
                             "nonzero_count": len(PSI2_Q_B)},
        "psi_strips_1d": {"psi3_c=v": {"v0": 2, "degree": 7, "b0": PSI3_STRIP_CV[0]},
                           "psi2_c=v": {"v0": 2, "degree": 6, "b0": PSI2_STRIP_CV[0]}},
        "delta_quadrant_2d": {"coords": "v=c+1+e covers EVERY step c<=v-1 (no strips needed)", "degree": 14,
                              "b00": tabD[(0,0)], "all_nonneg": True,
                              "nonzero_count": len(DELTA_Q_B)},
        "vmono_d_exact_1d": {"form": "NUM_X-DEN_X, NUM_X=(7v+1..7v+7)(3v+3)(3v+4)(3v+5)Psi3(v+1,v+1)Psi2(v,v), DEN_X=(6v+1..6v+6)(4v+4)(4v+5)(4v+6)(4v+7)Psi3(v,v)Psi2(v+1,v+1)",
                              "degree": 23, "v0": 2, "b0": bE[0], "all_nonneg": True},
    },
    "uniform_constant": {"margin_bound": "149591/140085",
                          "s3_over_s2_bound": "1047137/140085",
                          "sharp": True, "attained": True,
                          "attained_at": "(v,c)=(2,2), board a=10",
                          "note": "strict R-MONO (single all-nonneg quadrant Newton certificate, b00>0) and strict V-MONO (D_exact>0) give unique attainment; the anchor is the K8380 census worst point"},
    "boundary": {"status": "CLEAN: no failures anywhere in the M=3 slice",
                  "min_a": "min a = 3v+4 >= 10 (v>=2)",
                  "contrast": "M=1 had 3 a=6 failures, M=2 had 2 v=2 failures; M=3 has none"},
    "consequences": {
        "d7_observation": "d7(0)=s3-7s2+21s1-35s0 = (s3-7s2)+7(3s1-5s0) > 0 on v in [2,60] all c + spots (CENSUS, not theorem); 3s1>5s0 census-clean; with 3s1>5s0 the theorem gives d7(0) > 0 (conditional tie to the K8365 ROW-0-DOMINANCE row-0 chain, n=3, M=3 form)",
    },
    "rawstep3_status": "M=0 PROVED (K8380, uniform sharp 4096/729); M=1 PROVED (K8381, sharp attained margin 149990/133437); M=2 PROVED (K8382, sharp attained margin 3129836/2506595, sharp threshold a>=9); M=3 PROVED (this, sharp attained margin 149591/140085, slice clean); M>=4 census-only (K8380: M=4 v in [2,12] clean, worst at (2,0,13); M=7 v in [2,8] clean, worst at (2,0,22))",
    "deterministic": True,
    "elapsed_seconds": round(elapsed, 2),
}
if FAILS:
    result["fail_samples"] = FAILS[:20]
print(json.dumps(result, indent=1))
if FAILS:
    print("FAILURES:", *FAILS[:20], sep="\n  ")
    sys.exit(1)
