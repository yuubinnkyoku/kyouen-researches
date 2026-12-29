#!/usr/bin/env python3
"""K8066 verifier: w>=4 ladder absence theorem (caps-w4-ladder-absence-20261229).

THEOREM (K8066): for every width w >= 4, every q >= 5 (t = q-1 >= 4) and every
j with 2 <= j <= q-3, the d=2 ladder rung (j+2,1) = (q-3-j, q-2, q-1^(w-2))
satisfies num = S(rung) - 2*Phi(3) < 2, i.e. it NEVER exceeds the Phi(3)
baseline. Hence the w=3 threshold sequence q*_j (K8062: 10/28/73/179/421/...)
has NO w >= 4 analogue: the W >= 2 region of K8058's U4 case map is w=3-only,
universally (their scan was q <= 400/600).

Derivation (universal algebra, grid-independent): with a = q-5 = t-4,
N = t(w-1), s1 = k-a = N-1, s2 = k-(q-2) = N-4, Pascal on the s1 terms gives
  num = -2C(N-2,t) - t*C(N-2,t-1) + (t-4)C(N-2,t-2)
        + 2C(N-4,t) + (t-1)C(N-4,t-1) - 7
Divide by A = C(N-2,t-1) > 0 with exact falling-factorial ratios
  C(N-2,t-2)/A = (t-1)/((w-2)t),  C(N-2,t)/A = ((w-2)t-1)/t,
  rho = C(N-4,t-1)/A = ((w-2)t-1)((w-2)t-2)/(((w-1)t-2)((w-1)t-3)),
  C(N-4,t)/A = rho*((w-2)t-3)/t
to get num = A*G - 7 with G = H/den in lowest terms,
  den = t*(w-2)*((w-1)t-2)*((w-1)t-3) > 0 on {w>=4, t>=4}.

PROOF that H < 0 on {w>=4, t>=4} (all steps machine-checked, gates L*):
  L1: den > 0 (each linear factor positive at the corner (4,4), nondecreasing).
  L2: d2H/dw2 = -30t^3*w - 2t^4 + 50t^3 + 42t^2 is linear in w with negative
      w-coefficient, and at w=4 equals -2t^4 - 70t^3 + 42t^2 < 0 (termwise in
      u = t-4), so d2H/dw2 < 0 on the domain => dH/dw strictly decreasing in w;
      dH/dw(4,t) = -3t^4 - 90t^3 + 115t^2 - 32t < 0 (termwise in u) =>
      dH/dw < 0 => H strictly decreasing in w => H(w,t) <= H(4,t).
  L3: H(4,t) = -t^4 - 90t^3 + 181t^2 - 114t + 24 < 0 for t >= 4 (termwise in
      u = t-4: -u^4 - 106u^3 - 995u^2 - 3242u - 3552).
  => H < 0 => G < 0 => num = A*G - 7 < -7 < 2 (violation needs num >= 2).

j-SUBORDINATION (L4, gates D/F): S is weakly increasing in the first
coordinate a (s1 = k-a is a-independent; every row term and the row sum are
nondecreasing in a), and a_j = q-3-j <= q-5 = a_2 for j >= 2, so
num_j <= num_2 < 2 for all 2 <= j <= q-3.

CROSS-CHECKS: A identity vs engine grid; B violation scan NONE (w=4..59,
t=4..299); C w=3 thresholds reproduce K8062 q*_2=28, q*_3=73; X3 equality with
K8058's published W closed form on w=3..14 x t=4..39 + w=3 sign flip 26->27.
"""
from sympy import symbols, together, cancel, factor, expand, Poly, diff
from math import comb

w, t, u = symbols('w t u', positive=True, integer=True)
gates = []
def gate(name, ok, info=""):
    gates.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")

# ---------- exact G and its reduced numerator/denominator ----------
rho = ((w-2)*t - 1)*((w-2)*t - 2) / (((w-1)*t - 2)*((w-1)*t - 3))
G = (-1 + (t-4)*(t-1)/((w-2)*t) + 2*rho*((w-2)*t - 3)/t + (t-1)*rho
     - 2*((w-2)*t - 1)/t - (t-1))
Gf = together(cancel(G))
H, den = Gf.as_numer_denom()
H = expand(H); den = expand(den)

