#!/usr/bin/env python3
"""Exact CP-SAT test for proper subtrades of the tracked a=28 trade.

For k in 1..14: decide whether there are A' subset A and R' subset R,
|A'|=|R'|=k, whose 400-point incidence vectors are equal.

The model is direct: 56 Boolean variables (one per line of A and R), all 400
point-equality rows, and explicit cardinality constraints on both sides.
The range k<=14 suffices for all proper subtrades: if (A',R') is a subtrade
of size k with 15<=k<=27, then (A\\A', R\\R') is a subtrade of size 28-k in
1..13.  As controls we also solve k=0, k=28, k=15..27, and the aggregate
range 1<=|A'|<=14 with no fixed k.

Writes only into scratch/a28-subtrade-round30/results/.
"""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
import geom30

TRADE_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a28_trade.json"
MAX_TIME = 120.0
WORKERS = 8


def incidence(line_ids, lines):
    v = [0] * 400
    for li in line_ids:
        for p in lines[li]:
            v[p] += 1
    return v


def solve_k(geo, A, R, k, tag=None, bounds=None, seed=0):
    lines = geo["lines"]
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"xA_{i}") for i in range(28)]
    y = [model.NewBoolVar(f"yR_{j}") for j in range(28)]
    through = geo["through"]
    Aidx = {li: i for i, li in enumerate(A)}
    Ridx = {li: j for j, li in enumerate(R)}
    row_summary = {"inactive_0_0": 0, "single_eq": 0, "double_eq": 0}
    for p in range(400):
        al = [Aidx[li] for li in through[p] if li in Aidx]
        rl = [Ridx[li] for li in through[p] if li in Ridx]
        # Keep all 400 equality rows in the model, including trivial 0=0 rows.
        expr = sum(x[i] for i in al) - sum(y[j] for j in rl)
        model.Add(expr == 0)
        if not al and not rl:
            row_summary["inactive_0_0"] += 1
        elif len(al) == len(rl) == 1:
            row_summary["single_eq"] += 1
        elif len(al) == len(rl) == 2:
            row_summary["double_eq"] += 1
        else:
            raise AssertionError((p, al, rl))
    if bounds is not None:
        lo, hi = bounds
        model.Add(sum(x) >= lo)
        model.Add(sum(x) <= hi)
    else:
        model.Add(sum(x) == k)
    # Cardinality of y is in fact implied by summing the 400 rows and each
    # line having 8 points, but add it explicitly for an exact symmetric test.
    if bounds is not None:
        lo, hi = bounds
        model.Add(sum(y) >= lo)
        model.Add(sum(y) <= hi)
    else:
        model.Add(sum(y) == k)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = WORKERS
    solver.parameters.max_time_in_seconds = MAX_TIME
    solver.parameters.random_seed = seed
    t0 = time.perf_counter()
    status = solver.Solve(model)
    elapsed = time.perf_counter() - t0
    name = solver.StatusName(status)
    rec = {
        "k": k,
        "bounds": list(bounds) if bounds is not None else None,
        "tag": tag,
        "status": name,
        "seconds_wall": round(elapsed, 6),
        "seconds_solver_wall": round(solver.WallTime(), 6),
        "seconds_solver_user": round(solver.UserTime(), 6),
        "num_branches": solver.NumBranches(),
        "num_conflicts": solver.NumConflicts(),
        "num_booleans": solver.NumBooleans(),
        "num_integer_propagations": solver.num_integer_propagations,
        "num_binary_propagations": solver.num_binary_propagations,
        "deterministic_time": solver.deterministic_time,
        "row_summary": row_summary,
        "workers": WORKERS,
        "max_time_in_seconds": MAX_TIME,
        "random_seed": seed,
    }
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        xa = [i for i in range(28) if solver.Value(x[i])]
        rr = [j for j in range(28) if solver.Value(y[j])]
        A_sel = [A[i] for i in xa]
        R_sel = [R[j] for j in rr]
        incA = incidence(A_sel, lines)
        incR = incidence(R_sel, lines)
        rec["solution"] = {"x_indices": xa, "y_indices": rr, "A_lines": A_sel, "R_lines": R_sel}
        rec["verified"] = {
            "sizes": [len(A_sel), len(R_sel)],
            "k_matches": len(A_sel) == k and len(R_sel) == k if bounds is None else lo <= len(A_sel) <= hi,
            "A_subset_A": set(A_sel) <= set(A),
            "R_subset_R": set(R_sel) <= set(R),
            "disjoint": not (set(A_sel) & set(R_sel)),
            "incidence_equal": incA == incR,
        }
        if bounds is None:
            rec["verified"]["k_matches"] = len(A_sel) == k and len(R_sel) == k
    return rec


def main():
    t_start = time.time()
    geo = geom30.build()
    lines = geo["lines"]
    trade = json.loads(TRADE_PATH.read_text())
    A, R = sorted(trade["A"]), sorted(trade["R"])
    assert len(A) == len(R) == 28 and not set(A) & set(R)
    assert incidence(A, lines) == incidence(R, lines)
    results = []
    # Primary requested tests: fixed k=1..14.
    for k in range(1, 15):
        r = solve_k(geo, A, R, k, tag="primary_fixed_k")
        results.append(r)
        print(f"k={k:2d} status={r['status']:10s} wall={r['seconds_wall']:.4f}s "
              f"branches={r['num_branches']} conflicts={r['num_conflicts']}", flush=True)
    # Aggregate single model: any nonempty proper subtrade up to the
    # complement-symmetry half, 1<=sum(x)<=14. No fixed k.
    r = solve_k(geo, A, R, None, tag="primary_aggregate_1_to_14", bounds=(1, 14))
    results.append(r)
    print(f"aggregate 1<=k<=14 status={r['status']} wall={r['seconds_wall']:.4f}s "
          f"branches={r['num_branches']} conflicts={r['num_conflicts']}", flush=True)
    # Controls and symmetry cross-checks (not needed for the k<=14 proof).
    for k in [0, 28]:
        r = solve_k(geo, A, R, k, tag="control_fixed_k")
        results.append(r)
        print(f"control k={k:2d} status={r['status']:10s} wall={r['seconds_wall']:.4f}s "
              f"verified={r.get('verified')}", flush=True)
    for k in range(15, 28):
        r = solve_k(geo, A, R, k, tag="symmetry_extension_fixed_k")
        results.append(r)
        print(f"extension k={k:2d} status={r['status']:10s} wall={r['seconds_wall']:.4f}s "
              f"branches={r['num_branches']} conflicts={r['num_conflicts']}", flush=True)
    out = {
        "generated_by": "solve_cpsat.py",
        "solver": "OR-Tools CP-SAT (cp_model.CpSolver)",
        "ortools_version": __import__("ortools").__version__,
        "trade_path": str(TRADE_PATH.relative_to(ROOT)),
        "workers": WORKERS,
        "max_time_in_seconds": MAX_TIME,
        "results": results,
        "total_seconds_wall": round(time.time() - t_start, 6),
    }
    (OUT / "cpsat_results.json").write_text(json.dumps(out, indent=1))
    print("total seconds", out["total_seconds_wall"])
    print("wrote", OUT / "cpsat_results.json")


if __name__ == "__main__":
    main()
