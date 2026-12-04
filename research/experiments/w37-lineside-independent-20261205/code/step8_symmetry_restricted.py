"""Supplementary, symmetry-restricted search for the q=7 cases (sound for
positives, inconclusive for negatives).

Sp(4,q) acts transitively on the points of W(3,q) (it is transitive on nonzero
vectors) and on the lines (transitive on points plus transitive on the q+1 lines
through a point).  Hence, if any m-ovoid / m-cover exists, one exists that
contains a prescribed point p0 (resp. prescribed line L0): the extra equation
x[p0] = 1 is a WLOG restriction for *feasibility*.

For m >= 2 we additionally force a second object (a point on a fixed line
through p0, resp. a line meeting L0).  That one is only a heuristic restriction:
it can only remove solutions, never create them, so every solution returned is a
genuine m-ovoid / m-cover, while a negative answer proves nothing.

The implied weight equation sum(z) = m(q^2+1) is added as well (it follows from
flag counting, so it does not change the feasible set).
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


def solve(M, m, weight, fixed, time_limit=60.0):
    n = M.shape[1]
    rows = [M, np.ones((1, n)), np.eye(n)[list(fixed)]]
    A = np.vstack(rows)
    lb = np.concatenate([np.full(M.shape[0], float(m)), [float(weight)],
                         np.ones(len(fixed))])
    ub = lb.copy()
    t0 = time.perf_counter()
    res = milp(c=np.zeros(n), integrality=np.ones(n),
               bounds=Bounds(np.zeros(n), np.ones(n)),
               constraints=LinearConstraint(A, lb, ub),
               options={"time_limit": time_limit, "presolve": True,
                        "disp": False, "mip_rel_gap": 0.0})
    return res, time.perf_counter() - t0


def main():
    doc = {"experiment": "w37-lineside-independent-20261205",
           "step": "8-symmetry-restricted",
           "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "notes": "sound for positives only; supplementary",
           "runs": []}
    for q in (7,):
        G = W3(q)
        A = G.A
        p0 = 0
        p1 = G.line_points[G.point_lines[p0][0]][1]     # a point != p0 on a line through p0
        L0 = 0
        L1 = G.point_lines[G.line_points[L0][0]][1]     # a line != L0 through a point of L0
        doc["fixed_objects"] = {"p0": p0, "p1_collinear": p1, "L0": L0,
                                "L1_meets_L0": L1}
        for side in ("point", "line"):
            M = A if side == "point" else A.T
            for m in range(1, q + 1):
                if m == 1:
                    fixed = [p0] if side == "point" else [L0]
                else:
                    fixed = [p0, p1] if side == "point" else [L0, L1]
                w = m * (q * q + 1)
                res, secs = solve(M, m, w, fixed)
                st = int(res.status)
                rec = {"q": q, "side": side, "m": m, "fixed": fixed,
                       "status": STATUS.get(st, st), "status_code": st,
                       "seconds": round(secs, 2),
                       "mip_node_count": int(getattr(res, "mip_node_count", 0) or 0),
                       "has_solution": res.x is not None}
                if res.x is not None:
                    z = np.rint(np.asarray(res.x)).astype(np.int64)
                    ver = (verify_point_side(A, z, m, q) if side == "point"
                           else verify_line_side(A, z, m, q))
                    rec["verification"] = ver
                    rec["solution_support"] = [int(i) for i in np.nonzero(z)[0]]
                doc["runs"].append(rec)
                print(f"q={q} {side:5s} m={m}: {rec['status']:9s} "
                      f"{rec['seconds']:6.2f}s nodes={rec['mip_node_count']:>6d} "
                      f"weight={(rec.get('verification') or {}).get('weight')} "
                      f"valid={(rec.get('verification') or {}).get('valid')}",
                      flush=True)
    with open(OUT / "symmetry_restricted.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "symmetry_restricted.json")


if __name__ == "__main__":
    main()
