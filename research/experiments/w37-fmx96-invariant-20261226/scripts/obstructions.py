#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Two independent solvers (SciPy/HiGHS MILP and OR-Tools CP-SAT) for the
obstructions involving the four A-invariant 3-ovoids M3 of Q(4,7):

  contained_m1 : does M3 contain a 1-ovoid?          sum_{p in M3 cap L} x_p = 1
  contained_m2 : does M3 contain a 2-ovoid?          sum_{p in M3 cap L} x_p = 2
  disjoint_m1  : is there a 1-ovoid disjoint from M3? sum_{p in (Q\\M3) cap L} x_p = 1
  disjoint_m3  : is there a 3-ovoid disjoint from M3? sum_{p in (Q\\M3) cap L} x_p = 3

All variables are 0/1.  Every line constraint is included (400 equalities).
For each problem all variables are free (no symmetry breaking).

Run:
    python scripts/obstructions.py
Writes:
    output/obstructions.json
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

import hashlib
import importlib.util
import json
import os
import time
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix


HERE = Path(__file__).resolve().parent
EXP = HERE.parent
ROOT = EXP.parents[2]
OUT = EXP / "output"
TRACKED_SCRIPT = ROOT / "research/experiments/q47-fmx-three-ovoid-20261205/scripts/fmx_q47.py"
CENSUS = OUT / "fmx96_census.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_tracked_fmx():
    spec = importlib.util.spec_from_file_location("fmx_q47_tracked", str(TRACKED_SCRIPT))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def solve_highs(line_idx, selected, rhs, time_limit=60.0):
    """0/1 variables on selected points, one equality per Q line."""
    sel = sorted(selected)
    pos = {i: k for k, i in enumerate(sel)}
    selset = set(sel)
    rows, cols, vals = [], [], []
    for li, lidx in enumerate(line_idx):
        ent = [i for i in lidx if i in selset]
        for i in ent:
            rows.append(li)
            cols.append(pos[i])
            vals.append(1.0)
    mat = csc_matrix((vals, (rows, cols)), shape=(len(line_idx), len(sel)))
    b = np.full(len(line_idx), float(rhs))
    t0 = time.time()
    res = milp(
        c=np.zeros(len(sel)),
        integrality=np.ones(len(sel)),
        bounds=Bounds(0.0, 1.0),
        constraints=LinearConstraint(mat, b, b),
        options={"time_limit": float(time_limit), "presolve": True, "disp": False},
    )
    dt = time.time() - t0
    witness = None
    if res.x is not None:
        witness = [sel[k] for k in range(len(sel)) if res.x[k] > 0.5]
    return {
        "solver": "SciPy scipy.optimize.milp (HiGHS)",
        "status_code": int(res.status),
        "status": "optimal_feasible" if res.status == 0 else
                  ("infeasible" if res.status == 2 else str(res.message)),
        "message": str(res.message),
        "time_s": round(dt, 3),
        "witness_indices": witness,
        "witness_size": None if witness is None else len(witness),
        "num_variables": len(sel),
        "num_equalities": len(line_idx),
    }


def solve_cpsat(lines_of_indices, selected, rhs, time_limit=60.0, workers=8):
    from ortools.sat.python import cp_model

    sel = sorted(selected)
    pos = {i: k for k, i in enumerate(sel)}
    selset = set(sel)
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x_{k}") for k in range(len(sel))]
    for lidx in lines_of_indices:
        ent = [pos[i] for i in lidx if i in selset]
        model.Add(sum(x[k] for k in ent) == rhs)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = workers
    solver.parameters.max_time_in_seconds = float(time_limit)
    t0 = time.time()
    status = solver.Solve(model)
    dt = time.time() - t0
    name = solver.StatusName(status)
    witness = None
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        witness = [sel[k] for k in range(len(sel)) if solver.Value(x[k])]
    return {
        "solver": "OR-Tools CP-SAT",
        "status": name,
        "status_is_exact_infeasible": status == cp_model.INFEASIBLE,
        "time_s": round(dt, 3),
        "witness_indices": witness,
        "witness_size": None if witness is None else len(witness),
        "num_variables": len(sel),
        "num_equalities": len(lines_of_indices),
        "num_search_workers": workers,
        "time_limit_s": time_limit,
    }


