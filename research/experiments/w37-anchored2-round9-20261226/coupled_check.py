#!/usr/bin/env python3
"""Independent coupled check: two opposite-oriented anchored 2-covers.

X = R union U (contains R, avoids A), Y = A union V (contains A, avoids R),
where U,V are subsets of the same 352 neutral lines and U∩V=empty.
Both U,V satisfy the SAME residual demand because A and R have equal incidence.
Find whether a disjoint pair exists; also probe whether a neutral line is forced
in every single residual completion (which would immediately rule it out).
"""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402


def main():
    from ortools.sat.python import cp_model
    geo = common.Geo()
    dR = geo.anchored("R")
    dA = geo.anchored("A")
    assert dR["free"] == dA["free"] and dR["demand"] == dA["demand"]
    free = dR["free"]
    n = len(free)
    rows = dR["rows"]

    def base_model():
        m = cp_model.CpModel()
        x = [m.NewBoolVar(f"x{k}") for k in range(n)]
        for coef, d in rows:
            m.Add(sum(x[k] for k in coef) == d)
        return m, x

    # 1. coupled disjoint pair
    t0 = time.time()
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{k}") for k in range(n)]
    y = [m.NewBoolVar(f"y{k}") for k in range(n)]
    for coef, d in rows:
        m.Add(sum(x[k] for k in coef) == d)
        m.Add(sum(y[k] for k in coef) == d)
    for k in range(n):
        m.Add(x[k] + y[k] <= 1)
    s = cp_model.CpSolver()
    s.parameters.num_search_workers = 8
    s.parameters.max_time_in_seconds = 120.0
    st = s.Solve(m)
    coupled = dict(status=s.StatusName(st), wall=round(time.time() - t0, 3),
                   wall_solver=round(s.WallTime(), 3), conflicts=s.NumConflicts(), branches=s.NumBranches())
    print("COUPLED", coupled, flush=True)
    if s.StatusName(st) in ("OPTIMAL", "FEASIBLE"):
        U = sorted(free[k] for k in range(n) if s.Value(x[k]) == 1)
        V = sorted(free[k] for k in range(n) if s.Value(y[k]) == 1)
        X = sorted(geo.R + U)
        Y = sorted(geo.A + V)
        coupled.update(U=U, V=V, X=X, Y=Y, inter=sorted(set(X) & set(Y)),
                       okX=geo.verify(X)["ok"], okY=geo.verify(Y)["ok"],
                       ovX=geo.overlap_y0(X), ovY=geo.overlap_y0(Y),
                       labelX=geo.profile(X)["profile_label"], labelY=geo.profile(Y)["profile_label"])
        (HERE / "out" / "coupled_SAT_witness.json").write_text(json.dumps(coupled, indent=1) + "\n")
        print("FOUND COUPLED PAIR! X ov", coupled["ovX"], "Y ov", coupled["ovY"], flush=True)

    # 2. backbone probe of single residual completion
    found = []
    m0, x0 = base_model()
    s0 = cp_model.CpSolver()
    s0.parameters.num_search_workers = 8
    s0.parameters.max_time_in_seconds = 20.0
    st0 = s0.Solve(m0)
    if s0.StatusName(st0) in ("OPTIMAL", "FEASIBLE"):
        one = [free[k] for k in range(n) if s0.Value(x0[k]) == 1]
        print("single completion found size", len(one), flush=True)
        for k in range(n):
            if s0.Value(x0[k]) != 1:
                continue
            m1, x1 = base_model()
            m1.Add(x1[k] == 0)
            s1 = cp_model.CpSolver()
            s1.parameters.num_search_workers = 8
            s1.parameters.max_time_in_seconds = 15.0
            st1 = s1.Solve(m1)
            nm = s1.StatusName(st1)
            if nm == "INFEASIBLE":
                found.append(free[k])
                print("  forced neutral line", free[k], "INFEASIBLE without it", flush=True)
            elif nm not in ("OPTIMAL", "FEASIBLE"):
                print("  line", free[k], "without it", nm, flush=True)
    out = dict(coupled=coupled, forced_neutral_lines=found,
               note="A neutral line forced in every residual completion would make disjoint U,V impossible.")
    (HERE / "out" / "coupled_check.json").write_text(json.dumps(out, indent=1) + "\n")
    print("forced neutral lines", found, flush=True)


if __name__ == "__main__":
    main()
