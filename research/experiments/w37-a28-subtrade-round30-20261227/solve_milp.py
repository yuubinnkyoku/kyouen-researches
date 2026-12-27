#!/usr/bin/env python3
"""Third-backend corroboration: SciPy/HiGHS MILP for a=28 proper subtrades.

56 binary variables x_A[0..27], y_R[0..27]; 400 point-incidence equality rows
plus two explicit cardinality rows.  Feasibility objective zero, k=1..14,
controls k=0,28, extension k=15..27.  Writes results/milp_results.json.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
import geom30

TRADE_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a28_trade.json"


def solve_k(geo, A, R, k, time_limit=60.0):
    through = geo["through"]
    Aidx = {li: i for i, li in enumerate(A)}
    Ridx = {li: j for j, li in enumerate(R)}
    M = lil_matrix((402, 56), dtype=float)
    rhs = np.zeros(402)
    for p in range(400):
        for li in through[p]:
            if li in Aidx:
                M[p, Aidx[li]] += 1.0
            if li in Ridx:
                M[p, 28 + Ridx[li]] -= 1.0
    for i in range(28):
        M[400, i] = 1.0
        M[401, 28 + i] = 1.0
    rhs[400] = rhs[401] = float(k)
    res = milp(
        c=np.zeros(56),
        integrality=np.ones(56),
        bounds=Bounds(np.zeros(56), np.ones(56)),
        constraints=LinearConstraint(M.tocsr(), rhs, rhs),
        options={"time_limit": time_limit, "presolve": True},
    )
    status_map = {0: "OPTIMAL", 1: "LIMIT", 2: "INFEASIBLE", 3: "UNBOUNDED", 4: "OTHER"}
    rec = {
        "k": k,
        "status_code": int(res.status),
        "status": status_map.get(int(res.status), f"code_{res.status}"),
        "message": str(res.message),
        "success": bool(res.success),
        "fun": None if res.fun is None else float(res.fun),
        "mip_dual_bound": None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound),
        "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap),
    }
    if res.x is not None:
        x = np.rint(res.x).astype(int)
        rec["x_indices"] = [i for i in range(28) if x[i] == 1]
        rec["y_indices"] = [j for j in range(28) if x[28 + j] == 1]
        rec["sizes"] = [len(rec["x_indices"]), len(rec["y_indices"])]
        inc = np.zeros(400, dtype=int)
        for i in rec["x_indices"]:
            for p in geo["lines"][A[i]]:
                inc[p] += 1
        for j in rec["y_indices"]:
            for p in geo["lines"][R[j]]:
                inc[p] -= 1
        rec["incidence_equal"] = bool(np.all(inc == 0))
        rec["integral"] = bool(np.all((res.x > -1e-7) & (res.x < 1 + 1e-7)))
    return rec


def main():
    geo = geom30.build()
    trade = json.loads(TRADE_PATH.read_text(encoding="utf-8"))
    A, R = sorted(trade["A"]), sorted(trade["R"])
    results = []
    for k in range(1, 15):
        t0 = time.perf_counter()
        rec = solve_k(geo, A, R, k)
        rec["seconds_wall"] = round(time.perf_counter() - t0, 6)
        results.append(rec)
        print(f"[HiGHS] k={k:2d} {rec['status']:10s} wall={rec['seconds_wall']:.4f}s msg={rec['message'][:80]}", flush=True)
    for k in [0, 28]:
        t0 = time.perf_counter()
        rec = solve_k(geo, A, R, k)
        rec["seconds_wall"] = round(time.perf_counter() - t0, 6)
        rec["role"] = "control"
        results.append(rec)
        print(f"[HiGHS] control k={k:2d} {rec['status']:10s} wall={rec['seconds_wall']:.4f}s "
              f"sizes={rec.get('sizes')} equal={rec.get('incidence_equal')}", flush=True)
    for k in range(15, 28):
        t0 = time.perf_counter()
        rec = solve_k(geo, A, R, k)
        rec["seconds_wall"] = round(time.perf_counter() - t0, 6)
        rec["role"] = "symmetry_extension"
        results.append(rec)
        print(f"[HiGHS] extension k={k:2d} {rec['status']:10s} wall={rec['seconds_wall']:.4f}s msg={rec['message'][:80]}", flush=True)
    out = {"generated_by": "solve_milp.py", "scipy_version": __import__("scipy").__version__,
           "solver": "SciPy milp -> HiGHS", "trade_path": str(TRADE_PATH.relative_to(ROOT)),
           "results": results}
    (OUT / "milp_results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("wrote", OUT / "milp_results.json")


if __name__ == "__main__":
    main()