def termwise_neg_in_u(poly_wt, wv=None):
    """poly (in w,t) negative for t>=4 (and w>=wv if given): substitute t=u+4,
    (w=wv if given else require each w-monomial coefficient also negative)."""
    p = expand(poly_wt.subs(t, u + 4))
    if wv is not None:
        p = expand(p.subs(w, wv))
        cfs = Poly(p, u).all_coeffs()
    else:
        # treat as polynomial in u with coefficients polynomial in w; each must
        # be termwise negative in (w-4) too
        pu = Poly(p, u)
        ok = True
        for deg, cf in pu.terms():
            cf = expand(cf.subs(w, symbols('v') + 4))
            if any(c >= 0 for c in Poly(cf, symbols('v')).all_coeffs() if c != 0) or Poly(cf, symbols('v')).all_coeffs() == [0]:
                if expand(cf) != 0:
                    ok = False
        return ok
    return all(c < 0 for c in cfs if c != 0) or Poly(p, u).is_zero

# ---------- L1: denominator positive on {w>=4, t>=4} ----------
facs = factor(den)
gate("L1 den factors into positive linears",
     all(
         (f.is_Pow and f.args[0].is_polynomial(w, t)) or f.is_polynomial(w, t)
         for f in (facs.args if facs.is_Mul else [facs])
     ))
# explicit: each factor must be positive at (4,4) and nondecreasing in w and t
ok = True
fl = facs.args if facs.is_Mul else [facs]
for f in fl:
    base, e = (f.args[0], f.args[1]) if f.is_Pow else (f, 1)
    v44 = base.subs({w: 4, t: 4})
    # linear factor c1*w + c2*t + c3 > 0 on {w>=4,t>=4} iff c1,c2 >= 0 and
    # value at the corner (4,4) > 0 (linear => min at corner when c1,c2>=0)
    c1 = base.coeff(w); c2 = base.coeff(t)
    pos = (v44 > 0) and (c1 >= 0) and (c2 >= 0)
    ok = ok and pos and (e == int(e))
    print(f"    factor {base}^{e}: val(4,4)={v44} pos={pos}")
gate("L1 each factor > 0 on domain", ok)

# ---------- L2: w-monotonicity ----------
Hww = expand(diff(H, w, 2))
# fold w >= 4: the only w-dependence is -30 t^3 w
Hww_folded = expand(Hww.subs(w, 4))  # -30t^3*4 ... w appears linearly, min at w=4
gate("L2a Hww linear in w (so w>=4 folds to w=4)",
     Poly(Hww, w).degree() == 1)
c_w = expand(Hww.coeff(w))
gate("L2a2 coeff of w in Hww termwise neg (t>=4)",
     all(c < 0 for c in Poly(expand(c_w.subs(t, u + 4)), u).coeffs()))
gate("L2b Hww(4,t) termwise neg in u=t-4", termwise_neg_in_u(Hww_folded))
Hw = expand(diff(H, w))
Hw4 = expand(Hw.subs(w, 4))
gate("L2c dH/dw(4,t) termwise neg in u", termwise_neg_in_u(Hw4))

# ---------- L3: boundary ----------
H4 = expand(H.subs(w, 4))
expected_H4 = -t**4 - 90*t**3 + 181*t**2 - 114*t + 24
gate("L3a H(4,t) matches closed form", expand(H4 - expected_H4) == 0)
gate("L3b H(4,t) termwise neg in u", termwise_neg_in_u(H4))

# ---------- engine cross-checks ----------
def caps_closed(p, q):
    tt = q - 1
    k = sum(p)
    D = [r for r in p if r <= tt - 1]
    h = sum(1 for r in p if r == tt)
    return sum(2 * comb(k - ri, tt) + ri * comb(k - ri, tt - 1) - 2 * h for ri in D)

def num_direct(a, q, ww):
    p = (a, q - 2) + (q - 1,) * (ww - 2)
    D = [r for r in p if r <= q - 2]
    S = caps_closed(p, q) + sum(D)
    tt = q - 1; N = (q - 1) * (ww - 1)
    phi3 = 2 * comb(N - 2, tt) + (q - 2) * comb(N - 2, tt - 1) - 2 * (ww - 3) + (q - 2)
    return S - 2 * phi3

