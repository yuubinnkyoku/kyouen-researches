#!/usr/bin/env python3
"""K8069 verifier: X-edge emptiness (X not in {0,1}) and full U4 closure.

THEOREM (K8069): for all w >= 3, q >= 5 (t = q-1 >= 4), the K8058 quantity
    X = (t-3)C(N-3,t-3) - 2C(N-3,t-1) - 2C(N-3,t-2) - 6   (N = t(w-1))
never takes the values 0 or 1. Consequently K8058's U4 case map is total
(no tie/edge cases) and, combined with K8066 (W-region) and K8068
(X-region), U4 is the explicit function
    t <  T1(w)                    -> U4 = B(3,1)
    t >= T1(w), (w,q) != (3,q>=28) -> U4 = Phi(3)
    w = 3, q >= 28                 -> U4 = B(4,1)
with T1(3)=9, T1(4)=17, T1(w)=2w^2-6w+10 (w>=5).

PROOF (assembly of K8068 pieces + floor algebra):
  (i)  X in {0,1}  <=>  floor(X/2) = 0  <=>  B(3,1) = Phi(3)
       (K8058 identity floor(X/2) = B(3,1) - Phi(3))
  (ii) B(3,1) = Phi(3)  <=>  floor(S/2) = Phi(3)  <=>  S in {2Phi, 2Phi+1}
       <=>  num1 = S - 2Phi(3) in {0,1}      (pure floor algebra)
  (iii) K8068 proof gives the JUMP: for t < T1(w), H1 < 0 hence
       num1 + 6 = A*H1/den1 < 0, integer  =>  num1 <= -7;
       for t >= T1(w), A*H1 >= 8*den1  =>  num1 >= 2.
       So num1 not in [-6,1] universally  =>  X not in {0,1}.
Steps (i)/(ii) are verified pointwise + synthetically; (iii) is re-verified
here self-containedly (H1 boundary signs termwise) and on engine grids.
"""
from sympy import symbols, expand, cancel, together, Poly
from math import comb

w, t, u = symbols('w t u', positive=True, integer=True)
gates = []
def gate(name, ok, info=""):
    gates.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")

def T1(ww):
    return 9 if ww == 3 else 17 if ww == 4 else 2*ww*ww - 6*ww + 10

# ---------- engine ----------
def rung(tt, ww, j):
    q = tt + 1; a = q - 3 - j
    p = (a, q - 2) + (q - 1,) * (ww - 2)
    k = sum(p); N = tt * (ww - 1)
    D = [r for r in p if r <= q - 2]
    h = sum(1 for r in p if r == tt)
    caps = sum(2 * comb(k - r, tt) + r * comb(k - r, tt - 1) - 2 * h for r in D)
    S = caps + sum(D)
    phi3 = 2 * comb(N - 2, tt) + (q - 2) * comb(N - 2, tt - 1) - 2 * (ww - 3) + (q - 2)
    return S, S // 2, phi3, S - 2 * phi3

def X_of(tt, ww):
    N = tt * (ww - 1)
    return (tt - 3) * comb(N - 3, tt - 3) - 2 * comb(N - 3, tt - 1) \
           - 2 * comb(N - 3, tt - 2) - 6

def W_of(tt, ww):
    N = tt * (ww - 1)
    return -5 * comb(N - 4, tt - 1) - (tt + 6) * comb(N - 4, tt - 2) \
           + (tt - 8) * comb(N - 4, tt - 3) + (tt - 4) * comb(N - 4, tt - 4) - 7

# G1: K8058 identity floor(X/2) == B(3,1) - Phi(3)
bad = []
for ww in range(3, 13):
    for tt in range(4, 61):
        _, B31, phi3, _ = rung(tt, ww, 1)
        if X_of(tt, ww) // 2 != B31 - phi3:
            bad.append((ww, tt))
gate("G1 floor(X/2) == B(3,1)-Phi(3) (w3..12, t4..60)", not bad, str(bad[:3]))

