"""An m=3 solution of the dual side, by integer programming.

A 3-ovoid of Q(4,7) is, by the Klein duality, a set T of 150 lines of W(3,7)
such that every point of W(3,7) lies on exactly three lines of T.  With the
point-line incidence matrix N (400 x 400) this is the 0/1 system

    N^T t = 3 * 1,   t in {0,1}^400.

Summing the 400 equations gives 8 * |T| = 1200, so |T| = 150 automatically;
no size constraint is needed.  Existence is known (BLT 2009 Example 5).  The
point-side system N u = 3 * 1 is the one that is conjectured infeasible, so
this is the exactly parallel feasibility question and a solver success here
would be a genuine, exactly verifiable witness rather than a search claim.

HiGHS infeasibility is floating point and would never be reported as proof;
only an integral solution is used, and it is re-verified by direct counting.
"""

import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import geom


def incidence(g):
    n, nl = g["n"], g["nlines"]
    N = np.zeros((n, nl), dtype=np.float64)
    for li, L in enumerate(g["line_points"]):
        for p in L:
            N[p, li] = 1.0
    return N


def solve(N, rhs, time_limit=240.0, seed=0):
    """0/1 feasibility. Returns (t or None, info)."""
    nl = N.shape[1]
    t0 = time.time()
    res = milp(
        c=np.zeros(nl),
        constraints=LinearConstraint(N, lb=rhs, ub=rhs),
        integrality=np.ones(nl),
        bounds=Bounds(np.zeros(nl), np.ones(nl)),
        options={"time_limit": time_limit, "disp": False, "mip_rel_gap": 0.0,
                 "random_seed": seed},
    )
    info = {
        "status": int(res.status),
        "message": str(res.message),
        "seconds": round(time.time() - t0, 2),
        "objective": None if res.fun is None else float(res.fun),
        "has_solution": res.x is not None,
    }
    if res.x is None:
        return None, info
    return np.round(res.x).astype(np.int64), info


def verify_cover(g, t):
    """Exact count: is the set of lines t a 3-cover of the points?"""
    loads = np.zeros(g["n"], dtype=np.int64)
    picked = [i for i in range(len(t)) if t[i]]
    for li in picked:
        for p in g["line_points"][li]:
            loads[p] += 1
    hist = {int(k): int(v) for k, v in zip(*np.unique(loads, return_counts=True))}
    return {
        "n_lines": len(picked),
        "n_lines_expected": 150,
        "load_histogram": hist,
        "is_3_cover": bool(len(picked) == 150 and (loads == 3).all()),
        "lines": picked,
    }


def main():
    g = geom.build(7)
    N = incidence(g)
    assert N.shape == (400, 400) and N.sum() == 3200

    out = {"task": "3-cover of the lines of W(3,7) = 3-ovoid of Q(4,7)",
           "system": "N^T t = 3*1, t in {0,1}^400 (N = point-line incidence)",
           "note": "existence known from BLT 2009 Example 5; this is a "
                   "machine-checkable witness attempt, not a new existence claim"}

    t, info = solve(N.T, 3.0 * np.ones(400))
    out["milp"] = info
    print("milp:", info)
    if t is not None:
        v = verify_cover(g, t)
        out["witness"] = {k: v[k] for k in v if k != "lines"}
        out["witness_lines"] = v["lines"]
        print("verification:", out["witness"])
        assert v["is_3_cover"], "HiGHS returned a non-solution"
    else:
        out["no_witness"] = True
        out["note"] += ("; no integral point returned within the time limit, "
                        "which is not evidence either way")

    with open("output/milp_q47.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True, default=int)
    print("wrote output/milp_q47.json")


if __name__ == "__main__":
    main()
