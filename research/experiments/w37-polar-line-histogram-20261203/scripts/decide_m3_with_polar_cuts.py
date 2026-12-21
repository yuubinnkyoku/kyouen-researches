"""Decide BLP Q9.1 with the polar-pair theorem used as valid inequalities.

Three feasibility models for a 3-ovoid S of W(3,7) (x in {0,1}^400, one variable per point):

  base      :  sum_{p in L} x_p = 3   for all 400 isotropic lines L
  cuts      :  base  +  sum_{p in L} x_p <= 6  for all 2450 polar lines L
                       (Theorem PP: |S & L| + |S & L^perp| = 2m = 6, so |S & L| <= 6)
  cuts+card :  cuts  +  sum_p x_p = 150

The first two are the same *integer* problem (the polar inequality is valid for every
3-ovoid), so if HiGHS proves either infeasible then W(3,7) has no 3-ovoid; if either
returns a feasible 0/1 point that point is a 3-ovoid.  The point of the run is to see
whether the polarity inequalities move the solver, since every adjacency-matrix-based
relaxation is known to be blind (K1520, K1521).

Usage: python decide_m3_with_polar_cuts.py --model cuts --time 240
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w37geom import build  # noqa: E402


def incidence(rows, n_pts):
    """0/1 matrix with one row per line (list of point ids)."""
    data, indices, indptr = [], [], [0]
    for L in rows:
        for p in sorted(L):
            indices.append(p)
            data.append(1.0)
        indptr.append(len(indices))
    return csr_matrix((data, indices, indptr), shape=(len(rows), n_pts))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--model", choices=["base", "cuts", "cuts+card"], default="cuts")
    ap.add_argument("--time", type=float, default=240.0)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    q, m = args.q, args.m
    pts, iso, pol = build(q)
    n = len(pts)
    print(f"q={q} m={m}: {n} points, {len(iso)} isotropic, {len(pol)} polar lines", flush=True)

    A_iso = incidence(iso, n)
    rows, lb, ub = [], [], []
    rows.append(A_iso)
    lb += [m] * len(iso)
    ub += [m] * len(iso)
    n_cut = 0
    if args.model in ("cuts", "cuts+card"):
        A_pol = incidence(pol, n)
        rows.append(A_pol)
        lb += [-np.inf] * len(pol)
        ub += [2 * m] * len(pol)
        n_cut = len(pol)
    if args.model == "cuts+card":
        A_card = csr_matrix(np.ones((1, n)))
        rows.append(A_card)
        lb.append(m * (q * q + 1))
        ub.append(m * (q * q + 1))
    A = rows[0] if len(rows) == 1 else __import__("scipy.sparse", fromlist=["vstack"]).vstack(rows, format="csr")
    cons = LinearConstraint(A, np.array(lb, dtype=float), np.array(ub, dtype=float))
    c = np.zeros(n)

    print(f"model={args.model}: {A.shape[0]} rows, {n_cut} polar cuts, time limit {args.time}s",
          flush=True)
    res = milp(c=c, constraints=cons, integrality=np.ones(n),
               bounds=Bounds(0, 1),
               options={"time_limit": args.time, "mip_rel_gap": 0.0, "disp": False})
    print("status", res.status, res.message, flush=True)
    rep = {"q": q, "m": m, "model": args.model, "rows": int(A.shape[0]),
           "polar_cuts": n_cut, "time_limit": args.time,
           "status": int(res.status), "message": str(res.message),
           "found": res.x is not None}
    if res.x is not None:
        S = [i for i in range(n) if res.x[i] > 0.5]
        ks = sorted({len(L & set(S)) for L in iso})
        rep["size"] = len(S)
        rep["isotropic_intersections"] = ks
        rep["is_3ovoid"] = ks == [m]
        if rep["is_3ovoid"]:
            rep["S"] = S
        pol_ks = sorted({len(L & set(S)) for L in pol})
        rep["polar_intersections"] = pol_ks
        print(f"  candidate: |S|={len(S)} isotropic types={ks} polar types={pol_ks}", flush=True)
    print(f"  -> {'INFEASIBLE (no 3-ovoid)' if res.status == 2 else 'feasible/other'}", flush=True)

    if args.out:
        Path(args.out).write_text(json.dumps(rep, indent=1), encoding="utf-8")
        print("wrote", args.out)


if __name__ == "__main__":
    main()
