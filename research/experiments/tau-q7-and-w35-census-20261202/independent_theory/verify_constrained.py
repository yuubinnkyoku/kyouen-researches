"""Second verification pass: the constrained minima of Theorem D, and q = 4.

Theorem D (PROOF.md): if C subset of D(x,y) u Z with Z disjoint from D blocks and
f = |C n Z| <= q-1, then |C| >= q^2+q-1+f.

The unconstrained ILP minimum over D u Z is of course still q^2+q-1 (take C in D).
So the theorem is tested by *forcing* exactly f outside points.

Also: q = 4 is even, so W(3,4) has ovoids (q^2+1 = 17 points). An ovoid is
blocking. Theorem D (and K1483) say no blocking set of size < q^2+q-1 = 19 lies
inside a double plane, so every ovoid must meet the complement of every double
plane in >= 2 points; in particular the structure theorem "|C| <= q^2+q-2
=> C in some double plane" is FALSE at q = 4.

Usage: python verify_constrained.py [--q7]
"""
from __future__ import annotations

import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from gq import Board
from verify_theory import double_pencil, find_ovoid, min_blocking

OUT = {}


def min_blocking_with_outside(B, D, Z, f_exact=None, f_atleast=None,
                              time_limit=300.0):
    """Min |C|, C subset of D u Z, blocking, with |C n Z| = f_exact (or >=)."""
    Z = sorted(Z)
    D = sorted(D)
    idx = D + Z
    pos = {p: i for i, p in enumerate(idx)}
    n = len(idx)
    rows = []
    for L in B.lines:
        row = np.zeros(n)
        for p in L:
            j = pos.get(p)
            if j is not None:
                row[j] = 1.0
        rows.append(row)
    A = np.array(rows)
    lo = np.ones(len(rows))
    hi = np.full(len(rows), np.inf)
    cons = [LinearConstraint(A, lb=lo, ub=hi)]
    # outside-count row
    r = np.zeros(n)
    for p in Z:
        r[pos[p]] = 1.0
    if f_exact is not None:
        cons.append(LinearConstraint(r.reshape(1, -1), lb=[f_exact], ub=[f_exact]))
    if f_atleast is not None:
        cons.append(LinearConstraint(r.reshape(1, -1), lb=[f_atleast],
                                     ub=[np.inf]))
    t0 = time.time()
    res = milp(c=np.ones(n), constraints=cons, integrality=np.ones(n),
               bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "presolve": True})
    secs = round(time.time() - t0, 2)
    if res.x is None:
        return {"status": res.status, "message": res.message,
                "opt": None, "seconds": secs}
    sol = sorted(idx[i] for i in range(n) if res.x[i] > 0.5)
    return {"status": res.status, "opt": int(round(res.fun)), "set": sol,
            "size": len(sol), "blocks": B.blocks(sol),
            "n_outside": len(set(sol) & set(Z)), "seconds": secs}


def run(q, n_z=2):
    t0 = time.time()
    B = Board(q)
    x = B.idx[(1, 0, 0, 0)]
    y = B.idx[(0, 0, 1, 0)]
    dp = double_pencil(B, x, y)
    D = dp["D"]
    outside = [p for p in range(B.np) if p not in D]
    z1 = outside[0]
    z2 = next((z for z in outside if z != z1 and B.line_id(z, z1) is not None),
              outside[1])
    R = {"q": q, "predicted_base": q * q + q - 1}
    for f in (1, 2):
        Z = {z1} if f == 1 else {z1, z2}
        R[f"f{f}_exact"] = min_blocking_with_outside(B, D, Z, f_exact=f)
        R[f"f{f}_predicted"] = q * q + q - 1 + f
        R[f"f{f}_Z"] = sorted(Z)
    R["f_atleast1"] = min_blocking_with_outside(B, D, {z1, z2}, f_atleast=1)
    R["seconds"] = round(time.time() - t0, 2)
    return R


def run_q4():
    t0 = time.time()
    q = 4
    from gq4 import BoardGF4
    B = BoardGF4()          # GF(4), not F_q with q prime
    x = B.idx[(1, 0, 0, 0)]
    y = B.idx[(0, 0, 1, 0)]
    dp = double_pencil(B, x, y, inv=lambda a: [None, 1, 3, 2][a])
    D = dp["D"]
    R = {"q": q, "n_points": B.np, "n_lines": B.nl, "field": "GF(4)",
         "min_in_D": min_blocking(B, D, time_limit=900),
         "predicted_q2_plus_q_minus_1": q * q + q - 1}
    t1 = time.time()
    ovo, nodes, err = find_ovoid(B, limit_nodes=3_000_000)
    R["ovoid"] = {"found": ovo is not None, "nodes": nodes,
                  "seconds": round(time.time() - t1, 2), "err": err}
    if ovo:
        R["ovoid"]["size"] = len(ovo)
        R["ovoid"]["blocks"] = B.blocks(ovo)
        R["ovoid"]["hist"] = B.hist(ovo)
        best, inside, pairs = 0, None, 0
        for a in range(B.np):
            for b in range(a + 1, B.np):
                if B.B(B.pts[a], B.pts[b]) != 0:
                    continue
                pairs += 1
                Da = B.plane_pts(a) | B.plane_pts(b)
                k = len(set(ovo) & Da)
                if k > best:
                    best = k
                if set(ovo) <= Da:
                    inside = (a, b)
        R["ovoid"]["n_collinear_pairs"] = pairs
        R["ovoid"]["max_meet_double_plane"] = best
        R["ovoid"]["min_outside_a_double_plane"] = len(ovo) - best
        R["ovoid"]["contained_in_double_plane"] = inside
        R["ovoid"]["theorem_D_predicts_min_outside"] = 2   # f<=q-1=3 -> |C|>=19,21,22 > 17
        R["ST_counterexample"] = {
            "ovoid_size": len(ovo), "q2_plus_q_minus_2": q * q + q - 2,
            "size_le_bound": len(ovo) <= q * q + q - 2,
            "not_in_any_double_plane": inside is None,
        }
    R["seconds"] = round(time.time() - t0, 2)
    return R


def main():
    for q in (2, 3, 5):
        print(f"=== q = {q} (constrained) ===", flush=True)
        R = run(q)
        OUT[f"q{q}_constrained"] = R
        print(json.dumps(R, default=str)[:900], flush=True)
    print("=== q = 4 (even, ovoid) ===", flush=True)
    R4 = run_q4()
    OUT["q4"] = R4
    print(json.dumps(R4, default=str)[:1200], flush=True)
    with open("verify_constrained.json", "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, default=str)
    print("wrote verify_constrained.json")


if __name__ == "__main__":
    main()
