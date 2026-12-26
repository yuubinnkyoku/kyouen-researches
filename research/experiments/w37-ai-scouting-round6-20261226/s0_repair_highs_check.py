"""Independent SciPy/HiGHS cross-check of the S0 exact-repair feasibility model.

Same exact linear equations as s0_repair_probe.py, zero objective, integrality 1.
HiGHS status 2 = infeasible (exact MILP proof); status 1 = time limit (UNKNOWN).
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t", type=int, nargs="+", required=True)
    ap.add_argument("--cap", type=float, default=8.0)
    ap.add_argument("--out", default="s0_repair_highs_check.json")
    args = ap.parse_args()
    geo = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    S0 = json.loads((ROOT / "research/experiments/w37-local-2covers-round5-20261226/near_disjoint_I408.json").read_text())
    S0list = S0["lines"]
    S0set = set(S0list)
    Y0set = set(json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())["solution"])
    load = [0] * 400
    for li in S0list:
        for p in lines[li]:
            load[p] += 1
    add_lines = [li for li in range(400) if li not in S0set and li not in Y0set]
    rem_lines = S0list
    nrem, nadd = len(rem_lines), len(add_lines)  # 100, 200
    nv = nrem + nadd
    # Constant part of constraint matrix (point rows + two cardinality rows)
    base = lil_matrix((402, nv), dtype=float)
    for j in range(nrem):
        base[0, j] = 1.0
    for j in range(nadd):
        base[1, nrem + j] = 1.0
    for p in range(400):
        r = 2 + p
        for j, li in enumerate(rem_lines):
            if p in lines[li]:
                base[r, j] = -1.0
        for j, li in enumerate(add_lines):
            if p in lines[li]:
                base[r, nrem + j] = 1.0
    A = base.tocsr()
    results = []
    for t in args.t:
        lb = np.zeros(402)
        ub = np.zeros(402)
        lb[0] = ub[0] = t
        lb[1] = ub[1] = t
        for p in range(400):
            lb[2 + p] = ub[2 + p] = 2 - load[p]
        t0 = time.time()
        res = milp(c=np.zeros(nv), integrality=np.ones(nv),
                   bounds=Bounds(np.zeros(nv), np.ones(nv)),
                   constraints=LinearConstraint(A, lb, ub),
                   options={"time_limit": args.cap, "disp": False})
        wall = round(time.time() - t0, 3)
        status = {0: "OPTIMAL", 1: "TIME_LIMIT", 2: "INFEASIBLE", 3: "UNBOUNDED", 4: "OTHER"}.get(res.status, str(res.status))
        rec = {"t": t, "status": status, "raw_status": int(res.status), "wall_s": wall, "message": res.message}
        if res.x is not None:
            rec["verification_note"] = "nonzero x reported; inspect manually"
        results.append(rec)
        print(f"t={t} {status} wall={wall}s msg={res.message}")
    out = {"kind": "highs_crosscheck_s0_exact_repair", "solver": "scipy.optimize.milp/HiGHS", "cap_s": args.cap,
           "note": "INFEASIBLE is exact for fixed t; TIME_LIMIT is UNKNOWN, not negative.", "results": results}
    (HERE / args.out).write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print("wrote", HERE / args.out)


if __name__ == "__main__":
    main()
