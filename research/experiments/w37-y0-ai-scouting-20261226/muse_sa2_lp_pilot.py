"""Bounded SA2 (degree-2 Sherali-Adams / Shor LP) pilot for the fixed-Y0 problem.

Variables: x_i (300 free lines), X_ij for pairs of free lines co-occurring
in a point row (edges of the free-line intersection graph; 6000 pairs).
Constraints:
  point rows:              sum_{i in S_p} x_i = 2                  (400 eqs)
  row-product equations:   sum_{j in S_p, j!=i} X_ij - x_i = 0      (2400 eqs)
  McCormick:               X_ij <= x_i, X_ij <= x_j, X_ij >= x_i+x_j-1
Objective: zero (feasibility pilot). HiGHS through scipy.optimize.linprog.
Writes only scratch/opencode-muse-novel/sa2_lp_pilot.json.
Run: python -B scratch/opencode-muse-novel/sa2_lp_pilot.py --time-limit 120
"""
import argparse
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

ROOT = os.getcwd()
EXP = os.path.join(ROOT, "research", "experiments", "w37-3ovoid-satcl-20261205")
sys.path.insert(0, EXP)
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--time-limit", type=float, default=120.0)
ap.add_argument("--out", default="sa2_lp_pilot.json")
args = ap.parse_args()

fix = json.load(open(os.path.join(EXP, "output", "dual_q7_m2.json")))
Y = [int(x) for x in fix["solution"]]
geo = wplane.build(7)
n = geo["n"]
lines = geo["iso_lines"]
Yset = set(Y)
free = [i for i in range(400) if i not in Yset]
free_idx = {L: j for j, L in enumerate(free)}
point_free = [[] for _ in range(n)]
load = [0] * n
for L in Y:
    for p in lines[L]:
        load[p] += 1
assert set(load) == {2}
for j, L in enumerate(free):
    for p in lines[L]:
        point_free[p].append(j)
assert all(len(r) == 6 for r in point_free)

# Edges of G_F: unordered pairs of free lines that intersect (co-occur in a point row).
edge_list = []
edge_idx = {}
row_edges = []
for p, row in enumerate(point_free):
    es = []
    for a in range(6):
        for b in range(a + 1, 6):
            i, j = row[a], row[b]
            if i > j:
                i, j = j, i
            key = (i, j)
            if key not in edge_idx:
                edge_idx[key] = len(edge_list)
                edge_list.append(key)
            es.append(edge_idx[key])
    row_edges.append(es)
m = len(edge_list)
assert m == 6000, m
# every edge belongs to exactly one point row
edge_rows = {}
for p, es in enumerate(row_edges):
    for e in es:
        edge_rows[e] = edge_rows.get(e, 0) + 1
assert set(edge_rows.values()) == {1}
nvar = 300 + m

# equality matrix A_eq
eq_r, eq_c, eq_v = [], [], []
row_i = 0
for p, row in enumerate(point_free):
    for i in row:
        eq_r.append(row_i); eq_c.append(i); eq_v.append(1.0)
    row_i += 1
for p, row in enumerate(point_free):
    for i in row:
        eq_r.append(row_i); eq_c.append(i); eq_v.append(-1.0)
        for j in row:
            if j == i:
                continue
            key = (i, j) if i < j else (j, i)
            eq_r.append(row_i); eq_c.append(300 + edge_idx[key]); eq_v.append(1.0)
        row_i += 1
neq = row_i
A_eq = coo_matrix((eq_v, (eq_r, eq_c)), shape=(neq, nvar)).tocsr()
b_eq = np.zeros(neq)
b_eq[:400] = 2.0

# inequality matrix A_ub: X_e <= x_i; X_e <= x_j; x_i + x_j - X_e <= 1
ub_r, ub_c, ub_v = [], [], []
bub = []
row_i = 0
for e, (i, j) in enumerate(edge_list):
    xi = 300 + e
    ub_r += [row_i, row_i]; ub_c += [xi, i]; ub_v += [1.0, -1.0]; bub.append(0.0); row_i += 1
    ub_r += [row_i, row_i]; ub_c += [xi, j]; ub_v += [1.0, -1.0]; bub.append(0.0); row_i += 1
    ub_r += [row_i, row_i, row_i]; ub_c += [i, j, xi]; ub_v += [1.0, 1.0, -1.0]; bub.append(1.0); row_i += 1
