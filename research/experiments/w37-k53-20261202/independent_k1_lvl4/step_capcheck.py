"""Standalone cap-feasibility check: is there an independent set of size (q+1)|A|?

This is the KEY QUESTION for |A| = 4: alpha <= (q+1)|A| = 32 always (at most one point in
each (level,direction) cell), and the cap is attained iff the product CSP

     c_t(d) * c_s(d') != (s-t)/w(e_d,e_d')    (t != s, d != d',  c in F_q^*)

has a solution.  Here the question is decided by a 0/1 ILP with sum(x) = cap added to the
edge rows, the cell (clique) rows and the level cap rows.

Usage: python step_capcheck.py "1,2,3,4" [time_limit]
"""
import sys
import json
import time
import numpy as np
from scipy.sparse import csr_matrix, vstack
from scipy.optimize import milp, LinearConstraint, Bounds
from lvl4lib import HGraph, which_direction

H = HGraph(7)
q = H.q
results = {}
todo = sys.argv[1:] or ["1,2,3,4", "1,2,3,5", "1,2,5,6", "1,2,3,4,5"]
tl = 240.0
for spec in todo:
    A = tuple(int(x) for x in spec.split(","))
    keep, sub = H.sub(A)
    n = len(keep)
    cap = (q + 1) * len(A)
    rows, cols, vals, rhs = [], [], [], []
    r = 0
    for i, m in enumerate(sub):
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
    Amat = csr_matrix((vals, (rows, cols)), shape=(r, n))
    allrow = csr_matrix((np.ones(n), (np.zeros(n), np.arange(n))), shape=(1, n))
    A2 = vstack([Amat, allrow]).tocsr()
    ub = np.array(rhs + [float(cap)])
    lb = -np.inf * np.ones(len(ub))
    lb[-1] = float(cap)
    t0 = time.time()
    res = milp(c=np.zeros(n), constraints=[LinearConstraint(A2, lb, ub)],
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"time_limit": tl, "disp": False})
    dt = time.time() - t0
    rec = {"A": list(A), "cap": cap, "n_vertices": n, "seconds": round(dt, 1),
           "status": int(res.status), "message": str(res.message)}
    if res.status == 0 and res.x is not None:
        x = np.round(res.x).astype(int)
        bad = [(i, j) for i in range(n) for j in range(i + 1, n)
               if (sub[i] >> j) & 1 and x[i] + x[j] > 1]
        rec["cap_attained"] = bool(len(bad) == 0 and x.sum() == cap)
        rec["n_violated_edge_rows"] = len(bad)
        rec["size"] = int(x.sum())
    elif res.status == 2:
        rec["cap_attained"] = False
        rec["proof"] = "ILP proved infeasible (HiGHS status 2)"
    else:
        rec["cap_attained"] = None
    results[spec] = rec
    print(json.dumps(rec), flush=True)

with open("cap_checks.json", "w") as f:
    json.dump(results, f, indent=1)
