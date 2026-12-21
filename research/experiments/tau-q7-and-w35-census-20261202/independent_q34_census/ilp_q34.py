"""Independent exact ILP verification (scipy.optimize.milp / HiGHS) of tau(W(3,q)).

Model: binary x_p for each point p, constraints sum_{p in L} x_p >= 1 for every line L,
minimise sum x_p.  For q=3 the optimum must be 11 (and 10 must be infeasible);
for q=4 the optimum must be 17 (and 16 infeasible).  HiGHS returns a proof of
optimality / infeasibility, so this is an exact statement, not a heuristic.
"""

from __future__ import annotations

import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

from wq import W3


def incidence(G):
    n, m = len(G.points), len(G.lines)
    rows, cols = [], []
    for li, L in enumerate(G.lines):
        for p in L:
            rows.append(li)
            cols.append(p)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(m, n))
    return A


def solve(G, k_cap=None, time_limit=600.0):
    A = incidence(G)
    n = len(G.points)
    m = len(G.lines)
    c = np.ones(n)
    cl = [1.0] * m          # every line must be met:  sum_{p in L} x_p >= 1
    cu = [np.inf] * m
    if k_cap is not None:
        A = csr_matrix(np.vstack([A.toarray(), np.ones((1, n))]))
        cl = cl + [-np.inf]
        cu = cu + [k_cap]
    t0 = time.perf_counter()
    res = milp(
        c=c,
        integrality=np.ones(n),
        bounds=Bounds(np.zeros(n), np.ones(n)),
        constraints=LinearConstraint(A, np.array(cl), np.array(cu)),
        options={"presolve": True, "time_limit": time_limit, "mip_rel_gap": 0.0, "disp": False},
    )
    dt = time.perf_counter() - t0
    x = None if res.x is None else [int(round(v)) for v in res.x]
    chosen = None
    if x is not None and res.status == 0:
        chosen = [i for i, v in enumerate(x) if v == 1]
    return {
        "k_cap": k_cap,
        "status": int(res.status),
        "message": res.message,
        "objective": None if res.fun is None else float(res.fun),
        "seconds": round(dt, 3),
        "chosen_points": chosen,
        "n_chosen": None if chosen is None else len(chosen),
        "mip_gap": None if not hasattr(res, "mip_gap") else res.mip_gap,
        "mip_node_count": None if not hasattr(res, "mip_node_count") else res.mip_node_count,
    }


def main():
    out = {"results": {}, "timings": {}}
    for q, tau in ((3, 11), (4, 17)):
        G = W3(q)
        print(f"=== q={q}  (points {len(G.points)}, lines {len(G.lines)}), expected tau={tau}")
        rec = {}
        r = solve(G)
        print(f"  min blocking set: status={r['status']} obj={r['objective']} "
              f"({r['seconds']}s, {r['message']})")
        assert r["status"] == 0 and abs(r["objective"] - tau) < 1e-6, r
        C = frozenset(r["chosen_points"])
        assert G.is_blocking(C) and len(C) == tau
        rec["minimum"] = r
        rec["certificate_is_blocking"] = True

        r2 = solve(G, k_cap=tau - 1)
        print(f"  k<={tau - 1} feasibility: status={r2['status']} ({r2['message']})")
        assert r2["status"] == 2, r2  # 2 = infeasible
        rec["k_minus_1"] = r2

        r3 = solve(G, k_cap=tau)
        print(f"  k<={tau} feasibility: status={r3['status']} obj={r3['objective']}")
        assert r3["status"] == 0
        rec["k_equals_tau"] = r3

        out["results"][f"q{q}"] = rec
        out["results"][f"q{q}"]["tau_ilp"] = r["objective"]
    with open("results_ilp.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("-> results_ilp.json")


if __name__ == "__main__":
    main()
