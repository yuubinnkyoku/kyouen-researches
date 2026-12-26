"""SciPy/HiGHS MILP exact feasibility on reduced R-invariant 2-cover model."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csc_matrix, vstack, hstack, eye

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--time", type=float, default=600.0)
    ap.add_argument("--tag", default="highs_reduced")
    ap.add_argument("--no-break", action="store_true")
    args = ap.parse_args()
    d = np.load(HERE / "reduced_model.npz")
    M, B, D = d["M"].astype(float), d["B"].astype(float), d["D"].astype(float)
    nx, ny = M.shape[1], B.shape[1]
    A = vstack([hstack([csc_matrix(M), csc_matrix(B)]), hstack([csc_matrix((D.shape[0], nx)), csc_matrix(D)])], format="csc")
    lb = np.full(A.shape[0], 2.0); ub = np.full(A.shape[0], 2.0)
    fixed = {}
    if not args.no_break:
        # same sound symmetry breaking as run_cpsat_reduced.sym_edges
        import importlib.util
        spec = importlib.util.spec_from_file_location("rcr", HERE / "run_cpsat_reduced.py")
        # avoid importing ortools model construction: inline compute
        from collections import deque
        Dint = D.astype(int)
        n = Dint.shape[0]; adj = [[] for _ in range(n)]; edge = {}
        for l in range(Dint.shape[1]):
            a, b = np.nonzero(Dint[:, l])[0].tolist()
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
            fixed[nx + e] = 1.0
    lo = np.zeros(nx + ny); hi = np.ones(nx + ny)
    for j, v in fixed.items():
        lo[j] = hi[j] = v
    print(f"[{args.tag}] HiGHS reduced MILP vars={nx+ny} eqs={A.shape[0]} break={not args.no_break} time_limit={args.time}", flush=True)
    t0 = time.time()
    res = milp(c=np.zeros(nx + ny), integrality=np.ones(nx + ny), bounds=Bounds(lo, hi),
               constraints=LinearConstraint(A, lb, ub),
               options=dict(time_limit=args.time, presolve=True, disp=True))
    elapsed = time.time() - t0
    out = dict(tag=args.tag, status=int(res.status), message=str(res.message), elapsed=round(elapsed, 3),
               time_limit_s=args.time, break_sym=not args.no_break)
    if res.x is not None:
        xv = np.rint(res.x).astype(int)
        out.update(x_selected=[int(i) for i in np.nonzero(xv[:nx])[0]], y_selected=[int(i) for i in np.nonzero(xv[nx:])[0]])
        eq = A @ res.x
        out.update(check_eq_ok=bool(np.all(np.abs(eq - 2) < 1e-7)), max_dev=float(np.max(np.abs(eq - 2))))
    (HERE / f"{args.tag}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"[{args.tag}] RESULT status={res.status} {res.message} elapsed={elapsed:.2f}s saved", flush=True)
