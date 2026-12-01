"""Exact ILP (scipy.optimize.milp / HiGHS) for blocking sets of W(3,7).

Model (binaries x_p, p = 0..399):
  (1) every line L:            1 <= sum_{p in L} x_p <= cap        [400 rows]
  (2) sum_p x_p = k                                              [min form: objective]
  (3) x_0 = 1                  (PSp(4,7) is transitive on points; verified)
  (4) optional profile z_{L,j} (j = 1..cap), binary:
        sum_j z_{L,j} = 1                                        [400 rows]
        sum_{p in L} x_p = sum_j j z_{L,j}                       [400 rows]
        sum_L sum_{j>=2} (j-1) z_{L,j} = 8k-400                  [1 row]

The cap is the spread cut: for every line L there is a spread (q^2+1 = 50
disjoint lines covering all points) through L, and a blocking set C of size k
satisfies  k = sum_{i=1..50} |C cap L_i| >= |C cap L| + 49,  so |C cap L| <= k-49.

Usage:
  python ilp_blocking.py --k 53 --cap 4 --profile 1 --time-limit 600 --out res_k53.json
  python ilp_blocking.py --form min --cap 6 --time-limit 600 --out res_min.json
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

OUT = Path(__file__).resolve().parent

LINES = None
SPREAD = None
N = None
NL = None


def load(q):
    """Load the geometry for W(3,q) and set the module globals."""
    global LINES, SPREAD, N, NL
    G = np.load(OUT / f"geom_q{q}.npz" if q != 7 else OUT / "geom.npz")
    LINES = G["lines"]
    SPREAD = G["spread"]
    N = int(G["pts"].shape[0])
    NL = int(LINES.shape[0])


def build(k, cap, profile):
    rows, cols, vals, lb, ub = [], [], [], [], []
    r = 0

    def add(entries, lo, hi):
        nonlocal r
        for c, v in entries:
            rows.append(r)
            cols.append(c)
            vals.append(v)
        lb.append(lo)
        ub.append(hi)
        r += 1

    # (1) per-line cover + cap
    for li in range(NL):
        add([(int(p), 1.0) for p in LINES[li]], 1.0, float(cap))
    # (2) total
    if k is not None:
        add([(p, 1.0) for p in range(N)], float(k), float(k))
    # (4) profile
    if profile:
        off = N
        for li in range(NL):
            zs = [(off + li * cap + (j - 1), 1.0) for j in range(1, cap + 1)]
            add(zs, 1.0, 1.0)
            entries = [(int(p), 1.0) for p in LINES[li]]
            entries += [(off + li * cap + (j - 1), -float(j)) for j in range(1, cap + 1)]
            add(entries, 0.0, 0.0)
        if k is not None:
            add([(off + li * cap + (j - 1), float(j - 1))
                 for li in range(NL) for j in range(2, cap + 1)],
                float(8 * k - 400), float(8 * k - 400))
    nvar = N + (NL * cap if profile else 0)
    A = coo_matrix((vals, (rows, cols)), shape=(r, nvar)).tocsr()
    return A, np.array(lb), np.array(ub), nvar


def verify(xs, k):
    """Recompute line intersections straight from the geometry."""
    x = np.zeros(N, dtype=int)
    x[list(xs)] = 1
    inter = np.zeros(NL, dtype=int)
    for li in range(NL):
        inter[li] = x[LINES[li]].sum()
    hist = {int(j): int((inter == j).sum()) for j in sorted(set(inter.tolist()))}
    ok_block = bool(inter.min() >= 1)
    ok_size = int(x.sum()) == k
    return {
        "size": int(x.sum()),
        "blocking": ok_block,
        "uncovered_lines": int((inter == 0).sum()),
        "min_intersection": int(inter.min()),
        "max_intersection": int(inter.max()),
        "histogram_j_to_count": hist,
        "excess_sum": int(sum((j - 1) * c for j, c in hist.items())),
        "excess_target_8k_minus_400": int(8 * k - 400),
        "size_matches_k": ok_size,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--k", type=int, default=None)
    ap.add_argument("--form", choices=["fix", "min"], default="fix")
    ap.add_argument("--cap", type=int, required=True)
    ap.add_argument("--profile", type=int, default=0)
    ap.add_argument("--x0", type=int, default=1)
    ap.add_argument("--time-limit", type=float, default=600.0)
    ap.add_argument("--two-pencil", type=str, default=None,
                    help="x,y coordinates (4 ints each, 8 comma separated): restrict to perp(x) u perp(y)")
    ap.add_argument("--obj", choices=["zero", "sum", "random"], default=None)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    load(a.q)
    k = a.k if a.form == "fix" else None
    A, lb, ub, nvar = build(k, a.cap, bool(a.profile))
    integ = np.ones(nvar)
    lo = np.zeros(nvar)
    hi = np.ones(nvar)
    if a.x0:
        lo[0] = hi[0] = 1.0
    subset = None
    if a.two_pencil:
        vals = [int(t) for t in a.two_pencil.split(",")]
        xpt, ypt = vals[:4], vals[4:]
        Q = 7
        def Bf(u, v):
            return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2]) % Q
        P = np.load(OUT / "geom.npz")["pts"]
        subset = [p for p in range(N) if Bf(P[p], xpt) == 0 or Bf(P[p], ypt) == 0]
        for p in range(N):
            if p not in subset:
                lo[p] = hi[p] = 0.0
        print(f"two-pencil restriction: |perp(x) u perp(y)| = {len(subset)}")
    c = np.zeros(nvar)
    mode = a.obj or ("sum" if a.form == "min" else "zero")
    if mode == "sum":
        c[:N] = 1.0
    elif mode == "random":
        rng = np.random.default_rng(a.seed)
        c[:N] = rng.integers(1, 100, N).astype(float)

    t0 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lb, ub),
               integrality=integ, bounds=Bounds(lo, hi),
               options={"time_limit": a.time_limit, "mip_rel_gap": 0.0,
                        "disp": True, "presolve": True})
    dt = time.time() - t0

    out = {
        "q": a.q,
        "case": f"form={a.form} q={a.q} k={k} cap={a.cap} profile={bool(a.profile)} x0={a.x0} obj={mode}",
        "n_vars": int(nvar),
        "n_rows": int(A.shape[0]),
        "subset_size": None if subset is None else len(subset),
        "status": int(res.status),
        "status_meaning": {0: "optimal", 1: "iteration/time limit",
                           2: "infeasible", 3: "unbounded", 4: "other"}.get(int(res.status), "?"),
        "message": str(res.message),
        "seconds": round(dt, 2),
        "reported_objective": None if res.fun is None else float(res.fun),
        "mip_node_count": None if getattr(res, "mip_node_count", None) is None else int(res.mip_node_count),
        "mip_dual_bound": None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound),
        "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap),
    }
    if res.x is not None:
        xs = [i for i in range(N) if res.x[i] > 0.5]
        out["point_set"] = xs
        kk = k if k is not None else len(xs)
        out["verification"] = verify(xs, kk)
    print(json.dumps({kk2: vv for kk2, vv in out.items() if kk2 != "point_set"}, indent=2))
    (OUT / a.out).write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
