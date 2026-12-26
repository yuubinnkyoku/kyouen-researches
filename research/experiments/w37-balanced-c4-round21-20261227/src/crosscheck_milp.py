#!/usr/bin/env python3
"""Round21 independent SciPy/HiGHS MILP cross-check of the C4 balanced-slice
infeasibility results.  For each short choice: 392 binary variables, 98 orbit
equalities and 400 point equalities, zero objective.  Different solver stack
from OR-Tools CP-SAT.

Outputs output/crosscheck_milp_e{index}.json
"""
import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "src"))
from common_c4 import OUT, load_all_verified, load_geo  # noqa: E402


def build_matrix(data):
    n = len(data["long_lines"])
    assert n == 392
    rows, cols, vals = [], [], []
    row = 0
    # 98 orbit rows
    for o in data["long_orbs"]:
        for i in o:
            rows.append(row)
            cols.append(i)
            vals.append(1.0)
        row += 1
    assert row == 98
    # 400 point rows: row 98+p
    for p in range(400):
        for i in data["long_inc"][p]:
            rows.append(98 + p)
            cols.append(i)
            vals.append(1.0)
    A = coo_matrix((vals, (rows, cols)), shape=(498, n)).tocsc()
    b = np.zeros(498)
    b[:98] = 1.0
    return A, b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--element-index", type=int, default=0)
    ap.add_argument("--time-limit", type=float, default=15.0)
    ap.add_argument("--choices", default="all")
    ap.add_argument("--tag", default=None)
    args = ap.parse_args()
    t0 = time.time()
    geo = load_geo()
    metas, datas = load_all_verified(geo, [args.element_index])
    data = datas[0]
    A, b = build_matrix(data)
    choices = data["choices"]
    idxs = list(range(len(choices))) if args.choices == "all" else [int(s) for s in args.choices.split(",")]
    c = np.zeros(A.shape[1])
    integrality = np.ones(A.shape[1])
    bounds = Bounds(np.zeros(A.shape[1]), np.ones(A.shape[1]))
    results = []
    for ci in idxs:
        res = [2 - data["choice_loads"][ci][p] for p in range(400)]
        rhs = b.copy()
        rhs[98:] = np.array(res, dtype=float)
        te = time.time()
        try:
            r = milp(c=c, constraints=LinearConstraint(A, rhs, rhs), integrality=integrality,
                     bounds=bounds, options=dict(time_limit=float(args.time_limit), presolve=True,
                                                 mip_rel_gap=0.0, disp=False))
            elapsed = round(time.time() - te, 3)
            status = int(r.status)
            msg = str(r.message)
            sols = []
            if r.x is not None:
                x = np.rint(np.array(r.x)).astype(int)
                longS = [data["long_lines"][i] for i in range(len(x)) if x[i] == 1]
                sols.append({"long_lines": longS, "x_is_binary": bool(np.all((x == 0) | (x == 1)))})
            rec = dict(choice_index=ci, choice=choices[ci], scipy_status=status, message=msg,
                       elapsed=elapsed, solutions=sols, fun=(None if r.fun is None else float(r.fun)))
            if status == 0:
                rec["label"] = "FEASIBLE_OR_OPTIMAL"
            elif status == 2:
                rec["label"] = "INFEASIBLE"
            elif status == 1:
                rec["label"] = "TIME_LIMIT_UNKNOWN"
            else:
                rec["label"] = "OTHER_STATUS"
        except Exception as e:
            rec = dict(choice_index=ci, choice=choices[ci], scipy_status=None, message="EXCEPTION",
                       elapsed=round(time.time() - te, 3), error=repr(e), solutions=[], label="ERROR")
        results.append(rec)
        print("MILP element", args.element_index, "choice", ci, choices[ci], rec["label"],
              "scipy_status", rec.get("scipy_status"), "elapsed", rec["elapsed"], "nsol", len(rec["solutions"]),
              flush=True)
    elapsed = round(time.time() - t0, 2)
    lab = Counter(r["label"] for r in results)
    print("TOTAL MILP element", args.element_index, "elapsed", elapsed, "labels", dict(lab), flush=True)
    # Validate any MILP solutions independently.
    validated = []
    for r in results:
        for sol in r["solutions"]:
            S = sorted(sol["long_lines"] + [data["short_lines"][j] for j in r["choice"]])
            ld = geo.loads(S)
            ok = len(S) == 100 and len(set(S)) == 100 and all(v == 2 for v in ld)
            rec = dict(choice_index=r["choice_index"], lines=S, valid=bool(ok),
                       load_hist=dict(sorted(Counter(ld).items())))
            validated.append(rec)
    tag = args.tag or f"e{args.element_index}"
    outp = OUT / f"crosscheck_milp_{tag}.json"
    outp.write_text(json.dumps(dict(
        tag=tag, element_index=args.element_index, time_limit=args.time_limit,
        solver="scipy.optimize.milp / HiGHS, 392 binaries, 98+400 equality rows, zero objective",
        elapsed=elapsed, label_counts=dict(lab), results=results, solutions_validated=validated,
    ), indent=1) + "\n")
    print("wrote", outp, flush=True)


if __name__ == "__main__":
    main()