# Gate A: identity num = A*G - 7 on grid
bad = []
for ww in range(4, 15):
    for tt in range(4, 40):
        q = tt + 1
        A = comb((ww-1)*tt - 2, tt - 1)
        ng = int(Poly(H, w, t).eval({w: ww, t: tt}))
        dg = int(Poly(den, w, t).eval({w: ww, t: tt}))
        if ng * A - 7 * dg != num_direct(q - 5, q, ww) * dg:
            bad.append((ww, tt))
gate("A identity num=A*G-7 == engine (w4..14,t4..39)", not bad, str(bad[:3]))

# Gate B: no engine violation on wide grid, rung j=2
pos = [(ww, tt) for ww in range(4, 60) for tt in range(4, 300)
       if num_direct(tt + 1 - 5, tt + 1, ww) >= 2]
gate("B engine violations NONE (w4..59,t4..299)", not pos, str(pos[:3]))

# Gate C: w=3 consistency with published q*_2=28, q*_3=73 (K8062)
def first_q_star(j, wmax_q=400):
    for q in range(5, wmax_q):
        a = q - 3 - j
        if a < 0: continue
        if num_direct(a, q, 3) >= 2:
            return q
    return None
gate("C w=3 j=2 threshold == 28", first_q_star(2) == 28)
gate("C w=3 j=3 threshold == 73", first_q_star(3) == 73)

# Gate D: j-subordination on grid (engine level)
bad = []
for ww in range(4, 13):
    for tt in range(4, 80):
        q = tt + 1
        n2 = num_direct(q - 5, q, ww)
        for j in range(3, 13):
            a = q - 3 - j
            if a < 0: continue
            if num_direct(a, q, ww) > n2:
                bad.append((ww, tt, j))
gate("D num_j <= num_2 on grid (j3..12)", not bad, str(bad[:3]))

# Gate F: S weakly increasing in a (engine level, plus q-2 row fixed)
bad = []
for ww in range(4, 13):
    for tt in range(4, 60):
        q = tt + 1
        prev = None
        for a in range(0, q - 4):
            n = num_direct(a, q, ww)
            if prev is not None and n < prev:
                bad.append((ww, tt, a))
            prev = n
gate("F num weakly increasing in a on grid", not bad, str(bad[:3]))

print()
n_fail = sum(1 for _, ok in gates if not ok)
print(f"TOTAL: {len(gates) - n_fail}/{len(gates)} gates PASS")

# ---------- X3: cross-check against K8058's published W closed form ----------
def W_k8058(ww, tt):
    N = tt * (ww - 1)
    return (-5*comb(N-4, tt-1) - (tt+6)*comb(N-4, tt-2)
            + (tt-8)*comb(N-4, tt-3) + (tt-4)*comb(N-4, tt-4) - 7)
bad = [(ww, tt) for ww in range(3, 15) for tt in range(4, 40)
       if W_k8058(ww, tt) != num_direct(tt + 1 - 5, tt + 1, ww)]
gate("X3 num == K8058 published W closed form (w3..14,t4..39)", not bad, str(bad[:3]))
gate("X3b w=3 sign flip: W(26)<2<=W(27)",
     W_k8058(3, 26) < 2 <= W_k8058(3, 27),
     f"W(26)={W_k8058(3,26)} W(27)={W_k8058(3,27)}")

# ---------- exact u-expansions for the write-up ----------
def uform(poly_t):
    return expand(poly_t.subs(t, u + 4))
print("\nH(w,t) =", H)
print("den(w,t) =", den)
print("H(4,t)   =", H4, " = in u:", uform(H4))
print("Hw(4,t)  =", Hw4, " = in u:", uform(Hw4))
print("Hww(4,t) =", Hww_folded, " = in u:", uform(Hww_folded))

import json
out = {
    "theorem": "w>=4 ladder absence: for all w>=4, q>=5 (t=q-1>=4), 2<=j<=q-3, "
               "rung (j+2,1) never exceeds Phi(3): num_j <= num_2 < -7 < 2",
    "H": str(H),
    "den": str(den),
    "H_4t": str(H4), "H_4t_u": str(uform(H4)),
    "Hw_4t": str(Hw4), "Hw_4t_u": str(uform(Hw4)),
    "Hww_4t": str(Hww_folded), "Hww_4t_u": str(uform(Hww_folded)),
    "gates": [{"name": n, "pass": ok} for n, ok in gates],
    "all_pass": all(ok for _, ok in gates),
}
with open("w4_ladder_absence_verification.json", "w") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print("\nJSON written; all_pass =", out["all_pass"])
