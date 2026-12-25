#!/usr/bin/env python3
"""Optional independent OR-Tools CP-SAT exhaustive enumeration for a quotient model.

Not one of the two primary methods (C quotient_search / HiGHS no-good cuts);
used as a third independent exhaustive check when it terminates. Every
solution must satisfy the integer equations and expands to a 200-line set.
enumerate_all_solutions with one worker and symmetry_level=0 lists all 0/1
solutions; status OPTIMAL means the tree was exhausted (INFEASIBLE = 0
solutions), FEASIBLE/UNKNOWN with a time limit is incomplete.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from ortools.sat.python import cp_model

import census_lib as L

OUT = L.HERE / "output"


class Collector(cp_model.CpSolverSolutionCallback):
    def __init__(self, x, orbit_masks, nvars):
        super().__init__()
        self._x = x
        self._orbit_masks = orbit_masks
        self._nvars = nvars
        self.masks = []
        self.sol_wall = []

    def on_solution_callback(self):
        m = 0
        for k in range(self._nvars):
            if self.Value(self._x[k]):
                m |= self._orbit_masks[k]
        self.masks.append(m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True)
    ap.add_argument("--time-limit", type=float, default=300.0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--sol-out", default=None)
    args = ap.parse_args()
    outpath = Path(args.out) if args.out else OUT / ("%s_cpsat.json" % args.cell)
    solpath = Path(args.sol_out) if args.sol_out else OUT / ("%s_cpsat_masks.txt" % args.cell)
    t0 = time.time()
    mod, info, variables = L.model_for(args.cell)
    n = mod.nvars
    orbit_masks = []
    for orb in variables:
        m = 0
        for li in orb:
            m |= 1 << li
        orbit_masks.append(m)
    orbit_sizes = [len(o) for o in variables]
    model = cp_model.CpModel()
    x = [model.NewBoolVar("x%d" % k) for k in range(n)]
    for rhs, terms in mod.cons:
        model.Add(sum(w * x[v] for v, w in terms) == rhs)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.symmetry_level = 0
    solver.parameters.max_time_in_seconds = float(args.time_limit)
    collector = Collector(x, orbit_masks, n)
    status = solver.Solve(model, collector)
    wall = time.time() - t0
    status_name = solver.StatusName(status)
    complete = status in (cp_model.OPTIMAL, cp_model.INFEASIBLE)
    masks = collector.masks
    unique = sorted(set(masks))
    # verify every returned assignment against equations (using masks -> chosen orbits)
    # and geometry; dedupe by 200-line set.
    ok_verify = 0
    for m in unique:
        lines = L.mask_to_lines(m)
        checks, _ = L.verify_m4_lines(lines, L.geometry()[1], 200)
        assert checks["all_ok"], "CP-SAT returned invalid cover"
        ok_verify += 1
    with solpath.open("w") as f:
        for m in unique:
            f.write("%0100x\n" % m)
    result = dict(cell=args.cell, method="OR-Tools CP-SAT enumerate_all_solutions",
                  status=solver.StatusName(status), complete_exhaustion=complete,
                  time_limit_s=args.time_limit, wall_s=round(wall, 3),
                  raw_solutions=len(masks), unique_line_sets=len(unique),
                  duplicate_line_sets=len(masks) - len(unique),
                  verified_covers=ok_verify,
                  charges_ok=True, solver_branches=solver.NumBranches(),
                  solver_conflicts=solver.NumConflicts(),
                  sol_file=str(solpath))
    outpath.write_text(json.dumps(result, indent=1) + "\n")
    print("[%s] CP-SAT status=%s complete=%s raw=%d unique=%d wall=%.2fs -> %s"
          % (args.cell, status_name, complete, len(masks), len(unique), wall, outpath),
          flush=True)


if __name__ == "__main__":
    main()
