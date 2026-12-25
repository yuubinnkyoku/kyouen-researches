#!/usr/bin/env python3
"""Orbit-quotient MILP for prime-order invariant line-side m=4 covers.

Two modes:
  contain    Force every g-line-orbit meeting K2903 Y0 to 1 and ask for a
             g-invariant m=4 cover containing Y0 (all prime-order classes).
  solutions  Unforced. Find g-invariant m=4 covers; for four classes this
             yields explicit new covers (not containing Y0).

The quotient incidence model is built by the existing tracked
w37-quotient-exact-20261206/quotient.py. Solving is HiGHS via SciPy.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
QUOTIENT_DIR = ROOT / "research/experiments/w37-quotient-exact-20261206"
sys.path.insert(0, str(QUOTIENT_DIR))
import quotient as Q  # noqa: E402

Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def flat(rows):
    return [x % 7 for row in rows for x in row]


# Same representatives as K3293/K3294 (K1770 involutions, K1734/K1735 odd).
REPS = [
    ("A_inner_diag_a", flat([[1, 0, 0, 0], [0, 6, 0, 0], [0, 0, 1, 0], [0, 0, 0, 6]])),
    ("A_inner_diag_b", flat([[6, 0, 0, 0], [0, 1, 0, 0], [0, 0, 6, 0], [0, 0, 0, 1]])),
    ("B_pseudo", [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]),
    ("C_outer", flat([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 6, 0], [0, 0, 0, 6]])),
    ("D_class4", [0, 0, 0, 1, 0, 0, 6, 0, 0, 1, 0, 0, 6, 0, 0, 0]),
    ("p3_00", flat([[2, 0, 0, 0], [0, 2, 0, 0], [0, 0, 4, 0], [0, 0, 0, 4]])),
    ("p3_01", flat([[1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 1, 0], [0, 0, 0, 4]])),
    ("p5_02", flat([[0, 0, 6, 1], [6, 6, 0, 6], [1, 0, 0, 0], [1, 1, 0, 0]])),
    ("q7_211a", flat([[1, 0, 6, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_211b", flat([[1, 0, 4, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_22a", flat([[1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_22b", flat([[1, 0, 1, 0], [0, 1, 0, 3], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_4a", flat([[1, 0, 0, 0], [4, 1, 0, 1], [6, 1, 1, 4], [1, 0, 0, 1]])),
    ("q7_4b", flat([[1, 0, 0, 0], [1, 1, 0, 3], [1, 3, 1, 1], [3, 0, 0, 1]])),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["contain", "solutions"], required=True)
    ap.add_argument("--cells", default=None, help="comma-separated subset of names")
    ap.add_argument("--time-limit", type=float, default=60.0)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    wanted = set(args.cells.split(",")) if args.cells else None
    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])
    outpath = Path(args.out)
    outpath.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, flatm in REPS:
        if wanted is not None and name not in wanted:
            continue
        t0 = time.time()
        mod, info, (pts, lines, variables, side) = Q.model_for(
            name, flatm, q=7, m=4, verbose=False, side="lines")
        assert side == "lines"
        forced = set()
        if args.mode == "contain":
            forced = {k for k, orb in enumerate(variables)
                      if any(li in Y0 for li in orb)}
        free = [k for k in range(len(variables)) if k not in forced]
        A = lil_matrix((len(mod.cons), len(free)), dtype=float)
        rhs = []
        root = False
        for i, (r, terms) in enumerate(mod.cons):
            fs = sum(w for v, w in terms if v in forced)
            rr = r - fs
            rhs.append(rr)
            ft = [(v, w) for v, w in terms if v not in forced]
            for v, w in ft:
                A[i, free.index(v)] = w
            if rr < 0 or rr > sum(w for v, w in ft):
                root = True
        row = dict(name=name, mode=args.mode, nvars=len(variables),
                   forced_zero=len(variables) - len(free) - len(forced),
                   forced_one=len(forced), free=len(free))
        res = None
        if root:
            status = "root_contradiction"
        else:
            res = milp(c=np.zeros(len(free)), integrality=np.ones(len(free)),
                       bounds=Bounds(0, 1),
                       constraints=LinearConstraint(A.tocsr(), np.array(rhs),
                                                    np.array(rhs)),
                       options={"presolve": True, "time_limit": args.time_limit})
            status = {0: "optimal", 1: "limit", 2: "infeasible",
                      3: "unbounded", 4: "other"}.get(res.status, str(res.status))
        row.update(status=status)
        if status == "optimal" and res is not None and res.x is not None:
            chosen = sorted(forced | {free[j] for j in range(len(free))
                                      if res.x[j] > 0.5})
            chosen_no_forced = [k for k in chosen if k not in forced]
            C = sorted({li for k in chosen for li in variables[k]})
            loads = [0] * 400
            for li in C:
                for p in lines[li]:
                    loads[p] += 1
            row.update(size=len(C), loads={str(k): int(v) for k, v in
                                           zip(*np.unique(loads, return_counts=True))},
                       overlap_Y0=len(set(C) & Y0), contains_Y0=Y0.issubset(set(C)))
            sol = dict(cell=name, matrix=np.array(flatm, dtype=int).reshape(4, 4).tolist(),
                       variables=variables, chosen_vars=chosen_no_forced if args.mode == "solutions" else chosen,
                       lines=C, load_hist=row["loads"], overlapY0=row["overlap_Y0"],
                       contains_Y0=row["contains_Y0"])
            solpath = outpath.parent / f"{name}_{'m4' if args.mode=='solutions' else 'contain'}.json"
            solpath.write_text(json.dumps(sol, indent=1) + "\n")
        row["wall_s"] = round(time.time() - t0, 2)
        rows.append(row)
        print(json.dumps(row), flush=True)
    outpath.write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()
