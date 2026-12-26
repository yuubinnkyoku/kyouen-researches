"""OR-Tools CP-SAT exact feasibility on the reduced R-invariant 2-cover model.
x:168 non-fixed line-pair orbits; y:64 fixed lines forming a 2-factor of K_{8,8}.
208 equations: 192 point-pair loads (7 x + 1 y = 2) and 16 fixed-point degrees (sum y = 2).
Optional sound symmetry breaking: fix 3 edges of the 2-factor using PGL2(7)xPGL2(7).
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import deque
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent


def sym_edges(D):
    """Return column indices y for normalized edges (u0,v0),(u0,v1),(u1,v0) of K_{8,8}."""
    n = D.shape[0]
    adj = [[] for _ in range(n)]
    edge = {}
    for l in range(D.shape[1]):
        rows = np.nonzero(D[:, l])[0].tolist()
        assert len(rows) == 2
        a, b = rows
        adj[a].append(b); adj[b].append(a)
        edge[(a, b)] = l; edge[(b, a)] = l
    for a in range(n):
        assert len(adj[a]) == 8
    # 2-color via BFS
    color = [-1] * n
    color[0] = 0
    q = deque([0])
    while q:
        a = q.popleft()
        for b in adj[a]:
            if color[b] < 0:
                color[b] = 1 - color[a]; q.append(b)
            else:
                assert color[b] != color[a]
    U = [a for a in range(n) if color[a] == 0]
    V = [a for a in range(n) if color[a] == 1]
    assert len(U) == 8 and len(V) == 8
    u0 = U[0]
    v0, v1 = sorted(adj[u0])[:2]
    u1 = sorted(a for a in adj[v0] if a != u0)[0]
    e1, e2, e3 = edge[(u0, v0)], edge[(u0, v1)], edge[(u1, v0)]
    return dict(u0=int(u0), v0=int(v0), v1=int(v1), u1=int(u1), U=list(map(int, U)), V=list(map(int, V)),
                edge_indices=[int(e1), int(e2), int(e3)])


def build_model(break_sym=True, workers=16, time_limit=600.0, seed=1, log=True):
    d = np.load(HERE / "reduced_model.npz")
    M, B, D = d["M"].astype(np.int64), d["B"].astype(np.int64), d["D"].astype(np.int64)
    nx, ny = M.shape[1], B.shape[1]
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{o}") for o in range(nx)]
    y = [model.NewBoolVar(f"y{l}") for l in range(ny)]
    for i in range(M.shape[0]):
        terms = [x[o] for o in np.nonzero(M[i])[0]]
        terms += [y[l] for l in np.nonzero(B[i])[0]]
        assert len(terms) == 8
        model.Add(sum(terms) == 2)
    for v in range(D.shape[0]):
        terms = [y[l] for l in np.nonzero(D[v])[0]]
        assert len(terms) == 8
        model.Add(sum(terms) == 2)
    se = sym_edges(D)
    if break_sym:
        for e in se["edge_indices"]:
            model.Add(y[e] == 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = int(workers)
    solver.parameters.random_seed = int(seed)
    solver.parameters.log_search_progress = bool(log)
    return model, x, y, solver, se, M, B, D


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--time", type=float, default=600.0)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--no-break", action="store_true")
    ap.add_argument("--tag", default="cpsat_reduced")
    args = ap.parse_args()
    outfile = HERE / f"{args.tag}.json"
    t0 = time.time()
    model, x, y, solver, se, M, B, D = build_model(break_sym=not args.no_break,
                                                  workers=args.workers, time_limit=args.time, seed=args.seed)
    print(f"[{args.tag}] model built vars={len(x)+len(y)} constraints=208 break_sym={not args.no_break} sym={se['edge_indices']} workers={args.workers} time={args.time}", flush=True)
    status = solver.Solve(model)
    elapsed = time.time() - t0
    sn = solver.StatusName(status)
    res = dict(tag=args.tag, status=sn, elapsed=round(elapsed, 3), workers=args.workers,
               time_limit_s=args.time, seed=args.seed, break_sym=not args.no_break,
               sym_edges=se["edge_indices"],
               conflict_count=int(solver.NumConflicts()), branches=int(solver.NumBranches()),
               wall_time_s=float(solver.WallTime()))
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        xs = [int(solver.Value(v)) for v in x]
        ys = [int(solver.Value(v)) for v in y]
        res.update(x_selected=[i for i, v in enumerate(xs) if v], y_selected=[i for i, v in enumerate(ys) if v])
        # independent equation check
        lhs1 = M @ np.array(xs) + B @ np.array(ys)
        lhs2 = D @ np.array(ys)
        res.update(check_nonfixed_ok=bool(np.all(lhs1 == 2)), check_fixed_ok=bool(np.all(lhs2 == 2)),
                   n_x=int(sum(xs)), n_y=int(sum(ys)))
    outfile.write_text(json.dumps(res, indent=1) + "\n")
    print(f"[{args.tag}] RESULT {sn} elapsed={elapsed:.2f}s conflicts={res['conflict_count']} branches={res['branches']} saved={outfile}", flush=True)
