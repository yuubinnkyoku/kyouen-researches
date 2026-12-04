"""Supplementary runs (NOT part of the mandated 60 s zero-objective census).

Motivation: at q=7 HiGHS spends the whole 60 s in the root node and returns
"limit" with no incumbent for most m.  The feasible set of the system
        A x = m*1,  x in {0,1}^points
is unchanged if we add the *implied* equation  sum(x) = m(q^2+1)
(flag counting: m * #lines = |S| * (q+1)).  Adding it is a legitimate
reformulation (it can only help the LP relaxation / heuristics, and cannot add
or remove solutions), so any solution found is still a genuine m-ovoid.

The same is done for the line side (sum(y) = m(q^2+1)).

Each returned solution is verified from the raw incidence matrix.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from w37lib import W3, verify_line_side, verify_point_side

OUT = Path(__file__).resolve().parent.parent / "outputs"
STATUS = {0: "optimal", 1: "limit", 2: "infeasible", 3: "unbounded", 4: "other"}


def solve_with_weight(M: np.ndarray, m: int, weight: int, time_limit: float):
    n = M.shape[1]
    A = np.vstack([M, np.ones((1, n))])
    lb = np.concatenate([np.full(M.shape[0], float(m)), [float(weight)]])
    ub = lb.copy()
    t0 = time.perf_counter()
    res = milp(c=np.zeros(n), integrality=np.ones(n),
               bounds=Bounds(np.zeros(n), np.ones(n)),
               constraints=LinearConstraint(A, lb, ub),
               options={"time_limit": time_limit, "presolve": True,
                        "disp": False, "mip_rel_gap": 0.0})
    return res, time.perf_counter() - t0


def main() -> dict:
    doc = {"experiment": "w37-lineside-independent-20261205",
           "step": "5-supplementary-milp-with-implied-weight-equation",
           "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "time_limit_seconds": 60.0,
           "runs": []}
    for q in (5, 7):
        G = W3(q)
        A = G.A
        for side in ("point", "line"):
            M = A if side == "point" else A.T
            for m in range(1, q + 1):
                w = m * (q * q + 1)
                res, secs = solve_with_weight(M, m, w, 60.0)
                st = int(res.status)
                rec = {"q": q, "side": side, "m": m, "status": STATUS.get(st, st),
                       "status_code": st, "seconds": round(secs, 2),
                       "mip_node_count": int(getattr(res, "mip_node_count", 0) or 0),
                       "has_solution": res.x is not None}
                if res.x is not None:
                    z = np.rint(np.asarray(res.x)).astype(np.int64)
                    ver = (verify_point_side(A, z, m, q) if side == "point"
                           else verify_line_side(A, z, m, q))
                    rec["verification"] = ver
                    rec["solution_support"] = [int(i) for i in np.nonzero(z)[0]]
                doc["runs"].append(rec)
                print(f"q={q} {side:5s} m={m}: {rec['status']:10s} "
                      f"{rec['seconds']:6.2f}s nodes={rec['mip_node_count']:>7d} "
                      f"weight={(rec.get('verification') or {}).get('weight')} "
                      f"valid={(rec.get('verification') or {}).get('valid')}",
                      flush=True)
    with open(OUT / "supplementary_milp.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "supplementary_milp.json")
    return doc


if __name__ == "__main__":
    main()
