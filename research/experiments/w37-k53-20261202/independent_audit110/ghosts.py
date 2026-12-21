"""Claim 2 (3-ovoid => all moments exactly 3) and claim 3(b) (two-valued ghosts)."""
import json
import numpy as np
import sympy as sp
from wk import W3

G5 = W3(5)
G7 = W3(7)
res = {}

# ------------------------------------------------------------------ claim 2, q=5
x3 = np.load('ovoid_q5_m3_s0.npy')
A5 = G5.A
print("== claim 2: 3-ovoid at q=5, exact integer check ==")
print("   |S| =", int(x3.sum()), " (expected 3*(q^2+1) =", 3 * 26, ")")
print("   value distribution:", {int(v): int(c) for v, c in zip(*np.unique(x3, return_counts=True))})
for j in (1, 2, 3, 4):
    d = A5 @ (x3 ** j) - 3
    print(f"   j={j}: A x^(o{j}) - 3*1  -> max|.| = {int(np.max(np.abs(d)))}  (integer arithmetic, exact)")
    assert int(np.max(np.abs(d))) == 0
print("   => genuine 3-ovoid: every line has exactly 3, and all four moment equations hold EXACTLY (0).")
res['c2_q5_3ovoid_exact'] = True
# cross-check: is it a 3-ovoid by definition (line counts)?
lc = A5 @ x3
print("   line count multiset:", {int(v): int(c) for v, c in zip(*np.unique(lc, return_counts=True))})

# the same at q=7 would be a 3-ovoid; check whether any 3 was found
import os

# ------------------------------------------------------------------ claim 3(b)
def two_valued_ghost(G, x, k, tag):
    s = G.q + 1
    A = G.A
    km = s - k
    al, be = sp.symbols('alpha beta', real=True)
    sol = sp.solve([k * al + km * be - 3, k * al ** 2 + km * be ** 2 - 3], [al, be], dict=True)
    print(f"\n-- {tag}: k={k}, line size {s}, |S|={int(x.sum())}")
    print("   line-count multiset:", {int(v): int(c) for v, c in zip(*np.unique(A @ x, return_counts=True))})
    outs = []
    for sd in sol:
        a_ex = sp.nsimplify(sd[al]); b_ex = sp.nsimplify(sd[be])
        xf = x.astype(float)
        xx = np.where(xf > 0, float(a_ex), float(b_ex))
        r = {}
        for j in (1, 2, 3):
            d = A @ (xx ** j) - 3.0
            r[j] = float(np.max(np.abs(d)))
        exact3 = sp.simplify(k * a_ex ** 3 + km * b_ex ** 3 - 3)
        print(f"   alpha={sp.simplify(a_ex)}  beta={sp.simplify(b_ex)}")
        print(f"   max|A x^oj - 3| : j=1 {r[1]:.2e}  j=2 {r[2]:.2e}  j=3 {r[3]:.4f}"
              f"   (exact j=3 residual = {exact3} = {float(exact3):.6f})")
        outs.append({'alpha': str(sp.simplify(a_ex)), 'beta': str(sp.simplify(b_ex)),
                     'res1': r[1], 'res2': r[2], 'res3': r[3], 'exact_res3': str(exact3)})
    return outs

if os.path.exists('ovoid_q5_m2_s1.npy'):
    res['c3b_q5_k2'] = two_valued_ghost(G5, np.load('ovoid_q5_m2_s1.npy'), 2, 'q=5, 2-ovoid')
if os.path.exists('ovoid_q5_m4_s2.npy'):
    res['c3b_q5_k4'] = two_valued_ghost(G5, np.load('ovoid_q5_m4_s2.npy'), 4, 'q=5, 4-ovoid')
if os.path.exists('ovoid_q5_m3_s0.npy'):
    res['c2_q5_k3'] = two_valued_ghost(G5, np.load('ovoid_q5_m3_s0.npy'), 3, 'q=5, 3-ovoid (degenerate ghost)')
for f in ('ovoid_q7_m4_s4.npy',):
    if os.path.exists(f):
        res['c3b_q7_k4'] = two_valued_ghost(G7, np.load(f), 4, 'q=7, 4-ovoid')
if os.path.exists('ovoid_q7_m2_s5.npy'):
    res['c3b_q7_k2'] = two_valued_ghost(G7, np.load('ovoid_q7_m2_s5.npy'), 2, 'q=7, 2-ovoid')

# q=3 reference: 2-ovoid of W(3,3) -- build it to compare with the item's 0.375
G3 = W3(3)
from search import find_m_ovoid
sol3, cost3 = find_m_ovoid(G3, 2, iters=200000, seed=11)
if sol3 is not None:
    res['c3b_q3_k2'] = two_valued_ghost(G3, sol3, 2, 'q=3, 2-ovoid')

with open('ghost_residuals.json', 'w') as fh:
    json.dump(res, fh, indent=1)
print("\nwrote ghost_residuals.json")
