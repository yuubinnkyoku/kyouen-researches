#!/usr/bin/env python3
"""verify_rawstep3_m0.py - Theorem RAW-STEP-3-M0 (sharp uniform form)
(K8380 kit, 0245z fast lane).  Closes the M=0 slice of conjecture
RAW-STEP-3 and proves a SHARP UNIFORM strengthening.

THEOREM RAW-STEP-3-M0 (proved by this kit):
  For every v >= 5 and every c in [0, v-5]
  (M = 0, a = v-c+1 in [6, v+1], r = v-c in [5, v]):
      s3 > 4*s2,    s_u = NumL_a(a, 1+u, v)  (u=2,3 -> t=3,4),
  and moreover UNIFORMLY
      s3/s2 > 4096/729        (4096/729 = 5.618... > 5),
  i.e. margin3 := s3/(4*s2) > 1024/729 on the whole domain.
  The uniform constant is SHARP:  inf margin3 = 1024/729, the limit of
  the edge margin margin3(v,v-5) as v -> infinity (edge margin is
  grid-observed strictly decreasing, v in [5,300]; monotonicity is an
  OBSERVATION, not needed for the theorem).

PROOF STRUCTURE (all steps machine-verified, exact Fractions):
  (A) Closed forms (G2), with E2 = (3v)!/(2v+c-1)!, E3 = (4v)!/(3v+c+1)!,
      Y = (2v+c)(2v+c+1)(2v+c+2), Z3 = (3v+c+2)(3v+c+3):
        s2 = E2*A/Y  (K8378 closed form; A = 65v^3-237v^2-80v-24
              -51v^2c-75vc-28c-12vc^2-12c^2-2c^3),
        s3 = E3*A3/Z3 (NEW; A3 = 4(4v)(4v-1)(4v-2)(4v-3)
              + 24(4v)(4v-1)(4v-2)
              - 4(v+c+3)(4v+1)(4v+2)(4v+3)
              - 2(3v+c+1)(3v+c+2)(3v+c+3)(3v+c+6)).
  (B) margin3 ratio step in c: with all cross factors positive,
        margin3(v,c+1) <= margin3(v,c)  iff
        Delta3(v,c) := A3(v,c)*A(v,c+1)*(3v+c+4)
                       - A3(v,c+1)*A(v,c)*(2v+c+3)  >= 0.
  (C) A3 > 0 (G3): exact identity
        A3(v,c) - A3(v,c+1) = 4(4v+1)(4v+2)(4v+3)
              + 2(3v+c+2)(3v+c+3)(12v+4c+22)  > 0
      (all factors positive on the domain), so A3 decreases in c and
      A3(v,c) >= A3(v,v-5); the latter as a 1D poly in v has Newton
      certificate at v=5: degree 3, ALL b >= 0, b0 = 83616.
      A > 0: K8378 (grid-checked here; boundary identity
      A(v,v-5) = 81v^2-63v+66 verified).
  (D) R-MONO (G4): margin3 strictly decreases in c on steps
      c in [0, v-6]; Delta3 >= 0 there by ONE quadrant 2D Newton
      certificate in coordinates v = c+6+e (covers exactly c <= v-6):
      degree 8, ALL b >= 0, b00 = 5922783936, recon exact.
      Hence margin3(v,c) >= margin3(v,v-5) for all v >= 5, c in [0,v-5].
  (E) EDGE (G5): at c = v-5 the factors (3v-5)(3v-4)(3v-3) of E3/E2
      cancel against Y and (4v-3)(4v-2) against Z3, giving the exact
      identity margin3(v,v-5) = NUM(v)/(4*DEN(v)) with
        NUM = (4v-1)(4v)*A3(v,v-5),
        DEN = (3v-2)(3v-1)(3v)*(81v^2-63v+66).
      D_E := NUM - 4*DEN > 0  <=>  margin3 > 1:  1D Newton certificate
      at v=5, degree 5, ALL b >= 0
      (b = [12380160, 18071808, 16671648, 9491616, 3051936, 424800]).
  (F) UNIFORM (G5, NEW): lead coeffs NUM ~ 12288v^5, 4*DEN ~ 8748v^5 and
      729*12288 = 1024*8748, so margin3(v,v-5) -> 1024/729; the deficit
        F := 729*NUM - 4096*DEN  (degree 4, leading v^5 cancels)
      has 1D Newton certificate at v=5: ALL b >= 0,
      b0 = 3303930240.  Hence margin3(v,v-5) > 1024/729 for all v >= 5.
  (G) FINAL (G6): margin3(v,c) >= margin3(v,v-5) > 1024/729 on the
      whole domain  =>  s3 > (4096/729)*s2 > 4*s2.  QED.

Consequences (G7):
  d4(0) = s3-4*s2+6*s1-4*s0 = (s3-4*s2)+(6*s1-4*s0) > 0 by the theorem
  and G-STEP M=0 (s1 > 2*s0, K8367/K8368).  Together with d1(0) = s0 > 0
  (K8378 S0CF), d2(0) = s1-2*s0 > 0 (G-STEP), d3(0) = s2-3*s1+3*s0 > 0
  (K8378), the row-0 Newton positivity through order 3 holds, so by
  K8365 ROW-0-DOMINANCE (i) n=3 the THIRD beyond column D(p,3) is
  all-row positive on M=0 boards.  All d_k(0) identities are verified
  here against independent divided differences of g(t) = NumL(t)/t.
  Boundary sharpness: at a=5 (M=0) the closed form
      s3 = -192*v*(2v-1)*(4v+1) < 0   for all v >= 1
  (sign failure, much stronger than margin failure).
  Cross-M finite censuses (OBSERVATIONS, not theorems):
    M=1: fails exactly at the three a=6 boards (v,c) = (2,0),(3,2),
    (4,4) with margins 3645/5488, 1161/1540, 2689/3464; a=5 boards
    (v,r) = (2,1),(3,0) have s2 < 0 AND s3 < 0 (sign-flipped); census
    a >= 7, v in [2,80]: 0 violations, worst 149990/133437 at (5,0,7).
    -> CONJECTURE RAW-STEP-3-M1: s3 > 5*s2 for all M=1 boards a >= 7.
    M=2: COUNTEREXAMPLES to the naive all-v statement: (v,r,a) =
    (2,0,7) margin 10234/15705, (2,1,8) margin 16478/16525, both with
    s2,s3 > 0 (genuine).  Census v in [3,40]: 0 violations (worst
    3129836/2506595 at (3,0,9)); (2,2,9) passes.
    M=3: census v in [2,25] clean, worst 149591/140085 at (2,0,10)
    (tightest observed slice).  M=4 (v in [2,12]) and M=7 (v in [2,8])
    spot censuses clean.

Gates: G1-REG / G2-CF / G3-A3POS / G4-RMONO / G5-EDGE / G6-FINAL / G7-CONSEQ.
Standard library only, exact Fractions, deterministic.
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

def cmax(v): return v-5                      # M=0: c in [0, v-5], a=v-c+1
def mdomain(v): return range(0, cmax(v)+1)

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
def ev1(p, v): return sum(a*(v**i) for (i,),a in p.items())
def L(a, b):
    r = {}
    if a: r[(0,)] = a
    if b: r[(1,)] = b
    return {k: x for k, x in r.items() if x != 0}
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

# ------------------------------------------- A (K8378), A3 as 2D polys
A2D = padd({(3,0):65,(2,0):-237,(1,0):-80,(0,0):-24,
            (2,1):-51,(1,1):-75,(0,1):-28,(1,2):-12,(0,2):-12,(0,3):-2})
f3 = pmul(pmul(pmul(pcon(4,V), padd(pcon(4,V), K(-1))), padd(pcon(4,V), K(-2))), padd(pcon(4,V), K(-3)))
g3 = pmul(pmul(pcon(4,V), padd(pcon(4,V), K(-1))), padd(pcon(4,V), K(-2)))
h3 = pmul(pmul(pmul(padd(padd(V, C), K(3)), padd(pcon(4,V), K(1))), padd(pcon(4,V), K(2))), padd(pcon(4,V), K(3)))
k31 = padd(pcon(3,V), C, K(1)); k32 = padd(pcon(3,V), C, K(2))
k33 = padd(pcon(3,V), C, K(3)); k36 = padd(pcon(3,V), C, K(6))
A3 = padd(pcon(4, f3), pcon(24, g3), pcon(-4, h3),
          pcon(-2, pmul(pmul(k31, k32), pmul(k33, k36))))
Cp = padd(C, K(1))
DELTA3 = padd(
    pmul(pmul(A3, subst(A2D, V, Cp)), padd(pcon(3,V), C, K(4))),
    pcon(-1, pmul(pmul(subst(A3, V, Cp), A2D), padd(pcon(2,V), C, K(3)))),
)
# quadrant coordinates (c,e): v = c+6+e
CE_C = {(1,0): 1}; CE_E = {(0,1): 1}
Vq = padd(CE_C, K(6), CE_E)
D3Q = subst(DELTA3, Vq, CE_C)
A3_edge = to1d(subst(A3, V, padd(V, K(-5))))
A_edge = to1d(subst(A2D, V, padd(V, K(-5))))
Q1 = {(0,): 66, (1,): -63, (2,): 81}        # 81v^2-63v+66
NUM = mul1(L(-1,4), L(0,4), A3_edge)
DEN = mul1(L(-2,3), L(-1,3), L(0,3), Q1)
DE = {}
for (i,), x in NUM.items(): DE[(i,)] = DE.get((i,), 0) + x
for (i,), x in DEN.items(): DE[(i,)] = DE.get((i,), 0) - 4*x
DE = {k: x for k, x in DE.items() if x != 0}
F = {}
for (i,), x in NUM.items(): F[(i,)] = F.get((i,), 0) + 729*x
for (i,), x in DEN.items(): F[(i,)] = F.get((i,), 0) - 4096*x
F = {k: x for k, x in F.items() if x != 0}

# ------------------------------------------------------------- closed forms
def E2_of(v, c): return factorial(3*v)//factorial(2*v+c-1)
def E3_of(v, c): return factorial(4*v)//factorial(3*v+c+1)
def Y_of(v, c): return (2*v+c)*(2*v+c+1)*(2*v+c+2)
def Z3_of(v, c): return (3*v+c+2)*(3*v+c+3)
def s2_cf(v, c): return Fraction(E2_of(v,c)*pev2(A2D,v,c), Y_of(v,c))
def s3_cf(v, c): return Fraction(E3_of(v,c)*pev2(A3,v,c), Z3_of(v,c))
def s0_cf(v, c): return 3*(factorial(v)//factorial(c))*(v-c+1-5)
def margin3(v, c):
    a = v-c+1
    return Fraction(NumL_a(a,4,v), 4*NumL_a(a,3,v))
LIM = Fraction(1024, 729)

# ============================================================== G1-REG
t0 = time.time()
for v in range(5, 31):
    for c in mdomain(v):
        a = v-c+1
        g = geom(a, 0, v)
        chk(g['M'] == 0 and g['r'] == v-c, "G1", f"M/r v={v} c={c}")
        chk(a >= 6, "G1", f"a>=6 v={v} c={c}")
        for u in (0, 1, 2, 3):
            t = 1+u
            s = NumL_a(a, t, v)
            gg = geom(a, u, v)
            t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
            corr = 2*t5+t6
            chk(s == gg['P']*gg['Br'] - corr, "G1", f"TAIL-5TERM v={v} c={c} u={u}")
# anchors: same engine reproduces other M slices
for (v, M, r) in [(2,1,2),(3,1,0),(2,2,0),(3,3,0),(2,7,0),(4,7,0)]:
    a = M*(v+1)+r+1
    for u in (1, 2):
        s = NumL_a(a, M+1+u, v)
        g = geom(a, u, v)
        t1,t2,t3,t4,t5,t6 = numl_terms(a, M+1+u, v)
        chk(s == g['P']*g['Br'] - (2*t5+t6), "G1", f"anchor M={M} v={v} r={r} u={u}")
# spot anchor values (independently recorded): M=1 a=6 v=2 margins (K8379)
chk(Fraction(NumL_a(6,4,2), 4*NumL_a(6,3,2)) == Fraction(343,165), "G1", "K8379 anchor (2,0)")
chk(Fraction(NumL_a(6,4,4), 4*NumL_a(6,3,4)) == Fraction(3464,2035), "G1", "K8379 anchor (4,4)")
GATES.append(("G1-REG", CHECKS, len(FAILS))); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G2-CF
for v in range(5, 51):
    for c in mdomain(v):
        a = v-c+1
        s2 = NumL_a(a, 3, v); s3 = NumL_a(a, 4, v)
        chk(s2_cf(v,c) == s2, "G2", f"s2 cf v={v} c={c}")
        chk(s3_cf(v,c) == s3, "G2", f"s3 cf v={v} c={c}")
        chk(s0_cf(v,c) == NumL_a(a, 1, v), "G2", f"s0 cf (S0CF K8378) v={v} c={c}")
        chk(s0_cf(v,c) > 0, "G2", f"s0>0 v={v} c={c}")
for v in (60, 80, 100):
    for c in (0, (v-5)//2, v-5):
        a = v-c+1
        chk(s2_cf(v,c) == NumL_a(a,3,v), "G2", f"s2 spot v={v} c={c}")
        chk(s3_cf(v,c) == NumL_a(a,4,v), "G2", f"s3 spot v={v} c={c}")
GATES.append(("G2-CF", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G3-A3POS
# exact c-decrease identity
rhs = padd(pcon(4, pmul(pmul(padd(pcon(4,V),K(1)), padd(pcon(4,V),K(2))), padd(pcon(4,V),K(3)))),
           pcon(2, pmul(pmul(padd(pcon(3,V),C,K(2)), padd(pcon(3,V),C,K(3))),
                       padd(pcon(12,V), pcon(4,C), K(22)))))
diff = padd(A3, pcon(-1, subst(A3, V, Cp)))
chk(diff == rhs, "G3", "A3 c-decrease identity (polynomial equality)")
for v in range(5, 31):
    for c in range(0, 26):
        chk(pev2(diff,v,c) == pev2(rhs,v,c), "G3", f"A3 dec id v={v} c={c}")
        chk(pev2(diff,v,c) > 0, "G3", f"A3 dec >0 v={v} c={c}")
# factor positivity on domain
for v in range(5, 31):
    for c in range(0, v):
        chk((4*v+1)*(4*v+2)*(4*v+3) > 0, "G3", f"fac1 v={v} c={c}")
        chk((3*v+c+2)*(3*v+c+3)*(12*v+4*c+22) > 0, "G3", f"fac2 v={v} c={c}")
# A3(v,v-5) 1D Newton certificate at v=5
bA3, dA3 = newton1d(A3_edge, 5)
chk(all(x >= 0 for x in bA3), "G3", f"A3edge all b>=0 (n={len(bA3)})")
chk(bA3[0] > 0, "G3", f"A3edge b0={bA3[0]}")
chk(bA3 == [83616, 63936, 26496, 4608], "G3", f"A3edge b={bA3}")
for vv in range(5, 60):
    chk(recon1d(bA3, 5, vv) == ev1(A3_edge, vv), "G3", f"A3edge recon v={vv}")
    chk(ev1(A3_edge, vv) > 0, "G3", f"A3edge>0 v={vv}")
# A > 0 (K8378 cited; grid here) + boundary identity
for v in range(5, 81):
    for c in mdomain(v):
        chk(pev2(A2D,v,c) > 0, "G3", f"A>0 v={v} c={c}")
        chk(pev2(A3,v,c) > 0, "G3", f"A3>0 v={v} c={c}")
    chk(ev1(A_edge, v) == 81*v*v-63*v+66, "G3", f"A(v,v-5) K8378 id v={v}")
    chk(ev1(A_edge, v) > 0, "G3", f"A(v,v-5)>0 v={v}")
GATES.append(("G3-A3POS", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G4-RMONO
# equivalence: margin3(v,c+1) <= margin3(v,c)  iff  Delta3 >= 0
for v in range(5, 41):
    for c in range(0, v-5):
        mm = margin3(v, c+1) <= margin3(v, c)
        dd = pev2(DELTA3, v, c) >= 0
        chk(mm == dd, "G4", f"equiv v={v} c={c}")
        chk(pev2(DELTA3, v, c) > 0, "G4", f"Delta3>0 grid v={v} c={c}")
# cross-factor positivity on the step domain
for v in range(5, 26):
    for c in range(0, v-5):
        chk((3*v+c+4) > 0 and (2*v+c+3) > 0, "G4", f"linfac v={v} c={c}")
        chk(pev2(A2D,v,c+1) > 0 and pev2(A3,v,c+1) > 0, "G4", f"cfac v={v} c={c}")
# quadrant certificate (covers exactly the steps c <= v-6)
degQ = max(i+j for (i,j) in D3Q)
tabQ = newton2d(D3Q, degQ+2)
for (i,j), val in tabQ.items():
    chk(val >= 0, "G4", f"Delta3Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ:
        chk(val == 0, "G4", f"Delta3Q b({i},{j}) == 0 (degree)")
chk(tabQ[(0,0)] > 0, "G4", f"Delta3Q b00 = {tabQ[(0,0)]}")
chk(tabQ[(0,0)] == 5922783936, "G4", f"Delta3Q b00 value")
for c_ in range(0, 17):
    for e_ in range(0, 17):
        chk(recon2d(tabQ, c_, e_) == pev2(D3Q, c_, e_), "G4", f"Delta3Q recon c={c_} e={e_}")
# direct margin monotonicity on grid
for v in range(5, 61):
    for c in range(0, v-5):
        chk(margin3(v, c+1) < margin3(v, c), "G4", f"margin3 c-decr v={v} c={c}")
GATES.append(("G4-RMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G5-EDGE
# exact algebraic identity: margin3(v,v-5) = NUM/(4*DEN)
for v in range(5, 61):
    chk(margin3(v,v-5) == Fraction((4*v-1)*(4*v)*ev1(A3_edge,v), 4*(3*v-2)*(3*v-1)*(3*v)*(81*v*v-63*v+66)),
        "G5", f"edge identity v={v}")
# D_E sign equivalence
for v in range(5, 201):
    chk((margin3(v,v-5) > 1) == (ev1(DE, v) > 0), "G5", f"D_E sign-equiv v={v}")
bE, dE = newton1d(DE, 5)
chk(all(x >= 0 for x in bE), "G5", f"D_E all b>=0 (n={len(bE)}, deg={dE})")
chk(bE[0] > 0, "G5", f"D_E b0={bE[0]}")
chk(bE == [12380160, 18071808, 16671648, 9491616, 3051936, 424800], "G5", f"D_E b={bE}")
for vv in range(5, 300):
    chk(recon1d(bE, 5, vv) == ev1(DE, vv), "G5", f"D_E recon v={vv}")
    chk(ev1(DE, vv) > 0, "G5", f"D_E>0 v={vv}")
# F sign equivalence + certificate (uniform bound)
for v in range(5, 201):
    chk((margin3(v,v-5) > LIM) == (ev1(F, v) > 0), "G5", f"F sign-equiv v={v}")
bF, dF = newton1d(F, 5)
chk(all(x >= 0 for x in bF), "G5", f"F all b>=0 (n={len(bF)}, deg={dF})")
chk(bF[0] > 0, "G5", f"F b0={bF[0]}")
chk(bF[0] == 3303930240, "G5", f"F b0 value")
for vv in range(5, 120):
    chk(recon1d(bF, 5, vv) == ev1(F, vv), "G5", f"F recon v={vv}")
    chk(ev1(F, vv) > 0, "G5", f"F>0 v={vv}")
# leading-coefficient limit algebra (sharpness of the uniform constant)
lcNUM = NUM.get((5,)) or NUM.get((5,), 0)
lcDEN = DEN.get((5,))
chk(lcNUM == 12288, "G5", f"lead NUM = {lcNUM}")
chk(lcDEN == 2187, "G5", f"lead DEN = {lcDEN}")
chk(729*12288 == 1024*8748, "G5", "limit cancellation 729*12288 == 1024*8748")
chk(Fraction(12288, 8748) == LIM, "G5", "limit = 1024/729")
# edge margin grids: > 1024/729, strictly decreasing (OBSERVATION part)
for v in range(5, 301):
    chk(margin3(v,v-5) > LIM, "G5", f"edge > 1024/729 v={v}")
for v in range(5, 201):
    chk(margin3(v+1,v-4) < margin3(v,v-5), "G5", f"edge decr (observation) v={v}")
GATES.append(("G5-EDGE", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G6-FINAL
M50 = margin3(5, 0)
chk(M50 > LIM, "G6", f"margin3(5,0) = {M50} > 1024/729")
worst = None
for v in range(5, 81):
    for c in mdomain(v):
        m = margin3(v, c)
        chk(m >= margin3(v, v-5), "G6", f"chain1 v={v} c={c}")
        chk(m > LIM, "G6", f"chain2 v={v} c={c}")
        chk(m > 1, "G6", f"margin3>1 v={v} c={c}")
        if worst is None or m < worst[0]: worst = (m, v, c)
# grid argmin is the edge point at the largest v (edge decreasing)
chk(worst[1] == 80 and worst[2] == 75, "G6", f"grid argmin at (80,75) = {worst[0]}")
# direct integer census: s3 > 4 s2 and 729*s3 > 4096*s2
for v in range(5, 81):
    for c in mdomain(v):
        a = v-c+1
        chk(NumL_a(a,4,v) > 4*NumL_a(a,3,v), "G6", f"direct s3>4s2 v={v} c={c}")
        chk(729*NumL_a(a,4,v) > 4096*NumL_a(a,3,v), "G6", f"uniform v={v} c={c}")
for v in (120, 200):
    for c in (0, (v-5)//2, v-5):
        a = v-c+1
        chk(NumL_a(a,4,v) > 4*NumL_a(a,3,v), "G6", f"direct spot v={v} c={c}")
        chk(729*NumL_a(a,4,v) > 4096*NumL_a(a,3,v), "G6", f"uniform spot v={v} c={c}")
GATES.append(("G6-FINAL", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G7-CONSEQ
def dd_checks(v, c):
    a = v-c+1
    s = [NumL_a(a, t, v) for t in (1,2,3,4)]
    g = [Fraction(s[t-1], t) for t in (1,2,3,4)]
    d1 = 1*g[0]
    d2 = 2*(g[1]-g[0])
    dd3 = g[0]/((1-2)*(1-3)) + g[1]/((2-1)*(2-3)) + g[2]/((3-1)*(3-2))
    dd4 = (g[0]/((1-2)*(1-3)*(1-4)) + g[1]/((2-1)*(2-3)*(2-4))
           + g[2]/((3-1)*(3-2)*(3-4)) + g[3]/((4-1)*(4-2)*(4-3)))
    d3 = 6*dd3
    d4 = 24*dd4
    chk(d1 == s[0], "G7", f"d1 id v={v} c={c}")
    chk(d2 == s[1]-2*s[0], "G7", f"d2 id v={v} c={c}")
    chk(d3 == s[2]-3*s[1]+3*s[0], "G7", f"d3 id v={v} c={c}")
    chk(d4 == s[3]-4*s[2]+6*s[1]-4*s[0], "G7", f"d4 id v={v} c={c}")
    chk(d1 > 0 and d2 > 0 and d3 > 0 and d4 > 0, "G7", f"dk>0 v={v} c={c}")
    chk(d4 == (s[3]-4*s[2]) + (6*s[1]-4*s[0]), "G7", f"d4 split v={v} c={c}")
    chk(6*s[1]-4*s[0] > 0, "G7", f"6s1-4s0>0 (G-STEP) v={v} c={c}")
for v in range(5, 51):
    for c in mdomain(v):
        dd_checks(v, c)
for (v, c) in [(60, 0), (80, 40), (100, 95)]:
    dd_checks(v, c)
# boundary sharpness a=5: closed form s3 = -192v(2v-1)(4v+1) < 0
for v in range(1, 101):
    s3a5 = NumL_a(5, 4, v)
    chk(s3a5 == -192*v*(2*v-1)*(4*v+1), "G7", f"a5 cf v={v}")
    chk(s3a5 < 0, "G7", f"a5 s3<0 v={v}")
# M=1 boundary: the three a=6 failures (exact) + a=5 sign-flip + a>=7 census
chk(Fraction(NumL_a(6,5,2), 5*NumL_a(6,4,2)) == Fraction(3645,5488), "G7", "M1 (2,0) margin")
chk(Fraction(NumL_a(6,5,3), 5*NumL_a(6,4,3)) == Fraction(1161,1540), "G7", "M1 (3,2) margin")
chk(Fraction(NumL_a(6,5,4), 5*NumL_a(6,4,4)) == Fraction(2689,3464), "G7", "M1 (4,4) margin")
for (v, r) in [(2,1),(3,0)]:
    a = v+r+2
    chk(a == 5, "G7", f"M1 a5 board (v,r)=({v},{r})")
    chk(NumL_a(5,4,v) < 0 and NumL_a(5,5,v) < 0, "G7", f"M1 a5 sign-flip (v,r)=({v},{r})")
fails1 = 0; worst1 = None
for v in range(2, 81):
    for r in range(0, v+1):
        a = (v+1)+r+1
        if a < 7: continue
        s2 = NumL_a(a,4,v); s3 = NumL_a(a,5,v)
        if s2 <= 0: continue
        m = Fraction(s3, 5*s2)
        if m <= 1: fails1 += 1
        if worst1 is None or m < worst1[0]: worst1 = (m, v, r, a)
chk(fails1 == 0, "G7", f"M1 a>=7 census violations = {fails1}")
chk(worst1[0] == Fraction(149990,133437) and worst1[1:] == (5,0,7), "G7", f"M1 worst {worst1}")
# M=2: counterexamples + census v in [3,40]
chk(Fraction(NumL_a(7,6,2), 6*NumL_a(7,5,2)) == Fraction(10234,15705), "G7", "M2 (2,0,7) margin")
chk(Fraction(NumL_a(8,6,2), 6*NumL_a(8,5,2)) == Fraction(16478,16525), "G7", "M2 (2,1,8) margin")
chk(NumL_a(7,5,2) > 0 and NumL_a(7,6,2) > 0, "G7", "M2 counterexample s2,s3 > 0")
chk(NumL_a(8,5,2) > 0 and NumL_a(8,6,2) > 0, "G7", "M2 counterexample s2,s3 > 0 (b)")
chk(Fraction(NumL_a(9,6,2), 6*NumL_a(9,5,2)) > 1, "G7", "M2 (2,2,9) passes")
fails2 = 0; worst2 = None
for v in range(3, 41):
    for r in range(0, v+1):
        a = 2*(v+1)+r+1
        s2 = NumL_a(a,5,v); s3 = NumL_a(a,6,v)
        m = Fraction(s3, 6*s2)
        if m <= 1: fails2 += 1
        if worst2 is None or m < worst2[0]: worst2 = (m, v, r, a)
chk(fails2 == 0, "G7", f"M2 v>=3 census violations = {fails2}")
chk(worst2[0] == Fraction(3129836,2506595) and worst2[1:] == (3,0,9), "G7", f"M2 worst {worst2}")
# M=3 census v in [2,25]
fails3 = 0; worst3 = None
for v in range(2, 26):
    for r in range(0, v+1):
        a = 3*(v+1)+r+1
        s2 = NumL_a(a,6,v); s3 = NumL_a(a,7,v)
        m = Fraction(s3, 7*s2)
        if m <= 1: fails3 += 1
        if worst3 is None or m < worst3[0]: worst3 = (m, v, r, a)
chk(fails3 == 0, "G7", f"M3 census violations = {fails3}")
chk(worst3[0] == Fraction(149591,140085) and worst3[1:] == (2,0,10), "G7", f"M3 worst {worst3}")
# M=4 and M=7 spot censuses
for (M, vhi) in [(4, 12), (7, 8)]:
    for v in range(2, vhi+1):
        for r in range(0, v+1):
            a = M*(v+1)+r+1
            s2 = NumL_a(a,M+3,v); s3 = NumL_a(a,M+4,v)
            chk(s3 > (M+4)*s2, "G7", f"M={M} census v={v} r={r}")
GATES.append(("G7-CONSEQ", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
result = {
    "theorem": "RAW-STEP-3-M0 (sharp uniform form): s3 > 4*s2 and s3/s2 > 4096/729 for all v>=5, c in [0,v-5] (M=0, a=v-c+1); uniform constant sharp (inf margin3 = 1024/729)",
    "kit": "verify_rawstep3_m0.py",
    "lane": "0245z fast lane, K8380 (provisional)",
    "gates": [{"gate": g, "checks": n, "fails": f} for g, n, f in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "all_gates_pass": len(FAILS) == 0,
    "closed_forms": {"s2": "E2*A/Y, E2=(3v)!/(2v+c-1)!, Y=(2v+c)(2v+c+1)(2v+c+2), A=65v^3-237v^2-80v-24-51v^2c-75vc-28c-12vc^2-12c^2-2c^3 (K8378)",
                     "s3": "E3*A3/Z3, E3=(4v)!/(3v+c+1)!, Z3=(3v+c+2)(3v+c+3), A3=4(4v)(4v-1)(4v-2)(4v-3)+24(4v)(4v-1)(4v-2)-4(v+c+3)(4v+1)(4v+2)(4v+3)-2(3v+c+1)(3v+c+2)(3v+c+3)(3v+c+6)"},
    "certificates": {
        "a3_cdecrease_identity": "A3(v,c)-A3(v,c+1) = 4(4v+1)(4v+2)(4v+3) + 2(3v+c+2)(3v+c+3)(12v+4c+22) (exact)",
        "a3_edge_1d": {"degree": dA3, "b": bA3, "b0": bA3[0]},
        "delta3_quadrant_2d": {"degree": degQ, "b00": tabQ[(0,0)], "all_nonneg": all(v >= 0 for v in tabQ.values()), "coords": "v=c+6+e covers all steps c<=v-6"},
        "edge_de_1d": {"degree": dE, "b": bE, "b0": bE[0]},
        "uniform_f_1d": {"degree": dF, "b": bF, "b0": bF[0], "form": "F = 729*NUM - 4096*DEN, NUM=(4v-1)(4v)A3(v,v-5), DEN=(3v-2)(3v-1)(3v)(81v^2-63v+66)"},
    },
    "uniform_constant": {"value": "4096/729", "margin_limit": "1024/729", "sharp": True,
                          "note": "edge margin strictly decreasing (grid-observed v in [5,300]), limit 1024/729, never attained"},
    "grid_worst_margin": {"value": str(worst[0]), "at": f"(v,c)=({worst[1]},{worst[2]})", "note": "edge point at largest tested v; inf over domain = 1024/729"},
    "consequences": {
        "d4_identity": "d4(0) = s3-4s2+6s1-4s0 = (s3-4s2)+(6s1-4s0) > 0 (theorem + G-STEP s1>2s0)",
        "row0_newton_orders": "d1(0)=s0>0 (S0CF K8378), d2(0)=s1-2s0>0 (G-STEP), d3(0)=s2-3s1+3s0>0 (K8378), d4(0)>0 (this)",
        "row0_dominance": "K8365 (i) n=3 -> D(p,3) third beyond column all-row positivity on M=0 boards",
        "boundary_a5": "s3(5,v) = -192v(2v-1)(4v+1) < 0 for all v>=1 (sign failure)",
    },
    "cross_m_observations": {
        "M1": "fails exactly at a=6 boards (2,0),(3,2),(4,4): margins 3645/5488, 1161/1540, 2689/3464; a=5 boards sign-flipped (s2<0, s3<0); census a>=7 v in [2,80] clean, worst 149990/133437 at (5,0,7) -> CONJECTURE RAW-STEP-3-M1 (a>=7)",
        "M2": "COUNTEREXAMPLES (2,0,7)=10234/15705, (2,1,8)=16478/16525 (s2,s3>0); census v in [3,40] clean, worst 3129836/2506595 at (3,0,9); (2,2,9) passes -> naive all-v M=2 statement FALSE",
        "M3": "census v in [2,25] clean, worst 149591/140085 at (2,0,10) (tightest slice)",
        "M4_M7": "spot censuses clean (M=4 v in [2,12], M=7 v in [2,8])",
        "status": "finite censuses + exact counterexample fractions, NOT theorems (except the M=0 main theorem)",
    },
    "rawstep3_status": "M=0 PROVED (this, uniform 4096/729); M=1 conjectured a>=7 (3 exact a=6 counterexamples); M=2 has 2 exact counterexamples at v=2, conjectured v>=3; M>=3 census-only",
    "deterministic": True,
    "elapsed_seconds": round(elapsed, 2),
}
if FAILS:
    result["fail_samples"] = FAILS[:20]
print(json.dumps(result, indent=1))
if FAILS:
    print("FAILURES:", *FAILS[:20], sep="\n  ")
    sys.exit(1)
print("ALL GATES PASS")
