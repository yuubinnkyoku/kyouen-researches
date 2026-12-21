"""ILP for the blocking-set / line-free decision, generic in q (GQ(q,q) = W(3,q)).

cover form: min sum z  s.t.  sum_{p in L} z_p >= 1  (all lines L), z in {0,1}^P
            => tau(W(3,q));  max|D| = #points - tau.
dec form  : same constraints plus sum z <= k, objective 0 (pure feasibility).
pack form : max sum x s.t. sum_{p in L} x_p <= 7, x in {0,1}^P.

Usage: python ilp.py --q 7 --mode cover|dec|pack --k 54 --time 600 --out f.json [--fixpoint P0]
Always run through a watchdog: milp's time_limit is not always honoured.
"""
import argparse
import json
import os
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

import board as B


def board_for_q(q):
    global Q
    B.Q = q
    B.N = q + 1
    return B.build()


def incidence(lines, npts):
    A = lil_matrix((len(lines), npts))
    for i, L in enumerate(lines):
        for p in L:
            A[i, p] = 1
    return A.tocsr()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--mode", default="cover")
    ap.add_argument("--k", type=int, default=54)
    ap.add_argument("--time", type=float, default=600)
    ap.add_argument("--out", required=True)
    ap.add_argument("--fixpoint", type=int, default=-1)
    ap.add_argument("--gap", type=float, default=0.0)
    a = ap.parse_args()

    pts, lines = board_for_q(a.q)
    n = len(pts)
    A = incidence(lines, n)
    rows, cols = A.shape

    lb = np.ones(rows)
    ub = np.full(rows, np.inf)
    cons = [LinearConstraint(A, lb, ub)]
    nvar = n
    lbv = np.zeros(nvar)
    ubv = np.ones(nvar)

    if a.mode in ("cover", "dec"):
        c = np.ones(nvar) if a.mode == "cover" else np.zeros(nvar)
        if a.mode == "dec":
            extra = np.ones((1, nvar))
            cons.append(LinearConstraint(extra, -np.inf, a.k))
    elif a.mode == "pack":
        cap = a.q  # at most q of the q+1 points of a line
        cons = [LinearConstraint(A, -np.inf, np.full(rows, cap))]
        c = -np.ones(nvar)
    else:
        raise SystemExit("bad mode")

    if a.fixpoint >= 0:
        # Sp(4,q) is transitive on points: WLOG the fixed point is in the blocking
        # set (cover/dec).  Valid symmetry break.
        lbv[a.fixpoint] = 1.0 if a.mode in ("cover", "dec") else 0.0
        ubv[a.fixpoint] = 1.0 if a.mode in ("cover", "dec") else 0.0

    t0 = time.time()
    res = milp(c=c, constraints=cons, integrality=np.ones(nvar),
               bounds=Bounds(lbv, ubv),
               options={"time_limit": a.time, "mip_rel_gap": a.gap,
                        "presolve": True, "disp": False})
    wall = time.time() - t0
    out = {"q": a.q, "mode": a.mode, "k": a.k, "n_points": n, "n_lines": rows,
           "time_limit": a.time, "wall": round(wall, 1),
           "status": int(res.status), "message": str(res.message),
           "fun": None if res.fun is None else float(res.fun),
           "dual_bound": None if getattr(res, "mip_dual_bound", None) is None
           else float(res.mip_dual_bound),
           "mip_gap": None if getattr(res, "mip_gap", None) is None
           else float(res.mip_gap),
           "n_nodes": None if getattr(res, "mip_node_count", None) is None
           else int(res.mip_node_count),
           "fixpoint": a.fixpoint}
    if res.x is not None:
        sel = [int(i) for i in np.nonzero(res.x > 0.5)[0]]
        out["set_size"] = len(sel)
        out["set"] = sel
        out["all_integral"] = bool(np.all(np.abs(res.x - np.round(res.x)) < 1e-6))
    if a.mode in ("cover", "dec") and out.get("set") is not None:
        S = set(out["set"])
        out["blocks"] = all(len(S & set(L)) >= 1 for L in lines)
        if a.mode == "cover":
            out["max_line_free"] = n - out["set_size"]
    if a.mode == "pack" and out.get("set") is not None:
        out["max_line_count"] = max(len(set(out["set"]) & set(L)) for L in lines)
    print(json.dumps({k: v for k, v in out.items() if k != "set"}))
    with open(a.out, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main()
