"""Step 2b: for one level-set A, decide the cap question exactly and then compute f(A).

1. Feasibility ILP:   is there an independent set of size exactly cap = (q+1)|A| ?
   (valid:  the cap "<= q+1 points per level" is a proof, see SUMMARY)
   - feasible      -> f(A) = cap, PROVEN, and no optimiser run is needed.
2. otherwise run the maximisation with a time limit; report
   - primal value (valid lower bound, witness checked exactly), and
   - HiGHS dual bound (valid upper bound).

Usage: python step2b_f_one.py "1,2,3,4" <cap_time> <opt_time> <outfile>
"""
import sys
import json
import time
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import milp, LinearConstraint, Bounds
from lvl4lib import HGraph, direction_table, which_direction

A = tuple(int(x) for x in sys.argv[1].split(","))
cap_time = float(sys.argv[2])
opt_time = float(sys.argv[3])
outfile = sys.argv[4]

H = HGraph(7)
q = H.q
keep, sub_adj = H.sub(A)
n = len(keep)
cap = (q + 1) * len(A)

rows, cols, vals, rhs = [], [], [], []
r = 0
for i, m in enumerate(sub_adj):
    mm = m >> (i + 1)
    j = i + 1
    while mm:
        if mm & 1:
            rows += [r, r]
            cols += [i, j]
            vals += [1.0, 1.0]
            rhs.append(1.0)
            r += 1
        mm >>= 1
        j += 1
# clique rows per (level, direction)
cells = {}
for k, i in enumerate(keep):
    t, u = H.vs[i]
    if u == (0, 0):
        continue
    cells.setdefault((t, which_direction(u, q)), []).append(k)
for C in cells.values():
    for v in C:
        rows.append(r)
        cols.append(v)
        vals.append(1.0)
    rhs.append(1.0)
    r += 1
# per-level cap rows
lev = {}
for k, i in enumerate(keep):
    lev.setdefault(H.vs[i][0], []).append(k)
for t, L in lev.items():
    for v in L:
        rows.append(r)
        cols.append(v)
        vals.append(1.0)
    rhs.append(float(q + 1))
    r += 1
n_edge_rows = r
Amat = csr_matrix((vals, (rows, cols)), shape=(r, n))
out = {"A": list(A), "cap": cap, "n_vertices": n, "n_rows": r}

# ---------------- 1. cap feasibility ---------------------------------------
t0 = time.time()
allrow = csr_matrix((np.ones(n), (np.zeros(n), np.arange(n))), shape=(1, n))
from scipy.sparse import vstack
Amat2 = vstack([Amat, allrow]).tocsr()
rhs2 = np.array(rhs + [float(cap)])
ub2 = rhs2.copy()                 # edge rows <=1, cell rows <=1, level rows <=q+1
lb2 = -np.inf * np.ones(len(rhs2))
lb2[-1] = float(cap)              # sum x = cap
resf = milp(c=np.zeros(n), constraints=[LinearConstraint(Amat2, lb2, ub2)],
            integrality=np.ones(n), bounds=Bounds(0, 1),
            options={"time_limit": cap_time, "disp": False})
out["cap_check_seconds"] = round(time.time() - t0, 1)
out["cap_status"] = int(resf.status)
out["cap_message"] = str(resf.message)
if resf.x is not None and resf.status == 0:
    x = np.round(resf.x).astype(int)
    ok = all(x[i] + x[j] <= 1 for i in range(n) for j in range(i + 1, n)
             if (sub_adj[i] >> j) & 1)
    out["cap_feasible"] = bool(ok and x.sum() == cap)
    out["cap_witness_independent"] = bool(ok)
else:
    out["cap_feasible"] = False if resf.status == 2 else None   # 2 = infeasible
out["cap_f"] = cap if out.get("cap_feasible") else None
print(json.dumps(out, indent=1), flush=True)
if out.get("cap_feasible"):
    with open(outfile, "w") as f:
        json.dump(out, f, indent=1)
    sys.exit(0)

# ---------------- 2. exact optimisation (time limited) ---------------------
t0 = time.time()
reso = milp(c=-np.ones(n), constraints=[LinearConstraint(Amat, -np.inf, np.array(rhs))],
            integrality=np.ones(n), bounds=Bounds(0, 1),
            options={"time_limit": opt_time, "disp": False, "mip_rel_gap": 0.0})
out["opt_seconds"] = round(time.time() - t0, 1)
out["opt_status"] = int(reso.status)
out["opt_message"] = str(reso.message)
if getattr(reso, "mip_dual_bound", None) is not None:
    out["opt_dual_bound"] = float(reso.mip_dual_bound)
if reso.x is not None:
    x = np.round(reso.x).astype(int)
    ok = all(x[i] + x[j] <= 1 for i in range(n) for j in range(i + 1, n)
             if (sub_adj[i] >> j) & 1)
    out["opt_primal"] = int(x.sum())
    out["opt_primal_independent"] = bool(ok)
    per = {}
    for i in range(n):
        if x[i]:
            t = H.vs[keep[i]][0]
            per[str(t)] = per.get(str(t), 0) + 1
    out["opt_primal_per_level"] = per
out["f_exact"] = out.get("opt_primal") if reso.status == 0 else None
print(json.dumps(out, indent=1), flush=True)
with open(outfile, "w") as f:
    json.dump(out, f, indent=1)
