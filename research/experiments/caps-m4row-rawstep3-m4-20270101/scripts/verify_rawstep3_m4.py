#!/usr/bin/env python3
"""verify_rawstep3_m4.py - Theorem RAW-STEP-3-M4 (K8384 kit, 0245z fast lane).
Closes the M=4 slice of conjecture RAW-STEP-3 (K8380 census form) and
gives a SHARP ATTAINED uniform constant.  This slice has NO boundary
exceptions: the inequality holds on the ENTIRE M=4 slice.

THEOREM RAW-STEP-3-M4 (proved by this kit):
  For every M = 4 board on the framework domain, i.e. for every
  v >= 2 and every c in [0, v] (a = 5v-c+5 in [4v+5, 5v+5],
  r = v-c), with s_u = NumL_a(a, M+1+u, v) = NumL_a(a, 5+u, v):
      s3 > 8*s2,
  and moreover the uniform bound holds with a SHARP constant that
  is ATTAINED (uniquely) at (v,c) = (2,2) (the board a = 13):
      margin := s3/(8*s2) >= 610559/417505     (~ 1.46240),
  i.e. s3/s2 >= 4884472/417505, with equality iff (v,c) = (2,2).
  Like M = 3 (and unlike M = 1 with three a=6 failures and M = 2
  with two v=2 failures), the M = 4 slice is clean everywhere; the
  K8380 census worst point (v,r,a) = (2,0,13) IS the anchor.  With
  K8380 (M=0), K8381 (M=1), K8382 (M=2) and K8383 (M=3), this
  resolves RAW-STEP-3 for M in {0,1,2,3,4}.

PROOF STRUCTURE (all steps machine-verified, exact Fractions):
  (A) Closed forms (G2), all exact identities on the domain
      (verified against the raw engine on v in [2,40] all c plus
      spots, 0 mismatches; NO extra denominator beyond the
      factorial ratio in either):
        s2 = (7v)!/(2v+c+2)! * Psi2,
             Psi2 = (7v+1)(7v+2)(7v+3)*Br2
                  - (2v+c-3)(2v+c-2)(2v+c-1)(2v+c)(2v+c+1)
                    *(2v+c+2)*(4v+2c+34),
             Br2 = 4(7v)(7v-1)(7v-2)(7v-3)
                 + 84(7v)(7v-1)(7v-2)
                 + 7(3v-c-2)(7v+6)(7v+5)(7v+4),
        s3 = (8v)!/(3v+c+3)! * Psi3,
             Psi3 = (8v+1)(8v+2)(8v+3)(8v+4)*Br3
                  - (3v+c-3)(3v+c-2)(3v+c-1)(3v+c)(3v+c+1)
                    *(3v+c+2)(3v+c+3)*(6v+2c+48),
             Br3 = 4(8v)(8v-1)(8v-2)(8v-3)
                 + 112(8v)(8v-1)(8v-2)
                 + 8(3v-c-3)(8v+7)(8v+6)(8v+5).
      (M = 4: t = 5+u, w = (M-2)v+r-u = 3v-c-u.)
  (B) margin(v,c) = s3/(8*s2)
        = (8v)!*(2v+c+2)!*Psi3(v,c)
          / (8*(7v)!*(3v+c+3)!*Psi2(v,c))          (exact identity).
  (C) Positivity (G3): Psi2 > 0 and Psi3 > 0 on the whole domain,
      each by ONE quadrant 2D Newton certificate in coordinates
      v = c+1+e (covers c <= v-1; Psi3: total degree 8, ALL 45
      nonzero b >= 0, b00 = 526901760; Psi2: total degree 7, ALL
      36 nonzero b >= 0, b00 = 23768640; reconstructions exact)
      plus ONE strip c = v (1D Newton at v0 = 2; degrees 8 and 7;
      ALL b >= 0; b0 = 73853216640 and 1530345600).  Coverage is
      exhaustive on v >= 2 (machine-checked).
  (D) R-MONO (G4): with all factors positive,
        margin(v,c+1) <= margin(v,c)  iff
        Delta(v,c) := (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
                      - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c)  >= 0
      (same shape as M=1/M=2/M=3; the v-only factorial prefactor
      (8v)!/(7v)! cancels in every c-step).  The single quadrant
      certificate v = c+1+e (total degree 16, ALL 153 nonzero
      b >= 0, b00 = 24017094936576000, recon exact) covers EVERY
      step point c in [0, v-1], v >= 2 -- NO strips are needed
      for Delta.  Every covered point has Delta >= b00 > 0, so
      R-MONO is STRICT: margin(v,c) > margin(v,c+1).
  (E) V-MONO (G5): margin(v+1,v+1) >= margin(v,v) iff
        NUM_X >= DEN_X, where (exact cross-multiplied comparison)
        NUM_X = (8v+1)(8v+2)(8v+3)(8v+4)(8v+5)(8v+6)(8v+7)(8v+8)
                *(3v+3)(3v+4)(3v+5)*Psi3(v+1,v+1)*Psi2(v,v),
        DEN_X = (7v+1)(7v+2)(7v+3)(7v+4)(7v+5)(7v+6)(7v+7)
                *(4v+4)(4v+5)(4v+6)(4v+7)
                *Psi3(v,v)*Psi2(v+1,v+1).
      D_exact := NUM_X - DEN_X has a 1D Newton certificate at
      v0 = 2 (degree 26, ALL 27 coefficients >= 0,
      b0 = 36861534905051867854904937676800000), so V-MONO holds
      STRICTLY for all v >= 2 (the corner chain starts at (2,2)).
  (F) FINAL (G6): for v >= 2, c in [0, v]:
        margin(v,c) > margin(v,v)  (c < v; strict R-MONO chain)
        margin(v,v) >= margin(2,2) = 610559/417505 > 1
        (strict V-MONO induction, equality only at v=2),
      with margin = 610559/417505 exactly at (2,2) and nowhere
      else.  QED.
  Consequences (G7): OBSERVATIONS (finite censuses, NOT theorems):
      d8(0) = s3-8*s2+24*s1-40*s0 > 0 and 3*s1 > 5*s0 on
      v in [2,60] all c + spots.  Note
      d8(0) = (s3-8*s2) + 8*(3*s1-5*s0): with 3*s1 > 5*s0 the
      theorem would give d8(0) > 0 outright (conditional tie to
      the K8365 ROW-0-DOMINANCE row-0 chain, n=3, M=4 form).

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

def a_of(v, c):                       # M = 4 board label
    return 5*v - c + 5
def domain(v):                        # M = 4, all v >= 2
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

# --------------------------------------------- Psi2, Psi3 (new, M=4), Delta
T7 = pcon(7, V)
f2 = pmul(pmul(pmul(T7, padd(T7, K(-1))), padd(T7, K(-2))), padd(T7, K(-3)))
g2 = pmul(pmul(T7, padd(T7, K(-1))), padd(T7, K(-2)))
r3f2 = pmul(pmul(padd(T7, K(6)), padd(T7, K(5))), padd(T7, K(4)))   # (N-1)(N-2)(N-3), N=7v+7
W2 = padd(pcon(3,V), pcon(-1,C), K(-2))                             # 3v-c-2
BR2 = padd(pcon(4, f2), pcon(84, g2), pcon(7, pmul(r3f2, W2)))
Tc = padd(pcon(2,V), C)
D2S = pmul(pmul(pmul(pmul(padd(Tc, K(-3)), padd(Tc, K(-2))), padd(Tc, K(-1))), Tc),
           pmul(padd(Tc, K(1)), padd(Tc, K(2))))                    # (2v+c-3)..(2v+c+2)
PSI2 = padd(pmul(pmul(pmul(padd(T7, K(1)), padd(T7, K(2))), padd(T7, K(3))), BR2),
            pcon(-1, pmul(D2S, padd(pcon(4,V), pcon(2,C), K(34)))))
T8 = pcon(8, V)
f3 = pmul(pmul(pmul(T8, padd(T8, K(-1))), padd(T8, K(-2))), padd(T8, K(-3)))
g3 = pmul(pmul(T8, padd(T8, K(-1))), padd(T8, K(-2)))
r3f3 = pmul(pmul(padd(T8, K(7)), padd(T8, K(6))), padd(T8, K(5)))  # (N-1)(N-2)(N-3), N=8v+8
W3 = padd(pcon(3,V), pcon(-1,C), K(-3))                             # 3v-c-3
BR3 = padd(pcon(4, f3), pcon(112, g3), pcon(8, pmul(r3f3, W3)))
S3 = padd(pcon(3,V), C)
D7P = pmul(pmul(pmul(pmul(pmul(padd(S3, K(-3)), padd(S3, K(-2))), padd(S3, K(-1))), S3),
                pmul(padd(S3, K(1)), padd(S3, K(2)))), padd(S3, K(3)))  # (3v+c-3)..(3v+c+3)
PSI3 = padd(pmul(pmul(pmul(pmul(padd(T8, K(1)), padd(T8, K(2))), padd(T8, K(3))),
                     padd(T8, K(4))), BR3),
            pcon(-1, pmul(D7P, padd(pcon(6,V), pcon(2,C), K(48)))))
Cp = padd(C, K(1))
DELTA = padd(
    pmul(pmul(padd(pcon(3,V), C, K(4)), PSI3), subst(PSI2, V, Cp)),
    pcon(-1, pmul(pmul(padd(pcon(2,V), C, K(3)), subst(PSI3, V, Cp)), PSI2)),
)
# quadrant coordinates v = c+1+e (new c in the v slot -- K8380/K8381/
# K8382/K8383 convention)
NWC = {(1,0): 1}; NWE = {(0,1): 1}
VQ = padd(NWC, K(1), NWE)
PSI3_Q = subst(PSI3, VQ, NWC)
PSI2_Q = subst(PSI2, VQ, NWC)
DELTA_Q = subst(DELTA, VQ, NWC)
# V-MONO exact comparison polynomials
Vp = padd(V, K(1))
P21 = to1d(subst(PSI2, Vp, Vp)); P31 = to1d(subst(PSI3, Vp, Vp))
P20 = to1d(subst(PSI2, V, V));   P30 = to1d(subst(PSI3, V, V))
FAC_NUM = mul1(*[lin1(k,8) for k in range(1,9)],
               lin1(3,3), lin1(4,3), lin1(5,3))
FAC_DEN = mul1(*[lin1(k,7) for k in range(1,8)],
               lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4))
NUM_X = mul1(FAC_NUM, P31, P20)
DEN_X = mul1(FAC_DEN, P30, P21)
DEX = {}
for (i,), x in NUM_X.items(): DEX[(i,)] = DEX.get((i,), 0) + x
for (i,), x in DEN_X.items(): DEX[(i,)] = DEX.get((i,), 0) - x
DEX = {k: x for k, x in DEX.items() if x != 0}

# ------------------------------------------------- pinned certificate constants
PSI3_Q_B = {
            (0,0):526901760,
            (0,1):93191333760,
            (0,2):1618615837440,
            (0,3):10035636912000,
            (0,4):30404649623040,
            (0,5):50537261859840,
            (0,6):47200215283200,
            (0,7):23292590025600,
            (0,8):4734672364800,
            (1,0):83279992320,
            (1,1):1522178058240,
            (1,2):9616332902400,
            (1,3):29418195300480,
            (1,4):49187827503360,
            (1,5):46123298968320,
            (1,6):22826438046720,
            (1,7):4649938836480,
            (2,0):1425442233600,
            (2,1):9196075768320,
            (2,2):28430030039040,
            (2,3):47836564231680,
            (2,4):45045224340480,
            (2,5):22359884359680,
            (2,6):4565146521600,
            (3,0):8774238090240,
            (3,1):27439226680320,
            (3,2):46482623631360,
            (3,3):43965518929920,
            (3,4):21892781998080,
            (3,5):4480275824640,
            (4,0):26444380999680,
            (4,1):45124776345600,
            (4,2):42883521085440,
            (4,3):21424930652160,
            (4,4):4395300618240,
            (5,0):43761245552640,
            (5,1):41798305382400,
            (5,2):20956057436160,
            (5,3):4310186065920,
            (6,0):40708579000320,
            (6,1):20485790760960,
            (6,2):4224885719040,
            (7,0):20013624852480,
            (7,1):4139337646080,
            (8,0):4053459271680}   # deg=8 count=45 b00=526901760

PSI2_Q_B = {
            (0,0):23768640,
            (0,1):1898174880,
            (0,2):21740009760,
            (0,3):94379785920,
            (0,4):200382094080,
            (0,5):224292620160,
            (0,6):127478005200,
            (0,7):29053306800,
            (1,0):1702632960,
            (1,1):20441685600,
            (1,2):90383922720,
            (1,3):193765138560,
            (1,4):218185228800,
            (1,5):124509540960,
            (1,6):28459710720,
            (2,0):19140680160,
            (2,1):86381850240,
            (2,2):187140330720,
            (2,3):212072253120,
            (2,4):121538980080,
            (2,5):27865792080,
            (3,0):82367822880,
            (3,1):180501773760,
            (3,2):205950134880,
            (3,3):118565153280,
            (3,4):27271389600,
            (4,0):173839357440,
            (4,1):199813108320,
            (4,2):115586246160,
            (4,3):26676261360,
            (5,0):193651859520,
            (5,1):112599446400,
            (5,2):26080044480,
            (6,0):109600399440,
            (6,1):25482194640,
            (7,0):24881895360}   # deg=7 count=36 b00=23768640

DELTA_Q_B = {
            (0,0):24017094936576000,
            (0,1):490424281355435212800,
            (0,2):173017873865343048192000,
            (0,3):11503667331770421923942400,
            (0,4):288225949612405471711027200,
            (0,5):3663566643989845411338240000,
            (0,6):27588476914053886116560332800,
            (0,7):134680212038311151450211993600,
            (0,8):450264023321069404842845184000,
            (0,9):1065653691812872518764220825600,
            (0,10):1817418204263123404939680768000,
            (0,11):2244416873393840081846276505600,
            (0,12):1990693461707730932298144768000,
            (0,13):1237048628979359055974136422400,
            (0,14):511576679672469964187002368000,
            (0,15):126517728051914334257041920000,
            (0,16):14162960232085159189094400000,
            (1,0):390762119580456960000,
            (1,1):152755494363857374617600,
            (1,2):10557416027511421705728000,
            (1,3):269905283349228377477222400,
            (1,4):3473364907373974378730496000,
            (1,5):26375677995814124158366617600,
            (1,6):129538765993319721470215526400,
            (1,7):435055837851785769417859737600,
            (1,8):1033347312206357819926064947200,
            (1,9):1767399955139840806067009126400,
            (1,10):2187820610270113539607417036800,
            (1,11):1944346884261406990690203648000,
            (1,12):1210286503175179698365948928000,
            (1,13):501236081925143778737491968000,
            (1,14):124117009973319472304664268800,
            (1,15):13909629119605541354672640000,
            (2,0):133720869470221974528000,
            (2,1):9650591214583275603763200,
            (2,2):252170892947875475898777600,
            (2,3):3288130836155196212927692800,
            (2,4):25189740223386872908403865600,
            (2,5):124496453162628515125737216000,
            (2,6):420107850639910432454192640000,
            (2,7):1001538566283386816107179724800,
            (2,8):1718083309117447238311870156800,
            (2,9):2131953935580634269586748313600,
            (2,10):1898553547259523485954709811200,
            (2,11):1183822069465492514289553305600,
            (2,12):491003248048010556892759756800,
            (2,13):121739839832035281098930688000,
            (2,14):13658646151915524201054412800,
            (3,0):8782494113490584430182400,
            (3,1):235014134181092146079539200,
            (3,2):3107802805158209683101696000,
            (3,3):24030378931852015515684864000,
            (3,4):119552363314700081812355635200,
            (3,5):405417966453597122147595110400,
            (3,6):970223903396182559423364710400,
            (3,7):1669463791503744270499702272000,
            (3,8):2076812658713482530867848908800,
            (3,9):1853310570338952829532839219200,
            (3,10):1157653915072740000838411776000,
            (3,11):480877709562349966092654489600,
            (3,12):119386123446613564552680345600,
            (3,13):13410002655247332101532364800,
            (4,0):218424138297863133700915200,
            (4,1):2932304717507970780186624000,
            (4,2):22897248270982736888127744000,
            (4,3):114705406001894952613582080000,
            (4,4):390983705386480121654366208000,
            (4,5):939399164689804048479616819200,
            (4,6):1621536208560095199631231795200,
            (4,7):2022391954303918579264129228800,
            (4,8):1808614660145172413327642419200,
            (4,9):1131780434754087956172393676800,
            (4,10):470858937149477518474078310400,
            (4,11):117055754941541703310750003200,
            (4,12):13163688923410693783871078400,
            (5,0):2761544797963702167803904000,
            (5,1):21789935372791586643374592000,
            (5,2):109954292581616249104247347200,
            (5,3):376802164111557764873602713600,
            (5,4):909059522301785793694307328000,
            (5,5):1574294576792300529502952448000,
            (5,6):1968686301123203619529003622400,
            (5,7):1764462071503309633450761830400,
            (5,8):1106199813152422282522062643200,
            (5,9):460946335212070457048545075200,
            (5,10):114748615728206896912197120000,
            (5,11):12919694130070837966112256000,
            (6,0):20707955829024064639518412800,
            (6,1):105297520550678258821620940800,
            (6,2):362869980093861482628375091200,
            (6,3):879199421255822104018092288000,
            (6,4):1527732053878607313868618905600,
            (6,5):1915689421484349024048711321600,
            (6,6):1720848568506446539503108864000,
            (6,7):1080910006971266181622668134400,
            (6,8):451139236348941379343868825600,
            (6,9):112464573464988660341557555200,
            (6,10):12678006238917596137903104000,
            (7,0):100733361457049033087873433600,
            (7,1):349183300664446210941924556800,
            (7,2):849812526254795190912176486400,
            (7,3):1481840873203994564522942822400,
            (7,4):1863394222508779710994433280000,
            (7,5):1677769386210125413933403289600,
            (7,6):1055908727230508458112110233600,
            (7,7):441436895809072332987863808000,
            (7,8):110203481006842665714635059200,
            (7,9):12438611912481998022014054400,
            (8,0):335737759246602750946905292800,
            (8,1):820891676000718190282117939200,
            (8,2):1436612284329456186051692544000,
            (8,3):1811792740834983906327250944000,
            (8,4):1635219193740604577820868608000,
            (8,5):1031193421903349395546757529600,
            (8,6):431838486001764478920278016000,
            (8,7):107965175356470783042478080000,
            (8,8):12201496420483222319067955200,
            (9,0):792428848188687614856694579200,
            (9,1):1392036502155313866327137894400,
            (9,2):1760876092627587140936100249600,
            (9,3):1593192059760628730697309388800,
            (9,4):1006761259284097587261736550400,
            (9,5):422343091152097136825455411200,
            (9,6):105749476631087888306405376000,
            (9,7):11966643548727532947446169600,
            (10,0):1348102668068136762625622016000,
            (10,1):1710634431078562853112083251200,
            (10,2):1551681421396640283868928409600,
            (10,3):982609112493292214296254873600,
            (10,4):412949702204923586285076480000,
            (10,5):103556187060947666467946496000,
            (10,6):11734035509735073208074240000,
            (11,0):1661056914003302934954255974400,
            (11,1):1510680057924228737213251584000,
            (11,2):958733545593684326804855193600,
            (11,3):403657212096899546034261196800,
            (11,4):101385090038247105642312499200,
            (11,5):11503652856444350481825792000,
            (12,0):1470180070746237147092877312000,
            (12,1):935130801871434500101531238400,
            (12,2):394464411535273259026297651200,
            (12,3):99235949237886238132587724800,
            (12,4):11275474400543562180172185600,
            (13,0):911796794936280578093639270400,
            (13,1):385369985445344680818298060800,
            (13,2):97108507834940853139695206400,
            (13,3):11049477137210064084192460800,
            (14,0):376372510276938964496547840000,
            (14,1):95002487847777498289510809600,
            (14,2):10825636178314138382814412800,
            (15,0):92917589640722056237547520000,
            (15,1):10603924696473776576004096000,
            (16,0):10384313882750489311838208000}   # deg=16 count=153 b00=24017094936576000

PSI3_STRIP_CV = [73853216640, 1411527116160, 9776059050240, 34220425236480, 68838792744960, 83378446663680, 60249707642880, 23981205749760, 4053459271680]   # v0=2 deg=8

PSI2_STRIP_CV = [1530345600, 19537741440, 97481170080, 249527345760, 361319353920, 300250762560, 133881995520, 24881895360]   # v0=2 deg=7

DEX_B = [36861534905051867854904937676800000, 133399054729543162353138282921984000000, 63317316595828774056507820327462502400000, 8868519790472451352820362176143189606400000, 540328715532954369023225231538421471641600000, 17759465444852662637431799773202947689676800000, 359181690778806848009989195500015062808526848000, 4872377825278731359857699000205600924842328064000, 47042339791253621375541684316439620283661287424000, 337263291333968053258716569237265454294313730048000, 1852094250464521991817300880837843368190959943680000, 7972371831068869892616500292668130057745041457152000, 27365837575886618539851342558843613714489885065216000, 75862643338878810961085540535046838193081096339456000, 171378776118748544417826139664965169451514988593152000, 317358624731314133145770954834145492561028212326400000, 483202097206305615499217742715768311042414093533184000, 605078561504017628457057255723213188325751696392192000, 621518292951094177024554952833910943304946582290432000, 520556651560960579279378239280943661668325836980224000, 351950830684695595188806407255890732136747436605440000, 189114250430732801597884888056825605752884591329280000, 78868586603174536344225979181461044426388191313920000, 24605540747398944597407720018994541515616309739520000, 5403164907030505254407007248020156370815014666240000, 744755081611349049458737590234255060885307392000000, 48470304202282232126210899822464060364947456000000]   # v0=2 deg=26

ANCHOR = Fraction(610559, 417505)
S_RATIO = Fraction(4884472, 417505)     # = 8*ANCHOR, reduced

# ------------------------------------------------------------- closed forms
def s2_cf(v, c):
    return Fraction(factorial(7*v), factorial(2*v+c+2)) * pev2(PSI2, v, c)
def s3_cf(v, c):
    return Fraction(factorial(8*v), factorial(3*v+c+3)) * pev2(PSI3, v, c)
def margin(v, c):
    a = a_of(v, c)
    return Fraction(NumL_a(a, 8, v), 8*NumL_a(a, 7, v))
def margin_cf(v, c):
    return Fraction(factorial(8*v)*factorial(2*v+c+2)*pev2(PSI3, v, c),
                    8*factorial(7*v)*factorial(3*v+c+3)*pev2(PSI2, v, c))

# ============================================================== G1-REG
t0 = time.time()
for v in range(2, 26):
    for c in domain(v):
        a = a_of(v, c)
        g = geom(a, 0, v)
        chk(g['M'] == 4 and g['r'] == v-c, "G1", f"M/r v={v} c={c}")
        chk(4*v+5 <= a <= 5*v+5, "G1", f"a range v={v} c={c}")
        chk(a >= 13, "G1", f"M=4 slice min a = 4v+5 >= 13 v={v} c={c}")
        for u in (0, 1, 2, 3):
            t = 5+u
            s = NumL_a(a, t, v)
            gg = geom(a, u, v)
            chk(gg['t'] == t, "G1", f"t convention v={v} c={c} u={u}")
            chk(gg['w'] == 3*v-c-u, "G1", f"w convention v={v} c={c} u={u}")
            t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
            chk(s == gg['P']*gg['Br'] - (2*t5+t6), "G1", f"TAIL-5TERM v={v} c={c} u={u}")
# cross-M anchors: the same engine + decomposition serves other slices
for (v, M, r) in [(2,1,2),(3,1,0),(2,2,0),(2,3,0),(2,4,0),(2,7,0)]:
    a = M*(v+1)+r+1
    for u in (1, 2, 3):
        t = M+1+u
        s = NumL_a(a, t, v)
        g = geom(a, u, v)
        t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
        chk(s == g['P']*g['Br'] - (2*t5+t6), "G1", f"anchor M={M} v={v} r={r} u={u}")
# published-value anchors (K8379 / K8380 / K8381 / K8382 / K8383)
chk(Fraction(NumL_a(6,4,2), 4*NumL_a(6,3,2)) == Fraction(343,165), "G1", "K8379 anchor (2,0,6)")
chk(Fraction(NumL_a(6,5,2), 5*NumL_a(6,4,2)) == Fraction(3645,5488), "G1", "K8380 M1 a=6 (2,0)")
chk(Fraction(NumL_a(7,5,5), 5*NumL_a(7,4,5)) == Fraction(149990,133437), "G1", "K8381 M1 anchor (5,5,7)")
chk(Fraction(NumL_a(7,6,2), 6*NumL_a(7,5,2)) == Fraction(10234,15705), "G1", "K8380/K8382 M2 (2,2,7)")
chk(Fraction(NumL_a(8,6,2), 6*NumL_a(8,5,2)) == Fraction(16478,16525), "G1", "K8380/K8382 M2 (2,1,8)")
chk(Fraction(NumL_a(9,6,2), 6*NumL_a(9,5,2)) == Fraction(19679,13248), "G1", "K8380/K8382 M2 (2,0,9)")
chk(Fraction(NumL_a(9,6,3), 6*NumL_a(9,5,3)) == Fraction(3129836,2506595), "G1", "K8382 M2 anchor (3,3,9)")
chk(Fraction(NumL_a(10,7,2), 7*NumL_a(10,6,2)) == Fraction(149591,140085), "G1", "K8383 M3 anchor (2,2,10)")
chk(margin(2,2) == Fraction(610559,417505), "G1", "K8380 M4 census worst (2,2,13)")
GATES.append(("G1-REG", CHECKS, len(FAILS))); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G2-CF
for v in range(2, 41):
    for c in domain(v):
        a = a_of(v, c)
        chk(s2_cf(v,c) == NumL_a(a,7,v), "G2", f"s2 cf v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,8,v), "G2", f"s3 cf v={v} c={c}")
        chk(s2_cf(v,c) > 0 and s3_cf(v,c) > 0, "G2", f"positivity v={v} c={c}")
for v in (60, 80, 100):
    for c in (0, v//2, v):
        a = a_of(v, c)
        chk(s2_cf(v,c) == NumL_a(a,7,v), "G2", f"s2 spot v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,8,v), "G2", f"s3 spot v={v} c={c}")
GATES.append(("G2-CF", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G3-POS
# Psi3 quadrant 2D Newton certificate (covers c <= v-1)
degQ = max(i+j for (i,j) in PSI3_Q)
tabQ = newton2d(PSI3_Q, degQ+2)
chk(degQ == 8, "G3", f"PSI3_Q degree {degQ}")
for (i,j), val in tabQ.items():
    chk(val >= 0, "G3", f"PSI3_Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ:
        chk(val == 0, "G3", f"PSI3_Q b({i},{j}) == 0 (degree)")
    if (i,j) in PSI3_Q_B:
        chk(val == PSI3_Q_B[(i,j)], "G3", f"PSI3_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G3", f"PSI3_Q b({i},{j}) zero pinned")
chk(len(PSI3_Q_B) == 45, "G3", f"PSI3_Q pinned count {len(PSI3_Q_B)}")
chk(tabQ[(0,0)] == 526901760, "G3", f"PSI3_Q b00 = {tabQ[(0,0)]}")
for c_ in range(0, 16):
    for e_ in range(0, 16):
        chk(recon2d(tabQ, c_, e_) == pev2(PSI3_Q, c_, e_), "G3", f"PSI3_Q recon c={c_} e={e_}")
# Psi2 quadrant 2D Newton certificate (covers c <= v-1)
degQ2 = max(i+j for (i,j) in PSI2_Q)
tabQ2 = newton2d(PSI2_Q, degQ2+2)
chk(degQ2 == 7, "G3", f"PSI2_Q degree {degQ2}")
for (i,j), val in tabQ2.items():
    chk(val >= 0, "G3", f"PSI2_Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ2:
        chk(val == 0, "G3", f"PSI2_Q b({i},{j}) == 0 (degree)")
    if (i,j) in PSI2_Q_B:
        chk(val == PSI2_Q_B[(i,j)], "G3", f"PSI2_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G3", f"PSI2_Q b({i},{j}) zero pinned")
chk(len(PSI2_Q_B) == 36, "G3", f"PSI2_Q pinned count {len(PSI2_Q_B)}")
chk(tabQ2[(0,0)] == 23768640, "G3", f"PSI2_Q b00 = {tabQ2[(0,0)]}")
for c_ in range(0, 15):
    for e_ in range(0, 15):
        chk(recon2d(tabQ2, c_, e_) == pev2(PSI2_Q, c_, e_), "G3", f"PSI2_Q recon c={c_} e={e_}")
# strips c = v (k = 0) at v0 = 2 (both Psi2 and Psi3)
for name, P, bexp, dexp in [("PSI3", PSI3, PSI3_STRIP_CV, 8), ("PSI2", PSI2, PSI2_STRIP_CV, 7)]:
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
chk(degD == 16, "G4", f"DELTA_Q degree {degD}")
for (i,j), val in tabD.items():
    chk(val >= 0, "G4", f"DELTA_Q b({i},{j}) >= 0 (={val})")
    if i+j > degD:
        chk(val == 0, "G4", f"DELTA_Q b({i},{j}) == 0 (degree)")
    if (i,j) in DELTA_Q_B:
        chk(val == DELTA_Q_B[(i,j)], "G4", f"DELTA_Q b({i},{j}) pinned")
    else:
        chk(val == 0, "G4", f"DELTA_Q b({i},{j}) zero pinned")
chk(len(DELTA_Q_B) == 153, "G4", f"DELTA_Q pinned count {len(DELTA_Q_B)}")
chk(tabD[(0,0)] == 24017094936576000, "G4", f"DELTA_Q b00 = {tabD[(0,0)]}")
for c_ in range(0, 17):
    for e_ in range(0, 17):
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
chk(dE == 26, "G5", f"D_exact degree {dE}")
chk(len(bE) == 27, "G5", f"D_exact len {len(bE)}")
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
chk(S_RATIO == 8*ANCHOR and S_RATIO == Fraction(4884472,417505), "G6", "s-ratio")
# assembly grid: chain margin(v,c) >= margin(v,v) >= anchor
for v in range(2, 81):
    chk(margin(v, v) >= ANCHOR, "G6", f"chain2 v={v}")
    for c in domain(v):
        m = margin(v, c)
        chk(m >= margin(v, v), "G6", f"chain1 v={v} c={c}")
        chk(m >= ANCHOR, "G6", f"uniform v={v} c={c}")
        if (v, c) != (2, 2):
            chk(m > ANCHOR, "G6", f"strict-uniform v={v} c={c}")
# uniform integer form: 417505*s3 >= 4884472*s2 (equality iff (2,2))
for v in range(2, 61):
    for c in domain(v):
        a = a_of(v, c)
        s2 = NumL_a(a,7,v); s3 = NumL_a(a,8,v)
        chk(417505*s3 >= 4884472*s2, "G6", f"uniform int v={v} c={c}")
        chk(s3 > 8*s2, "G6", f"direct s3>8s2 v={v} c={c}")
for v in (100, 150, 200):
    for c in (0, v//2, v):
        a = a_of(v, c)
        chk(NumL_a(a,8,v) > 8*NumL_a(a,7,v), "G6", f"direct spot v={v} c={c}")
        chk(417505*NumL_a(a,8,v) >= 4884472*NumL_a(a,7,v), "G6", f"uniform spot v={v} c={c}")
# census worst point = anchor at (2,2)
worst = None
for v in range(2, 81):
    for c in domain(v):
        m = margin(v, c)
        if worst is None or m < worst[0]: worst = (m, v, c)
chk(worst[0] == ANCHOR and worst[1:] == (2,2), "G6", f"census worst {worst}")
GATES.append(("G6-FINAL", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G7-CONSEQ
# the M=4 slice is CLEAN: no a-threshold and no boundary exceptions
chk(min(a_of(v,c) for v in range(2,26) for c in domain(v)) == 13, "G7", "M=4 min a = 13 at (2,2)")
chk(margin(2,2) == ANCHOR, "G7", "worst IS in-domain anchor (2,2,13)")
# OBSERVATIONS (finite censuses, NOT theorems): d8(0) > 0 and 3*s1 > 5*s0
d8viol = 0; s1viol = 0
for v in range(2, 61):
    for c in domain(v):
        a = a_of(v, c)
        s0 = NumL_a(a,5,v); s1 = NumL_a(a,6,v)
        s2 = NumL_a(a,7,v); s3 = NumL_a(a,8,v)
        d8 = s3 - 8*s2 + 24*s1 - 40*s0
        if d8 <= 0: d8viol += 1
        if 3*s1 - 5*s0 <= 0: s1viol += 1
chk(d8viol == 0, "G7", f"d8 census violations = {d8viol}")
chk(s1viol == 0, "G7", f"3s1>5s0 census violations = {s1viol}")
for v in (100, 150):
    for c in (0, v//2, v):
        a = a_of(v, c)
        s0 = NumL_a(a,5,v); s1 = NumL_a(a,6,v)
        s2 = NumL_a(a,7,v); s3 = NumL_a(a,8,v)
        chk(s3-8*s2+24*s1-40*s0 > 0, "G7", f"d8 spot v={v} c={c}")
        chk(3*s1 > 5*s0, "G7", f"3s1>5s0 spot v={v} c={c}")
# d8 split identity (definition-level check)
for v in range(2, 26):
    for c in domain(v):
        a = a_of(v, c)
        s0 = NumL_a(a,5,v); s1 = NumL_a(a,6,v)
        s2 = NumL_a(a,7,v); s3 = NumL_a(a,8,v)
        chk(s3-8*s2+24*s1-40*s0 == (s3-8*s2) + 8*(3*s1-5*s0), "G7", f"d8 split v={v} c={c}")
GATES.append(("G7-CONSEQ", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
result = {
    "theorem": "RAW-STEP-3-M4: s3 > 8*s2 for ALL M=4 boards v>=2 (c in [0,v], a=5v-c+5 in [4v+5,5v+5]); uniform sharp attained bound margin = s3/(8*s2) >= 610559/417505 with equality iff (v,c)=(2,2); the slice is clean everywhere (no boundary exceptions; the K8380 census worst (2,0,13) IS the anchor)",
    "kit": "verify_rawstep3_m4.py",
    "lane": "0245z fast lane, K8384 (provisional)",
    "gates": [{"gate": g, "checks": n, "fails": f} for g, n, f in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "all_gates_pass": len(FAILS) == 0,
    "closed_forms": {
        "s2": "(7v)!/(2v+c+2)! * Psi2; Psi2=(7v+1)(7v+2)(7v+3)*Br2-(2v+c-3)(2v+c-2)(2v+c-1)(2v+c)(2v+c+1)(2v+c+2)(4v+2c+34), Br2=4(7v)(7v-1)(7v-2)(7v-3)+84(7v)(7v-1)(7v-2)+7(3v-c-2)(7v+6)(7v+5)(7v+4)",
        "s3": "(8v)!/(3v+c+3)! * Psi3; Psi3=(8v+1)(8v+2)(8v+3)(8v+4)*Br3-(3v+c-3)(3v+c-2)(3v+c-1)(3v+c)(3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+48), Br3=4(8v)(8v-1)(8v-2)(8v-3)+112(8v)(8v-1)(8v-2)+8(3v-c-3)(8v+7)(8v+6)(8v+5)",
        "margin": "(8v)!*(2v+c+2)!*Psi3 / (8*(7v)!*(3v+c+3)!*Psi2)",
    },
    "certificates": {
        "psi3_quadrant_2d": {"coords": "v=c+1+e covers c<=v-1", "degree": 8,
                              "b00": tabQ[(0,0)], "all_nonneg": True,
                              "nonzero_count": len(PSI3_Q_B)},
        "psi2_quadrant_2d": {"coords": "v=c+1+e covers c<=v-1", "degree": 7,
                             "b00": tabQ2[(0,0)], "all_nonneg": True,
                             "nonzero_count": len(PSI2_Q_B)},
        "psi_strips_1d": {"psi3_c=v": {"v0": 2, "degree": 8, "b0": PSI3_STRIP_CV[0]},
                           "psi2_c=v": {"v0": 2, "degree": 7, "b0": PSI2_STRIP_CV[0]}},
        "delta_quadrant_2d": {"coords": "v=c+1+e covers EVERY step c<=v-1 (no strips needed)", "degree": 16,
                              "b00": tabD[(0,0)], "all_nonneg": True,
                              "nonzero_count": len(DELTA_Q_B)},
        "vmono_d_exact_1d": {"form": "NUM_X-DEN_X, NUM_X=(8v+1..8v+8)(3v+3)(3v+4)(3v+5)Psi3(v+1,v+1)Psi2(v,v), DEN_X=(7v+1..7v+7)(4v+4)(4v+5)(4v+6)(4v+7)Psi3(v,v)Psi2(v+1,v+1)",
                              "degree": 26, "v0": 2, "b0": bE[0], "all_nonneg": True},
    },
    "uniform_constant": {
        "margin_bound": "610559/417505",
        "s3_over_s2_bound": "4884472/417505",
        "sharp": True, "attained": True,
        "attained_at": "(v,c)=(2,2), board a=13",
        "note": "strict R-MONO (single all-nonneg quadrant Newton certificate, b00>0) and strict V-MONO (D_exact>0) give unique attainment; the anchor is the K8380 census worst point",
    },
    "boundary": {
        "status": "CLEAN: no failures anywhere in the M=4 slice",
        "min_a": "min a = 4v+5 >= 13 (v>=2)",
        "contrast": "M=1 had 3 a=6 failures, M=2 had 2 v=2 failures; M=3 and M=4 have none",
    },
    "consequences": {
        "d8_observation": "d8(0)=s3-8s2+24s1-40s0 = (s3-8s2)+8(3s1-5s0) > 0 on v in [2,60] all c + spots (CENSUS, not theorem); 3s1>5s0 census-clean; with 3s1>5s0 the theorem gives d8(0) > 0 (conditional tie to the K8365 ROW-0-DOMINANCE row-0 chain, n=3, M=4 form)",
    },
    "rawstep3_status": "M=0 PROVED (K8380, uniform sharp 4096/729); M=1 PROVED (K8381, sharp attained margin 149990/133437); M=2 PROVED (K8382, sharp attained margin 3129836/2506595, sharp threshold a>=9); M=3 PROVED (K8383, sharp attained margin 149591/140085, slice clean); M=4 PROVED (this, sharp attained margin 610559/417505, slice clean); M>=5 census-only (K8380: M=7 v in [2,8] clean, worst at (2,0,22))",
    "deterministic": True,
    "elapsed_seconds": round(elapsed, 2),
}
if FAILS:
    result["fail_samples"] = FAILS[:20]
print(json.dumps(result, indent=1))
if FAILS:
    print("FAILURES:", *FAILS[:20], sep="\n  ")
    sys.exit(1)
