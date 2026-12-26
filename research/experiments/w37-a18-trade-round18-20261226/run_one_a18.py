#!/usr/bin/env python3
"""Normalized direct CP-SAT for a=18 nonpartial trades (scratch round18).

Direct adaptation of tracked round17 root/run_one_a17.py:
  P_l,N_l Bool over all 400 lines; sum P = sum N = 18; P_l+N_l<=1;
  P0=P1=1 and N_r0=N_r1=1 for an H8-orbit R-pair representative rp;
  for every point p: kp,kn IntVar(0,2) equal to the incident sums, kp=kn;
  z_p Bool with kp<=1+z_p and kp>=2*z_p (z_p iff kp=2); sum z_p = n2.
No extra constraint is added in the default mode. Optional --fix-fiber-zero
fixes the four further lines through p0 to zero on both sides (logically
implied: P0=P1=1 already forces k_{p0}=2 and k<=2; same for N).
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
from ortools.sat.python import cp_model

A_SIZE = 18
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n2", type=int)
    ap.add_argument("r0", type=int)
    ap.add_argument("r1", type=int)
    ap.add_argument("timeout", type=float)
    ap.add_argument("workers", type=int)
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=2026122618)
    ap.add_argument("--fix-fiber-zero", action="store_true")
    ap.add_argument("--log", action="store_true")
    args = ap.parse_args()
    n2 = args.n2
    rp = [args.r0, args.r1]
    assert 1 <= n2 <= 8 and tuple(rp) in REPS, (n2, rp)
    pts, lines, through, pop = common.get_geom()
    assert len(lines) == 400 and len(through) == 400
    m = cp_model.CpModel()
    P = [m.NewBoolVar(f"P{l}") for l in range(400)]
    N = [m.NewBoolVar(f"N{l}") for l in range(400)]
    m.Add(sum(P) == A_SIZE)
    m.Add(sum(N) == A_SIZE)
    for l in range(400):
        m.Add(P[l] + N[l] <= 1)
    m.Add(P[0] == 1)
    m.Add(P[1] == 1)
    m.Add(N[rp[0]] == 1)
    m.Add(N[rp[1]] == 1)
    if args.fix_fiber_zero:
        for l in through[0]:
            if l in (0, 1):
                continue
            m.Add(P[l] == 0)
            if l not in rp:
                m.Add(N[l] == 0)
    z = []
    for p in range(400):
        kp = m.NewIntVar(0, 2, f"k{p}")
        kn = m.NewIntVar(0, 2, f"kn{p}")
        zp = m.NewBoolVar(f"z{p}")
        m.Add(kp == sum(P[l] for l in through[p]))
        m.Add(kn == sum(N[l] for l in through[p]))
        m.Add(kp == kn)
        m.Add(kp <= 1 + zp)
        m.Add(kp >= 2 * zp)
        z.append(zp)
    m.Add(sum(z) == n2)
    nvars = len(m.Proto().variables)
    ncons = len(m.Proto().constraints)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.timeout
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    logf = None
    if args.log:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        logf = open(str(out) + ".search.log", "w")
        solver.parameters.log_search_progress = True
        solver.log_callback = lambda s: (logf.write(s + "\n"), logf.flush())
    t = time.time()
    st = solver.Solve(m)
    wall_process = time.time() - t
    rec = {
        "model": "direct_normalized_full400_a18_v1",
        "a": A_SIZE,
        "rep": rp,
        "n2": n2,
        "status": solver.StatusName(st),
        "wall": round(solver.WallTime(), 2),
        "process_wall": round(wall_process, 2),
        "conflicts": solver.NumConflicts(),
        "branches": solver.NumBranches(),
        "workers": args.workers,
        "timeout": args.timeout,
        "seed": args.seed,
        "fix_fiber_zero": bool(args.fix_fiber_zero),
        "nvars": nvars,
        "ncons": ncons,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A = [l for l in range(400) if solver.Value(P[l])]
        R = [l for l in range(400) if solver.Value(N[l])]
        ok = common.verify(A, R, lines, through)
        rec.update(A=A, R=R, verify={k: v for k, v in ok.items() if k not in ("A", "R")})
        good = bool(ok["ok"] and ok["a"] == A_SIZE and ok["n2"] == n2 and n2 in range(1, 9))
        rec["FOUND"] = good
        print("FOUND A18!!!", json.dumps(rec, ensure_ascii=False), flush=True)
        (out.with_name(out.stem + "_FOUND.json")).write_text(json.dumps(rec, indent=1) + "\n")
        if not good:
            raise SystemExit("solution failed independent verification")
    out.write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print("RESULT", json.dumps(rec, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
