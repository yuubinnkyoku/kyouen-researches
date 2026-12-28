"""Exact MILP for K_10 = max safe set on 10x10 (q=4).

Formulation: binary x_p for each grid point; for every line with >=4 grid
points and every circle with >=4 grid points: sum of x over the support <= 3.
This is exactly equivalent to safety (a bad 4-set is 4-on-line or 4-on-circle;
supports dominate all 4-subset constraints). Maximize sum x.

Writes results to output/milp_k10_result.json in addition to stdout.
"""
import json, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

sup = json.load(open("/home/user/work/kyouen-fast/output/supports.json"))
lines = sup["lines4"]
circles = [c[1] for c in sup["circles4"]]
supports = lines + circles
n = 100
rows, cols, vals = [], [], []
for ri, s in enumerate(supports):
    for p in s:
        rows.append(ri); cols.append(p); vals.append(1.0)
A = csr_matrix((vals, (rows, cols)), shape=(len(supports), n))
ub = np.full(len(supports), 3.0)
c = -np.ones(n)
cons = LinearConstraint(A, -np.inf, ub)

t0 = time.time()
from scipy.optimize import linprog
lp = linprog(c, A_ub=A, b_ub=ub, bounds=[(0, 1)] * n, method="highs")
print(f"LP relaxation: status={lp.status} opt={-lp.fun:.6f} time={time.time()-t0:.1f}s", flush=True)

tl = float(sys.argv[1]) if len(sys.argv) > 1 else 2400.0
t0 = time.time()
res = milp(c=c, constraints=cons, integrality=np.ones(n),
           bounds=Bounds(0, 1), options={"time_limit": tl, "mip_rel_gap": 0.0, "presolve": True})
elapsed = time.time() - t0
print(f"MILP: status={res.status} message={res.message}", flush=True)
print(f"time={elapsed:.1f}s", flush=True)
out = {"time_limit": tl, "elapsed": elapsed, "status": res.status, "message": res.message}
if res.fun is not None:
    out["incumbent"] = -res.fun
    print("objective (incumbent safe size):", -res.fun, flush=True)
if res.mip_dual_bound is not None:
    out["dual_bound"] = -res.mip_dual_bound
    print("dual bound (upper bound on K_10):", -res.mip_dual_bound, flush=True)
if res.x is not None:
    sol = [i for i in range(n) if res.x[i] > 0.5]
    out["incumbent_points"] = sorted(p % 10 + 10 * (p // 10) for p in sol)
    print("incumbent size:", len(sol), flush=True)
    print("incumbent points (x+10y):", out["incumbent_points"], flush=True)
with open("/home/user/work/kyouen-fast/output/milp_k10_result.json", "w") as f:
    json.dump(out, f, indent=1)
