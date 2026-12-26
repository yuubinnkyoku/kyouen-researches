#!/usr/bin/env python3
"""Exact Hamming-distance lower bound from the overlap-5 witness to a disjoint 2-cover.

Parent H (100 lines, 2-cover, |H cap Y0|=5). Any Y0-disjoint 2-cover Z is
parameterized by removed lines R subset Z0=H\Y0 and added lines A outside
H union Y0:
    |R|=a, |A|=a+5, Hamming(H,Z)=|R|+|A|=5+2a,
    load_Z0(p) - deg_R(p) + deg_A(p) = 2 for every point p.
For fixed a this is a 0/1 feasibility problem solved by CP-SAT.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

HERE_OUT = HERE / "output"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parent", default=str(HERE_OUT / "best_orbit_candidate.json"))
    ap.add_argument("--a-max", type=int, default=35)
    ap.add_argument("--a-min", type=int, default=1)
    ap.add_argument("--time-limit", type=float, default=5.0)
    ap.add_argument("--out", default=str(HERE_OUT / "repair_overlap5_distance_bound.json"))
    args = ap.parse_args()
    lines = wplane.build(7)["iso_lines"]
    H = set(json.loads(Path(args.parent).read_text())["lines"])
    Y0 = set(json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())["solution"])
    assert len(H) == 100
    r = len(H & Y0)
    arg_r = getattr(args, "radius", r)
    assert arg_r == r, (arg_r, r)
    a_offset = r
    Z0 = sorted(H - Y0)
    cand = [li for li in range(400) if li not in H and li not in Y0]
    loadZ0 = [sum(1 for li in Z0 if p in lines[li]) for p in range(400)]
    records = []
    for a in range(args.a_min, args.a_max + 1):
        t0 = time.time()
        model = cp_model.CpModel()
        rem = {li: model.NewBoolVar(f"r{li}") for li in Z0}
        add = {li: model.NewBoolVar(f"a{li}") for li in cand}
        for p in range(400):
            model.Add(sum(rem[li] for li in Z0 if p in lines[li])
                      - sum(add[li] for li in cand if p in lines[li]) == loadZ0[p] - 2)
        model.Add(sum(rem.values()) == a)
        model.Add(sum(add.values()) == a + a_offset)
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = args.time_limit
        solver.parameters.num_search_workers = 8
        status = solver.StatusName(solver.Solve(model))
        rec = [a, a_offset + 2 * a, status, round(time.time() - t0, 3)]
        records.append(rec)
        print(rec, flush=True)
        if status in ("FEASIBLE", "OPTIMAL"):
            R = sorted(li for li in Z0 if solver.Value(rem[li]))
            A = sorted(li for li in cand if solver.Value(add[li]))
            S = sorted((set(Z0) - set(R)) | set(A))
            loads = {str(k): v for k, v in __import__("collections").Counter(
                sum(1 for li in S if p in lines[li]) for p in range(400)).items()}
            assert loads == {"2": 400} and len(S) == 100 and not (set(S) & Y0)
            hit = dict(parent_overlap5=sorted(H), removed=R, added=A, solution=S,
                       overlapY0=0, edits=a_offset + 2 * a)
            (HERE_OUT / "repair_overlap5_found.json").write_text(json.dumps(hit, indent=1) + "\n")
            print("FOUND DISJOINT 2-COVER", a, A, flush=True)
            break
    if not (HERE_OUT / "repair_overlap5_found.json").exists():
        Path(args.out).write_text(json.dumps(records, indent=1) + "\n")


if __name__ == "__main__":
    main()
