"""PySAT direct CNF for reduced R-invariant 2-cover model.

Every one of the 208 constraints is exactly-2-of-8 over orbit Booleans:
- 192 non-fixed point-pair loads: 7 non-fixed line-pair orbits + 1 fixed line;
- 16 fixed-point degrees: 8 fixed lines (2-factor of K_{8,8}).
Direct CNF: all triple at-most-2 clauses + eight at-least-2 clauses per constraint.
No cardinality auxiliaries. Optionally add sound WLOG units fixing 3 edges of the 2-factor.
"""
from __future__ import annotations
import argparse, json, threading, time
from collections import deque
from pathlib import Path
import numpy as np
from pysat.solvers import Solver

HERE = Path(__file__).resolve().parent


def build_cnf(break_sym=True):
    d = np.load(HERE / "reduced_model.npz")
    M, B, D = d["M"].astype(np.int64), d["B"].astype(np.int64), d["D"].astype(np.int64)
    nx, ny = M.shape[1], B.shape[1]
    constraints = []
    for i in range(M.shape[0]):
        lits = [int(o) + 1 for o in np.nonzero(M[i])[0]] + [nx + int(l) + 1 for l in np.nonzero(B[i])[0]]
        assert len(lits) == 8
        constraints.append(lits)
    for v in range(D.shape[0]):
        lits = [nx + int(l) + 1 for l in np.nonzero(D[v])[0]]
        assert len(lits) == 8
        constraints.append(lits)
    cnf = []
    for lits in constraints:
        # at most 2: forbid every triple of true literals
        for i in range(8):
            for j in range(i + 1, 8):
                for k in range(j + 1, 8):
                    cnf.append([-lits[i], -lits[j], -lits[k]])
        # at least 2: every 7-subset must contain a true literal
        for k in range(8):
            cnf.append([lits[j] for j in range(8) if j != k])
    units = []
    if break_sym:
        n = D.shape[0]; adj = [[] for _ in range(n)]; edge = {}
        for l in range(D.shape[1]):
            a, b = np.nonzero(D[:, l])[0].tolist()
            adj[a].append(b); adj[b].append(a); edge[(a, b)] = l; edge[(b, a)] = l
        color = [-1] * n; color[0] = 0; q = deque([0])
        while q:
            a = q.popleft()
            for b in adj[a]:
                if color[b] < 0:
                    color[b] = 1 - color[a]; q.append(b)
        U = [a for a in range(n) if color[a] == 0]
        u0 = U[0]; v0, v1 = sorted(adj[u0])[:2]; u1 = sorted(a for a in adj[v0] if a != u0)[0]
        for e in (edge[(u0, v0)], edge[(u0, v1)], edge[(u1, v0)]):
            units.append(nx + e + 1)
        cnf += [[u] for u in units]
    return cnf, nx, ny, units


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--time", type=float, default=300.0)
    ap.add_argument("--tag", default=None)
    ap.add_argument("--no-break", action="store_true")
    args = ap.parse_args()
    tag = args.tag or f"sat_{args.solver}"
    cnf, nx, ny, units = build_cnf(break_sym=not args.no_break)
    print(f"[{tag}] solver={args.solver} cnf vars={nx+ny} clauses={len(cnf)} units={units} timeout={args.time}", flush=True)
    t0 = time.time()
    res = dict(tag=tag, solver=args.solver, n_vars=nx + ny, n_clauses=len(cnf), units=units,
               break_sym=not args.no_break, time_limit_s=args.time)
    try:
        with Solver(name=args.solver, bootstrap_with=cnf) as s:
            timer = threading.Timer(args.time, s.interrupt)
            timer.start()
            try:
                ans = s.solve_limited(expect_interrupt=True)
            finally:
                timer.cancel()
            elapsed = time.time() - t0
            res.update(answer=ans, elapsed=round(elapsed, 3))
            if ans is True:
                model = [v for v in s.get_model() if v > 0]
                chosen = set(model)
                xs = [1 if (i + 1) in chosen else 0 for i in range(nx)]
                ys = [1 if (nx + l + 1) in chosen else 0 for l in range(ny)]
                res.update(x_selected=[i for i, v in enumerate(xs) if v], y_selected=[i for i, v in enumerate(ys) if v])
                M = np.load(HERE / "reduced_model.npz")["M"]; B = np.load(HERE / "reduced_model.npz")["B"]; D = np.load(HERE / "reduced_model.npz")["D"]
                res.update(check_nonfixed_ok=bool(np.all(M @ np.array(xs) + B @ np.array(ys) == 2)),
                           check_fixed_ok=bool(np.all(D @ np.array(ys) == 2)), n_x=sum(xs), n_y=sum(ys))
            print(f"[{tag}] RESULT answer={ans} elapsed={elapsed:.2f}s saved", flush=True)
    except Exception as e:
        res.update(answer=None, error=f"{type(e).__name__}: {e}", elapsed=round(time.time() - t0, 3))
        print(f"[{tag}] ERROR {res['error']}", flush=True)
    (HERE / f"{tag}.json").write_text(json.dumps(res, indent=1) + "\n")
