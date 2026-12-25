"""Bounded CROSS-ROW SA2-LP pilot suggested by Muse's second-round critique.

Variables: x_i (300 free lines), X_ij for ALL 300*299/2 = 44850 pairs i<j
(including pairs of free lines that never co-occur in a point row).
Constraints:
  (R) row sums: for every point p, sum_{j in S_p} x_j = 2             (400 eqs)
  (C) cross-row product equations: for every p and every k in 0..299,
        sum_{j in S_p} X_{jk} - 2 x_k = 0, with convention X_{kk}=x_k
      (400*300 = 120000 eqs; 2400 have k in S_p and reduce to row-local
       product equations, 117600 couple different point rows)
  (M) McCormick for every pair i<j: X_ij<=x_i, X_ij<=x_j,
      x_i+x_j-X_ij<=1                                    (3*44850 = 134550)
Zero objective feasibility; HiGHS via scipy.optimize.linprog.
Writes only scratch/opencode-muse-novel/sa2_crossrow_lp_pilot.json.
Run: python -B scratch/opencode-muse-novel/sa2_crossrow_lp_pilot.py --time-limit 90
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
ap.add_argument("--time-limit", type=float, default=90.0)
ap.add_argument("--out", default="sa2_crossrow_lp_pilot.json")
args = ap.parse_args()

fix = json.load(open(os.path.join(EXP, "output", "dual_q7_m2.json")))
Y = [int(x) for x in fix["solution"]]
geo = wplane.build(7)
n = geo["n"]
lines = geo["iso_lines"]
Yset = set(Y)
free = [i for i in range(400) if i not in Yset]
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

N = 300
NP = N * (N - 1) // 2
OFF = 300

def pidx(i, j):
    if i > j:
        i, j = j, i
    assert i < j
    return OFF + i * (2 * N - i - 1) // 2 + (j - i - 1)

nvar = OFF + NP
assert nvar == 45150

# Equality rows: first 400 row sums, then 120000 cross-row product rows.
n_eq = 400 + n * N
er = np.empty(400 * 6 + 2400 * 6 + 117600 * 7, dtype=np.int32)
ec = np.empty(er.size, dtype=np.int32)
ev = np.empty(er.size, dtype=np.float64)
pos = 0
# row sums
for p, row in enumerate(point_free):
    for i in row:
        er[pos] = p; ec[pos] = i; ev[pos] = 1.0; pos += 1
assert pos == 2400
ri = 400
for p, row in enumerate(point_free):
    rowset = set(row)
    for k in range(N):
        if k in rowset:
            # sum_{j in row, j!=k} X_kj = x_k
            er[pos] = ri; ec[pos] = k; ev[pos] = -1.0; pos += 1
            for j in row:
                if j != k:
                    er[pos] = ri; ec[pos] = pidx(j, k); ev[pos] = 1.0; pos += 1
        else:
            # sum_{j in row} X_kj - 2 x_k = 0
            er[pos] = ri; ec[pos] = k; ev[pos] = -2.0; pos += 1
            for j in row:
                er[pos] = ri; ec[pos] = pidx(j, k); ev[pos] = 1.0; pos += 1
        ri += 1
assert ri == n_eq and pos == er.size, (ri, n_eq, pos, er.size)
A_eq = coo_matrix((ev, (er, ec)), shape=(n_eq, nvar)).tocsr()
del er, ec, ev
b_eq = np.zeros(n_eq)
b_eq[:400] = 2.0
print(f"A_eq built: {A_eq.shape}, nnz={A_eq.nnz}", flush=True)

# McCormick inequalities for all 44850 pairs.
n_ub = 3 * NP
ur = np.empty(4 * NP + 3 * NP, dtype=np.int32)  # 4*NP entries for two upper bounds + 3*NP for McCormick lower
uc = np.empty(4 * NP + 3 * NP, dtype=np.int32)
uv = np.empty(4 * NP + 3 * NP, dtype=np.float64)
bub = np.zeros(n_ub)
pos = 0
ur_ = []
rowi = 0
for i in range(N):
    base = i * (2 * N - i - 1) // 2 + OFF
    for j in range(i + 1, N):
        xi = base + (j - i - 1)
        # X <= x_i
        ur[pos] = rowi; uc[pos] = xi; uv[pos] = 1.0; pos += 1
        ur[pos] = rowi; uc[pos] = i; uv[pos] = -1.0; pos += 1
        rowi += 1
        # X <= x_j
        ur[pos] = rowi; uc[pos] = xi; uv[pos] = 1.0; pos += 1
        ur[pos] = rowi; uc[pos] = j; uv[pos] = -1.0; pos += 1
        rowi += 1
        # x_i + x_j - X <= 1
        ur[pos] = rowi; uc[pos] = i; uv[pos] = 1.0; pos += 1
        ur[pos] = rowi; uc[pos] = j; uv[pos] = 1.0; pos += 1
        ur[pos] = rowi; uc[pos] = xi; uv[pos] = -1.0; pos += 1
        bub[rowi] = 1.0
        rowi += 1
assert rowi == n_ub and pos == 4 * NP + 3 * NP, (rowi, pos)
A_ub = coo_matrix((uv[:pos], (ur[:pos], uc[:pos])), shape=(n_ub, nvar)).tocsr()
del ur, uc, uv
bounds = [(0.0, 1.0)] * nvar
c = np.zeros(nvar)
print(f"SA2 cross-row LP: nvar={nvar} (300 x + {NP} X), eq={n_eq}, ub={n_ub}, nnz={A_eq.nnz + A_ub.nnz}", flush=True)
t0 = time.time()
res = linprog(c, A_ub=A_ub, b_ub=bub, A_eq=A_eq, b_eq=b_eq, bounds=bounds,
              method="highs", options={"time_limit": args.time_limit, "presolve": True})
wall = time.time() - t0
print("status", res.status, res.message, "wall_s", round(wall, 3), flush=True)
rec = {
    "formulation": "Cross-row SA2-LP: x_i (300) and X_ij for all 44850 pairs; 400 row sums; 400*300 cross-row product equations sum_{j in S_p} X_jk = 2 x_k (X_kk=x_k); 134550 McCormick inequalities for all pairs.",
    "nvar": nvar, "n_x": 300, "n_pair_vars": NP, "n_eq": n_eq, "n_ub": n_ub,
    "nnz_Aeq": int(A_eq.nnz), "nnz_Aub": int(A_ub.nnz), "nnz_total": int(A_eq.nnz + A_ub.nnz),
    "objective": "zero (feasibility only)", "time_limit_s": args.time_limit,
    "solver": "scipy.optimize.linprog(method='highs', presolve=True)",
    "status": int(res.status), "message": str(res.message), "wall_s": round(wall, 3),
}
if res.x is not None:
    x = res.x[:300]; Xall = res.x[OFF:]
    tol = 1e-7
    frac_x = np.abs(x - np.round(x)) > tol
    frac_X = np.abs(Xall - np.round(Xall)) > tol
    # reconstruct edge/nonedge stats
    edge_mask = np.zeros(NP, dtype=bool)
    # edges are pairs appearing in any point row
    for row in point_free:
        for a in range(6):
            for b in range(a + 1, 6):
                i, j = row[a], row[b]
                if i > j: i, j = j, i
                edge_mask[i * (2 * N - i - 1) // 2 + (j - i - 1)] = True
    assert int(edge_mask.sum()) == 6000
    rec.update({
        "feasible_solution_returned": True,
        "objective_value": float(res.fun),
        "x_min": float(x.min()), "x_max": float(x.max()), "x_sum": float(x.sum()),
        "x_fractional_count": int(frac_x.sum()), "x_integral_count": int((~frac_x).sum()),
        "x_sample_first20": [round(float(v), 8) for v in x[:20]],
        "X_edge_min": float(Xall[edge_mask].min()), "X_edge_max": float(Xall[edge_mask].max()),
        "X_edge_mean": float(Xall[edge_mask].mean()),
        "X_nondedge_min": float(Xall[~edge_mask].min()), "X_nondedge_max": float(Xall[~edge_mask].max()),
        "X_nondedge_mean": float(Xall[~edge_mask].mean()),
        "X_fractional_count": int(frac_X.sum()),
        "max_eq_residual": float(np.abs(A_eq @ res.x - b_eq).max()),
        "max_ub_violation": float((A_ub @ res.x - bub).max()),
        "is_integral_solution": bool(not frac_x.any()),
    })
if res.status == 2:
    rec["infeasible"] = True
    rec["certificate_objects"] = {}
    for attr in ["ineqlin", "eqlin", "lower", "upper"]:
        obj = getattr(res, attr, None)
        if obj is not None:
            rec["certificate_objects"][attr] = {"has_marginals": hasattr(obj, "marginals"),
                                                "marginals_not_none": getattr(obj, "marginals", None) is not None}
else:
    rec["infeasible"] = False
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), args.out)
json.dump(rec, open(out, "w"), indent=1)
for k in ["status","message","wall_s","feasible_solution_returned","x_min","x_max","x_sum","x_fractional_count","X_edge_mean","X_nondedge_mean","X_fractional_count","max_eq_residual","max_ub_violation","is_integral_solution"]:
    if k in rec: print(k, "=", rec[k])
