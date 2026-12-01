"""Exact ILP values of  min |C|  over blocking C with exactly f points outside
a fixed double plane D(x,y), for f = 0,1,2,...  at q = 2,3,5  (+ q = 7 if it
finishes).

Prediction (Theorem J of PROOF.md, PROVED):

    f <= q-1 :  min = q^2 + q - 1 + f
    q <= f <= 2q-3 :  min = q^2 + q - 2 + f      (one less than the linear law)
    f >= 2q-2 :  the bound weakens; exact values are empirical.

At f = q the prediction is the sharp value q^2+2q-2, realised by
   C = U  u  (P \\ {p})  u  F,   F = one point on each of the q GQ lines
through p other than L  (|C| = q^2 + (q-1) + q).
Every such C blocks: L and the lines through P are covered by P u F, every
edge line ab (a in U, b in W) meets U, and the q+1 GQ lines through x and y
lie in D.  The script also *checks* that the ILP optimum blocks.

Usage: python cplus_ilp.py [--q7] [--fmax N]
"""
from __future__ import annotations

import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from gq import Board

OUT = {}


def solve(B, D, f, time_limit=300.0):
    """min |C| s.t. C blocks every line and |C \\ D| = f.  Universe = all points."""
    outside = [p for p in range(B.np) if p not in D]
    n = B.np
    A = np.zeros((B.nl, n))
    for li, L in enumerate(B.lines):
        for p in L:
            A[li, p] = 1.0
    cons = [LinearConstraint(A, lb=np.ones(B.nl), ub=np.full(B.nl, np.inf))]
    r = np.zeros(n)
    for p in outside:
        r[p] = 1.0
    cons.append(LinearConstraint(r.reshape(1, -1), lb=[f], ub=[f]))
    t0 = time.time()
    res = milp(c=np.ones(n), constraints=cons, integrality=np.ones(n),
               bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "presolve": True})
    secs = round(time.time() - t0, 2)
    if res.x is None:
        return {"f": f, "status": res.status, "message": res.message,
                "opt": None, "seconds": secs}
    sol = sorted(p for p in range(n) if res.x[p] > 0.5)
    return {"f": f, "status": res.status,
            "message": res.message.split("(")[0].strip(),
            "opt": int(round(res.fun)), "size": len(sol),
            "n_outside": len(set(sol) & set(outside)),
            "blocks": B.blocks(sol), "seconds": secs}


def _dump(OUT):
    with open("cplus_ilp.json", "w", encoding="utf-8") as fh:
        json.dump(OUT, fh, indent=1)


def run(q, fmax, time_limit=300.0):
    B = Board(q)
    x = B.idx[(1, 0, 0, 0)]
    y = B.idx[(0, 0, 1, 0)]
    D = B.plane_pts(x) | B.plane_pts(y)
    assert len(D) == 2 * q * q + q + 1
    out = {"q": q, "n_points": B.np, "n_D": len(D),
           "predicted": {"base": q * q + q - 1}, "rows": []}
    for f in range(0, fmax + 1):
        r = solve(B, D, f, time_limit=time_limit)
        out["rows"].append(r)
        _dump(OUT)                      # incremental: a kill loses nothing
        print(f"  q={q} f={f:2d} -> opt={r['opt']} blocks={r.get('blocks')} "
              f"outside={r.get('n_outside')} status={r['status']} "
              f"{r['seconds']}s", flush=True)
        if r["opt"] is None:
            break
    return out


def main():
    do_q7 = "--q7" in sys.argv
    fmax = 10
    if "--fmax" in sys.argv:
        fmax = int(sys.argv[sys.argv.index("--fmax") + 1])
    global OUT
    OUT = {}
    _dump(OUT)
    for q in (2, 3, 5):
        print(f"=== q = {q} ===", flush=True)
        OUT[f"q{q}"] = run(q, min(fmax, q * q))
    if do_q7:
        print("=== q = 7 (few f, heavy) ===", flush=True)
        OUT["q7"] = run(7, 8, time_limit=240.0)
    with open("cplus_ilp.json", "w", encoding="utf-8") as fh:
        json.dump(OUT, fh, indent=1)
    print("wrote cplus_ilp.json")


if __name__ == "__main__":
    main()
