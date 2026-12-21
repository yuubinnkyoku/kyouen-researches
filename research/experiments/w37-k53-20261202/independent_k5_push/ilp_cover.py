"""ILP route: minimum 3-fold blocking set of W(3,7) (HiGHS via scipy).

    min  sum_p y_p    s.t.  sum_{p in L} y_p >= 3  for all 400 lines,  y binary

Any feasible y gives a 5-safe set S = complement of supp(y) (|S| = 400 - |supp y|),
because every line then has |S cap L| = 8 - (>=3) <= 5.  Optimum 150 <=> 3-ovoid.
Also solved: max sum x s.t. sum_{p in L} x_p <= 5 (packing dual, same optimum).
"""
import json
import sys
import time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

import k5core as K


def solve(mode="cover", time_limit=600.0, extra_eq=None, seed=0):
    L, INC = K.load_board()
    A = np.zeros((400, 400), dtype=float)
    for lid in range(400):
        A[lid, L[lid]] = 1.0
    if mode == "cover":
        c = np.ones(400)
        cons = [LinearConstraint(A, lb=np.full(400, 3.0), ub=np.full(400, np.inf))]
        if extra_eq is not None:
            cons.append(LinearConstraint(np.ones((1, 400)), lb=[extra_eq], ub=[extra_eq]))
        integrality = np.ones(400)
        bnds = Bounds(0, 1)
    else:
        c = -np.ones(400)
        cons = [LinearConstraint(A, lb=np.full(400, -np.inf), ub=np.full(400, 5.0))]
        if extra_eq is not None:
            cons.append(LinearConstraint(np.ones((1, 400)), lb=[extra_eq], ub=[extra_eq]))
        integrality = np.ones(400)
        bnds = Bounds(0, 1)
    t0 = time.time()
    res = milp(c, constraints=cons, integrality=integrality, bounds=bnds,
               options=dict(time_limit=time_limit, mip_rel_gap=0.0, disp=True,
                            presolve=True, mip_heuristic_effort=0.2))
    dt = time.time() - t0
    out = dict(mode=mode, status=str(res.status), message=str(res.message),
               fun=(None if res.fun is None else float(res.fun)),
               mip_gap=(None if getattr(res, "mip_gap", None) is None else float(res.mip_gap)),
               mip_dual_bound=(None if getattr(res, "mip_dual_bound", None) is None
                               else float(res.mip_dual_bound)),
               elapsed=dt)
    if res.x is not None:
        pts = [int(i) for i in np.flatnonzero(res.x > 0.5)]
        ccounts = K.counts(pts, INC)
        out["size"] = len(pts)
        if mode == "cover":
            out["min_line"] = int(ccounts.min())
            out["excess"] = int(np.maximum(ccounts - 3, 0).sum())
            out["deficit"] = int(np.maximum(3 - ccounts, 0).sum())
            out["points"] = sorted(pts)
        else:
            out["max_line"] = int(ccounts.max())
            out["points"] = sorted(pts)
    print(json.dumps(out, indent=1)[:4000], flush=True)
    return out


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "cover"
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 600.0
    eq = int(sys.argv[3]) if len(sys.argv) > 3 else None
    out = solve(mode, tl, eq)
    fn = f"ilp_{mode}_{int(tl)}" + ("" if eq is None else f"_eq{eq}") + ".json"
    with open(fn, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote", fn, flush=True)
