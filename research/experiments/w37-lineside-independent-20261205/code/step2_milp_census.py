"""Deliverable 2: HiGHS (via scipy.optimize.milp) census of both systems.

POINT SIDE  A  x = m*1,  x in {0,1}^points   (m-ovoid of W(3,q))
LINE  SIDE  A^T y = m*1, y in {0,1}^lines    (m-cover of W(3,q) = m-ovoid of Q(4,q))

For every q in {3,5,7} and m in 1..q both systems are solved with a 60 s time
limit, integrality on, bounds [0,1], zero objective.  Every returned solution is
re-verified from the raw incidence matrix (never trusting the solver).

Control runs with a known answer (m = 0 -> empty set, m = q+1 -> everything) are
included to validate the MILP plumbing itself.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from w37lib import W3, verify_line_side, verify_point_side

OUT = Path(__file__).resolve().parent.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

STATUS = {0: "optimal", 1: "limit", 2: "infeasible", 3: "unbounded", 4: "other"}


def solve_system(M: np.ndarray, m: int, time_limit: float) -> dict:
    """Solve M z = m*1, z in {0,1}^n, zero objective, with HiGHS."""
    n = M.shape[1]
    c = np.zeros(n)
    res = milp(
        c=c,
        integrality=np.ones(n),
        bounds=Bounds(np.zeros(n), np.ones(n)),
        constraints=LinearConstraint(M, np.full(M.shape[0], float(m)),
                                     np.full(M.shape[0], float(m))),
        options={"time_limit": time_limit, "presolve": True, "disp": False,
                 "mip_rel_gap": 0.0},
    )
    st = int(res.status)
    out = {
        "status_code": st,
        "status": STATUS.get(st, f"unknown({st})"),
        "message": getattr(res, "message", None),
        "n_vars": int(n),
        "n_cons": int(M.shape[0]),
        "mip_node_count": int(getattr(res, "mip_node_count", -1) or 0),
        "mip_gap": (None if getattr(res, "mip_gap", None) is None
                    else float(res.mip_gap)),
        "mip_dual_bound": (None if getattr(res, "mip_dual_bound", None) is None
                           else float(res.mip_dual_bound)),
        "objective": None if res.fun is None else float(res.fun),
        "has_solution": res.x is not None,
        "solution": None,
    }
    if res.x is not None:
        xi = np.rint(np.asarray(res.x)).astype(np.int64)
        out["solution"] = [int(v) for v in xi]
        out["solution_support"] = [int(i) for i, v in enumerate(xi) if v]
        out["solver_raw_max_dev_from_integrality"] = float(
            np.max(np.abs(np.asarray(res.x) - xi)))
    return out


def lp_relaxation(M: np.ndarray, m: int) -> dict:
    """Same constraints without integrality (diagnostic)."""
    n = M.shape[1]
    t0 = time.perf_counter()
    res = milp(
        c=np.zeros(n),
        integrality=np.zeros(n),
        bounds=Bounds(np.zeros(n), np.ones(n)),
        constraints=LinearConstraint(M, np.full(M.shape[0], float(m)),
                                     np.full(M.shape[0], float(m))),
        options={"time_limit": 60.0, "presolve": True, "disp": False},
    )
    return {
        "status": STATUS.get(int(res.status), str(res.status)),
        "seconds": round(time.perf_counter() - t0, 4),
        "fun": None if res.fun is None else float(res.fun),
    }


def run(q: int, side: str, m: int, time_limit: float) -> dict:
    G = W3(q)
    A = G.A
    M = A if side == "point" else A.T
    t0 = time.perf_counter()
    res = solve_system(M, m, time_limit)
    secs = time.perf_counter() - t0

    rec = {
        "q": q,
        "side": side,
        "m": m,
        "seconds": round(secs, 3),
        **res,
    }

    if res["has_solution"]:
        z = np.array(res["solution"])
        if side == "point":
            ver = verify_point_side(A, z, m, q)
        else:
            ver = verify_line_side(A, z, m, q)
        rec["verification"] = ver
        rec["verification"]["independent_recheck_passed"] = bool(ver["valid"])
    else:
        rec["verification"] = None

    rec["lp_relaxation"] = lp_relaxation(M, m)
    return rec


def main() -> dict:
    ap = argparse.ArgumentParser()
    ap.add_argument("--time-limit", type=float, default=60.0)
    ap.add_argument("--qs", default="3,5,7")
    ap.add_argument("--tag", default="")
    args = ap.parse_args()

    doc = {
        "experiment": "w37-lineside-independent-20261205",
        "step": "2-milp-census",
        "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "solver": "scipy.optimize.milp (HiGHS)",
        "time_limit_seconds": args.time_limit,
        "objective": "zero",
        "bounds": "[0,1]",
        "integrality": "all variables integer",
        "runs": [],
        "controls": [],
    }

    qs = [int(s) for s in args.qs.split(",")]
    for q in qs:
        for m in range(1, q + 1):
            for side in ("point", "line"):
                r = run(q, side, m, args.time_limit)
                doc["runs"].append(r)
                v = r.get("verification")
                print(
                    f"q={q} {side:5s} m={m}: {r['status']:10s} "
                    f"{r['seconds']:7.2f}s nodes={r['mip_node_count']:>8d} "
                    f"weight={(v or {}).get('weight')} "
                    f"valid={(v or {}).get('valid')} "
                    f"lp={r['lp_relaxation']['status']}",
                    flush=True,
                )

    # ------- control runs with known answers (plumbing validation) --------
    for q in (3, 5):
        G = W3(q)
        for side, M in (("point", G.A), ("line", G.A.T)):
            for m in (0, q + 1):
                r = run(q, side, m, 60.0)
                r["expected"] = ("feasible_empty_set" if m == 0
                                 else "feasible_full_set")
                doc["controls"].append(r)
                v = r.get("verification")
                print(f"CONTROL q={q} {side} m={m}: {r['status']} "
                      f"weight={(v or {}).get('weight')} "
                      f"valid={(v or {}).get('valid')}", flush=True)

    name = f"milp_census{('_' + args.tag) if args.tag else ''}.json"
    with open(OUT / name, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / name)
    return doc


if __name__ == "__main__":
    main()