def main():
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    t_start = time.time()
    fmx = load_tracked_fmx()
    Q = fmx.quadric_points()
    lines = fmx.quadric_lines(Q)
    pidx = {p: i for i, p in enumerate(Q)}
    line_idx = [tuple(pidx[p] for p in line) for line in lines]
    line_sets = [frozenset(li) for li in line_idx]
    assert len(Q) == 400 and len(lines) == 400 and all(len(s) == 8 for s in line_sets)

    census = json.loads(CENSUS.read_text(encoding="utf-8"))
    m3_objects = census["A_invariant_m3_objects"]
    assert len(m3_objects) == 4
    all_idx = set(range(400))

    specs = [
        ("contained_m1", "M3", 1,
         "a 1-ovoid (50 points) contained in M3: |O cap L|=1 for every line"),
        ("contained_m2", "M3", 2,
         "a 2-ovoid (100 points) contained in M3: |Z cap L|=2 for every line"),
        ("disjoint_m1", "Q\\M3", 1,
         "a 1-ovoid disjoint from M3: |O cap L|=1 for every line"),
        ("disjoint_m3", "Q\\M3", 3,
         "a 3-ovoid disjoint from M3: |M' cap L|=3 for every line"),
    ]
    records = []
    witnesses = []
    for o in m3_objects:
        name = o["name"]
        M = set(o["point_indices"])
        assert len(M) == 150
        assert Counter(len(M & ls) for ls in line_sets) == {3: 400}
        for tag, side, rhs, desc in specs:
            selected = M if side == "M3" else (all_idx - M)
            # sanity on row lengths
            lengths = Counter(sum(1 for i in lidx if i in selected) for lidx in line_idx)
            expected_len = 3 if side == "M3" else 5
            assert set(lengths) == {expected_len}, (name, side, lengths)
            print(f"[{name}] {tag}: {desc}  (vars={len(selected)}, each line offers {expected_len})", flush=True)
            h = solve_highs(line_idx, selected, rhs)
            c = solve_cpsat(line_idx, selected, rhs)
            both_infeasible = (h["status"] == "infeasible") and c["status_is_exact_infeasible"]
            rec = {
                "m3": name,
                "problem": tag,
                "description": desc,
                "selected_side": side,
                "rhs": rhs,
                "num_variables": len(selected),
                "num_equalities": 400,
                "points_per_line_available_min": min(lengths),
                "points_per_line_available_max": max(lengths),
                "highs": h,
                "cpsat": c,
                "both_solvers_infeasible": both_infeasible,
            }
            records.append(rec)
            print(f"    HiGHS: {h['status']} ({h['time_s']}s)   CP-SAT: {c['status']} ({c['time_s']}s)   "
                  f"both_infeasible={both_infeasible}", flush=True)
            if h["witness_indices"] is not None or c["witness_indices"] is not None:
                for solver_name, w in (("highs", h["witness_indices"]), ("cpsat", c["witness_indices"])):
                    if w is not None:
                        w = sorted(w)
                        witnesses.append({
                            "m3": name, "problem": tag, "solver": solver_name,
                            "size": len(w), "indices": w,
                            "line_histogram": {str(k): v for k, v in sorted(Counter(len(set(w) & ls) for ls in line_sets).items())},
                            "points": [list(Q[i]) for i in w],
                        })

    payload = {
        "meta": {
            "title": "Independent solver obstructions for the four A-invariant 3-ovoids of Q(4,7)",
            "date": "2026-12-26",
            "inputs": {
                "census": str(CENSUS.relative_to(ROOT)),
                "census_sha256": sha256(CENSUS),
                "tracked_geometry_script": str(TRACKED_SCRIPT.relative_to(ROOT)),
                "tracked_geometry_script_sha256": sha256(TRACKED_SCRIPT),
            },
            "script": "scripts/obstructions.py",
            "run": "python scripts/obstructions.py",
            "solvers": ["SciPy scipy.optimize.milp / HiGHS", "OR-Tools CP-SAT"],
            "all_variables_free_no_symmetry_breaking": True,
            "time_limit_per_solver_cell_s": 60.0,
        },
        "problems": records,
        "witnesses": witnesses,
        "summary": {
            "cells": len(records),
            "hiGHS_infeasible": sum(1 for r in records if r["highs"]["status"] == "infeasible"),
            "cpsat_infeasible": sum(1 for r in records if r["cpsat"]["status_is_exact_infeasible"]),
            "both_infeasible": sum(1 for r in records if r["both_solvers_infeasible"]),
            "witnesses_found": len(witnesses),
            "any_limit_or_unknown": any(r["highs"]["status"] not in ("infeasible", "optimal_feasible")
                                        or r["cpsat"]["status"] not in ("INFEASIBLE", "OPTIMAL", "FEASIBLE")
                                        for r in records),
        },
        "timings_s": {"total": round(time.time() - t_start, 3)},
    }
    outfile = OUT / "obstructions.json"
    outfile.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(f"\nwrote {outfile} ({outfile.stat().st_size} bytes)")
    print("summary:", payload["summary"])
    ok = (payload["summary"]["both_infeasible"] == len(records) and
          payload["summary"]["witnesses_found"] == 0 and
          not payload["summary"]["any_limit_or_unknown"])
    if not ok:
        print("SOME CELL NOT EXACTLY INFEASIBLE; see output")
        return 1
    print("ALL 16 CELLS PROVED INFEASIBLE BY BOTH SOLVERS; 0 WITNESSES")
    return 0


if __name__ == "__main__":
    sys.exit(main())
