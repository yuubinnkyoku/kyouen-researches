#!/usr/bin/env python3
# AUDIT script (requires sympy; NOT part of the fail-closed gates).
# Re-derives the closed-form asymptotic expansion of the diagonal threshold
# T(d) from the exact threshold condition
#     2*B*(R-1) = t-1+eps,   B = (d-2)(t-1)/t,   R = C(N,t)/C(n,t),
#     N = (d-1)t,  n = (d-1)(t-1),  eps = (2d+t-3)/C(n,t-1),
# by formal series matching with L = log R expanded by Euler-Maclaurin.
#
# Usage: python derive_closed_forms.py [order]   (order = 3|4|5|6, default 6)
#   order 3 -> alpha, beta, gamma          (L to O(d^-2))
#   order 4 -> + delta                     (L to O(d^-3))
#   order 5 -> + eta                       (L to O(d^-4))
#   order 6 -> + zeta                       (L to O(d^-5))
#
# EM pieces of L = sum_{m=A0}^{Bm} log(1+(d-1)/m), A0 = (d-2)(t-1), Bm = (d-1)(t-1):
#   L = (d-1)[u - u^2/2 + u^3/3 - u^4/4 + u^5/5 - u^6/6]   (u = t/(A0-1))
#     + (d-1)[1/(2Bm) - 1/(2(A0-1))]                       (H boundary, O(d^-2))
#     - (d-1)[1/(12Bm^2) - 1/(12(A0-1)^2)]                 (H B2, O(d^-4))
#     - (d-1)^2/2 [1/A0 - 1/(Bm+1)]                        (S2 integral)
#     - (d-1)^2/4 [1/A0^2 - 1/(Bm+1)^2]                     (S2 boundary)
#     + (d-1)^3/6 [1/A0^2 - 1/(Bm+1)^2]                     (S3 integral)
#     + (d-1)^3/6 [1/A0^3 - 1/(Bm+1)^3]                     (S3 boundary)
#     - (d-1)^4/12 [1/A0^3 - 1/(Bm+1)^3]                    (S4 integral)
#     + (d-1)^5/20 [1/A0^4 - 1/(Bm+1)^4]                     (S5 integral)
#     - (d-1)^2/12 [1/A0^3 - 1/(Bm+1)^3]                     (S2 B2, O(d^-5))
#     - (d-1)^4/8  [1/A0^4 - 1/(Bm+1)^4]                     (S4 boundary, O(d^-5))
#     - (d-1)^6/30 [1/A0^5 - 1/(Bm+1)^5]                     (S6 integral, O(d^-5))
#   The last four pieces only contribute at O(d^-5) and above, so orders 3-5
#   are unaffected by their presence. Dropped pieces and their orders are
#   documented in README.md (all are O(d^-6) or smaller for the zeta derivation).
import sympy as sp
import sys

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 6
x = sp.Symbol('x', positive=True)
al, ta, ga, de, ep, ze = sp.symbols('al ta ga de ep ze', positive=True)
E = sp.E
d = 1/x
t = al/x + ta + ga*x + de*x**2 + ep*x**3 + ze*x**4
A0 = (d-2)*(t-1); A0m1 = A0 - 1; Bm = (d-1)*(t-1); Bp = Bm + 1
u = t/A0m1

L = (d-1)*(u - u**2/2 + u**3/3 - u**4/4 + u**5/5 - u**6/6) \
  + (d-1)*(sp.Rational(1,2)/Bm - sp.Rational(1,2)/A0m1) \
  - (d-1)*(sp.Rational(1,12)/Bm**2 - sp.Rational(1,12)/A0m1**2) \
  - (d-1)**2/2*(1/A0 - 1/Bp) \
  - (d-1)**2/4*(1/A0**2 - 1/Bp**2) \
  + (d-1)**3/6*(1/A0**2 - 1/Bp**2) \
  + (d-1)**3/6*(1/A0**3 - 1/Bp**3) \
  - (d-1)**4/12*(1/A0**3 - 1/Bp**3) \
  + (d-1)**5/20*(1/A0**4 - 1/Bp**4) \
  - (d-1)**2/12*(1/A0**3 - 1/Bp**3) \
  - (d-1)**4/8*(1/A0**4 - 1/Bp**4) \
  - (d-1)**6/30*(1/A0**5 - 1/Bp**5)

need = ORDER - 1  # series order in x for L
Ls = sp.series(L, x, 0, need+1).removeO().expand()
Lp = sp.Poly(sp.expand(Ls), x)
Lc = [sp.simplify(Lp.coeff_monomial(x**k)) for k in range(0, need+1)]
assert sp.simplify(Lc[0] - 1) == 0
print("L coefficients:")
for k in range(1, need+1):
    print(f"  L{k} = {Lc[k]}")

# threshold condition G = 2*B*(e^L - 1) - (t-1), expand x*G to x^need
Ltr = 1 + sum(Lc[k]*x**k for k in range(1, need+1))
eLm1 = sp.series(E*sp.exp(Ltr - 1) - 1, x, 0, need+1).removeO().expand()
G = 2*(A0/t)*eLm1 - (t - 1)
Gs = sp.series(x*G, x, 0, need+1).removeO().expand()
Gp = sp.Poly(sp.expand(Gs), x)
gc = [sp.simplify(Gp.coeff_monomial(x**k)) for k in range(0, need+1)]

# sequential solve
sol = {}
sol[al] = sp.solve(sp.simplify(gc[0]), al)[0]
print("\nalpha = ", sol[al])
assert sp.simplify(sol[al] - 2*(E-1)) == 0
sol[ta] = sp.simplify((5*sol[al] - 3*E*sol[al] + 2 - E)/sol[al])
assert sp.simplify(gc[1].subs({al: sol[al], ta: sol[ta]})) == 0
print("beta  = ", sol[ta])
if ORDER >= 4:
    sol[ga] = sp.simplify((-E*sol[al]**2 + 18*E*sol[al] - 48*sol[al]
                           + 12*E*sol[ta] - 24*sol[ta] - E)/(12*sol[al]**2))
    assert sp.simplify(gc[2].subs({al: sol[al], ta: sol[ta], ga: sol[ga]})) == 0
    print("gamma = ", sol[ga])
if ORDER >= 5:
    g2e = sp.expand(gc[3].subs({al: sol[al], ta: sol[ta], ga: sol[ga]}))
    sol[de] = sp.simplify(-g2e.subs(de, 0)/g2e.diff(de))
    assert sp.simplify(g2e.subs(de, sol[de])) == 0
    print("delta = ", sol[de])
    g3e = sp.expand(gc[4].subs({al: sol[al], ta: sol[ta], ga: sol[ga], de: sol[de]}))
    sol[ep] = sp.simplify(-g3e.subs(ep, 0)/g3e.diff(ep))
    assert sp.simplify(g3e.subs(ep, sol[ep])) == 0
    print("eta   = ", sol[ep])
if ORDER >= 6:
    g4e = sp.expand(gc[5].subs({al: sol[al], ta: sol[ta], ga: sol[ga],
                                de: sol[de], ep: sol[ep]}))
    sol[ze] = sp.simplify(-g4e.subs(ze, 0)/g4e.diff(ze))
    assert sp.simplify(g4e.subs(ze, sol[ze])) == 0
    print("zeta  = ", sol[ze])

print("\nnumeric values:")
for s in [al, ta, ga, de, ep, ze]:
    if s in sol:
        print(f"  {s} = {sp.N(sol[s], 40)}")
print("\nAll coefficient equations vanish at the closed forms: OK")
