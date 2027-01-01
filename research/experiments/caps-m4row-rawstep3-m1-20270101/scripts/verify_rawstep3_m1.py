#!/usr/bin/env python3
"""verify_rawstep3_m1.py - Theorem RAW-STEP-3-M1 (K8381 kit, 0245z fast lane).
Closes the M=1 slice of conjecture RAW-STEP-3 (K8380 census form) and
gives a SHARP ATTAINED uniform constant.

THEOREM RAW-STEP-3-M1 (proved by this kit):
  For every M = 1 board on the framework domain with a >= 7, i.e. for
  every v >= 3 and every c in [0, min(v, 2v-5)] (a = 2v-c+2, r = v-c),
  with s_u = NumL_a(a, M+1+u, v) = NumL_a(a, 2+u, v):
      s3 > 5*s2,
  and moreover the uniform bound holds with a SHARP constant that is
  ATTAINED (uniquely) at (v,c) = (5,5):
      margin := s3/(5*s2) >= 149990/133437      (149990/133437 ~ 1.1241),
  i.e. s3/s2 >= 749950/133437, with equality iff (v,c) = (5,5).
  The M=1 boundary is fully characterized: within the M=1 framework
  domain a >= 6 the inequality s3 > 5*s2 fails at EXACTLY the three
  a=6 boards (v,c) = (2,0), (3,2), (4,4) (margins 3645/5488,
  1161/1540, 2689/3464, all with s2,s3 > 0), and the two a=5 boards
  (v,r) = (2,1),(3,0) are sign-flipped (s2 < 0 AND s3 < 0).

PROOF STRUCTURE (all steps machine-verified, exact Fractions):
  (A) Closed forms (G2), all exact identities on the domain:
        s2 = E2*Psi2/D2    (K8379; E2 = (4v)!/(2v+c-2)!,
             D2 = (2v+c-1)(2v+c)(2v+c+1)(2v+c+2)),
        s3 = E3*Psi3       (NEW; E3 = (5v)!/(3v+c+3)!, NO extra
             denominator; Psi3 = (5v+1)*Br3 - D1*(6v+2c+18) with
             Br3 = 4(5v)(5v-1)(5v-2)(5v-3) + 40(5v)(5v-1)(5v-2)
                    - 5(5v+2)(5v+3)(5v+4)(c+3),
             D1 = (3v+c)(3v+c+1)(3v+c+2)(3v+c+3)),
        s0 = 2(2v)!/c!*(2(2v-2)^2-(2v+1)c-c^2)   (S0CF-M1, K8379),
        s1 = E1*Psi1/D1'   (K8379; E1 = (3v)!/(v+c-2)!,
             D1' = 3v(v+c-1)(v+c)(v+c+1)).
  (B) margin(v,c) = s3/(5*s2)
        = (5v)!*(2v+c-2)!*Psi3(v,c)*D2(v,c)
          / (5*(4v)!*(3v+c+3)!*Psi2(v,c))          (exact identity).
  (C) Positivity (G3): Psi2 > 0 on the M=1 a>=6 domain (K8379
      certificates re-derived and grid-checked); Psi3 > 0 on the
      a>=7 domain by ONE quadrant 2D Newton certificate in
      coordinates v = c+5+e (covers c <= v-5; total degree 5,
      ALL b >= 0, b00 = 33850920, reconstruction exact) plus five
      strips c = v-k, k in {0,1,2,3,4} (1D Newton at
      v0 = 5,4,3,3,4; degree 5; ALL b >= 0), covering c in
      {v-4,...,v} and the finite boards v in {3,4} exactly.
  (D) R-MONO (G4): with all factors positive,
        margin(v,c+1) <= margin(v,c)  iff
        Delta(v,c) := (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
                      - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c)  >= 0,
      and Delta > 0 on the whole step domain by the quadrant
      certificate (v = c+5+e; degree 10; ALL b >= 0;
      b00 = 91403096448960; recon exact) covering steps c <= v-5
      plus strips c = v-k, k in {1,2,3,4} (1D Newton at
      v0 = 5,3,3,4; degree 10; ALL b >= 0), covering steps
      c in {v-4,...,v-1} and the finite step boards. Every step
      point has Delta >= b00 (resp. b0) > 0, so R-MONO is STRICT:
        margin(v,c) > margin(v,c+1)   (all steps in domain).
  (E) V-MONO (G5): margin(v+1,v+1) >= margin(v,v) iff
        NUM_X >= DEN_X, where (exact cross-multiplied comparison)
        NUM_X = (5v+1)(5v+2)(5v+3)(5v+4)(5v+5)(3v+3)(3v+4)(3v+5)
                * Psi3(v+1,v+1) * Psi2(v,v),
        DEN_X = (4v+1)(4v+2)(4v+3)(4v+4)^2(4v+5)(4v+6)(4v+7)
                * Psi3(v,v) * Psi2(v+1,v+1).
      D_exact := NUM_X - DEN_X has a 1D Newton certificate at
      v = 5 (degree 17, ALL 18 coefficients >= 0,
      b0 = 162955223531377385472000), so V-MONO holds STRICTLY
      for all v >= 5.
      ERRATUM (recorded): an earlier draft compared a WEAKER
      quantity (3v)(3v+1)*NUM_X - DEN_X (degree 19, all-b->=0
      Newton certificate at v=5); that is only a NECESSARY
      condition for the corner comparison and was DISCARDED.
      This kit proves the exact comparison.
  (F) FINAL (G6): for v >= 5, c in [0,v]:
        margin(v,c) > margin(v,v)  (c < v, strict R-MONO chain)
        margin(v,v) >= margin(5,5) = 149990/133437 > 1
        (V-MONO induction, strict for v > 5),
      with equality margin = 149990/133437 exactly at (5,5).
      v in {3,4}: six finite exact checks (all margins > 1, worst
      9538/8183 at (4,3) > 149990/133437).  QED.
  Consequences (G7): exact a=6 counterexample margins, a=5
      sign-flips, and OBSERVATIONS (finite censuses, NOT theorems):
      d5(0) = s3-5*s2+10*s1-10*s0 > 0 and s1 > s0 on the domain
      (v in [3,60] all c + spots); with s1 > s0 the theorem would
      give d5(0) > 10*(s1-s0) > 0, tying to the D(p,3) row-0 chain
      (K8365 ROW-0-DOMINANCE (i) n=3, M=1 form).

Gates: G1-REG / G2-CF / G3-PSI3 / G4-RMONO / G5-VMONO / G6-FINAL /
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

def domain7(v):                      # a >= 7, M = 1
    return range(0, min(v, 2*v-5) + 1)
def domain6(v):                      # a >= 6, M = 1
    return range(0, min(v, 2*v-4) + 1)
def steps(v):                        # c -> c+1 both inside domain7
    return range(0, min(v, 2*v-5))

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

# --------------------------------------------- Psi1/Psi2 (K8379), Psi3 (new)
f2 = pmul(pmul(pmul(pcon(4,V), padd(pcon(4,V), K(-1))), padd(pcon(4,V), K(-2))), padd(pcon(4,V), K(-3)))
g2 = pmul(pmul(pcon(4,V), padd(pcon(4,V), K(-1))), padd(pcon(4,V), K(-2)))
h2 = pmul(pmul(pmul(padd(C, K(2)), padd(pcon(4,V), K(1))), padd(pcon(4,V), K(2))), padd(pcon(4,V), K(3)))
T = padd(pcon(2,V), C)
D2P = pmul(pmul(pmul(padd(T, K(-1)), T), padd(T, K(1))), padd(T, K(2)))
T3P = pmul(pmul(T, padd(T, K(1))), padd(T, K(2)))
PSI2 = padd(pcon(4, f2), pcon(24, g2), pcon(-4, h2), pcon(-2, D2P), pcon(-12, T3P))
# Psi1 (K8379): 4(3v)(3v-1)(3v-2)(3v-3) + 12(3v)(3v-1)(3v-2)
#   - 3(c+1)(3v)(3v+1)(3v+2) - 6v(v+c)(v+c+1)(v+c+2)
f1 = pmul(pmul(pmul(pcon(3,V), padd(pcon(3,V), K(-1))), padd(pcon(3,V), K(-2))), padd(pcon(3,V), K(-3)))
g1 = pmul(pmul(pcon(3,V), padd(pcon(3,V), K(-1))), padd(pcon(3,V), K(-2)))
# -3(c+1)(3v)(3v+1)(3v+2)
h1 = pmul(padd(C, K(1)), pmul(pmul(pcon(3,V), padd(pcon(3,V), K(1))), padd(pcon(3,V), K(2))))
U = padd(V, C)
h1b = pmul(pcon(6, V), pmul(pmul(U, padd(U, K(1))), padd(U, K(2))))
PSI1 = padd(pcon(4, f1), pcon(12, g1), pcon(-3, h1), pcon(-1, h1b))
# Psi3 (new, M=1 s3 numerator)
f3 = pmul(pmul(pmul(pcon(5,V), padd(pcon(5,V), K(-1))), padd(pcon(5,V), K(-2))), padd(pcon(5,V), K(-3)))
g3 = pmul(pmul(pcon(5,V), padd(pcon(5,V), K(-1))), padd(pcon(5,V), K(-2)))
h3 = pmul(pmul(pmul(padd(C, K(3)), padd(pcon(5,V), K(2))), padd(pcon(5,V), K(3))), padd(pcon(5,V), K(4)))
BR3 = padd(pcon(4, f3), pcon(40, g3), pcon(-5, h3))
S3 = padd(pcon(3,V), C)
D1P = pmul(pmul(pmul(S3, padd(S3, K(1))), padd(S3, K(2))), padd(S3, K(3)))
PSI3 = padd(pmul(padd(pcon(5,V), K(1)), BR3),
            pcon(-1, pmul(D1P, padd(pcon(6,V), pcon(2,C), K(18)))))
Cp = padd(C, K(1))
DELTA = padd(
    pmul(pmul(padd(pcon(3,V), C, K(4)), PSI3), subst(PSI2, V, Cp)),
    pcon(-1, pmul(pmul(padd(pcon(2,V), C, K(3)), subst(PSI3, V, Cp)), PSI2)),
)
# quadrant coordinates v = c+5+e (new c in slot 0, new e in slot 1)
NWC = {(1,0): 1}; NWE = {(0,1): 1}
VQ = padd(NWC, K(5), NWE)
PSI3_Q = subst(PSI3, VQ, NWC)
DELTA_Q = subst(DELTA, VQ, NWC)
# V-MONO exact comparison polynomials
Vp = padd(V, K(1))
P21 = to1d(subst(PSI2, Vp, Vp)); P31 = to1d(subst(PSI3, Vp, Vp))
P20 = to1d(subst(PSI2, V, V));   P30 = to1d(subst(PSI3, V, V))
FAC_NUM = mul1(lin1(1,5), lin1(2,5), lin1(3,5), lin1(4,5), lin1(5,5),
                lin1(3,3), lin1(4,3), lin1(5,3))
FAC_DEN = mul1(lin1(1,4), lin1(2,4), lin1(3,4), lin1(4,4), lin1(4,4),
               lin1(5,4), lin1(6,4), lin1(7,4))
NUM_X = mul1(FAC_NUM, P31, P20)
DEN_X = mul1(FAC_DEN, P30, P21)
DEX = {}
for (i,), x in NUM_X.items(): DEX[(i,)] = DEX.get((i,), 0) + x
for (i,), x in DEN_X.items(): DEX[(i,)] = DEX.get((i,), 0) - x
DEX = {k: x for k, x in DEX.items() if x != 0}

# pinned certificate constants
PSI3_Q_B00 = 33850920
PSI3_Q_B = {(0,0):33850920,(0,1):53460840,(0,2):51820560,(0,3):30565560,
            (0,4):10108440,(0,5):1441680,(1,0):45820920,(1,1):46068600,
            (1,2):27803280,(1,3):9339960,(1,4):1347240,(2,0):39698400,
            (2,1):24788760,(2,2):8511000,(2,3):1246320,(3,0):21424800,
            (3,1):7599960,(3,2):1136760,(4,0):6577560,(4,1):1015680,
            (5,0):879240}
PSI3_STRIPS = {
    0: (5, [10799280, 23079120, 25964400, 16764600, 5895360, 879240]),
    1: (4, [4337280, 11806920, 16328400, 12574800, 5152560, 879240]),
    2: (3, [1331280, 5178720, 9380400, 8976000, 4409760, 879240]),
    3: (3, [2020800, 6469920, 10668600, 9635160, 4546200, 879240]),
    4: (4, [10311840, 19562880, 22174320, 14961600, 5561880, 879240]),
}
DELTA_Q_B00 = 91403096448960
DELTA_STRIPS = {
    1: (5, [17317820053440, 120742138175040, 490150402989120,
            1288007619266880, 2312519299853760, 2907434313380160,
            2568258178171200, 1566022072991040, 629000525502720,
            150008377317120, 16112459865600]),
    2: (3, [121724812800, 2820656252160, 26264350955520,
            128663238585600, 379558480590720, 720633967776000,
            905075535738240, 750025581984000, 395301740037120,
            120288582973440, 16112459865600]),
    3: (3, [303538026240, 5079490502400, 39271192133760,
            171497001306240, 467869159529280, 839032650993600,
            1008608014393920, 807128401988160, 413372349976320,
            122793708360960, 16112459865600]),
    4: (4, [8289653137920, 61414355445120, 270991316171520,
            777601912371840, 1521366758599680, 2075257408037760,
            1979054701332480, 1296412100000640, 556831814031360,
            141411293614080, 16112459865600]),
}
DEX_B = [162955223531377385472000, 3290165748729246759321600,
         37854178220941157493964800, 282125662111483564425523200,
         1469302665997481818712064000, 5609849886566259136776806400,
         16204881704353626753025228800, 36157440677844934313961984000,
         63129319813597439399226163200, 86829498766500826973530521600,
         94188534554696661303456153600, 80210596102260317911023206400,
         53023687198930758460940697600, 26663585357661601005296640000,
         9858278073940991340200755200, 2527247926638593441547264000,
         401369630623559426949120000, 29752617361942595248128000]
ANCHOR = Fraction(149990, 133437)
FINITE_MARGINS = {(3,0): Fraction(191555,103059), (3,1): Fraction(12943,10494),
                  (4,0): Fraction(10602,3029), (4,1): Fraction(816221,342056),
                  (4,2): Fraction(220875,132964), (4,3): Fraction(9538,8183)}

# ------------------------------------------------------------- closed forms
def E1_of(v, c): return factorial(3*v)//factorial(v+c-2)
def E2_of(v, c): return factorial(4*v)//factorial(2*v+c-2)
def E3_of(v, c): return factorial(5*v)//factorial(3*v+c+3)
def D1p_of(v, c): return 3*v*(v+c-1)*(v+c)*(v+c+1)
def D2_of(v, c): return (2*v+c-1)*(2*v+c)*(2*v+c+1)*(2*v+c+2)
def s0_cf(v, c):
    return Fraction(2*factorial(2*v), factorial(c)) * (2*(2*v-2)**2-(2*v+1)*c-c*c)
def s1_cf(v, c): return Fraction(E1_of(v,c)*pev2(PSI1,v,c), D1p_of(v,c))
def s2_cf(v, c): return Fraction(E2_of(v,c)*pev2(PSI2,v,c), D2_of(v,c))
def s3_cf(v, c): return Fraction(E3_of(v,c)*pev2(PSI3,v,c))
def margin(v, c):
    a = 2*v-c+2
    return Fraction(NumL_a(a,5,v), 5*NumL_a(a,4,v))
def margin_cf(v, c):
    return Fraction(factorial(5*v)*factorial(2*v+c-2)*pev2(PSI3,v,c)*D2_of(v,c),
                    5*factorial(4*v)*factorial(3*v+c+3)*pev2(PSI2,v,c))

# ============================================================== G1-REG
t0 = time.time()
for v in range(2, 26):
    for c in domain6(v):
        a = 2*v-c+2
        g = geom(a, 0, v)
        chk(g['M'] == 1 and g['r'] == v-c, "G1", f"M/r v={v} c={c}")
        chk(6 <= a <= 2*v+2, "G1", f"a range v={v} c={c}")
        for u in (0, 1, 2, 3):
            t = 2+u
            s = NumL_a(a, t, v)
            gg = geom(a, u, v)
            chk(gg['t'] == t, "G1", f"t convention v={v} c={c} u={u}")
            t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
            chk(s == gg['P']*gg['Br'] - (2*t5+t6), "G1", f"TAIL-5TERM v={v} c={c} u={u}")
# anchors: same engine reproduces other M slices
for (v, M, r) in [(2,1,2),(3,1,0),(2,2,0),(3,3,0),(2,7,0),(4,7,0)]:
    a = M*(v+1)+r+1
    for u in (1, 2):
        t = M+1+u
        s = NumL_a(a, t, v)
        g = geom(a, u, v)
        t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
        chk(s == g['P']*g['Br'] - (2*t5+t6), "G1", f"anchor M={M} v={v} r={r} u={u}")
# published-value anchors (K8379 / K8380)
chk(Fraction(NumL_a(6,4,2), 4*NumL_a(6,3,2)) == Fraction(343,165), "G1", "K8379 anchor (2,0)")
chk(Fraction(NumL_a(6,4,4), 4*NumL_a(6,3,4)) == Fraction(3464,2035), "G1", "K8379 anchor (4,4)")
chk(Fraction(NumL_a(7,6,2), 6*NumL_a(7,5,2)) == Fraction(10234,15705), "G1", "K8380 M2 counterexample (2,0,7)")
chk(Fraction(NumL_a(8,6,2), 6*NumL_a(8,5,2)) == Fraction(16478,16525), "G1", "K8380 M2 counterexample (2,1,8)")
chk(Fraction(NumL_a(6,5,2), 5*NumL_a(6,4,2)) == Fraction(3645,5488), "G1", "K8380 M1 a=6 (2,0)")
GATES.append(("G1-REG", CHECKS, len(FAILS))); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G2-CF
for v in range(2, 41):
    for c in domain6(v):
        a = 2*v-c+2
        chk(s0_cf(v,c) == NumL_a(a,2,v), "G2", f"s0 cf v={v} c={c}")
        chk(s1_cf(v,c) == NumL_a(a,3,v), "G2", f"s1 cf v={v} c={c}")
        chk(s2_cf(v,c) == NumL_a(a,4,v), "G2", f"s2 cf v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,5,v), "G2", f"s3 cf v={v} c={c}")
        chk(s0_cf(v,c) > 0 and s1_cf(v,c) > 0 and s2_cf(v,c) > 0 and s3_cf(v,c) > 0,
            "G2", f"positivity v={v} c={c}")
for v in (60, 80, 100):
    for c in (0, v//2, min(v, 2*v-4)):
        a = 2*v-c+2
        chk(s2_cf(v,c) == NumL_a(a,4,v), "G2", f"s2 spot v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,5,v), "G2", f"s3 spot v={v} c={c}")
GATES.append(("G2-CF", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G3-PSI3
# Psi3 quadrant 2D Newton certificate (covers c <= v-5)
degQ = max(i+j for (i,j) in PSI3_Q)
tabQ = newton2d(PSI3_Q, degQ+2)
chk(degQ == 5, "G3", f"PSI3_Q degree {degQ}")
for (i,j), val in tabQ.items():
    chk(val >= 0, "G3", f"PSI3_Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ:
        chk(val == 0, "G3", f"PSI3_Q b({i},{j}) == 0 (degree)")
    if (i,j) in PSI3_Q_B:
        chk(val == PSI3_Q_B[(i,j)], "G3", f"PSI3_Q b({i},{j}) pinned")
chk(tabQ[(0,0)] == PSI3_Q_B00, "G3", f"PSI3_Q b00 = {tabQ[(0,0)]}")
for c_ in range(0, 14):
    for e_ in range(0, 14):
        chk(recon2d(tabQ, c_, e_) == pev2(PSI3_Q, c_, e_), "G3", f"PSI3_Q recon c={c_} e={e_}")
# Psi3 strips c = v-k, k in {0..4}
for k, (v0, bexp) in PSI3_STRIPS.items():
    Pk = to1d(subst(PSI3, V, padd(V, K(-k))))
    b, d = newton1d(Pk, v0)
    chk(d == 5, "G3", f"PSI3 strip k={k} degree {d}")
    chk(b == bexp, "G3", f"PSI3 strip k={k} b pinned")
    chk(all(x >= 0 for x in b) and b[0] > 0, "G3", f"PSI3 strip k={k} all b>=0")
    for vv in range(v0, v0+25):
        chk(recon1d(b, v0, vv) == ev1(Pk, vv), "G3", f"PSI3 strip k={k} recon v={vv}")
# coverage: every domain7 point is covered by quadrant or a strip with v >= v0
for v in range(3, 61):
    for c in domain7(v):
        cov = (c <= v-5) or any(c == v-k and v >= PSI3_STRIPS[k][0] for k in range(5))
        chk(cov, "G3", f"PSI3 coverage v={v} c={c}")
        chk(pev2(PSI3, v, c) > 0, "G3", f"PSI3>0 v={v} c={c}")
# Psi2 > 0 (K8379 certificates re-derived) on domain6 (steps need c+1)
PSI2_Q = subst(PSI2, padd(NWC, K(4), NWE), NWC)
deg2 = max(i+j for (i,j) in PSI2_Q)
tab2 = newton2d(PSI2_Q, deg2+2)
chk(tab2[(0,0)] == 190128, "G3", f"PSI2_Q b00 = {tab2[(0,0)]}")
chk(all(x >= 0 for x in tab2.values()), "G3", "PSI2_Q all b>=0")
for c_ in range(0, 12):
    for e_ in range(0, 12):
        chk(recon2d(tab2, c_, e_) == pev2(PSI2_Q, c_, e_), "G3", f"PSI2_Q recon c={c_} e={e_}")
PSI2_STRIPS_EXP = {0: 41568, 1: 84168, 2: 122736, 3: 157872}
for k in range(4):
    Pk = to1d(subst(PSI2, V, padd(V, K(-k))))
    b, d = newton1d(Pk, 4)
    chk(all(x >= 0 for x in b) and b[0] == PSI2_STRIPS_EXP[k], "G3", f"PSI2 strip k={k} b0={b[0] if b else None}")
for v in range(2, 61):
    for c in domain6(v):
        chk(pev2(PSI2, v, c) > 0, "G3", f"PSI2>0 v={v} c={c}")
# Psi1 > 0 (K8379 cited; grid)
for v in range(2, 46):
    for c in domain6(v):
        chk(pev2(PSI1, v, c) > 0, "G3", f"PSI1>0 v={v} c={c}")
GATES.append(("G3-PSI3", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G4-RMONO
# exact identity margin = (5v)!(2v+c-2)! Psi3 D2 / (5 (4v)! (3v+c+3)! Psi2)
for v in range(3, 36):
    for c in domain7(v):
        chk(margin(v,c) == margin_cf(v,c), "G4", f"margin identity v={v} c={c}")
# step ratio identity + equivalence iff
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
# Delta quadrant certificate (covers steps c <= v-5)
degD = max(i+j for (i,j) in DELTA_Q)
tabD = newton2d(DELTA_Q, degD+2)
chk(degD == 10, "G4", f"DELTA_Q degree {degD}")
for (i,j), val in tabD.items():
    chk(val >= 0, "G4", f"DELTA_Q b({i},{j}) >= 0 (={val})")
    if i+j > degD:
        chk(val == 0, "G4", f"DELTA_Q b({i},{j}) == 0 (degree)")
chk(tabD[(0,0)] == DELTA_Q_B00, "G4", f"DELTA_Q b00 = {tabD[(0,0)]}")
for c_ in range(0, 14):
    for e_ in range(0, 14):
        chk(recon2d(tabD, c_, e_) == pev2(DELTA_Q, c_, e_), "G4", f"DELTA_Q recon c={c_} e={e_}")
# Delta strips c = v-k, k in {1,2,3,4}
for k, (v0, bexp) in DELTA_STRIPS.items():
    Pk = to1d(subst(DELTA, V, padd(V, K(-k))))
    b, d = newton1d(Pk, v0)
    chk(d == 10, "G4", f"DELTA strip k={k} degree {d}")
    chk(b == bexp, "G4", f"DELTA strip k={k} b pinned")
    chk(all(x >= 0 for x in b) and b[0] > 0, "G4", f"DELTA strip k={k} all b>=0")
    for vv in range(v0, v0+20):
        chk(recon1d(b, v0, vv) == ev1(Pk, vv), "G4", f"DELTA strip k={k} recon v={vv}")
# coverage: every step point covered by quadrant (c <= v-5) or strip k in 1..4
for v in range(3, 61):
    for c in steps(v):
        cov = (c <= v-5) or any(c == v-k and v >= DELTA_STRIPS[k][0] for k in range(1,5))
        chk(cov, "G4", f"Delta coverage v={v} c={c}")
# direct strict c-monotonicity grid
for v in range(3, 61):
    for c in steps(v):
        chk(margin(v, c+1) < margin(v, c), "G4", f"margin c-decr v={v} c={c}")
GATES.append(("G4-RMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G5-VMONO
# exact corner ratio identity
for v in range(5, 41):
    rat = Fraction(margin(v+1, v+1), margin(v, v))
    rat_cf = Fraction(ev1(NUM_X, v), ev1(DEN_X, v))
    chk(rat == rat_cf, "G5", f"corner ratio identity v={v}")
    chk(ev1(DEN_X, v) > 0, "G5", f"DEN_X>0 v={v}")
    mm = margin(v+1, v+1) >= margin(v, v)
    dd = ev1(DEX, v) >= 0
    chk(mm == dd, "G5", f"equiv v={v}")
# D_exact 1D Newton certificate at v=5
bE, dE = newton1d(DEX, 5)
chk(dE == 17, "G5", f"D_exact degree {dE}")
chk(len(bE) == 18, "G5", f"D_exact len {len(bE)}")
chk(bE == DEX_B, "G5", "D_exact b pinned")
chk(all(x >= 0 for x in bE) and bE[0] > 0, "G5", f"D_exact all b>=0, b0={bE[0]}")
for vv in range(5, 130):
    chk(recon1d(bE, 5, vv) == ev1(DEX, vv), "G5", f"D_exact recon v={vv}")
    chk(ev1(DEX, vv) > 0, "G5", f"D_exact>0 v={vv}")
# direct strict v-monotonicity on corners
for v in range(5, 61):
    chk(margin(v+1, v+1) > margin(v, v), "G5", f"corner v-incr v={v}")
GATES.append(("G5-VMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G6-FINAL
chk(margin(5,5) == ANCHOR, "G6", f"anchor margin(5,5) = {margin(5,5)}")
chk(ANCHOR > 1, "G6", "anchor > 1")
# finite boards v in {3,4}
for (v,c), mexp in FINITE_MARGINS.items():
    m = margin(v, c)
    chk(m == mexp, "G6", f"finite ({v},{c}) = {m}")
    chk(m > 1, "G6", f"finite >1 ({v},{c})")
    chk(m > ANCHOR, "G6", f"finite >anchor ({v},{c})")
# assembly grid: chain margin(v,c) >= margin(v,v) >= anchor
for v in range(5, 81):
    chk(margin(v, v) >= ANCHOR, "G6", f"chain2 v={v}")
    for c in domain7(v):
        m = margin(v, c)
        chk(m >= margin(v, v), "G6", f"chain1 v={v} c={c}")
        chk(m >= ANCHOR, "G6", f"uniform v={v} c={c}")
        if (v, c) != (5, 5):
            chk(m > ANCHOR, "G6", f"strict-uniform v={v} c={c}")
# uniform integer form: 133437*s3 >= 749950*s2 (equality iff (5,5))
for v in range(3, 61):
    for c in domain7(v):
        a = 2*v-c+2
        s2 = NumL_a(a,4,v); s3 = NumL_a(a,5,v)
        chk(133437*s3 >= 749950*s2, "G6", f"uniform int v={v} c={c}")
        chk(s3 > 5*s2, "G6", f"direct s3>5s2 v={v} c={c}")
for v in (100, 150, 200):
    for c in (0, v//2, min(v, 2*v-5)):
        a = 2*v-c+2
        chk(NumL_a(a,5,v) > 5*NumL_a(a,4,v), "G6", f"direct spot v={v} c={c}")
        chk(133437*NumL_a(a,5,v) >= 749950*NumL_a(a,4,v), "G6", f"uniform spot v={v} c={c}")
# census worst point = anchor at (5,5)
worst = None
for v in range(3, 81):
    for c in domain7(v):
        m = margin(v, c)
        if worst is None or m < worst[0]: worst = (m, v, c)
chk(worst[0] == ANCHOR and worst[1:] == (5,5), "G6", f"census worst {worst}")
GATES.append(("G6-FINAL", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G7-CONSEQ
# a=6: exactly three M=1 boards, all genuine failures (exact margins)
a6_boards = []
for v in range(2, 5):
    for c in domain6(v):
        if 2*v-c+2 == 6: a6_boards.append((v,c))
chk(a6_boards == [(2,0),(3,2),(4,4)], "G7", f"a6 boards {a6_boards}")
for (v,c), mexp in [((2,0), Fraction(3645,5488)),
                    ((3,2), Fraction(1161,1540)),
                    ((4,4), Fraction(2689,3464))]:
    m = margin(v, c)
    chk(m == mexp, "G7", f"a=6 ({v},{c}) margin {m}")
    chk(m < 1, "G7", f"a=6 ({v},{c}) fails")
    s2 = NumL_a(6,4,v); s3 = NumL_a(6,5,v)
    chk(s2 > 0 and s3 > 0, "G7", f"a=6 ({v},{c}) genuine (s2,s3>0)")
# a=5 sign-flip boards
for (v, r) in [(2,1),(3,0)]:
    a = (v+1)+r+1
    chk(a == 5, "G7", f"a5 board (v,r)=({v},{r})")
    chk(NumL_a(5,4,v) < 0 and NumL_a(5,5,v) < 0, "G7", f"a5 sign-flip (v,r)=({v},{r})")
# OBSERVATIONS (finite censuses, NOT theorems): d5(0) > 0 and s1 > s0
d5viol = 0; s1viol = 0; d5min = None
for v in range(3, 61):
    for c in domain7(v):
        a = 2*v-c+2
        s0 = NumL_a(a,2,v); s1 = NumL_a(a,3,v)
        s2 = NumL_a(a,4,v); s3 = NumL_a(a,5,v)
        d5 = s3 - 5*s2 + 10*s1 - 10*s0
        if d5 <= 0: d5viol += 1
        if s1 <= s0: s1viol += 1
        if d5min is None or d5 < d5min: d5min = d5
chk(d5viol == 0, "G7", f"d5 census violations = {d5viol}")
chk(s1viol == 0, "G7", f"s1>s0 census violations = {s1viol}")
for v in (100, 150):
    for c in (0, v//2, min(v, 2*v-5)):
        a = 2*v-c+2
        s0 = NumL_a(a,2,v); s1 = NumL_a(a,3,v)
        s2 = NumL_a(a,4,v); s3 = NumL_a(a,5,v)
        chk(s3-5*s2+10*s1-10*s0 > 0, "G7", f"d5 spot v={v} c={c}")
        chk(s1 > s0, "G7", f"s1>s0 spot v={v} c={c}")
# d5 split identity (definition-level check)
for v in range(3, 26):
    for c in domain7(v):
        a = 2*v-c+2
        s0 = NumL_a(a,2,v); s1 = NumL_a(a,3,v)
        s2 = NumL_a(a,4,v); s3 = NumL_a(a,5,v)
        chk(s3-5*s2+10*s1-10*s0 == (s3-5*s2) + 10*(s1-s0), "G7", f"d5 split v={v} c={c}")
GATES.append(("G7-CONSEQ", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
result = {
    "theorem": "RAW-STEP-3-M1: s3 > 5*s2 for all M=1 boards a>=7 (v>=3, c in [0,min(v,2v-5)]); uniform sharp attained bound margin = s3/(5*s2) >= 149990/133437 with equality iff (v,c)=(5,5); boundary fully characterized (3 exact a=6 failures, 2 a=5 sign-flips)",
    "kit": "verify_rawstep3_m1.py",
    "lane": "0245z fast lane, K8381 (provisional)",
    "gates": [{"gate": g, "checks": n, "fails": f} for g, n, f in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "all_gates_pass": len(FAILS) == 0,
    "closed_forms": {
        "s2": "E2*Psi2/D2 (K8379); E2=(4v)!/(2v+c-2)!, D2=(2v+c-1)(2v+c)(2v+c+1)(2v+c+2)",
        "s3": "E3*Psi3 (NEW, no extra denominator); E3=(5v)!/(3v+c+3)!, Psi3=(5v+1)*Br3-(3v+c)(3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+18), Br3=4(5v)(5v-1)(5v-2)(5v-3)+40(5v)(5v-1)(5v-2)-5(5v+2)(5v+3)(5v+4)(c+3)",
        "s0": "2(2v)!/c!*(2(2v-2)^2-(2v+1)c-c^2) (S0CF-M1, K8379)",
        "s1": "E1*Psi1/D1p (K8379)",
        "margin": "(5v)!*(2v+c-2)!*Psi3*D2 / (5*(4v)!*(3v+c+3)!*Psi2)",
    },
    "certificates": {
        "psi3_quadrant_2d": {"coords": "v=c+5+e covers c<=v-5", "degree": 5,
                              "b00": tabQ[(0,0)], "all_nonneg": True,
                              "nonzero_count": len([1 for x in tabQ.values() if x])},
        "psi3_strips_1d": {f"c=v-{k}": {"v0": PSI3_STRIPS[k][0], "degree": 5,
                                        "b0": PSI3_STRIPS[k][1][0]} for k in range(5)},
        "delta_quadrant_2d": {"coords": "v=c+5+e covers steps c<=v-5", "degree": 10,
                               "b00": tabD[(0,0)], "all_nonneg": True,
                               "nonzero_count": len([1 for x in tabD.values() if x])},
        "delta_strips_1d": {f"c=v-{k}": {"v0": DELTA_STRIPS[k][0], "degree": 10,
                                          "b0": DELTA_STRIPS[k][1][0]} for k in range(1,5)},
        "vmono_d_exact_1d": {"form": "NUM_X-DEN_X, NUM_X=(5v+1..5v+5)(3v+3)(3v+4)(3v+5)Psi3(v+1,v+1)Psi2(v,v), DEN_X=(4v+1)(4v+2)(4v+3)(4v+4)^2(4v+5)(4v+6)(4v+7)Psi3(v,v)Psi2(v+1,v+1)",
                              "degree": 17, "v0": 5, "b0": bE[0], "all_nonneg": True},
    },
    "uniform_constant": {"margin_bound": "149990/133437", "s3_over_s2_bound": "749950/133437",
                          "sharp": True, "attained": True, "attained_at": "(v,c)=(5,5)",
                          "note": "strict R-MONO (Delta>0 everywhere via positive b00/b0 Newton certificates) and strict V-MONO (D_exact>0) give unique attainment"},
    "boundary": {"a6_failures": {"(2,0)": "3645/5488", "(3,2)": "1161/1540", "(4,4)": "2689/3464"},
                  "a5_signflip": "(v,r)=(2,1),(3,0): s2<0 and s3<0"},
    "consequences": {
        "d5_observation": "d5(0)=s3-5s2+10s1-10s0 > 0 on v in [3,60] all c + spots (CENSUS, not theorem); s1>s0 census-clean; with s1>s0 the theorem gives d5(0) > 10(s1-s0) > 0 (conditional tie to K8365 ROW-0-DOMINANCE (i) n=3 M=1 form)",
    },
    "erratum": "an earlier draft's V-MONO polynomial (3v)(3v+1)*NUM_X - DEN_X (deg 19, all-b-nonneg Newton at v=5) is only a NECESSARY condition for the corner comparison and was DISCARDED; this kit proves the exact deg-17 comparison NUM_X >= DEN_X",
    "rawstep3_status": "M=0 PROVED (K8380, uniform sharp 4096/729); M=1 PROVED (this, uniform sharp attained 749950/133437 for s3/s2, boundary a>=7 fully characterized); M=2 has 2 exact counterexamples at v=2, conjectured v>=3; M>=3 census-only",
    "deterministic": True,
    "elapsed_seconds": round(elapsed, 2),
}
if FAILS:
    result["fail_samples"] = FAILS[:20]
print(json.dumps(result, indent=1))
if FAILS:
    print("FAILURES:", *FAILS[:20], sep="\n  ")
    sys.exit(1)
