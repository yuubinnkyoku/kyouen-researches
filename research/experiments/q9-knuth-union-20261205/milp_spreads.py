"""q=9: stage-wise search for pairwise disjoint spreads of W(3,9) via MILP.

Each stage is a 0/1 set-partitioning problem (an exact cover of the 820 points
by totally isotropic lines), with the lines already used in earlier stages
fixed to 0.  Solved with HiGHS through scipy.optimize.milp.

Usage: python milp_spreads.py [time_limit_per_stage] [n_stages_max] [tag]
"""
import json
import sys
import time

import numpy as np
import scipy.sparse as sp
from scipy.optimize import Bounds, LinearConstraint, milp

import geom
import search_spread
import util


def incidence_matrix(W):
    """(points x lines) 0/1 matrix"""
    rows, cols = [], []
    for li, s in enumerate(W["lines"]):
        for p in s:
            rows.append(p)
            cols.append(li)
    data = np.ones(len(rows), dtype=float)
    return sp.csr_matrix((data, (rows, cols)), shape=(len(W["pts"]), len(W["lines"])))


def solve_cover(M, used, tlim, seed=0, obj="random"):
    """find x in {0,1}^L with M x = 1 and x[used] = 0"""
    L = M.shape[1]
    lb = np.zeros(L)
    ub = np.ones(L)
    for u in used:
        ub[u] = 0.0
    rng = np.random.RandomState(seed)
    if obj == "random":
        c = rng.rand(L)
    elif obj == "minweight":
        c = np.ones(L)
    else:
        c = np.zeros(L)
    t0 = time.time()
    res = milp(c, constraints=LinearConstraint(M, np.ones(M.shape[0]), np.ones(M.shape[0])),
               integrality=np.ones(L), bounds=Bounds(lb, ub),
               options={"time_limit": tlim, "mip_rel_gap": 0.0, "presolve": True})
    dt = time.time() - t0
    status = {0: "optimal", 1: "limit", 2: "infeasible", 3: "unbounded", 4: "error"}.get(
        res.status, str(res.status))
    out = {"status": status, "seconds": round(dt, 2), "nodes": int(getattr(res, "mip_node_count", -1) or -1)}
    if res.x is None:
        out["x"] = None
        return out
    x = np.round(res.x).astype(int)
    out["x"] = x
    out["weight"] = int(x.sum())
    out["feasible"] = bool(np.all(M @ x == 1)) and bool(np.all((x == 0) | (x == 1)))
    if not out["feasible"]:
        out["x"] = None
    return out


def main(tlim=60.0, max_stages=10, tag=""):
    t0 = time.time()
    W = util.load_W(9)
    M = incidence_matrix(W)
    used = set()
    chain = []
    prov = []
    for stage in range(1, max_stages + 1):
        r = solve_cover(M, used, tlim, seed=stage)
        rec = {k: v for k, v in r.items() if k != "x"}
        if r["x"] is None or not r.get("feasible"):
            print(f"stage {stage}: {rec} -> stop", flush=True)
            prov.append(rec)
            break
        sp_lines = [int(i) for i in np.nonzero(r["x"])[0]]
        assert geom.is_spread(W, sp_lines), "MILP solution is not a spread"
        assert not (set(sp_lines) & used)
        chain.append(sorted(sp_lines))
        used |= set(sp_lines)
        prov.append(rec)
        print(f"stage {stage}: spread #{len(chain)} found ({rec['status']}, "
              f"{rec['seconds']}s, nodes={rec['nodes']}, weight={rec['weight']})", flush=True)
        if len(used) == len(W["lines"]):
            print("all lines used -> the spreads partition the 820 lines", flush=True)
            break
    out = {"q": 9, "tag": tag, "j": len(chain), "spreads": chain, "provenance": prov,
           "seconds": round(time.time() - t0, 1)}
    fn = f"output/q9_milp_chain{('_' + tag) if tag else ''}.json"
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(out, fh)
    print(f"j = {len(chain)}; written {fn}", flush=True)
    return out


if __name__ == "__main__":
    tlim = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    ms = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    tag = sys.argv[3] if len(sys.argv) > 3 else ""
    main(tlim, ms, tag)
