"""Calibration with OR-Tools CP-SAT:  alpha(H(q)) = 6 (q=3), 17 (q=5).
Exact: CP-SAT proves the optimum (status OPTIMAL) on these controls.
"""
import json, time
from build import build, chart
from ortools.sat.python import cp_model


def solve(q, time_limit=120.0):
    POINTS, IDX, LINES, adj = build(q)
    coord, Hg, mism = chart(q, adj, POINTS)
    keys = sorted(Hg)
    idx = {c: i for i, c in enumerate(keys)}
    E = [(idx[c], idx[d]) for c in keys for d in Hg[c] if idx[c] < idx[d]]
    n = len(keys)
    t0 = time.time()
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(n)]
    for u, v in E:
        m.AddBoolOr([x[u].Not(), x[v].Not()])
    m.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_limit
    s.parameters.num_workers = 4
    st = s.Solve(m)
    W = [i for i in range(n) if s.Value(x[i])]
    Es = {tuple(sorted(e)) for e in E}
    bad = sum(1 for i in range(len(W)) for j in range(i + 1, len(W))
              if tuple(sorted((W[i], W[j]))) in Es)
    return dict(q=q, n=n, m=len(E), chart_mismatch=mism, status=s.StatusName(st),
                alpha=len(W), witness_edges_inside=bad,
                objective=s.ObjectiveValue(), bound=s.BestObjectiveBound(),
                wall=round(time.time() - t0, 2))


if __name__ == "__main__":
    out = [solve(3), solve(5)]
    for r in out:
        print(json.dumps(r))
    open("calibration_cpsat.json", "w").write(json.dumps(out, indent=1))
