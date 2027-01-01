#!/usr/bin/env python3
"""verify_rawstep2_m1.py - Theorem RAW-STEP-2-M1 + Lemma S0CF-M1
(K8379 kit, 0245z fast lane).  Closes the M=1 slice of conjecture
RAW-STEP-2, COMPLETING its resolution on the framework domain a >= 6.

THEOREM RAW-STEP-2-M1 (proved by this kit):
  For every v >= 2 and every c in [0, min(v, 2v-4)]
  (M = 1, a = 2v-c+2 in [6, 2v+2], r = v-c):
      s2 > 4*s1,    s_u = NumL_a(a, 1+u, v)  (u=1,2 -> t=2,3,4).
  With K8378 (M=0), K8373 (M=2), K8374 (M in [3,6]), K8377 (M >= 7),
  conjecture RAW-STEP-2 holds for ALL M >= 0 on the domain a >= 6.

Lemma S0CF-M1 (new, universal on the same domain):
  s0 = NumL_a(a, 2, v) = 2*(2v)!/c! * [2*(2v-2)^2 - (2v+1)c - c^2] > 0.

PROOF STRUCTURE (all steps machine-verified, exact Fractions):
  (A) Closed forms (G2), with E1 = (3v)!/(v+c-2)!, E2 = (4v)!/(2v+c-2)!,
      D1' = 3v(v+c-1)(v+c)(v+c+1), D2 = (2v+c-1)(2v+c)(2v+c+1)(2v+c+2):
        Psi1 = 4(3v)(3v-1)(3v-2)(3v-3) + 12(3v)(3v-1)(3v-2)
               - 3(c+1)(3v)(3v+1)(3v+2) - 6v(v+c)(v+c+1)(v+c+2),
        Psi2 = 4(4v)(4v-1)(4v-2)(4v-3) + 24(4v)(4v-1)(4v-2)
               - 4(c+2)(4v+1)(4v+2)(4v+3) - 2D2 - 12(2v+c)(2v+c+1)(2v+c+2),
        s1 = E1*Psi1/D1',   s2 = E2*Psi2/D2.
  (B) margin = s2/(4*s1) = Er*H1/4 (exact algebra), where
        Er = (4v)!/(3v)! * (v+c-2)!/(2v+c-2)!,   H1 = Psi2*D1'/(Psi1*D2).
  (C) PSI2 > 0 (G3): for v >= 4, 0 <= c <= v:
        quadrant v = c+4+e (covers c <= v-4): 2D Newton certificate in
        (c,e), ALL b >= 0, recon exact;  strips c = v-k, k in {0,1,2,3}:
        1D Newton at v=4, ALL b >= 0, recon exact;  v in {2,3}: finite.
      Psi1 > 0: s1 = E1*Psi1/D1' with E1, D1' > 0 and s1 > 0 universally
      by G-STEP (K8367/K8368, all a >= 6) -> Psi1 > 0 (grid-checked here).
  (D) R-MONO (G4): margin strictly decreases in c for v >= 4.  By (B),
        margin(v,c+1) <= margin(v,c)  iff
        Delta1(v,c) := Psi2(v,c)*Psi1(v,c+1)*(2v+c+3)
                       - Psi2(v,c+1)*Psi1(v,c)*(v+c+2)  >= 0
      (all cross-multiplied factors positive: (C), G-STEP, linear > 0).
      Delta1 >= 0 on {v >= 4, 0 <= c <= v-1} by quadrant 2D Newton
      certificate (v = c+4+e, degree 9, ALL b >= 0) + strips c = v-k,
      k in {1,2,3} (1D Newton at v=4, ALL b >= 0).  Hence
        margin(v,c) >= margin(v,v)   for all v >= 4, 0 <= c <= v.
  (E) V-MONO (G5): margin(v+1,v+1) >= margin(v,v) for v >= 4, iff
        D_V(v) := NUM(v) - DEN(v) >= 0  (degree 22), where
        NUM = (4v+1)(4v+2)(4v+3)(4v+4)(2v)(2v-1)
              * Psi2(v+1,v+1) * Psi1(v,v)
              * (3v+3)(2v+1)(2v+2)(2v+3) * (3v-1)(3v)(3v+1)(3v+2),
        DEN = (3v+1)(3v+2)(3v+3)(3v)(3v+1)
              * Psi2(v,v) * Psi1(v+1,v+1)
              * 3v(2v-1)(2v)(2v+1) * (3v+2)(3v+3)(3v+4)(3v+5).
      1D Newton certificate at v=4: ALL 23 b >= 0, recon exact.
      Hence margin(v,v) >= margin(4,4) = 3464/2035 > 1 for v >= 4.
  (F) FINAL (G6): v >= 4: margin(v,c) >= margin(v,v) >= 3464/2035 > 1;
      v in {2,3}: finite exact check (worst 550/303 at (v,c)=(3,2)).
      QED: s2 > 4*s1 on the whole M=1 domain.
Consequences (G7):
  S0CF-M1: the bracket 2(2v-2)^2-(2v+1)c-c^2 is strictly decreasing in c,
  worst at c = min(v,2v-4):  v >= 4 -> c = v -> 5v^2-17v+8 > 0 (roots
  (17+-sqrt(129))/10 < 3);  v in {2,3} finite -> 8, 14 > 0.  So s0 > 0 and
  G-CONV d4(0) = s2 - 4*s1 + 6*s0 > 6*s0 > 0  =>  (K8365 ROW-0-DOMINANCE
  (i) n=2) third-column D(p,2) all-row positivity on M=1 boards; g-ascent
  step 2 for M=1 (weight identity (M+3)^(M+1) = ((M+3)/2)(M+2)^(M+1) with
  M=1) as in K8373/K8377.  Boundary sharpness: at a=5 the M=1 admissible
  boards (v,r) = (2,1),(3,0) both FAIL s2 > 4*s1 (K8378 SHARP-A5 family).

Gates: G1-REG / G2-CF / G3-PSI2 / G4-RMONO / G5-VMONO / G6-FINAL / G7-CONSEQ.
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

def cmax(v): return min(v, 2*v-4)          # M=1: c in [0, cmax(v)], a=2v-c+2
def mdomain(v): return range(0, cmax(v)+1)

# ---------------------------------------------------- polynomial machinery
# 2D polys keyed (i,j) = (deg_v, deg_c); 1D polys keyed (i,) = deg_v.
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
    """p(v,c) with v,c replaced by polys in the SAME 2D coordinates."""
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
    """b_{ij} with p(x,y) = sum b_ij C(x,i) C(y,j), via inclusion-exclusion."""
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

# ------------------------------------------- Psi1, Psi2 as 2D polys (v,c)
f1 = pmul(pmul(pmul(pcon(3,V), padd(pcon(3,V), K(-1))), padd(pcon(3,V), K(-2))), padd(pcon(3,V), K(-3)))
g1 = pmul(pmul(pcon(3,V), padd(pcon(3,V), K(-1))), padd(pcon(3,V), K(-2)))
h1 = pmul(pmul(pmul(padd(C, K(1)), pcon(3,V)), padd(pcon(3,V), K(1))), padd(pcon(3,V), K(2)))
BR1 = padd(pcon(4,f1), pcon(12,g1), pcon(-3,h1))
S = padd(V, C)
q1 = pmul(pmul(pmul(S, padd(S, K(1))), padd(S, K(2))), V)
PSI1 = padd(BR1, pcon(-6, q1))
f2 = pmul(pmul(pmul(pcon(4,V), padd(pcon(4,V), K(-1))), padd(pcon(4,V), K(-2))), padd(pcon(4,V), K(-3)))
g2 = pmul(pmul(pcon(4,V), padd(pcon(4,V), K(-1))), padd(pcon(4,V), K(-2)))
h2 = pmul(pmul(pmul(padd(C, K(2)), padd(pcon(4,V), K(1))), padd(pcon(4,V), K(2))), padd(pcon(4,V), K(3)))
BR2 = padd(pcon(4,f2), pcon(24,g2), pcon(-4,h2))
T = padd(pcon(2,V), C)
d2p = pmul(pmul(pmul(padd(T, K(-1)), T), padd(T, K(1))), padd(T, K(2)))
t2p = pmul(pmul(T, padd(T, K(1))), padd(T, K(2)))
PSI2 = padd(BR2, pcon(-2, d2p), pcon(-12, t2p))
# Delta1 as 2D poly (v,c); strip/quadrant substitutions below.
Cp = padd(C, K(1))
DELTA1 = padd(
    pmul(pmul(PSI2, subst(PSI1, V, Cp)), padd(pcon(2,V), C, K(3))),
    pcon(-1, pmul(pmul(subst(PSI2, V, Cp), PSI1), padd(V, C, K(2)))),
)
# quadrant coordinates (c,e): v = c+4+e
CE_C = {(1,0): 1}; CE_E = {(0,1): 1}
Vq = padd(CE_C, K(4), CE_E)
def to_ce(p): return subst(p, Vq, CE_C)
PSI2_Q = to_ce(PSI2)
DELTA1_Q = to_ce(DELTA1)

# ------------------------------------------------------------- closed forms
def E1_of(v, c): return factorial(3*v)//factorial(v+c-2)
def E2_of(v, c): return factorial(4*v)//factorial(2*v+c-2)
def D1p_of(v, c): return 3*v*(v+c-1)*(v+c)*(v+c+1)
def D2_of(v, c): return (2*v+c-1)*(2*v+c)*(2*v+c+1)*(2*v+c+2)
def s1_cf(v, c): return Fraction(E1_of(v,c)*pev2(PSI1,v,c), D1p_of(v,c))
def s2_cf(v, c): return Fraction(E2_of(v,c)*pev2(PSI2,v,c), D2_of(v,c))
def s0_cf(v, c):
    return 2*(factorial(2*v)//factorial(c))*(2*(2*v-2)**2-(2*v+1)*c-c*c)
def Er_of(v, c):
    return Fraction(factorial(4*v)*factorial(v+c-2), factorial(3*v)*factorial(2*v+c-2))
def H1_of(v, c):
    return Fraction(pev2(PSI2,v,c)*D1p_of(v,c), pev2(PSI1,v,c)*D2_of(v,c))
def margin_of(v, c):
    a = 2*v-c+2
    return Fraction(NumL_a(a,4,v), 4*NumL_a(a,3,v))

# ============================================================== G1-REG
t0 = time.time()
for v in range(2, 26):
    for c in mdomain(v):
        a = 2*v-c+2
        g = geom(a, 0, v)
        chk(g['M'] == 1 and g['r'] == v-c, "G1", f"M/r v={v} c={c}")
        for u in (0, 1, 2):
            t = 2+u
            s = NumL_a(a, t, v)
            gg = geom(a, u, v)
            t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
            corr = 2*t5+t6
            chk(s == gg['P']*gg['Br'] - corr, "G1", f"TAIL-5TERM v={v} c={c} u={u}")
# anchors: same engine reproduces other M slices (K8373/K8377 anchor values)
for (v, M, r) in [(2,2,0),(3,3,0),(2,7,0),(4,7,0),(5,0,5)]:
    a = M*(v+1)+r+1
    for u in (1,2):
        s = NumL_a(a, M+1+u, v)
        g = geom(a, u, v)
        t1,t2,t3,t4,t5,t6 = numl_terms(a, M+1+u, v)
        chk(s == g['P']*g['Br'] - (2*t5+t6), "G1", f"anchor M={M} v={v} r={r} u={u}")
GATES.append(("G1-REG", CHECKS, len(FAILS))); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G2-CF
for v in range(2, 46):
    for c in mdomain(v):
        a = 2*v-c+2
        s0 = NumL_a(a, 2, v); s1 = NumL_a(a, 3, v); s2 = NumL_a(a, 4, v)
        chk(s0_cf(v,c) == s0, "G2", f"S0CF-M1 v={v} c={c}")
        chk(s1_cf(v,c) == s1, "G2", f"s1 cf v={v} c={c}")
        chk(s2_cf(v,c) == s2, "G2", f"s2 cf v={v} c={c}")
for v in (60, 80, 100):
    for c in (0, cmax(v)//2, cmax(v)):
        a = 2*v-c+2
        chk(s0_cf(v,c) == NumL_a(a,2,v), "G2", f"s0 spot v={v} c={c}")
        chk(s1_cf(v,c) == NumL_a(a,3,v), "G2", f"s1 spot v={v} c={c}")
        chk(s2_cf(v,c) == NumL_a(a,4,v), "G2", f"s2 spot v={v} c={c}")
GATES.append(("G2-CF", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G3-PSI2
# grid positivity Psi2, Psi1
for v in range(4, 61):
    for c in range(0, v+1):
        chk(pev2(PSI2,v,c) > 0, "G3", f"Psi2>0 v={v} c={c}")
        chk(pev2(PSI1,v,c) > 0, "G3", f"Psi1>0 v={v} c={c}")
for v in (2, 3):
    for c in mdomain(v):
        chk(pev2(PSI2,v,c) > 0, "G3", f"Psi2>0 finite v={v} c={c}")
        chk(pev2(PSI1,v,c) > 0, "G3", f"Psi1>0 finite v={v} c={c}")
# Psi1 > 0 justification: s1 = E1*Psi1/D1', E1,D1'>0, s1>0 by G-STEP (cited);
# identity itself is checked in G2; grid consistency here:
for v in range(4, 61):
    for c in range(0, v+1):
        a = 2*v-c+2
        chk(a >= 6, "G3", f"a>=6 v={v} c={c}")
        chk(E1_of(v,c) > 0 and D1p_of(v,c) > 0, "G3", f"E1,D1'>0 v={v} c={c}")
# quadrant certificate for Psi2 > 0 (covers c <= v-4)
degQ = max(i+j for (i,j) in PSI2_Q)
NQ = degQ+2
tabQ = newton2d(PSI2_Q, NQ)
for (i,j), val in tabQ.items():
    chk(val >= 0, "G3", f"Psi2Q b({i},{j}) >= 0 (={val})")
    if i+j > degQ:
        chk(val == 0, "G3", f"Psi2Q b({i},{j}) == 0 (degree)")
chk(tabQ[(0,0)] > 0, "G3", f"Psi2Q b00 = {tabQ[(0,0)]}")
for c_ in range(0, 21):
    for e_ in range(0, 21):
        chk(recon2d(tabQ, c_, e_) == pev2(PSI2_Q, c_, e_), "G3", f"Psi2Q recon c={c_} e={e_}")
# strips c = v-k, k in {0,1,2,3} (cover c in {v-3..v})
for k in (0,1,2,3):
    Pk = to1d(subst(PSI2, V, padd(V, K(-k))))
    b, d = newton1d(Pk, 4)
    chk(all(x >= 0 for x in b), "G3", f"Psi2 strip k={k} all b>=0")
    chk(b[0] > 0, "G3", f"Psi2 strip k={k} b0={b[0]}")
    for vv in range(4, 40):
        chk(recon1d(b, 4, vv) == ev1(Pk, vv), "G3", f"Psi2 strip k={k} recon v={vv}")
GATES.append(("G3-PSI2", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G4-RMONO
# margin identity + H1 identity
for v in range(4, 51):
    for c in range(0, v+1):
        m = margin_of(v, c)
        chk(m == Fraction(Er_of(v,c),1)*H1_of(v,c)/4, "G4", f"margin=Er*H1/4 v={v} c={c}")
# equivalence: margin(v,c+1) <= margin(v,c)  iff  Delta1 >= 0
for v in range(4, 41):
    for c in range(0, v):
        mm = margin_of(v, c+1) <= margin_of(v, c)
        dd = pev2(DELTA1, v, c) >= 0
        chk(mm == dd, "G4", f"equiv v={v} c={c}")
        chk(pev2(DELTA1, v, c) > 0, "G4", f"Delta1>0 grid v={v} c={c}")
# quadrant certificate (covers steps c <= v-4)
degD = max(i+j for (i,j) in DELTA1_Q)
ND = degD+2
tabD = newton2d(DELTA1_Q, ND)
for (i,j), val in tabD.items():
    chk(val >= 0, "G4", f"Delta1Q b({i},{j}) >= 0 (={val})")
    if i+j > degD:
        chk(val == 0, "G4", f"Delta1Q b({i},{j}) == 0 (degree)")
chk(tabD[(0,0)] > 0, "G4", f"Delta1Q b00 = {tabD[(0,0)]}")
for c_ in range(0, 17):
    for e_ in range(0, 17):
        chk(recon2d(tabD, c_, e_) == pev2(DELTA1_Q, c_, e_), "G4", f"Delta1Q recon c={c_} e={e_}")
# strips c = v-k, k in {1,2,3}
for k in (1,2,3):
    Pk = to1d(subst(DELTA1, V, padd(V, K(-k))))
    b, d = newton1d(Pk, 4)
    chk(all(x >= 0 for x in b), "G4", f"Delta1 strip k={k} all b>=0")
    chk(b[0] > 0, "G4", f"Delta1 strip k={k} b0={b[0]}")
    for vv in range(4, 40):
        chk(recon1d(b, 4, vv) == ev1(Pk, vv), "G4", f"Delta1 strip k={k} recon v={vv}")
# direct margin monotonicity on grid
for v in range(4, 61):
    for c in range(0, v):
        chk(margin_of(v, c+1) < margin_of(v, c), "G4", f"margin c-decr v={v} c={c}")
    chk(margin_of(v, v) >= margin_of(4,4), "G4", f"margin(v,v)>=margin(4,4) v={v}")
GATES.append(("G4-RMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G5-VMONO
Vp = padd(V, K(1))
Psi2_vv   = to1d(subst(PSI2, V, V))
Psi1_vv   = to1d(subst(PSI1, V, V))
Psi2_v1v1 = to1d(subst(PSI2, Vp, Vp))
Psi1_v1v1 = to1d(subst(PSI1, Vp, Vp))
NUM = mul1(L(1,4), L(2,4), L(3,4), L(4,4), L(0,2), L(-1,2),
           Psi2_v1v1, Psi1_vv,
           L(3,3), L(1,2), L(2,2), L(3,2),
           L(-1,3), L(0,3), L(1,3), L(2,3))
DEN = mul1(L(1,3), L(2,3), L(3,3), L(0,3), L(1,3),
           Psi2_vv, Psi1_v1v1,
           L(0,3), L(-1,2), L(0,2), L(1,2),
           L(2,3), L(3,3), L(4,3), L(5,3))
DV = {}
for (i,), a_ in NUM.items(): DV[(i,)] = DV.get((i,), 0) + a_
for (i,), a_ in DEN.items(): DV[(i,)] = DV.get((i,), 0) - a_
DV = {k: x for k, x in DV.items() if x != 0}
bV, dV = newton1d(DV, 4)
chk(all(x >= 0 for x in bV), "G5", f"DV all b>=0 (n={len(bV)}, deg={dV})")
chk(bV[0] > 0, "G5", f"DV b0={bV[0]}")
for vv in range(4, 80):
    chk(recon1d(bV, 4, vv) == ev1(DV, vv), "G5", f"DV recon v={vv}")
    chk(ev1(DV, vv) >= 0, "G5", f"DV(v)>=0 v={vv}")
# equivalence: margin(v+1,v+1) >= margin(v,v)  iff  DV(v) >= 0
for v in range(4, 26):
    mm = margin_of(v+1, v+1) >= margin_of(v, v)
    dd = ev1(DV, v) >= 0
    chk(mm == dd, "G5", f"equiv v={v}")
    chk(margin_of(v+1, v+1) > margin_of(v, v), "G5", f"v-mono strict v={v}")
GATES.append(("G5-VMONO", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G6-FINAL
M44 = margin_of(4, 4)
chk(M44 == Fraction(3464, 2035), "G6", f"margin(4,4) = {M44}")
chk(M44 > 1, "G6", "margin(4,4) > 1")
# finite v in {2,3}
fin = []
for v in (2, 3):
    for c in mdomain(v):
        m = margin_of(v, c)
        fin.append(str(m))
        chk(m > 1, "G6", f"finite margin v={v} c={c} = {m}")
chk(margin_of(3,2) == Fraction(550,303), "G6", "worst finite = 550/303")
chk(margin_of(2,0) == Fraction(343,165), "G6", "margin(2,0) = 343/165")
# assembly chain on grid + direct census
worst = None
for v in range(4, 81):
    for c in range(0, v+1):
        m = margin_of(v, c)
        chk(m >= margin_of(v, v), "G6", f"chain1 v={v} c={c}")
        chk(m >= M44, "G6", f"chain2 v={v} c={c}")
        chk(m > 1, "G6", f"margin>1 v={v} c={c}")
        if worst is None or m < worst[0]: worst = (m, v, c)
chk(worst[0] == M44 and worst[1] == 4 and worst[2] == 4, "G6", f"grid argmin {worst}")
# direct integer census s2 > 4 s1
for v in range(2, 81):
    for c in mdomain(v):
        a = 2*v-c+2
        chk(NumL_a(a,4,v) > 4*NumL_a(a,3,v), "G6", f"direct v={v} c={c}")
for v in (120, 200):
    for c in (0, cmax(v)//2, cmax(v)):
        a = 2*v-c+2
        chk(NumL_a(a,4,v) > 4*NumL_a(a,3,v), "G6", f"direct spot v={v} c={c}")
GATES.append(("G6-FINAL", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== G7-CONSEQ
# S0CF-M1 positivity: bracket decreasing in c, worst at c = min(v, 2v-4)
for v in range(4, 81):
    chk(5*v*v-17*v+8 == 2*(2*v-2)**2-(2*v+1)*v-v*v, "G7", f"bracket id v={v}")
    chk(5*v*v-17*v+8 > 0, "G7", f"bracket(v,v)>0 v={v}")
# 5v^2-17v+8: P(v+1)-P(v) = 10v-12 > 0 for v >= 2 (increasing),
# P(3) = 2 > 0  =>  P(v) > 0 for all integers v >= 3.
chk(2 == 5*3*3-17*3+8, "G7", "P(3) = 2 > 0")
for v in range(2, 120):
    chk(5*(v+1)**2-17*(v+1)+8 - (5*v*v-17*v+8) == 10*v-12, "G7", f"delta id v={v}")
    chk(10*v-12 > 0, "G7", f"delta>0 v={v}")
for v in range(3, 200):
    chk(5*v*v-17*v+8 > 0, "G7", f"P(v)>0 v={v}")
for v in range(2, 46):
    for c in mdomain(v):
        brc = 2*(2*v-2)**2-(2*v+1)*c-c*c
        if c+1 <= cmax(v):
            brc1 = 2*(2*v-2)**2-(2*v+1)*(c+1)-(c+1)*(c+1)
            chk(brc > brc1, "G7", f"bracket c-decr v={v} c={c}")
        chk(brc > 0, "G7", f"bracket>0 v={v} c={c}")
        s0 = NumL_a(2*v-c+2, 2, v)
        chk(s0 > 0, "G7", f"s0>0 v={v} c={c}")
# G-CONV d4(0) = s2 - 4 s1 + 6 s0 > 0
for v in range(2, 46):
    for c in mdomain(v):
        a = 2*v-c+2
        s0 = NumL_a(a,2,v); s1 = NumL_a(a,3,v); s2 = NumL_a(a,4,v)
        d4 = s2 - 4*s1 + 6*s0
        chk(d4 > 6*s0, "G7", f"G-CONV strict v={v} c={c}")
        chk(d4 > 0, "G7", f"G-CONV v={v} c={c}")
# boundary sharpness: a=5 fails on the two M=1 admissible boards
m21 = Fraction(NumL_a(5,4,2), 4*NumL_a(5,3,2))
m30 = Fraction(NumL_a(5,4,3), 4*NumL_a(5,3,3))
chk(m21 == Fraction(-18,5), "G7", f"a5 (v,r)=(2,1) margin {m21}")
chk(m30 == Fraction(-65,12), "G7", f"a5 (v,r)=(3,0) margin {m30}")
chk(m21 < 1 and m30 < 1, "G7", "a=5 fails M=1")
GATES.append(("G7-CONSEQ", CHECKS-c1, len(FAILS)-f1_)); c1, f1_ = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
result = {
    "theorem": "RAW-STEP-2-M1 + S0CF-M1 (completes RAW-STEP-2 for a>=6, all M>=0)",
    "kit": "verify_rawstep2_m1.py",
    "lane": "0245z fast lane, K8379 (provisional)",
    "gates": [{"gate": g, "checks": n, "fails": f} for g, n, f in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "all_gates_pass": len(FAILS) == 0,
    "psi2_quadrant": {"degree": degQ, "b00": tabQ[(0,0)], "all_nonneg": all(v >= 0 for v in tabQ.values())},
    "delta1_quadrant": {"degree": degD, "b00": tabD[(0,0)], "all_nonneg": all(v >= 0 for v in tabD.values())},
    "vmono_dv": {"degree": dV, "b0": bV[0], "all_nonneg": all(x >= 0 for x in bV)},
    "anchor_margin_4_4": "3464/2035 > 1",
    "finite_margins": fin,
    "grid_worst_margin": {"value": str(worst[0]), "at": f"(v,c)=({worst[1]},{worst[2]})"},
    "rawstep2_status": "M=0 (K8378) + M=1 (this) + M=2 (K8373) + M in [3,6] (K8374) + M>=7 (K8377): ALL M>=0, a>=6",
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
