#!/usr/bin/env python3
"""Adversarial extra: direct-geometry all-solutions check for the explicit a49 R.

Uses R = tracked spread0 \\ {line0} (root/K3553 explicit a49 R).  The structural
theorem predicts exactly the tracked V with V cap U0 = {0}, excluding U0.
This is an extra empirical test of the a49 boundary, not the cited fixed-R(D0)
CP-SAT artifact; bounded honestly if the solver does not finish.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"


def main():
    t0 = time.time()
    raw = json.loads(PACK.read_text())
    spreads = [sum(1 << int(l) for l in s) for s in raw["spreads"]]
    S0 = spreads[0]
    Dmask = 1 << 0
    assert (S0 & Dmask) == Dmask
    Rmask = S0 ^ Dmask
    R = [l for l in range(400) if (Rmask >> l) & 1]
    assert len(R) == 49
    # Predicted A sides: tracked V != U0 with V cap U0 == D exactly (six).
    predicted = []
    for v, V in enumerate(spreads):
        if v == 0:
            continue
        if (V & S0) == Dmask:
            predicted.append({"V_index": v, "A": [l for l in range(400) if ((V ^ Dmask) >> l) & 1]})
    assert len(predicted) == 6

    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    from ortools.sat.python import cp_model
    import ortools
    geo = wplane.build(7)
    lines = [tuple(sorted(int(p) for p in L)) for L in geo["iso_lines"]]
    lpm = [sum(1 << p for p in L) for L in lines]
    supp = 0
    for r in R:
        supp |= lpm[r]
    assert supp.bit_count() == 392
    Rset = set(R)
    cand = [l for l in range(400) if l not in Rset and (lpm[l] & ~supp) == 0]
    model = cp_model.CpModel()
    y = {l: model.NewBoolVar(f"y_{l}") for l in cand}
    for p in range(400):
        if (supp >> p) & 1:
            model.Add(sum(y[l] for l in cand if p in lines[l]) == 1)
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 4242
    solver.parameters.max_time_in_seconds = 45.0
    sols = []

    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            sols.append(sorted(l for l in cand if self.Value(y[l])))

    t1 = time.time()
    status = solver.Solve(model, CB())
    wall = time.time() - t1
    status_name = solver.StatusName(status)
    complete = status_name == "OPTIMAL"
    for A in sols:
        cov = 0
        for l in A:
            assert (lpm[l] & cov) == 0
            cov |= lpm[l]
            assert (lpm[l] & supp) == lpm[l]
        assert len(A) == 49 and cov == supp and not (set(A) & Rset)
    pred_sets = {tuple(p["A"]) for p in predicted}
    got_sets = {tuple(A) for A in sols}
    out = {
        "ortools_version": ortools.__version__,
        "U0_index": 0,
        "D_shared_line": 0,
        "R": R,
        "support_points": supp.bit_count(),
        "candidate_lines": len(cand),
        "predicted_six_tracked_A_sides": predicted,
        "status": status_name,
        "complete": complete,
        "timeout_hit": not complete,
        "wall_seconds": wall,
        "branches": solver.NumBranches(),
        "conflicts": solver.NumConflicts(),
        "solutions_found": len(sols),
        "solutions": sols,
        "solution_count_equals_predicted_6": len(sols) == 6,
        "all_found_are_predicted_tracked_V_minus_D": got_sets <= pred_sets,
        "solutions_equal_predicted_six": got_sets == pred_sets,
        "extras_not_in_predicted_six": [A for A in sols if tuple(A) not in pred_sets],
        "wall_seconds_total": round(time.time() - t0, 3),
    }
    out["verdict"] = (
        f"Exploratory a49 boundary direct-geometry CP-SAT: status {status_name}; found {len(sols)}; "
        f"predicted six tracked V\\D exactly={got_sets == pred_sets}; "
        f"extras={len(out['extras_not_in_predicted_six'])}."
    )
    (HERE / "boundary_a49_results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("predicted_six_tracked_A_sides", "solutions", "R")}, indent=1))
    for p in predicted:
        print("predicted V", p["V_index"], "A", p["A"])


if __name__ == "__main__":
    main()
