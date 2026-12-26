"""Bounded calibration of Muse idea #1: exact Hamming-ball repair of S0.

S0 = overlap-0 near-disjoint residual (w37-local-2covers-round5-20261226/
near_disjoint_I408.json): 100 lines outside Y0, loads {1:8,2:384,3:8}.
Question: for fixed edit count t, does there exist a disjoint-from-Y0 2-cover
Z with |Z minus S0| = |S0 minus Z| = t?

CP-SAT model:
  rem_L in {0,1} for L in S0; add_L in {0,1} for L not in S0 union Y0.
  sum rem = sum add = t.
  For every point p: load(p) - sum_{L in S0, L ni p} rem_L
                             + sum_{L outside S0,Y0, L ni p} add_L = 2.
This is exact for Hamming distance t from S0 among Y0-disjoint covers.
UNSAT at t is a scoped lower bound (distance > t); timeout is UNKNOWN.
Only tiny bounded pilot, not a proof or candidate unless SAT is independently verified.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

from ortools.sat.python import cp_model

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

S0_JSON = ROOT / "research/experiments/w37-local-2covers-round5-20261226/near_disjoint_I408.json"
Y0_JSON = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def verify(geo_lines, S0set, Y0set, Z):
    return {
        "size": len(Z),
        "distinct": len(set(Z)),
        "all_int_in_range": all(isinstance(x, int) and 0 <= x < len(geo_lines) for x in Z),
        "overlapY0": len(set(Z) & Y0set),
        "loads": dict(sorted(Counter(p for li in Z for p in geo_lines[li]).items())),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--t", type=int, nargs="+", default=[8, 9, 10])
    ap.add_argument("--cap", type=float, default=10.0)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--out", default="s0_repair_probe.json")
    args = ap.parse_args()

    geo = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    assert len(lines) == 400 and len(set(lines)) == 400
    S0 = json.loads(S0_JSON.read_text(encoding="utf-8"))
    S0list = list(S0["lines"])
    S0set = set(S0list)
    Y0set = set(json.loads(Y0_JSON.read_text(encoding="utf-8"))["solution"])
    assert len(S0list) == 100 and len(S0set) == 100 and len(Y0set) == 100
    assert S0set.isdisjoint(Y0set)
    load = [0] * 400
    for li in S0list:
        for p in lines[li]:
            load[p] += 1
    assert Counter(load) == {1: 8, 2: 384, 3: 8}
    deficit = [p for p in range(400) if load[p] == 1]
    excess = [p for p in range(400) if load[p] == 3]
    add_lines = [li for li in range(400) if li not in S0set and li not in Y0set]
    rem_lines = S0list
    # elementary lower-bound bookkeeping: every usable removal/addition line has
    # <=1 deficit and <=1 excess point (all deficits lie on Y0 line 103, all
    # excesses on Y0 line 117; those two lines are forbidden as additions and
    # neither is in S0).
    assert max(sum(load[p] == 1 for p in lines[li]) for li in add_lines + rem_lines) <= 1
    assert max(sum(load[p] == 3 for p in lines[li]) for li in add_lines + rem_lines) <= 1
    results = []

    for t in args.t:
        t0 = time.time()
        m = cp_model.CpModel()
        rem = {li: m.NewBoolVar(f"rem_{li}") for li in rem_lines}
        add = {li: m.NewBoolVar(f"add_{li}") for li in add_lines}
        m.Add(sum(rem.values()) == t)
        m.Add(sum(add.values()) == t)
        for p in range(400):
            m.Add(sum(add[li] for li in add_lines if p in lines[li])
                  - sum(rem[li] for li in rem_lines if p in lines[li]) == 2 - load[p])
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = args.cap
        solver.parameters.num_search_workers = args.workers
        solver.parameters.random_seed = 20261226
        status = solver.Solve(m)
        wall = round(time.time() - t0, 3)
        status_name = solver.StatusName(status)
        rec = {
            "t": t, "status": status_name, "wall_s": wall,
            "conflicts": solver.NumConflicts(), "branches": solver.NumBranches(),
            "removed": [], "added": [], "verification": None,
        }
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            R = [li for li in rem_lines if solver.Value(rem[li])]
            A = [li for li in add_lines if solver.Value(add[li])]
            Z = (S0set - set(R)) | set(A)
            rec["removed"] = R
            rec["added"] = A
            rec["verification"] = verify(lines, S0set, Y0set, Z)
            rec["lines"] = sorted(Z)
            print(f"t={t} {status_name} wall={wall}s removed={len(R)} added={len(A)} verification={rec['verification']}")
        else:
            print(f"t={t} {status_name} wall={wall}s conflicts={rec['conflicts']} branches={rec['branches']}")
        rec["wall_s"] = round(time.time() - t0, 3)
        results.append(rec)

    out = {
        "kind": "bounded_s0_exact_repair_pilot",
        "note": "UNKNOWN/timeout is not evidence of non-existence; UNSAT is scoped to the fixed t model.",
        "seed": "S0 near_disjoint_I408.json, 100 lines outside Y0, loads {1:8,2:384,3:8}, I=408",
        "lower_bound_note": "Each line meets at most one deficit point (all 8 deficits lie on line 103) and at most one excess point (all 8 excesses lie on line 117); sum of point load equations over deficits gives A_D - R_D = 8, hence t >= 8.",
        "deficit_points": deficit, "excess_points": excess,
        "rem_candidates": len(rem_lines), "add_candidates": len(add_lines),
        "per_t_cap_s": args.cap, "workers": args.workers,
        "results": results,
    }
    (HERE / args.out).write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print("wrote", HERE / args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
