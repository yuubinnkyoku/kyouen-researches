"""MILP for m-ovoids with the point-plane rows added to the line rows.

The line-only system (400 rows, 8 non-zeros each) is what every previous
attempt used; at (q,m) = (7,3) HiGHS could not produce even a feasible point
in 1500 s.  The plane rows are implied by the line rows, so the feasible
0/1 set is unchanged -- but each row is dense (57 non-zeros) and carries the
polarity, so the LP relaxation is much stronger.

    python milp_plane.py --q 7 --m 3 --time 300
"""

import argparse
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import wplane  # noqa: E402
import lines as line_mod  # noqa: E402


def run(q, m, time_limit=300.0, planes=True, fix0=True, out=None, polar=False):
    t0 = time.time()
    geo = wplane.build(q)
    n = geo["n"]
    rows, cols, vals, lb, ub = [], [], [], [], []
    r = 0
    for L in geo["iso_lines"]:
        for v in L:
            rows.append(r); cols.append(v); vals.append(1.0)
        lb.append(float(m)); ub.append(float(m)); r += 1
    nlines = r
    if planes:
        for p in range(n):
            for v in geo["perp"][p]:
                rows.append(r); cols.append(v)
                vals.append(1.0 + q if v == p else 1.0)
            lb.append(float((q + 1) * m)); ub.append(float((q + 1) * m)); r += 1
    npairs = 0
    if polar:
        # redundant (implied) pole-pair rows: |S cap M| + |S cap M^perp| = 2m
        _, pairs = line_mod.polar_pairs(q)
        for M, Mp in pairs:
            for v in set(M) | set(Mp):
                rows.append(r); cols.append(v); vals.append(1.0)
            lb.append(float(2 * m)); ub.append(float(2 * m)); r += 1
            npairs += 1
    A = csr_matrix((vals, (rows, cols)), shape=(r, n))
    lo = np.zeros(n)
    hi = np.ones(n)
    if fix0:
        lo[0] = hi[0] = 1.0          # lossless: PSp(4,q) is point-transitive
    c = np.zeros(n)
    t1 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lb, ub),
               integrality=np.ones(n), bounds=Bounds(lo, hi),
               options={"time_limit": float(time_limit), "disp": False,
                        "mip_rel_gap": 0.0})
    wall = time.time() - t0
    rec = {
        "q": q, "m": m, "planes": planes, "fix0": fix0, "polar": polar,
        "rows": r, "lines_rows": nlines, "polar_rows": npairs,
        "build_s": round(t1 - t0, 2), "wall_s": round(wall, 2),
        "status": int(res.status), "message": str(res.message),
        "fun": None if res.fun is None else float(res.fun),
        "mip_gap": getattr(res, "mip_gap", None),
        "mip_dual_bound": getattr(res, "mip_dual_bound", None),
        "mip_node_count": getattr(res, "mip_node_count", None),
    }
    sol = None
    if res.x is not None:
        x = [1 if v > 0.5 else 0 for v in res.x]
        loads = {}
        for L in geo["iso_lines"]:
            k = sum(x[v] for v in L)
            loads[k] = loads.get(k, 0) + 1
        rec["recomputed_line_loads"] = {str(k): v for k, v in sorted(loads.items())}
        rec["is_m_ovoid"] = loads == {m: len(geo["iso_lines"])}
        if rec["is_m_ovoid"]:
            sol = [i for i in range(n) if x[i]]
            rec["size"] = len(sol)
    rec["solution"] = sol
    if out:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        json.dump(rec, open(out, "w"), indent=1)
    print(json.dumps(rec, indent=1))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--time", type=float, default=300.0)
    ap.add_argument("--no-planes", action="store_true")
    ap.add_argument("--polar", action="store_true")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    run(a.q, a.m, a.time, not a.no_planes, True, a.out or None, a.polar)
    return 0


if __name__ == "__main__":
    sys.exit(main())
