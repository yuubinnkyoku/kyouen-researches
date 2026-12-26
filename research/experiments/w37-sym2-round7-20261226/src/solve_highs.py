#!/usr/bin/env python3
"""SciPy/HiGHS MILP feasibility probe for a quotient m2 cell."""
from __future__ import annotations
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import csc_matrix

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Geo, sha_sorted  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cell")
    ap.add_argument("--time-limit", type=float, default=180.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--objective", choices=["zero", "random", "minlines", "maxlines"], default="zero")
    ap.add_argument("--presolve", default="on")
    args = ap.parse_args()
    t0 = time.time()
    g = Geo(args.cell, m=2)
    mod = g.mod
    rows, cols, vals, rhs = [], [], [], []
    for r, (b, terms) in enumerate(mod.cons):
        for v, w in terms:
            rows.append(r); cols.append(v); vals.append(float(w))
        rhs.append(float(b))
    A = csc_matrix((vals, (rows, cols)), shape=(len(rhs), mod.nvars))
    if args.objective == "zero":
        c = np.zeros(mod.nvars)
    elif args.objective == "random":
        rng = np.random.default_rng(args.seed)
        c = rng.integers(1, 1000, size=mod.nvars).astype(float)
    elif args.objective == "minlines":
        c = np.ones(mod.nvars)
    else:
        c = -np.ones(mod.nvars)
    opts = {"time_limit": args.time_limit, "disp": False, "presolve": args.presolve}
    res = milp(c=c, integrality=np.ones(mod.nvars), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, np.array(rhs), np.array(rhs)), options=opts)
    out = dict(cell=args.cell, tag=args.tag, solver="scipy_highs_milp", status=int(res.status),
               status_msg=str(res.message), elapsed_s=round(time.time() - t0, 3),
               time_limit=args.time_limit, seed=args.seed, objective=args.objective,
               presolve=args.presolve, nvars=mod.nvars, ncons=len(mod.cons), nrows=len(rhs),
               fun=float(res.fun) if res.fun is not None else None,
               mip_node_count=int(res.mip_node_count) if getattr(res, "mip_node_count", None) is not None else None,
               mip_dual_bound=float(res.mip_dual_bound) if getattr(res, "mip_dual_bound", None) is not None else None)
    if res.x is not None:
        bits = [1 if v > 0.5 else 0 for v in res.x]
        # exact rational/integer residual check
        worst = 0
        for b, terms in mod.cons:
            s = sum(w * bits[v] for v, w in terms)
            worst = max(worst, abs(s - b))
        S = g.expand(bits)
        v = g.verify(S)  # includes invariance
        p = g.profile(S)
        out["verification"] = v
        out["max_equation_residual"] = worst
        out["profile_label"] = p["profile_label"]
        out["histogram"] = p["compact"]
        out["adjacent_hist"] = p["adjacent_common_neighbor_hist"]
        out["degree_hist"] = p["degree_histogram"]
        out["sha256"] = sha_sorted(S)
        out["solution"] = S
    (HERE / "out" / ("highs_%s.json" % args.tag)).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "solution"}, indent=1))


if __name__ == "__main__":
    main()
