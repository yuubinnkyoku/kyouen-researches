#!/usr/bin/env python3
"""verify_rawstep2_m0.py - Theorem RAW-STEP-2-M0 + Lemma S0CF + Theorem SHARP-A5
(K8378 kit, 0245z fast lane).

THEOREM RAW-STEP-2-M0 (proved by this kit; closes the M=0 slice of conjecture
RAW-STEP-2 on the framework domain a >= 6):
  For every v >= 5 and every a in [6, v+1]  (M = 0, r = a-1 in [5,v],
  c = v-r in [0, v-5]):   s2 > 3*s1,   s_u = NumL_a(a, 1+u, v).
Together with K8373 (M=2), K8374 (M in [3,6]), K8377 (M >= 7) this leaves ONLY
the M=1 slice of RAW-STEP-2.

Lemma S0CF (new, universal on the same domain):  s0 = NumL_a(a, 1, v)
  = 3*(v!/c!)*(a-5)  > 0.  (Exact closed form; in particular s0 > 0.)

Theorem SHARP-A5 (new, universal): the restriction a >= 6 is SHARP.
  At a = 5 (M = 0, r = 4, requires v >= 4):
    s1 = 16*v*(v-1)*(2v-1),  s2 = 72*v*(3v-1),
    3*s1 - s2 = 24*v*(4v^2-15v+5) > 0  for all v >= 4
  (1D Newton certificate at v0=4: [864, 2736, 2160, 576], all >= 0),
  so RAW-STEP-2 FAILS at a=5 for every admissible v, and
  s2/s1 = (9/2)(3v-1)/((v-1)(2v-1)) -> 0.

PROOF STRUCTURE for RAW-STEP-2-M0 (all steps machine-verified, exact Fractions):
  (A) Closed forms (G2): with E1 = (2v)!/(v+c-1)!, E2 = (3v)!/(2v+c-1)!,
      X = (v+c)(v+c+1), Y = (2v+c)(2v+c+1)(2v+c+2),
      Psi = 5v^2-4cv-21v-c^2-3c+6                     [K8368 G-STEP-M0],
      A = 65v^3-237v^2-80v-24-51v^2c-75vc-28c-12vc^2-12c^2-2c^3,
      s1 = 2*E1*Psi/X,  s2 = E2*A/Y   (exact on the whole grid).
  (B) margin = s2/(3*s1) = (E2/E1) * H / 6,  H = A*X/(Psi*Y)   (exact algebra).
  (C) POS (G3): A and Psi are strictly decreasing in c (all c-coefficients
      negative), so A >= A(v,v-5) = 81v^2-63v+66 > 0 and
      Psi >= Psi(v,v-5) = 6v-4 > 0 on the wedge.
  (D) ERATIO (G4): E2/E1 = prod_{i=1..v} (2v+i)/(v+c+i-1)
      >= prod (2v+i)/(2v+i-6)   [c <= v-5]
      = rho(v) = prod_{j=0..5} (3v-5+j)/(2v-5+j)   [telescope]
      >= (3/2)^6 = 729/64          [each factor >= 3/2 iff j <= 5].
  (E) HCERT (G5): H >= 3/2 iff D := 2*A*X - 3*Psi*Y >= 0 (by POS; Y > 0).
      D >= 0 on the wedge by a 2D Newton certificate in QUADRANT coordinates
      v = c+5+e (c >= 0, e >= 0):  Dq(c,e) = D(c+5+e, c) has total degree 5,
      Dq(c,e) = sum_{j+k<=5} b_{jk} C(c,j) C(e,k) with ALL b_{jk} >= 0 and
      b00 = 3600 > 0  (20 nonzero coefficients), so Dq >= 3600 > 0.
  (F) FINAL (G6): margin >= (729/64)*(3/2)/6 = 729/256 > 1.  QED.
Consequences (same dependent chain as K8373/K8374/K8377):
  S0CF gives s0 > 0, so G-CONV d3(0) = s2 - 3*s1 + 3*s0 > 3*s0 > 0 for every
  M=0 board with a in [6, v+1]  =>  (K8365 ROW-0-DOMINANCE (i) n=2)  second
  beyond column D(p,2) all-row positivity on M=0 boards; g-ascent step 2 for
  M=0 (weight identity (M+3)^{(M+1)} = ((M+3)/2)(M+2)^{(M+1)} with M=0)
  follows the same way as in K8373/K8377.

Gates: G1-REG (engine/TAIL-5TERM regression) / G2-CF (closed forms) /
G3-POS (positivity) / G4-ERATIO (E-ratio telescope) / G5-HCERT (2D Newton) /
G6-FINAL (assembly + direct census) / G7-CONSEQ (S0CF + G-CONV + SHARP-A5).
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

def wedge(v):
    """all c for M=0, a in [6, v+1]: c in [0, v-5], a = v-c+1."""
    return range(0, v-4)

# ------------------------------------------------------------- closed forms
def A_of(v, c):
    return 65*v**3-237*v**2-80*v-24-51*v*v*c-75*v*c-28*c-12*v*c*c-12*c*c-2*c**3
def Psi_of(v, c):
    return 5*v*v-4*c*v-21*v-c*c-3*c+6
def E1_of(v, c): return factorial(2*v)//factorial(v+c-1)
def E2_of(v, c): return factorial(3*v)//factorial(2*v+c-1)
def X_of(v, c): return (v+c)*(v+c+1)
def Y_of(v, c): return (2*v+c)*(2*v+c+1)*(2*v+c+2)
def s1_cf(v, c): return Fraction(2*E1_of(v,c)*Psi_of(v,c), X_of(v,c))
def s2_cf(v, c): return Fraction(E2_of(v,c)*A_of(v,c), Y_of(v,c))
def H_of(v, c):
    return Fraction(A_of(v,c)*X_of(v,c), Psi_of(v,c)*Y_of(v,c))
def D_of(v, c):
    return 2*A_of(v,c)*X_of(v,c) - 3*Psi_of(v,c)*Y_of(v,c)

def Dq(c, e):  # quadrant coordinates: v = c+5+e
    return D_of(c+5+e, c)

# ============================================================== G1-REG
t0 = time.time()
for v in range(5, 21):
    for c in wedge(v):
        a = v-c+1
        for u in (0, 1, 2):
            t = 1+u
            s = NumL_a(a, t, v)
            g = geom(a, u, v)
            t1,t2,t3,t4,t5,t6 = numl_terms(a, t, v)
            corr = 2*t5+t6
            chk(g['M'] == 0 and g['r'] == a-1, "G1", f"M/r v={v} c={c}")
            chk(s == g['P']*g['Br'] - corr, "G1", f"TAIL-5TERM v={v} c={c} u={u}")
# engine regression vs previous kits: M>=2 anchor values recomputed identically
for (v, M, r) in [(2,2,0),(3,3,0),(2,7,0),(4,7,0)]:
    a = M*(v+1)+r+1
    for u in (1,2):
        s = NumL_a(a, M+1+u, v)
        g = geom(a, u, v)
        t1,t2,t3,t4,t5,t6 = numl_terms(a, M+1+u, v)
        chk(s == g['P']*g['Br'] - (2*t5+t6), "G1", f"anchor M={M} v={v} r={r} u={u}")
GATES.append(("G1-REG", CHECKS, len(FAILS)))
c1 = CHECKS; f1 = len(FAILS)

# ============================================================== G2-CF
for v in range(5, 46):
    for c in wedge(v):
        a = v-c+1
        s1 = NumL_a(a, 2, v); s2 = NumL_a(a, 3, v)
        chk(s1_cf(v,c) == s1, "G2", f"s1 cf v={v} c={c}")
        chk(s2_cf(v,c) == s2, "G2", f"s2 cf v={v} c={c}")
for v in (60, 80, 100, 150):
    for c in (0, (v-5)//2, v-5):
        a = v-c+1
        chk(s1_cf(v,c) == NumL_a(a,2,v), "G2", f"s1 spot v={v} c={c}")
        chk(s2_cf(v,c) == NumL_a(a,3,v), "G2", f"s2 spot v={v} c={c}")
GATES.append(("G2-CF", CHECKS-c1, len(FAILS)-f1)); c1, f1 = CHECKS, len(FAILS)

# ============================================================== G3-POS
for v in range(5, 61):
    for c in wedge(v):
        if c+1 <= v-5:
            chk(A_of(v,c) > A_of(v,c+1), "G3", f"A c-decr v={v} c={c}")
            chk(Psi_of(v,c) > Psi_of(v,c+1), "G3", f"Psi c-decr v={v} c={c}")
        chk(A_of(v,c) >= 81*v*v-63*v+66, "G3", f"A>=A(v,v-5) v={v} c={c}")
        chk(Psi_of(v,c) >= 6*v-4, "G3", f"Psi>=6v-4 v={v} c={c}")
for v in range(5, 81):
    chk(A_of(v, v-5) == 81*v*v-63*v+66, "G3", f"A(v,v-5) id v={v}")
    chk(Psi_of(v, v-5) == 6*v-4, "G3", f"Psi(v,v-5) id v={v}")
    chk(81*v*v-63*v+66 > 0, "G3", f"Amin pos v={v}")
    chk(6*v-4 > 0, "G3", f"Psimin pos v={v}")
GATES.append(("G3-POS", CHECKS-c1, len(FAILS)-f1)); c1, f1 = CHECKS, len(FAILS)

# ============================================================== G4-ERATIO
for v in range(5, 41):
    for c in wedge(v):
        exact = Fraction(E2_of(v,c), E1_of(v,c))
        prod = Fraction(1)
        for i in range(1, v+1):
            prod *= Fraction(2*v+i, v+c+i-1)
        chk(prod == exact, "G4", f"factorization v={v} c={c}")
        # denominator bound: v+c+i-1 <= 2v+i-6 (iff c <= v-5)
        for i in (1, v//2, v):
            chk(v+c+i-1 <= 2*v+i-6, "G4", f"denom bound v={v} c={c} i={i}")
        # rho(v) telescope identity
        rho = Fraction(1)
        for i in range(1, v+1):
            rho *= Fraction(2*v+i, 2*v+i-6)
        rho2 = Fraction(1)
        for j in range(0, 6):
            rho2 *= Fraction(3*v-5+j, 2*v-5+j)
        chk(rho == rho2, "G4", f"rho telescope v={v} c={c}")
        chk(exact >= rho, "G4", f"E2/E1 >= rho v={v} c={c}")
        chk(exact >= Fraction(729,64), "G4", f"E2/E1 >= 729/64 v={v} c={c}")
for v in range(5, 101):
    for j in range(0, 6):
        chk(Fraction(3*v-5+j, 2*v-5+j) >= Fraction(3,2), "G4", f"factor j={j} v={v}")
    chk(Fraction(3*v+1, 2*v+1) < Fraction(3,2), "G4", f"j=6 violates v={v}")
GATES.append(("G4-ERATIO", CHECKS-c1, len(FAILS)-f1)); c1, f1 = CHECKS, len(FAILS)

# ============================================================== G5-HCERT
hmin = None
for v in range(5, 121):
    for c in wedge(v):
        h = H_of(v, c)
        chk(h >= Fraction(3,2), "G5", f"H>=3/2 v={v} c={c}")
        if hmin is None or h < hmin[0]: hmin = (h, v, c)
        # H - 3/2 == D/(2 Psi Y)
        chk(h - Fraction(3,2) == Fraction(D_of(v,c), 2*Psi_of(v,c)*Y_of(v,c)),
            "G5", f"H-3/2 identity v={v} c={c}")
        chk(D_of(v,c) > 0, "G5", f"D>0 grid v={v} c={c}")
chk(hmin[0] == Fraction(222,143) and hmin[1] == 5 and hmin[2] == 0,
    "G5", f"grid argmin {hmin}")
# b-table via inclusion-exclusion (self-contained derivation)
def bjk(j, k):
    s = 0
    for m in range(j+1):
        for n in range(k+1):
            s += (-1)**(j-m+k-n) * comb(j,m) * comb(k,n) * Dq(m, n)
    return s
BT = {}
for j in range(0, 8):
    for k in range(0, 8):
        BT[(j,k)] = bjk(j,k)
for (j,k), val in BT.items():
    chk(val >= 0, "G5", f"b({j},{k}) >= 0 (={val})")
    if j+k > 5:
        chk(val == 0, "G5", f"b({j},{k}) == 0 (degree)")
chk(BT[(0,0)] == 3600, "G5", "b00 == 3600")
def recon(c, e):
    return sum(b * comb(c,j) * comb(e,k) for (j,k), b in BT.items())
for c in range(0, 26):
    for e in range(0, 26):
        chk(recon(c,e) == Dq(c,e), "G5", f"recon c={c} e={e}")
        chk(Dq(c,e) >= 3600, "G5", f"Dq>=3600 c={c} e={e}")
# spot large-v D
for v in (200, 400, 800):
    for c in (0, (v-5)//2, v-5):
        chk(D_of(v,c) > 0, "G5", f"D spot v={v} c={c}")
GATES.append(("G5-HCERT", CHECKS-c1, len(FAILS)-f1)); c1, f1 = CHECKS, len(FAILS)

# ============================================================== G6-FINAL
chk(Fraction(729,64)*Fraction(3,2)/6 == Fraction(729,256), "G6", "final constant")
chk(Fraction(729,256) > 1, "G6", "729/256 > 1")
worst = None
for v in range(5, 81):
    for c in wedge(v):
        a = v-c+1
        s1 = NumL_a(a,2,v); s2 = NumL_a(a,3,v)
        chk(s2 > 3*s1, "G6", f"direct v={v} c={c}")
        m = Fraction(s2, 3*s1)
        # margin == (E2/E1)*H/6 exact
        chk(m == Fraction(E2_of(v,c),E1_of(v,c))*H_of(v,c)/6, "G6", f"margin id v={v} c={c}")
        chk(m >= Fraction(729,256), "G6", f"margin >= 729/256 v={v} c={c}")
        if worst is None or m < worst[0]: worst = (m, v, c)
for v in (150, 250):
    for c in wedge(v):
        a = v-c+1
        chk(NumL_a(a,3,v) > 3*NumL_a(a,2,v), "G6", f"direct spot v={v} c={c}")
GATES.append(("G6-FINAL", CHECKS-c1, len(FAILS)-f1)); c1, f1 = CHECKS, len(FAILS)

# ============================================================== G7-CONSEQ
# S0CF: s0 = 3*(v!/c!)*(a-5)
for v in range(5, 46):
    for c in wedge(v):
        a = v-c+1
        s0 = NumL_a(a,1,v)
        chk(s0 == 3*(factorial(v)//factorial(c))*(a-5), "G7", f"S0CF v={v} c={c}")
        chk(s0 > 0, "G7", f"s0>0 v={v} c={c}")
# G-CONV d3(0) = s2 - 3 s1 + 3 s0 > 0
for v in range(5, 61):
    for c in wedge(v):
        a = v-c+1
        s0 = NumL_a(a,1,v); s1 = NumL_a(a,2,v); s2 = NumL_a(a,3,v)
        chk(s2 - 3*s1 + 3*s0 > 0, "G7", f"G-CONV v={v} c={c}")
# SHARP-A5
for v in range(4, 61):
    s1 = NumL_a(5,2,v); s2 = NumL_a(5,3,v)
    chk(s1 == 16*v*(v-1)*(2*v-1), "G7", f"A5 s1 v={v}")
    chk(s2 == 72*v*(3*v-1), "G7", f"A5 s2 v={v}")
    chk(3*s1 - s2 == 24*v*(4*v*v-15*v+5), "G7", f"A5 P v={v}")
    chk(s2 < 3*s1, "G7", f"A5 fails v={v}")
    chk(Fraction(s2,3*s1) < 1, "G7", f"A5 margin<1 v={v}")
PA5 = [864, 2736, 2160, 576]
for v in range(4, 80):
    val = sum(b*comb(v-4,i) for i, b in enumerate(PA5))
    chk(val == 3*NumL_a(5,2,v)-NumL_a(5,3,v), "G7", f"A5 cert recon v={v}")
chk(all(b >= 0 for b in PA5), "G7", "A5 cert coeffs")
# M=1 boundary finite facts (a=5 occurs at (v,r) = (2,1),(3,0); both fail)
m21 = Fraction(NumL_a(5,4,2), 4*NumL_a(5,3,2))
m30 = Fraction(NumL_a(5,4,3), 4*NumL_a(5,3,3))
chk(m21 < 1, "G7", f"M1 a5 (2,1) margin {m21}")
chk(m30 < 1, "G7", f"M1 a5 (3,0) margin {m30}")
GATES.append(("G7-CONSEQ", CHECKS-c1, len(FAILS)-f1)); c1, f1 = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
result = {
    "theorem": "RAW-STEP-2-M0 + S0CF + SHARP-A5",
    "kit": "verify_rawstep2_m0.py",
    "lane": "0245z fast lane, K8378 (provisional)",
    "gates": [{"gate": g, "checks": n, "fails": f} for g, n, f in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "all_gates_pass": len(FAILS) == 0,
    "h_grid_argmin": {"H": "222/143", "at": "(v,c)=(5,0)"},
    "b_table_b00": 3600,
    "final_constant": "729/256 > 1",
    "grid_worst_margin": {"value": str(worst[0]), "at": f"(v,c)=({worst[1]},{worst[2]})"},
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
