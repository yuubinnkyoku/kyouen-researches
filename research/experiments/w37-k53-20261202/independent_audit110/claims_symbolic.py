"""Claims 1, 3(c) arithmetic, 4 (Vandermonde), 5 (compositions), 6 (quartic). Symbolic + exact."""
import itertools, json
import numpy as np
import sympy as sp

out = {}

# ---------------------------------------------------------------- claim 1
xs = sp.symbols('x1:9')
print("== claim 1: SOS identity, 8 symbolic variables ==")
# LHS = sum over the 8 points of the line of x^2 (x-1)^2
lhs = sum(x ** 2 * (x - 1) ** 2 for x in xs)
# RHS with the line-incidence row: (A x^{.j})_L = sum_{p in L} x_p^j   (A is 0/1)
rhs = sum(x ** 4 for x in xs) - 2 * sum(x ** 3 for x in xs) + sum(x ** 2 for x in xs)
print("   simplify(LHS - RHS) =", sp.simplify(sp.expand(lhs - rhs)))
out['c1_symbolic_diff'] = str(sp.simplify(sp.expand(lhs - rhs)))

# general 0/1 row of any hypergraph (shows geometry is not used at all)
w = sp.symbols('w1:9')
gen = sp.expand(sum(wi * (xi ** 4 - 2 * xi ** 3 + xi ** 2) for wi, xi in zip(w, xs))
                - sum(wi * xi ** 2 * (xi - 1) ** 2 for wi, xi in zip(w, xs)))
print("   with arbitrary 0/1 row weights w: simplify =", sp.simplify(gen))
out['c1_symbolic_general'] = str(sp.simplify(gen))

# per-term factorisation check
print("   factor(x^2(x-1)^2 - (x^4-2x^3+x^2)) =", sp.factor(xs[0] ** 2 * (xs[0] - 1) ** 2
                                                            - (xs[0] ** 4 - 2 * xs[0] ** 3 + xs[0] ** 2)))

# numeric: real geometry, random real vectors
from wk import W3
for q in (5, 7):
    G = W3(q)
    A = G.A.astype(float)
    worst = 0.0
    for t in range(200):
        rng = np.random.default_rng(1000 + t)
        scale = 10 ** rng.uniform(-3, 3)
        x = rng.normal(0, scale, G.n)
        L = (A @ (x ** 4)) - 2 * (A @ (x ** 3)) + (A @ (x ** 2))
        LHS = A @ (x ** 2 * (x - 1) ** 2)
        worst = max(worst, float(np.max(np.abs(L - LHS) / (1 + np.abs(LHS)))))
    print(f"   q={q}: 200 random real x, max relative error over all {len(G.lines)} lines = {worst:.3e}")
    out[f'c1_numeric_q{q}'] = worst

# control: random 0/1 matrix -> identity still holds (geometry irrelevant)
rng = np.random.default_rng(7)
B = (rng.random((50, 20)) < 0.3).astype(float)
x = rng.normal(size=20)
print("   control random 0/1 matrix: max err =",
      float(np.max(np.abs((B @ x ** 4 - 2 * B @ x ** 3 + B @ x ** 2) - B @ (x ** 2 * (x - 1) ** 2)))))

# ---------------------------------------------------------------- claim 3(c) values
print("\n== claim 3(c): four values v = (0, 1/2, (1 +- sqrt(3/2))/2) ==")
s = sp.sqrt(sp.Rational(3, 2))
v = [sp.Integer(0), sp.Rational(1, 2), (1 + s) / 2, (1 - s) / 2]
for j in (1, 2, 3, 4):
    pj = sp.simplify(sum(vi ** j for vi in v))
    print(f"   j={j}: sum v^j = {pj},  2*sum v^j = {sp.nsimplify(2*pj)},  2*sum v^j - 3 = {sp.simplify(2*pj-3)}")
    out[f'c3c_p{j}'] = str(sp.simplify(sum(vi ** j for vi in v)))
print("   polynomial with these roots:", sp.expand(sp.prod([sp.Symbol('t') - vi for vi in v])))
print("   e =", [sp.simplify(sp.expand(sp.prod([sp.Symbol('t') - vi for vi in v])).coeff(sp.Symbol('t'), 4 - k) *
                            (-1) ** k) for k in range(1, 5)])

# ---------------------------------------------------------------- claim 4
print("\n== claim 4: Vandermonde uniqueness ==")
a, b, c = sp.symbols('a b c')
V = sp.Matrix([[a, b, c], [a ** 2, b ** 2, c ** 2], [a ** 3, b ** 3, c ** 3]])
print("   det =", sp.factor(V.det()))
out['c4_det'] = str(sp.factor(V.det()))

