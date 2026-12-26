"""Necessary conditions on fixed-line 2-factor y alone, from left-nullspace of M mod p.

If Mx + By = 2 over integers, then for every w with w^T M = 0 mod p:
   (w^T B) y = 2 sum(w) mod p.
Together with y being a 2-factor of K_{8,8}, this gives a small (64-var) necessary
subproblem. UNSAT for any p proves the full R-invariant model infeasible.
"""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
d = np.load(HERE / "reduced_model.npz")
M, B, D = d["M"].astype(np.int64), d["B"].astype(np.int64), d["D"].astype(np.int64)


def rref_mod(A, p):
    A = np.array(A, dtype=np.int64) % p
    m, n = A.shape
    piv = []; r = 0
    for c in range(n):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        col = A[:, c].copy(); rows = np.nonzero(col)[0]
        for rr in rows:
            if rr != r:
                A[rr] = (A[rr] - col[rr] * A[r]) % p
        piv.append(c); r += 1
        if r == m:
            break
    return A, piv, r


def left_null(A, p):
    AT = A.T
    R, piv, rank = rref_mod(AT, p)
    n = A.shape[0]
    free = [j for j in range(n) if j not in piv]
    bas = []
    for f in free:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for row, pc in enumerate(piv):
            v[pc] = (-R[row, f]) % p
        assert np.all((v @ A) % p == 0)
        bas.append(v)
    return np.array(bas, dtype=np.int64), rank


def constraints(p):
    LN, rank = left_null(M, p)
    C = (LN @ B) % p
    rhs = (2 * LN.sum(1)) % p
    # keep unique nonzero rows
    seen = set(); rows = []
    for c, r in zip(C.tolist(), rhs.tolist()):
        key = (tuple(c), int(r))
        if any(c) and key not in seen:
            seen.add(key); rows.append((c, int(r)))
    return rows, len(LN), rank


def solve_y(primes, time_limit=120.0, workers=8, seed=1, tag="y_only"):
    model = cp_model.CpModel()
    y = [model.NewBoolVar(f"y{l}") for l in range(64)]
    for v in range(16):
        model.Add(sum(y[l] for l in np.nonzero(D[v])[0]) == 2)
    info = {}
    for p in primes:
        rows, nl, rank = constraints(p)
        info[p] = dict(rankM=rank, left_null=nl, unique_constraints=len(rows))
        for ri, (c, r) in enumerate(rows):
            expr = sum(int(c[l]) * y[l] for l in range(64) if c[l])
            t = model.NewIntVar(0, p - 1, f"t_{p}_{ri}")
            model.AddModuloEquality(t, expr, p)
            model.Add(t == r)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = int(workers)
    solver.parameters.random_seed = int(seed)
    solver.parameters.log_search_progress = False
    t0 = time.time(); status = solver.Solve(model); el = time.time() - t0
    res = dict(tag=tag, primes=list(primes), status=solver.StatusName(status), elapsed=round(el, 3),
               conflicts=int(solver.NumConflicts()), branches=int(solver.NumBranches()), info=info)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        ys = [int(solver.Value(v)) for v in y]
        res["y_selected"] = [i for i, v in enumerate(ys) if v]
        # verify degree and modular constraints
        res["deg_ok"] = bool(np.all(D @ np.array(ys) == 2))
        res["n_y"] = int(sum(ys))
        okmods = {}
        for p in primes:
            rows, _, _ = constraints(p)
            okmods[str(p)] = bool(all(sum(c[l] * ys[l] for l in range(64)) % p == r for c, r in rows))
        res["mod_constraints_ok"] = okmods
    (HERE / f"{tag}.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1), flush=True)
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--primes", default="2,3")
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--tag", default="y_only")
    args = ap.parse_args()
    solve_y([int(x) for x in args.primes.split(",")], time_limit=args.time, workers=args.workers, tag=args.tag)
