#!/usr/bin/env python3
"""CP-SAT lower-bound search for minimum-support incidence trade.

Any nonzero trade t=p-n has at least one positive line. Aut(W(3,7)) is
transitive on the 400 lines, so transport a positive line to line 0 and fix
p_0=1. Minimize sum(p)+sum(n)=2a over all 400 line pairs. A known a=25 trade
(normalized by random symplectic transvections) is supplied as a valid hint.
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=300.0)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--hint", default=str(HERE / "output/a25_normalized_hint.json"))
    ap.add_argument("--out", default=str(HERE / "output/min_trade_cpsat_seeded.json"))
    args = ap.parse_args()
    lines = wplane.build(7)["iso_lines"]
    hint = json.loads(Path(args.hint).read_text())
    Pset, Nset = set(hint.get("P", hint.get("A"))), set(hint.get("N", hint.get("R")))
    hint_a = len(Pset)
    assert 0 in Pset and len(Pset) == len(Nset) and not (Pset & Nset)
    model = cp_model.CpModel()
    P = [model.NewBoolVar(f"p{i}") for i in range(400)]
    N = [model.NewBoolVar(f"n{i}") for i in range(400)]
    for li in range(400):
        model.Add(P[li] + N[li] <= 1)
        model.AddHint(P[li], 1 if li in Pset else 0)
        model.AddHint(N[li], 1 if li in Nset else 0)
    model.Add(P[0] == 1)
    model.Add(N[0] == 0)
    for q in range(400):
        model.Add(sum(P[li] - N[li] for li in range(400) if q in lines[li]) == 0)
    model.Minimize(sum(P) + sum(N))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.log_search_progress = False
    t0 = time.time()
    status = solver.Solve(model)
    wall = round(time.time() - t0, 3)
    name = solver.StatusName(status)
    out = dict(status=name, wall_s=wall, objective=solver.ObjectiveValue() if status in (cp_model.FEASIBLE, cp_model.OPTIMAL) else None,
               best_bound=solver.BestObjectiveBound(), hint_a=hint_a, hint_objective=2 * hint_a,
               transitive_normalization="p_0=1, n_0=0, sum p+n minimized; a=(sum p+n)/2")
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A = [li for li in range(400) if solver.Value(P[li])]
        R = [li for li in range(400) if solver.Value(N[li])]
        incA = [sum(1 for li in A if q in lines[li]) for q in range(400)]
        incR = [sum(1 for li in R if q in lines[li]) for q in range(400)]
        assert incA == incR and len(A) == len(R) and not (set(A) & set(R))
        out.update(a=len(A), A=A, R=R,
                   point_incidence_hist={str(k): incA.count(k) for k in sorted(set(incA))})
        print("FEASIBLE a=", len(A), "objective", len(A) + len(R), "bound", solver.BestObjectiveBound(), "wall", wall)
    else:
        print(name, wall, "bound", solver.BestObjectiveBound())
    Path(args.out).write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", args.out)


if __name__ == "__main__":
    main()
