#!/usr/bin/env python3
"""Independent re-implementation of the normalized direct CP-SAT model for a=17.

No pattern/degree reduction is used here: only the definition of a normalized
trade plus the H-orbit normalisation p0=0, A-lines {line0,line1}, R-pair rep.
Own code (not importing scratch/lead-r17) for independent reproduction.
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom, verify
from ortools.sat.python import cp_model

REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n2", type=int, required=True)
    ap.add_argument("--rep", required=True)
    ap.add_argument("--seconds", type=float, default=45.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=2026122617)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    rep = tuple(int(x) for x in args.rep.split(","))
    assert rep in REPS
    pts, lines, through, _ = get_geom()
    m = cp_model.CpModel()
    P = [m.NewBoolVar(f"P{l}") for l in range(400)]
    N = [m.NewBoolVar(f"N{l}") for l in range(400)]
    m.Add(sum(P) == 17)
    m.Add(sum(N) == 17)
    for l in range(400):
        m.Add(P[l] + N[l] <= 1)
    # normalisation: fixed double point 0, ordered A pair (0,1), R pair rep
    m.Add(P[0] == 1); m.Add(P[1] == 1)
    m.Add(N[rep[0]] == 1); m.Add(N[rep[1]] == 1)
    z = []
    for p in range(400):
        kp = m.NewIntVar(0, 2, f"kp{p}")
        kn = m.NewIntVar(0, 2, f"kn{p}")
        zp = m.NewBoolVar(f"z{p}")
        m.Add(kp == sum(P[l] for l in through[p]))
        m.Add(kn == sum(N[l] for l in through[p]))
        m.Add(kp == kn)
        m.Add(kp <= 1 + zp)   # kp=2 => zp=1
        m.Add(kp >= 2 * zp)   # zp=1 => kp>=2
        z.append(zp)
    m.Add(sum(z) == args.n2)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    t0 = time.time()
    st = solver.Solve(m)
    rec = dict(model="direct_normalized_reimpl_v1", a=17, n2=args.n2, rep=list(rep),
               status=solver.StatusName(st), wall_s=round(time.time() - t0, 3),
               solve_s=round(solver.WallTime(), 3), conflicts=solver.NumConflicts(),
               branches=solver.NumBranches(), workers=args.workers,
               internal_limit_s=args.seconds, seed=args.seed,
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A = [l for l in range(400) if solver.Value(P[l])]
        R = [l for l in range(400) if solver.Value(N[l])]
        v = verify(A, R, lines, through)
        rec["verification"] = v
        rec["FOUND"] = bool(v["ok"] and v["a"] == 17 and v["n2"] == args.n2)
        assert rec["FOUND"]
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: val for k, val in rec.items() if k != "verification"}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
