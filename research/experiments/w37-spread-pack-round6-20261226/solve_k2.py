"""CP-SAT: two pairwise disjoint spreads in W(3,7)?  and k=4 packing.

Model: x[c][L] in {0,1}; for every color c and point p,
sum_{L contains p} x[c][L] == 1 (each color is a spread: 50 lines, every
point exactly once); for every line L, sum_c x[c][L] <= 1 (line-disjoint).

Run 1 (k=2, no symmetry breaking): the full unconstrained feasibility model.
Run 2 (k=2, x[0][0]=1): WLOG by transitivity of PSp(4,7) on the 400 lines
      (any line of the first spread can be mapped to line 0).
Run 3 (k=4, x[0][0]=1): the 4-packing / splittable m=4 model, time-boxed.
"""
import sys
sys.dont_write_bytecode = True
import json
import os
import time

from ortools.sat.python import cp_model
from common import SCR, load_geometry, P, NL


def build(k):
    lines, through = load_geometry(verbose=True)
    m = cp_model.CpModel()
    x = [[m.NewBoolVar(f"x_{c}_{L}") for L in range(NL)] for c in range(k)]
    for c in range(k):
        for p in range(P):
            m.Add(sum(x[c][L] for L in through[p]) == 1)
    for L in range(NL):
        m.Add(sum(x[c][L] for c in range(k)) <= 1)
    return m, x


def run(name, k, time_limit, symmetry, num_workers=16, log=False):
    t0 = time.time()
    m, x = build(k)
    if symmetry:
        m.Add(x[0][0] == 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = num_workers
    if log:
        solver.parameters.log_search_progress = True
        solver.parameters.log_to_stdout = True
    status = solver.Solve(m)
    dt = round(time.time() - t0, 3)
    sname = solver.StatusName(status)
    out = {"run": name, "k": k, "symmetry_x00": bool(symmetry),
           "time_limit_s": time_limit, "workers": num_workers,
           "status": sname, "wall_seconds": dt,
           "solver_wall_seconds": solver.WallTime(),
           "num_branches": solver.NumBranches(),
           "num_conflicts": solver.NumConflicts(),
           "num_booleans": len(x) * NL,
           "num_constraints": k * P + NL}
    spreads = None
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        spreads = [[L for L in range(NL) if solver.Value(x[c][L])] for c in range(k)]
        out["spreads"] = spreads
        out["sizes"] = [len(s) for s in spreads]
        # independent load / disjointness recheck
        loads = [0] * P
        for s in spreads:
            for L in s:
                for p in lines[L]:
                    loads[p] += 1
        out["loads_hist"] = {str(v): loads.count(v) for v in sorted(set(loads))}
        out["pairwise_line_disjoint"] = all(
            not (set(spreads[a]) & set(spreads[b]))
            for a in range(k) for b in range(a + 1, k))
        ok_cover = True
        for s in spreads:
            ll = [0] * P
            for L in s:
                for p in lines[L]:
                    ll[p] += 1
            ok_cover = ok_cover and len(s) == 50 and all(v == 1 for v in ll)
        out["each_color_is_spread"] = ok_cover
        print(name, "FOUND", out["sizes"], out["loads_hist"],
              "disjoint", out["pairwise_line_disjoint"], "spread", ok_cover)
    print(f"{name}: k={k} status={sname} wall={dt}s solver_wall={solver.WallTime():.3f}s "
          f"branches={solver.NumBranches()} conflicts={solver.NumConflicts()}", flush=True)
    return out


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    results = {}
    path = os.path.join(SCR, "cpsat_results.json")
    if os.path.exists(path):
        try:
            results = json.load(open(path))
        except Exception:
            results = {}
    if which in ("all", "k2_full"):
        r = run("k2_full_no_symmetry", 2,
                int(sys.argv[2]) if len(sys.argv) > 2 else 180, False,
                log=True)
        results[r["run"]] = r
        json.dump(results, open(path, "w"), indent=1)
    if which in ("all", "k2_sym"):
        r = run("k2_x00", 2,
                int(sys.argv[2]) if len(sys.argv) > 2 else 180, True,
                log=True)
        results[r["run"]] = r
        json.dump(results, open(path, "w"), indent=1)
    if which in ("all", "k4"):
        r = run("k4_x00", 4,
                int(sys.argv[2]) if len(sys.argv) > 2 else 60, True,
                log=True)
        results[r["run"]] = r
        json.dump(results, open(path, "w"), indent=1)


if __name__ == "__main__":
    main()