A_ub = coo_matrix((ub_v, (ub_r, ub_c)), shape=(row_i, nvar)).tocsr()
b_ub = np.array(bub)
bounds = [(0.0, 1.0)] * nvar
c = np.zeros(nvar)

print(f"SA2-LP: nvar={nvar} (300 x + {m} X), eq={neq}, ub={row_i}, nnz={A_eq.nnz + A_ub.nnz}", flush=True)
t0 = time.time()
res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds,
              method="highs", options={"time_limit": args.time_limit, "presolve": True})
wall = time.time() - t0
print("status", res.status, res.message, "wall_s", round(wall, 3), flush=True)
rec = {
    "formulation": "SA2-LP (level-2 Sherali-Adams / Shor LP): x_i for 300 free lines, X_ij for the 6000 co-occurring pairs (edges of free-line intersection graph). 400 row-sum eqs, 2400 row-product eqs, 18000 McCormick inequalities.",
    "nvar": nvar, "m_pair_vars": m, "n_eq": int(neq), "n_ub": int(row_i),
    "nnz_Aeq": int(A_eq.nnz), "nnz_Aub": int(A_ub.nnz), "nnz_total": int(A_eq.nnz + A_ub.nnz),
    "objective": "zero (feasibility only)",
    "time_limit_s": args.time_limit, "solver": "scipy.optimize.linprog(method='highs', presolve=True)",
    "status": int(res.status), "message": str(res.message), "wall_s": round(wall, 3),
}
if res.x is not None:
    x = res.x[:300]
    X = res.x[300:]
    tol = 1e-7
    frac_x = np.abs(x - np.round(x)) > tol
    frac_X = np.abs(X - np.round(X)) > tol
    hist = {}
    for v in x:
        key = f"{v:.6f}"
        hist[key] = hist.get(key, 0) + 1
    rec.update({
        "feasible": True,
        "objective_value": float(res.fun),
        "x_min": float(x.min()), "x_max": float(x.max()), "x_sum": float(x.sum()),
        "x_fractional_count_tol1e-7": int(frac_x.sum()),
        "x_integral_count_tol1e-7": int((~frac_x).sum()),
        "x_rounded_histogram_top": dict(sorted(hist.items(), key=lambda kv: -kv[1])[:12]),
        "x_sample_first30": [round(float(v), 9) for v in x[:30]],
        "X_min": float(X.min()), "X_max": float(X.max()),
        "X_fractional_count_tol1e-7": int(frac_X.sum()),
        "X_mean": float(X.mean()),
        "max_eq_residual": float(np.abs(A_eq @ res.x - b_eq).max()),
        "max_ub_violation": float((A_ub @ res.x - b_ub).max()),
        "is_integral_solution": bool(not frac_x.any()),
    })
    # if integral, verify as actual 2-cover / 4-cover
    if not frac_x.any():
        xr = np.round(x).astype(int)
        Z = sorted(free[i] for i in range(300) if xr[i] == 1)
        full_load = [0] * n
        for L in Z:
            for p in lines[L]:
                full_load[p] += 1
        union_load = [0] * n
        for L in Z + Y:
            for p in lines[L]:
                union_load[p] += 1
        rec["integral_check"] = {"Z_size": len(Z), "disjoint_from_Y0": len(set(Z) & Yset) == 0,
                                 "Z_point_load_hist": {str(k): full_load.count(k) for k in set(full_load)},
                                 "Y0_union_Z_point_load_hist": {str(k): union_load.count(k) for k in set(union_load)}}
if res.status == 2:
    # try to preserve any dual/marginal certificate exposed by SciPy
    rec["infeasible_certificate"] = {}
    for attr in ["ineqlin", "eqlin", "lower", "upper"]:
        obj = getattr(res, attr, None)
        if obj is not None:
            rec["infeasible_certificate"][attr] = {
                "has_marginals": hasattr(obj, "marginals"),
                "marginals_sample": (list(map(float, obj.marginals[:10])) if hasattr(obj, "marginals") and obj.marginals is not None else None),
            }
    rec["x"] = None
else:
    rec["x"] = None

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), args.out)
json.dump(rec, open(out, "w"), indent=1)
print("feasible:", rec.get("feasible"), "frac_x:", rec.get("x_fractional_count_tol1e-7"),
      "x range:", rec.get("x_min"), rec.get("x_max"), "X range:", rec.get("X_min"), rec.get("X_max"),
      "X_mean:", rec.get("X_mean"), "max residual:", rec.get("max_eq_residual"),
      "max ub viol:", rec.get("max_ub_violation"))
