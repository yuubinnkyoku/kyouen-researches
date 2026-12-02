"""LP relaxation bound of the exact CP model used in cpsat_tau.py (GLOP, from ortools).

Answers: does the spread cut / perp cut / x0=1 raise the LP bound above the trivial
400/8 = 50?  (If not, no branch-and-bound pruning from bounds is available and the
whole gap 50 -> 53/54/55 must be closed by search.)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cpsat_tau import build, perp_sets  # noqa: E402
from ortools.linear_solver import pywraplp  # noqa: E402


def lp(q, x0_fixed=True, spread=True, perp_cut=True, k=None):
    pts, lines, _ = build(q)
    n = len(pts)
    perps = perp_sets(q, pts, lines)
    s = pywraplp.Solver.CreateSolver("GLOP")
    s.SetTimeLimit(120000)
    x = [s.NumVar(0.0, 1.0, f"x{p}") for p in range(n)]
    for L in lines:
        c = s.Constraint(1.0, s.infinity())
        for p in L:
            c.SetCoefficient(x[p], 1.0)
    if spread:
        for L in lines:
            sL = set(L)
            c = s.Constraint(q * q, s.infinity())
            for p in range(n):
                if p not in sL:
                    c.SetCoefficient(x[p], 1.0)
    if perp_cut:
        for p in range(n):
            c = s.Constraint(q + 1, s.infinity())
            for r in perps[p]:
                if r != p:
                    c.SetCoefficient(x[r], 1.0)
            c.SetCoefficient(x[p], q + 1)
    if x0_fixed:
        c = s.Constraint(1.0, 1.0)
        c.SetCoefficient(x[0], 1.0)
    if k is not None:
        c = s.Constraint(-s.infinity(), float(k))
        for p in range(n):
            c.SetCoefficient(x[p], 1.0)
    obj = s.Objective()
    for p in range(n):
        obj.SetCoefficient(x[p], 1.0)
    obj.SetMinimization()
    st = s.Solve()
    name = {pywraplp.Solver.OPTIMAL: "OPTIMAL", pywraplp.Solver.INFEASIBLE: "INFEASIBLE",
            pywraplp.Solver.FEASIBLE: "FEASIBLE", pywraplp.Solver.ABNORMAL: "ABNORMAL"}.get(st, str(st))
    out = {"q": q, "x0_fixed": x0_fixed, "spread_cut": spread, "perp_cut": perp_cut,
           "k_cap": k, "status": name,
           "lp_min_sum_x": (round(obj.Value(), 4) if st == pywraplp.Solver.OPTIMAL else None),
           "lp_feasible_at_k": st != pywraplp.Solver.INFEASIBLE}
    if st == pywraplp.Solver.OPTIMAL and k is not None:
        nz = sum(1 for p in range(n) if x[p].solution_value() > 1e-9)
        loads = [sum(x[p].solution_value() for p in L) for L in lines]
        out["n_nonzero"] = nz
        out["load_min"] = round(min(loads), 3)
        out["load_max"] = round(max(loads), 3)
    return out


if __name__ == "__main__":
    res = []
    for q in (3, 5, 7):
        res.append(lp(q, x0_fixed=False, spread=False, perp=False))
        res.append(lp(q, x0_fixed=False, spread=True, perp=True))
        res.append(lp(q, x0_fixed=True, spread=True, perp=True))
    for q, k in ((7, 53), (7, 54), (7, 55), (5, 28)):
        res.append(lp(q, x0_fixed=True, spread=True, perp=True, k=k))
    print(json.dumps(res, indent=1))
    Path(Path(__file__).resolve().parent / "lp_bounds.json").write_text(
        json.dumps(res, indent=1), encoding="utf-8")
