"""Step 6 (bonus): attempt an exact alpha(H') by 0/1 ILP, with a time limit.

The ILP is exact (all rows are valid): edge rows, per-(level,direction) clique rows
(size 6), per-level cap rows (<= 8).  With these rows the LP relaxation is already
<= 48.  If HiGHS finishes, the value is alpha(H') exactly; otherwise we report the
dual bound it reached.
"""
import sys
import json
import time
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import milp, LinearConstraint, Bounds
from lvl4lib import HGraph, direction_table, which_direction

tl = float(sys.argv[1]) if len(sys.argv) > 1 else 600.0
H = HGraph(7)
n = H.n
rows, cols, vals, rhs = [], [], [], []
r = 0
for i, m in enumerate(H.adj):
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
# clique rows: (level, direction) classes
cells = {}
for i, (t, u) in enumerate(H.vs):
    if u == (0, 0):
        continue
    cells.setdefault((t, which_direction(u, 7)), []).append(i)
for key, C in cells.items():
    for v in C:
        rows.append(r)
        cols.append(v)
        vals.append(1.0)
    rhs.append(1.0)
    r += 1
# level caps
lev = {}
for i, (t, u) in enumerate(H.vs):
    lev.setdefault(t, []).append(i)
for t, L in lev.items():
    for v in L:
        rows.append(r)
        cols.append(v)
        vals.append(1.0)
    rhs.append(8.0)
    r += 1
A = csr_matrix((vals, (rows, cols)), shape=(r, n))
print(f"ILP rows={r} cols={n}", flush=True)
t0 = time.time()
res = milp(c=-np.ones(n), constraints=[LinearConstraint(A, -np.inf, np.array(rhs))],
           integrality=np.ones(n), bounds=Bounds(0, 1),
           options={"time_limit": tl, "disp": True, "mip_rel_gap": 0.0})
dt = time.time() - t0
info = {"seconds": round(dt, 1), "status": int(res.status), "message": str(res.message),
        "n_rows": r, "n_cols": n}
if getattr(res, "mip_dual_bound", None) is not None:
    info["dual_bound"] = float(res.mip_dual_bound)
if res.x is not None:
    x = np.round(res.x).astype(int)
    ok = all(x[i] + x[j] <= 1 for i in range(n) for j in range(i + 1, n)
             if (H.adj[i] >> j) & 1)
    info["primal_value"] = int(x.sum())
    info["primal_independent"] = bool(ok)
    info["chosen_levels"] = {}
    for i in range(n):
        if x[i]:
            t = H.vs[i][0]
            info["chosen_levels"][str(t)] = info["chosen_levels"].get(str(t), 0) + 1
print(json.dumps(info, indent=1), flush=True)
with open(f"alpha_full_ilp_{int(tl)}s.json", "w") as f:
    json.dump(info, f, indent=1)