# G2: floor algebra: B=Phi <=> num1 in {0,1}; synthetic + pointwise
ok = all(((s // 2 == ph) == (s - 2 * ph in (0, 1)))
         for s in range(0, 200) for ph in (0, 3, 17, 55))
bad = []
for ww in range(3, 13):
    for tt in range(4, 61):
        S, B31, phi3, num1 = rung(tt, ww, 1)
        if (X_of(tt, ww) in (0, 1)) != (num1 in (0, 1)):
            bad.append((ww, tt))
gate("G2 X in {0,1} <=> num1 in {0,1} (synthetic floor algebra + grid)",
     ok and not bad, str(bad[:3]))

# G3: X never in {0,1} (engine scan)
bad = [(ww, tt, X_of(tt, ww)) for ww in range(3, 16) for tt in range(4, 101)
       if X_of(tt, ww) in (0, 1)]
gate("G3 X not in {0,1} (w3..15, t4..100)", not bad, str(bad[:3]))

# G4: the jump: num1 not in [-6,1] (engine scan, stronger than G3)
bad = [(ww, tt, rung(tt, ww, 1)[3]) for ww in range(3, 16) for tt in range(4, 101)
       if -6 <= rung(tt, ww, 1)[3] <= 1]
gate("G4 num1 not in [-6,1] (w3..15, t4..100)", not bad, str(bad[:3]))

# G5: jump structure per w: below T1 num1 <= -7, above num1 >= 2
bad = []
for ww in range(3, 13):
    for tt in range(4, T1(ww)):
        if rung(tt, ww, 1)[3] > -7: bad.append((ww, tt, "above-7"))
    for tt in range(T1(ww), T1(ww) + 61):
        if rung(tt, ww, 1)[3] < 2: bad.append((ww, tt, "below-2"))
gate("G5 jump: num1 <= -7 below T1, >= 2 on [T1, T1+60] (w3..12)", not bad, str(bad[:3]))

# ---------- self-contained re-verification of the K8068 boundary pieces ----------
rho1 = ((w-2)*t - 1) / ((w-1)*t - 2)
G1s = (-2*((w-2)*t - 1)/t - (t-1) + (t-3)*(t-1)/((w-2)*t)
       + 2*rho1*((w-2)*t - 2)/t + (t-1)*rho1)
H1, den1 = together(cancel(G1s)).as_numer_denom()
H1 = expand(H1); den1 = expand(den1)
T = 2*w**2 - 6*w + 10
def tw(poly, w0):
    return Poly(expand(poly.subs(w, u + w0)), u).all_coeffs()
gate("S1 H1 == t^3 - T t^2 + (4w+3)t - 6",
     expand(H1 - (t**3 - T*t**2 + (4*w+3)*t - 6)) == 0)
gate("S2 den1 == t(w-2)((w-1)t-2) > 0",
     expand(den1 - t*(w-2)*((w-1)*t - 2)) == 0 and (3-2 > 0) and (2*4-2 > 0))
gate("S3 H1(T-1) < 0 for w>=5 (u=w-5 termwise all-neg)",
     all(c < 0 for c in tw(expand(H1.subs(t, T - 1)), 5) if c != 0))
gate("S4 H1(T) > 0 for w>=5 (u=w-5 termwise all-pos)",
     all(c > 0 for c in tw(expand(H1.subs(t, T)), 5) if c != 0))
h = lambda ww, tt: int(Poly(H1, w, t).eval({w: ww, t: tt}))
gate("S5 w=3,4 boundary: H1(3,8)<0<H1(3,9), H1(4,16)<0<H1(4,17)",
     h(3, 8) < 0 < h(3, 9) and h(4, 16) < 0 < h(4, 17))
# magnitude: A*H1 >= 8*den1 at/above threshold (exact, wide t range)
def mag(ww, tt):
    A = comb((ww-1)*tt - 2, tt - 1)
    d = tt * (ww - 2) * ((ww - 1) * tt - 2)
    return A * h(ww, tt) >= 8 * d
ok = all(mag(ww, tt) for ww in range(3, 13) for tt in range(T1(ww), T1(ww) + 61))
gate("S6 A*H1 >= 8*den1 on [T1, T1+60] for w=3..12 (exact)", ok)

# ---------- W-region regression (K8066) and U4 closed map ----------
# G6: W closed form == num2 (rung (4,1) engine)
bad = []
for ww in range(3, 13):
    for tt in range(4, 61):
        if W_of(tt, ww) != rung(tt, ww, 2)[3]:
            bad.append((ww, tt))
gate("G6 W closed form == num2 engine (w3..12, t4..60)", not bad, str(bad[:3]))
# G7: W >= 2 <=> (w==3 and t >= 27)  [K8066: q >= 28]
bad = []
for ww in range(3, 13):
    for tt in range(4, 61):
        if (W_of(tt, ww) >= 2) != (ww == 3 and tt >= 27):
            bad.append((ww, tt))
gate("G7 W >= 2 <=> (w=3, t>=27) (w3..12, t4..60, K8066 regression)", not bad, str(bad[:3]))
# G8: U4 closed map vs direct case evaluation
bad = []
for ww in range(3, 13):
    for tt in range(4, 61):
        X = X_of(tt, ww); W = W_of(tt, ww)
        _, B31, phi3, _ = rung(tt, ww, 1)
        _, B41, _, _ = rung(tt, ww, 2)
        # direct (K8058 case structure, now total by the theorem)
        if X <= -1: u4_direct = B31
        elif W >= 2: u4_direct = B41
        else: u4_direct = phi3
        # closed map
        if ww == 3 and tt >= 27: u4_map = B41
        elif tt >= T1(ww): u4_map = phi3
        else: u4_map = B31
        if u4_direct != u4_map: bad.append((ww, tt))
        # consistency of the case predicates
        if (B41 > phi3) != (W >= 2): bad.append((ww, tt, "B41"))
        if (B31 > phi3) != (X >= 2): bad.append((ww, tt, "B31"))
gate("G8 U4 closed map == direct case eval + predicate consistency (w3..12, t4..60)",
     not bad, str(bad[:3]))

print()
n_fail = sum(1 for _, ok in gates if not ok)
print(f"TOTAL: {len(gates) - n_fail}/{len(gates)} gates PASS")
import json
with open("xedge_verification.json", "w") as f:
    json.dump({"theorem": "X-edge emptiness: X not in {0,1} for all w>=3, q>=5; "
               "U4 case map total: t<T1(w)->B(3,1), t>=T1(w)&!(w=3,q>=28)->Phi(3), "
               "(w=3,q>=28)->B(4,1)",
               "gates": [{"name": n, "pass": ok} for n, ok in gates],
               "all_pass": all(ok for _, ok in gates)}, f, indent=1, ensure_ascii=False)
print("JSON written; all_pass =", all(ok for _, ok in gates))
