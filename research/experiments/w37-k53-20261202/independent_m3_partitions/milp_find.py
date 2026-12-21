"""Exact MIP search for m-ovoids of W(3,7) (HiGHS via scipy.optimize.milp).

Modes
  --m M            target multiplicity
  --forbid F       json file with list of point ids forbidden (=0)
  --require R      json file with list of point ids forced to 1
  --tl SECONDS     time limit
  --out FILE       write solution

A m-ovoid of W(3,7): 0/1 vector x with sum_{p in L} x_p = M for all 400 lines.
"""
import argparse
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import LinearConstraint, Bounds, milp
from scipy.sparse import csr_matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gq import Board


def incidence(b):
    rows, cols = [], []
    for li, L in enumerate(b.lines):
        for p in L:
            rows.append(li)
            cols.append(p)
    data = np.ones(len(rows))
    return csr_matrix((data, (rows, cols)), shape=(b.nl, b.np))


def solve(m, forbid=(), require=(), tl=60.0, seed=0):
    b = Board(7)
    A = incidence(b)
    lb = np.full(b.np, 0.0)
    ub = np.full(b.np, 1.0)
    for p in forbid:
        ub[p] = 0.0
    for p in require:
        lb[p] = 1.0
    if lb.sum() > m * (b.q ** 2 + 1):
        return {"status": "infeasible-by-weight", "m": m}
    cons = [LinearConstraint(A, np.full(b.nl, float(m)), np.full(b.nl, float(m)))]
    c = np.zeros(b.np)
    t0 = time.time()
    res = milp(c=c, constraints=cons, integrality=np.ones(b.np),
               bounds=Bounds(lb, ub),
               options={"time_limit": tl, "mip_rel_gap": 0.0, "presolve": True,
                        "disp": False})
    dt = time.time() - t0
    out = {"m": m, "status": res.status, "message": res.message,
           "seconds": round(dt, 2), "fun": None, "support": None}
    if res.x is not None:
        xs = [int(round(v)) for v in res.x]
        out["support"] = [i for i, v in enumerate(xs) if v == 1]
        out["size"] = len(out["support"])
        ok, hist, bad = b.verify_movoid(out["support"], m)
        out["verified"] = ok
        out["hist"] = {str(k): v for k, v in hist.items()}
        out["bad_lines"] = bad[:20]
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--forbid", default=None)
    ap.add_argument("--require", default=None)
    ap.add_argument("--tl", type=float, default=60.0)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    f = json.load(open(a.forbid)) if a.forbid else []
    r = json.load(open(a.require)) if a.require else []
    res = solve(a.m, f, r, a.tl)
    print(json.dumps({k: v for k, v in res.items() if k != "support"}))
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)
    elif res.get("support"):
        json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                         f"sol_m{a.m}.json"), "w"), indent=1)
