#!/usr/bin/env python3
"""Adversarial extra: direct-geometry all-solutions check for an a42 fixed-R
class of multiplicity 2 (two partners, i.e. three tracked spreads including S0).

The theorem predicts exactly the two tracked A=V\\D sides.  Different R class
from the canonical D0 class of size3 checked by audit_direct_fixedR.py.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import collections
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
    groups = collections.defaultdict(list)
    for v in range(1, 1176):
        inter = S0 & spreads[v]
        if inter.bit_count() == 8:
            groups[inter].append(v)
    size2 = sorted((m, vs) for m, vs in groups.items() if len(vs) == 2)
    assert len(size2) == 175
    Dmask, partners = size2[0]
    D = [l for l in range(400) if (Dmask >> l) & 1]
    Rmask = S0 ^ Dmask
    R = [l for l in range(400) if (Rmask >> l) & 1]
    assert len(R) == 42
    predicted = [{"V_index": v, "A": [l for l in range(400) if ((spreads[v] ^ Dmask) >> l) & 1]} for v in partners]
    assert all(len(p["A"]) == 42 for p in predicted)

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
    assert supp.bit_count() == 336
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
    solver.parameters.random_seed = 1717
    solver.parameters.max_time_in_seconds = 60.0
    sols = []

    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            sols.append(sorted(l for l in cand if self.Value(y[l])))

    t1 = time.time()
    status = solver.Solve(model, CB())
    wall = time.time() - t1
    status_name = solver.StatusName(status)
    for A in sols:
        cov = 0
        for l in A:
            assert (lpm[l] & cov) == 0 and (lpm[l] & supp) == lpm[l]
            cov |= lpm[l]
        assert len(A) == 42 and cov == supp and not (set(A) & Rset)
    pred_sets = {tuple(p["A"]) for p in predicted}
    got_sets = {tuple(A) for A in sols}
    out = {
        "ortools_version": ortools.__version__,
        "S0_index": 0, "D": D, "R": R, "partners_of_S0_for_this_D": partners,
        "predicted_tracked_A_sides": predicted,
        "support_points": supp.bit_count(), "candidate_lines": len(cand),
        "status": status_name, "complete": status_name == "OPTIMAL", "timeout_hit": status_name != "OPTIMAL",
        "wall_seconds": wall, "branches": solver.NumBranches(), "conflicts": solver.NumConflicts(),
        "solutions_found": len(sols), "solutions": sols,
        "solutions_equal_predicted_two": got_sets == pred_sets,
        "extras": [A for A in sols if tuple(A) not in pred_sets],
        "wall_seconds_total": round(time.time() - t0, 3),
    }
    out["verdict"] = f"Exploratory a42 m=2 fixed-R direct-geometry CP-SAT: {status_name}, found {len(sols)}, predicted two exactly={got_sets == pred_sets}, extras={len(out['extras'])}."
    (HERE / "boundary_a42_m2_results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("solutions", "predicted_tracked_A_sides", "R", "D")}, indent=1))


if __name__ == "__main__":
    main()
