"""Supplementary heuristic hunt for the q=7 cases the 60 s census left at
"limit": minimise the total violation instead of asking for pure feasibility.

      min  sum_L (s+_L + s-_L)
      s.t. M z - s+ + s- = m*1,  z in {0,1}^n,  s+-, s- >= 0
           sum(z) = m(q^2+1)            (implied by the system, kept for help)

Optimum 0 <=> a genuine solution exists, and any z with zero violation is
re-verified from the raw incidence matrix.  A positive optimum is only a
statement about the search, not a proof of infeasibility.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import hstack, csr_matrix, identity

from w37lib import W3, verify_line_side, verify_point_side

OUT = Path(__file__).resolve().parent.parent / "outputs"
STATUS = {0: "optimal", 1: "limit", 2: "infeasible", 3: "unbounded", 4: "other"}


def run_case(q: int, side: str, m: int, time_limit: float = 300.0) -> dict:
    G = W3(q)
    A = G.A
    M = A if side == "point" else A.T
    nrow, n = M.shape
    w = m * (q * q + 1)
    # variables: z (n), sp (nrow), sm (nrow)
    N = n + 2 * nrow
    c = np.concatenate([np.zeros(n), np.ones(2 * nrow)])
    integrality = np.concatenate([np.ones(n), np.zeros(2 * nrow)])
    lb = np.concatenate([np.zeros(n), np.zeros(2 * nrow)])
    ub = np.concatenate([np.ones(n), np.full(2 * nrow, np.inf)])
    # M z - sp + sm = m*1
    top = hstack([csr_matrix(M), -identity(nrow), identity(nrow)]).tocsr()
    # sum z = w
    bot = csr_matrix(np.concatenate([np.ones(n), np.zeros(2 * nrow)])[None, :])
    from scipy.sparse import vstack
    Aall = vstack([top, bot]).tocsr()
    cons_lb = np.concatenate([np.full(nrow, float(m)), [float(w)]])
    cons_ub = cons_lb.copy()
    t0 = time.perf_counter()
    res = milp(c=c, integrality=integrality, bounds=Bounds(lb, ub),
               constraints=LinearConstraint(Aall, cons_lb, cons_ub),
               options={"time_limit": time_limit, "presolve": True,
                        "disp": False, "mip_rel_gap": 0.0})
    secs = time.perf_counter() - t0
    st = int(res.status)
    out = {"q": q, "side": side, "m": m, "status": STATUS.get(st, st),
           "status_code": st, "seconds": round(secs, 2),
           "objective_total_violation": None if res.fun is None else float(res.fun),
           "mip_node_count": int(getattr(res, "mip_node_count", 0) or 0),
           "has_solution": res.x is not None}
    if res.x is not None:
        z = np.rint(np.asarray(res.x)[:n]).astype(np.int64)
        ver = (verify_point_side(A, z, m, q) if side == "point"
               else verify_line_side(A, z, m, q))
        out["verification"] = ver
        out["solution_support"] = [int(i) for i in np.nonzero(z)[0]]
        out["zero_violation"] = bool(ver["valid"])
    return out


def main() -> dict:
    doc = {"experiment": "w37-lineside-independent-20261205",
           "step": "7-minviolation-hunt",
           "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "note": "supplementary; not the mandated census",
           "runs": []}
    todo = [(7, "point", 2), (7, "point", 3), (7, "line", 2), (7, "line", 3)]
    for q, side, m in todo:
        r = run_case(q, side, m)
        doc["runs"].append(r)
        print(f"q={q} {side:5s} m={m}: {r['status']:8s} {r['seconds']:7.2f}s "
              f"viol={r['objective_total_violation']} "
              f"zero_violation={r.get('zero_violation')}", flush=True)
    with open(OUT / "minviolation_hunt.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "minviolation_hunt.json")
    return doc


if __name__ == "__main__":
    main()