parts = [(6, 1, 1), (5, 2, 1), (4, 3, 1), (3, 3, 2), (4, 2, 2)]
print("   all partitions of 8 into exactly 3 positive parts:",
      sorted([p for p in parts]), "->", sorted(parts) == sorted(
          [t for t in itertools.product(range(1, 9), repeat=3)
           if sum(t) == 8 and t[0] <= t[1] <= t[2]]))

def solve_m(m):
    """all real solution triples (lam1,lam2,lam3) of sum m_i lam_i^j = 3, j=1..3"""
    import scipy.optimize as opt
    sols = []
    def F(y):
        l1, l2, l3 = y
        return [m[0] * l1 + m[1] * l2 + m[2] * l3 - 3,
                m[0] * l1 ** 2 + m[1] * l2 ** 2 + m[2] * l3 ** 2 - 3,
                m[0] * l1 ** 3 + m[1] * l2 ** 3 + m[2] * l3 ** 3 - 3]
    rng = np.random.default_rng(0)
    for _ in range(4000):
        y0 = rng.normal(0, 2, 3)
        try:
            r = opt.root(F, y0, method='hybr')
        except Exception:
            continue
        if r.success and np.max(np.abs(F(r.x))) < 1e-10:
            key = np.sort(np.round(r.x, 6))
            if not any(np.max(np.abs(key - kk)) < 1e-5 for kk in sols):
                sols.append(key)
    return sols

for m in parts:
    sols = solve_m(m)
    realdistinct = [s_ for s_ in sols if np.min(np.abs(np.diff(s_))) > 1e-6]
    print(f"   m={m}: {len(sols)} distinct real solution sets up to permutation; "
          f"with 3 distinct values: {len(realdistinct)}")
    for s_ in realdistinct:
        resid = [float(m[0] * s_[0] ** j + m[1] * s_[1] ** j + m[2] * s_[2] ** j - 3) for j in (1, 2, 3)]
        print("        values", np.round(s_, 6), " residuals j=1..3", ["%.1e" % abs(r) for r in resid])
        out[f'c4_m{m}'] = [list(map(float, s_))]
    if not realdistinct:
        print("        NO solution with three distinct real values")
        out[f'c4_m{m}'] = []

# ---------------------------------------------------------------- claim 5
print("\n== claim 5: r>=5 line-regular partitions force a 3-subset ==")
def comps(n, r):
    if r == 1:
        yield (n,)
        return
    for first in range(1, n - r + 2):
        for rest in comps(n - first, r - 1):
            yield (first,) + rest

bad = []
cnt = 0
for r in range(5, 9):
    for cm in comps(8, r):
        cnt += 1
        sums = {0}
        ok = False
        for part in cm:
            sums = sums | {s0 + part for s0 in sums}
            if 3 in sums:
                ok = True
                break
        if not ok:
            bad.append(cm)
print(f"   compositions of 8 with r>=5 parts: {cnt}; without a sub-multiset summing to 3: {len(bad)}")
print("   examples that do have one:", [c for c in list(comps(8, 5))[:4]])
out['c5_count'] = cnt
out['c5_bad'] = bad

# ---------------------------------------------------------------- claim 6
print("\n== claim 6: (2,2,2,2) quartic ==")
t = sp.Symbol('t')
p = [sp.Rational(3, 2)] * 4          # sum v_i^j = 3/2 for j=1..4
e = []
e1 = p[0]
e2 = (e1 * p[0] - p[1]) / 2
e3 = (e2 * p[0] - e1 * p[1] + p[2]) / 3
e4 = (e3 * p[0] - e2 * p[1] + e1 * p[2] - p[3]) / 4
print("   Newton: e1..e4 =", [e1, e2, e3, e4])
f = t ** 4 - e1 * t ** 3 + e2 * t ** 2 - e3 * t + e4
print("   f(t) =", sp.expand(f))
print("   discriminant =", sp.factor(sp.discriminant(sp.Poly(f, t))))
rr = sp.nroots(f)
print("   nroots:", [sp.nsimplify(r) for r in rr])
nr = np.roots([1, float(-e1), float(e2), float(-e3), float(e4)])
print("   numpy.roots:", np.round(np.sort_complex(nr), 6))
nreal = sum(1 for z in nr if abs(z.imag) < 1e-12)
print("   number of real roots:", nreal)
out['c6_e'] = [str(x) for x in (e1, e2, e3, e4)]
out['c6_roots'] = [[float(z.real), float(z.imag)] for z in nr]
out['c6_nreal'] = int(nreal)

print("\nJSON:", json.dumps(out))
with open('claims_symbolic.json', 'w') as fh:
    json.dump(out, fh, indent=1)
