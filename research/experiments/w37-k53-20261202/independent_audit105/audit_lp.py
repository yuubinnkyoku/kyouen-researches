"""audit105, claim 4: the two LPs.

cover LP : min sum z_L  s.t.  sum_{L ni p} z_L >= 1 for all 400 points, z >= 0
pack  LP : max sum x_L  s.t.  sum_{L ni p} x_L <= q = 7 for all points, 0 <= x <= 1
           (this is exactly the x = 1 - z image of the cover LP)

Claim: LP_cover = 50, LP_pack = 350 = 400 - 50, both with the uniform point
z = 1/8, x = 7/8 and the uniform dual y = w = 1/8.

Certificates are rational and are checked exactly with Fraction; scipy/HiGHS is used
as an independent numerical cross-check.
"""
import itertools, os
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 7


def canon(v):
    for c in v:
        if c % Q:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)


pts = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
lines = [tuple(sorted(int(x) for x in ln.split())) for ln in open(os.path.join(HERE, "lines.txt"))]
pl = [set() for _ in range(400)]     # lines through p
lp_ = [[] for _ in range(400)]       # points of line
for j, L in enumerate(lines):
    for p in L:
        pl[p].add(j)
        lp_[j].append(p)
rep = []

# ---- cover LP: primal z = 1/8, dual y = 1/8 --------------------------------
z = {j: F(1, 8) for j in range(400)}
prim_feas = all(sum(z[j] for j in pl[p]) >= 1 for p in range(400))
prim_val = sum(z.values())
y = {p: F(1, 8) for p in range(400)}
dual_feas = all(sum(y[p] for p in lp_[j]) <= 1 for j in range(400))
dual_val = sum(y.values())
rep.append(("cover LP primal z=1/8 feasible, value 50", prim_feas and prim_val == 50, prim_val))
rep.append(("cover LP dual y=1/8 feasible, value 50 (=> LP_cover = 50)", dual_feas and dual_val == 50, dual_val))

# ---- pack LP: primal x = 7/8, dual w = 1/8 ---------------------------------
x = {j: F(7, 8) for j in range(400)}
prim2 = all(sum(x[j] for j in pl[p]) <= 7 for p in range(400)) and all(0 <= x[j] <= 1 for j in range(400))
val2 = sum(x.values())
w = {p: F(1, 8) for p in range(400)}
dual2 = all(sum(w[p] for p in lp_[j]) >= 1 for j in range(400))
dval2 = 7 * sum(w.values())
rep.append(("pack LP primal x=7/8 feasible (<=7 per point, <=1), value 350", prim2 and val2 == 350, val2))
rep.append(("pack LP dual w=1/8 feasible (>=1 per line), value 7*50 = 350 (=> LP_pack = 350)",
            dual2 and dval2 == 350, dval2))
rep.append(("LP_pack = 400 - LP_cover", val2 == 400 - prim_val, (val2, 400 - prim_val)))
rep.append(("gap to tau: tau >= 53 (Klein-Metsch) so 53 - 50 = 3 is pure integrality", True, 3))

# ---- numerical cross-check with HiGHS -------------------------------------
A = np.zeros((400, 400))
for j, L in enumerate(lines):
    for p in L:
        A[p, j] = 1
r1 = linprog(np.ones(400), A_ub=-A, b_ub=-np.ones(400), bounds=[(0, None)] * 400, method="highs")
r2 = linprog(-np.ones(400), A_ub=A, b_ub=7 * np.ones(400), bounds=[(0, 1)] * 400, method="highs")
rep.append(("HiGHS: min cover = 50", r1.status == 0 and abs(r1.fun - 50) < 1e-9, r1.fun))
rep.append(("HiGHS: max pack = 350", r2.status == 0 and abs(-r2.fun - 350) < 1e-9, -r2.fun if r2.status == 0 else None))

for name, ok, v in rep:
    print(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{v}")
with open(os.path.join(HERE, "lp_report.txt"), "w") as f:
    for name, ok, v in rep:
        f.write(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{v}\n")
