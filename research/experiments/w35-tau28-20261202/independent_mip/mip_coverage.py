"""Variant (e): max-coverage / min-uncovered-line formulation for K = 28.

The decision models (a)-(d) have a zero objective, so HiGHS gets no dual bound to prune with.
Here the same feasible region (which contains every 28-point blocking set) is turned into an
optimisation problem:

    min  sum_L s_L
    s.t. sum_{p in L} x_p + s_L >= 1      (s_L = 1 iff line L is missed)
         sum_p x_p = 28
         sum_{p in L} x_p <= 3            (spread cap, valid for blocking 28-sets)
         profile: sum_j z_{L,j} = 1, sum_j j z_{L,j} = sum_{p in L} x_p, sum_L z_{L,3} <= 6

Soundness of the conclusion "optimal value >= 1":  every 28-blocking set satisfies ALL
constraints (blocking => cap by the spread argument, blocking => t_3 <= 6 by the pair
identity), so the feasible region is a *relaxation* of the set of 28-blocking sets.  If even
this relaxation cannot cover all 156 lines, no 28-point blocking set exists.  Conversely a
value of 0 yields a 28-set covering every line, i.e. a witness (verified directly).
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

import mip28

HERE = Path(__file__).resolve().parent
NPT, NLN, LINES = mip28.NPT, mip28.NLN, mip28.LINES
K = 28
VERDICT = {0: "optimal", 1: "time limit", 2: "infeasible", 3: "unbounded", 4: "error"}


def build(profile=True):
    rows, cols, vals, lo, hi = [], [], [], [], []
    nrow = 0
    sbase = NPT                    # slack s_L
    zbase = NPT + NLN              # profile z_{L,j}
    nv = NPT + NLN + (3 * NLN if profile else 0)
    c = np.zeros(nv)
    c[sbase:sbase + NLN] = 1.0

    def add(entries, l, h):
        nonlocal nrow
        for j, v in entries:
            rows.append(nrow); cols.append(j); vals.append(v)
        lo.append(l); hi.append(h); nrow += 1

    for li, L in enumerate(LINES):
        # covering with slack:  sum_{p in L} x_p + s_L >= 1
        add([(p, 1.0) for p in L] + [(sbase + li, 1.0)], 1.0, np.inf)
    add([(p, 1.0) for p in range(NPT)], float(K), float(K))
    for L in LINES:
        add([(p, 1.0) for p in L], -np.inf, float(K - 25))
    if profile:
        for li in range(NLN):
            z1, z2, z3 = (zbase + 3 * li + j - 1 for j in (1, 2, 3))
            add([(z1, 1.0), (z2, 1.0), (z3, 1.0)], 1.0, 1.0)
            add([(z1, 1.0), (z2, 2.0), (z3, 3.0)] + [(p, -1.0) for p in LINES[li]], 0.0, 0.0)
        add([(zbase + 3 * li + 2, 1.0) for li in range(NLN)], -np.inf, 6.0)
    A = coo_matrix((vals, (rows, cols)), shape=(nrow, nv)).tocsr()
    return c, A, np.array(lo), np.array(hi), nv


def main():
    import sys
    tl = float(sys.argv[1]) if len(sys.argv) > 1 else 360.0
    c, A, lo, hi, nv = build(profile=True)
    log = open(HERE / "log_e.txt", "w", encoding="utf-8")
    print("variant e: max-coverage K=28, nvars=%d rows=%d tl=%.0f" % (nv, A.shape[0], tl), flush=True)
    t0 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lo, hi), integrality=np.ones(nv),
               bounds=Bounds(0.0, 1.0),
               options={"time_limit": tl, "mip_rel_gap": 0.0, "disp": True})
    secs = time.time() - t0
    out = {"name": "e", "K": K, "time_limit": tl,
           "blocks": ["cover+slack, min sum s", "card", "spread<=3", "profile t3<=6"],
           "nvars": int(nv), "nrows": int(A.shape[0]),
           "status": int(res.status), "message": str(res.message),
           "verdict": VERDICT.get(int(res.status)), "seconds": round(secs, 3),
           "fun": None if res.fun is None else float(res.fun),
           "mip_node_count": None if getattr(res, "mip_node_count", None) is None else int(res.mip_node_count),
           "mip_dual_bound": None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound),
           "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap)}
    if res.x is not None:
        pts = [int(i) for i in range(NPT) if res.x[i] > 0.5]
        out["point_set"] = pts
        out["verification"] = mip28.verify(pts, K)
        out["uncovered_lines_from_slack"] = int(sum(1 for li in range(NLN) if res.x[NPT + li] > 0.5))
    print(json.dumps({k: v for k, v in out.items() if k != "point_set"}, indent=1), flush=True)
    (HERE / "mip_e.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("wrote mip_e.json", flush=True)


if __name__ == "__main__":
    main()
