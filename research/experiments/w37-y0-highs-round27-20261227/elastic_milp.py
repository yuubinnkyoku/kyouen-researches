#!/usr/bin/env python3
"""OPTIONAL round27 variant: elastic L1 slack formulation of the same residual.

x_l in {0,1} free lines; s+_p, s-_p >= 0 continuous; rows
    sum_{l through p} x_l + s+_p - s-_p = 2
minimize sum_p (s+_p + s-_p) = sum_p |load_p - 2| at binary x.
An exact E0 2-cover has objective 0; however every binary x is feasible with
finite slack, so a positive incumbent (e.g. 16 = L1 energy of E16 masks) is
NOT a witness. Only returned res.x with objective 0 and all loads 2 validates.
Primary deliverable remains direct-equality cover_milp.py; this is an auxiliary
bounded experiment.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_array, hstack, vstack, eye

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import Geom, NP, NFREE  # noqa: E402
from cover_milp import build, highs_version, validate_binary  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time", type=float, default=420.0)
    ap.add_argument("--tag", default="elastic_420s")
    ap.add_argument("--out", default="runs/elastic_420s.json")
    ap.add_argument("--disp", action=argparse.BooleanOptionalAction, default=True)
    args = ap.parse_args()
    g = Geom()
    A = build(g)
    n = NFREE + 2 * NP
    I = eye(NP, format="csc", dtype=np.float64)
    Ae = hstack([A, I, -I], format="csc")
    assert Ae.shape == (NP, n)
    c = np.zeros(n)
    c[NFREE:] = 1.0
    lb = np.zeros(n)
    ub = np.full(n, np.inf)
    ub[:NFREE] = 1.0
    integ = np.zeros(n, dtype=np.uint8)
    integ[:NFREE] = 1
    cons = LinearConstraint(Ae, np.full(NP, 2.0), np.full(NP, 2.0))
    opts = {"disp": bool(args.disp), "time_limit": float(args.time), "mip_rel_gap": 0.0, "presolve": True}
    rec = {
        "task": "task-125", "round": 27, "variant": "ELASTIC L1 SLACK (auxiliary, not direct equality feasibility)",
        "engine": "scipy.optimize.milp -> embedded HiGHS",
        "scipy_version": scipy.__version__, "numpy_version": np.__version__, "highs": highs_version(),
        "tag": args.tag,
        "model": {
            "num_vars": n, "num_binary_vars": NFREE, "num_continuous_slack_vars": 2 * NP,
            "num_rows": NP, "nnz": int(Ae.nnz),
            "description": "minimize sum_p (s+_p + s-_p) s.t. sum_{l thru p} x_l + s+_p - s-_p = 2, x binary, s>=0",
            "objective_c_x": "zero", "objective_c_slacks": "ones (all 2*400)",
            "rows_equal_direct_model": "x-only equalities are recovered iff objective 0",
        },
        "options": opts,
    }
    t0 = time.perf_counter()
    res = milp(c=c, integrality=integ, bounds=Bounds(lb, ub), constraints=cons, options=opts)
    wall = time.perf_counter() - t0
    rec["wall_seconds"] = wall
    sr = {
        "status": int(res.status) if res.status is not None else None,
        "success": bool(res.success) if res.success is not None else None,
        "message": str(res.message) if res.message is not None else None,
        "fun": float(res.fun) if res.fun is not None else None,
        "mip_node_count": int(res.mip_node_count) if res.mip_node_count is not None else None,
        "mip_gap": float(res.mip_gap) if res.mip_gap is not None else None,
        "mip_dual_bound": float(res.mip_dual_bound) if res.mip_dual_bound is not None else None,
        "has_x": res.x is not None,
    }
    rec["scipy_result"] = sr
    if res.x is not None:
        full = np.asarray(res.x, float)
        x = full[:NFREE]
        sp = full[NFREE:NFREE + NP]
        sm = full[NFREE + NP:]
        rec["objective_recomputed"] = float(c @ full)
        rec["slack_sums"] = {"sum_s_plus": float(sp.sum()), "sum_s_minus": float(sm.sum()),
                             "max_abs_slack": float(max(np.abs(sp).max(), np.abs(sm).max()))}
        rec["raw_x"] = [float(v) for v in x]
        rec["raw_slacks_plus"] = [float(v) for v in sp]
        rec["raw_slacks_minus"] = [float(v) for v in sm]
        rec["residual_max_abs_Ax_plus_slacks_minus_2"] = float(np.max(np.abs(Ae @ full - 2.0)))
        rec["validation"] = validate_binary(g, x)
        rec["note"] = "If fun>0 this is only a near-solution incumbent, not an E0 witness; E0 requires fun==0 and validation.valid_E0_2cover."
        if rec["validation"]["valid_E0_2cover"] and abs(sr["fun"] or 1.0) <= 1e-6:
            rec["HUGE_valid_E0_witness"] = True
        else:
            rec["HUGE_valid_E0_witness"] = False
    Path(args.out).write_text(json.dumps(rec, indent=1))
    print("ELASTIC_DONE tag=%s wall=%.3f status=%s success=%s fun=%s nodes=%s gap=%s dual=%s msg=%s HUGE=%s" % (
        args.tag, wall, sr["status"], sr["success"], sr["fun"], sr["mip_node_count"], sr["mip_gap"],
        sr["mip_dual_bound"], sr["message"], rec.get("HUGE_valid_E0_witness")), flush=True)
    if "validation" in rec:
        v = rec["validation"]
        print("ELASTIC validation valid_E0=%s chosen=%s loads=%s E=%s hist=%s" % (
            v["valid_E0_2cover"], v["chosen_count"], (v["point_loads_min"], v["point_loads_max"]),
            v["E_energy"], v["point_loads_hist"]), flush=True)


if __name__ == "__main__":
    main()
