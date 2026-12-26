#!/usr/bin/env python3
"""CP-SAT for k_p in {0,1,2} trades with n=n2 double points (round9, scratch).

Uses the round9 rigorous reduction: for a<=23 every trade has k_p<=2
(any point with k_p=j>=2 forces a>=8j). Extra implied constraints:
  * R_l := #double points on line l = sum_{q in l} (k_q-1).
  * selected line: R_l <= a-8 (since d(l)=8+R_l <= a).
  * for every double point q: sum_{l ni q, l selected P} R_l <= a-14
    (and same for N); proven from cross-edge counting in the report.
Normalisation P0=1,N0=0.
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pattern_trade import get_geom, verify


def build(a, n, lines, through, partial=False):
    m = cp_model.CpModel()
    P = [m.NewBoolVar(f"P{i}") for i in range(400)]
    N = [m.NewBoolVar(f"N{i}") for i in range(400)]
    for l in range(400):
        m.Add(P[l] + N[l] <= 1)
    m.Add(P[0] == 1); m.Add(N[0] == 0)
    x = []  # x_q = 1 iff k_q=2
    k = []
    for q in range(400):
        ps = sum(P[l] for l in through[q])
        ns = sum(N[l] for l in through[q])
        m.Add(ps == ns)
        m.Add(ps <= 1 if partial else ps <= 2)
        kv = m.NewIntVar(0, 1 if partial else 2, f"k{q}")
        m.Add(kv == ps)
        k.append(kv)
        xq = m.NewBoolVar(f"x{q}")
        m.Add(kv == 2).OnlyEnforceIf(xq)
        m.Add(kv != 2).OnlyEnforceIf(xq.Not())
        x.append(xq)
    m.Add(sum(x) == n)
    # R_l = number of double points on line l
    Rdeg = []
    for l in range(400):
        rv = m.NewIntVar(0, 8, f"R{l}")
        m.Add(rv == sum(x[q] for q in lines[l]))
        Rdeg.append(rv)
    # ZP_l = P_l * R_l, ZN_l = N_l * R_l
    ZP = []; ZN = []
    for l in range(400):
        zp = m.NewIntVar(0, 8, f"ZP{l}")
        zn = m.NewIntVar(0, 8, f"ZN{l}")
        m.Add(zp <= Rdeg[l]); m.Add(zp <= 8 * P[l]); m.Add(zp >= Rdeg[l] - 8 * (1 - P[l]))
        m.Add(zn <= Rdeg[l]); m.Add(zn <= 8 * N[l]); m.Add(zn >= Rdeg[l] - 8 * (1 - N[l]))
        # selected line: R_l <= a-8.  If R_l>=1 it has a double-point neighbour
        # (an edge in Gamma), whose degree is >=1, so edge inequality gives
        # R_l <= a-15.  Hence positive selected degrees are <= capdeg = a-15.
        capdeg = min(8, a - 8, a - 15) if not partial else 8
        if capdeg < 8:
            m.Add(Rdeg[l] <= capdeg + 8 * (1 - P[l]))
            m.Add(Rdeg[l] <= capdeg + 8 * (1 - N[l]))
        ZP.append(zp); ZN.append(zn)
    m.Add(sum(ZP) == 2 * n)
    m.Add(sum(ZN) == 2 * n)
    # local double-point inequality sum_{l ni q} ZP_l <= a-14 when x_q=1
    cap = a - 14
    for q in range(400):
        if cap < 0:
            m.Add(x[q] == 0)
        else:
            m.Add(sum(ZP[l] for l in through[q]) <= cap + 8 * (1 - x[q]))
            m.Add(sum(ZN[l] for l in through[q]) <= cap + 8 * (1 - x[q]))
    m.Add(sum(P) == a); m.Add(sum(N) == a)
    return m, P, N


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, required=True)
    ap.add_argument("--n2", type=int, default=0)
    ap.add_argument("--partial", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--log", action="store_true")
    args = ap.parse_args()
    pts, lines, through = get_geom()
    t0 = time.time()
    m, P, N = build(args.a, args.n2, lines, through, partial=args.partial)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    logf = None
    if args.log:
        logf = open(args.out + ".log", "w")
        solver.parameters.log_search_progress = True
        solver.log_callback = lambda s: (logf.write(s + "\n"), logf.flush())
    status = solver.Solve(m)
    wall = time.time() - t0
    name = solver.StatusName(status)
    rec = dict(tag=args.tag, a=args.a, n2=args.n2, partial=args.partial, workers=args.workers,
               time_limit=args.seconds, seed=args.seed, status=name, wall_s=round(wall, 3),
               solve_s=round(solver.WallTime(), 3), conflicts=solver.NumConflicts(),
               branches=solver.NumBranches(), timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A = [l for l in range(400) if solver.Value(P[l])]
        R = [l for l in range(400) if solver.Value(N[l])]
        v = verify(A, R, lines)
        rec["verification"] = v
        rec["FOUND"] = bool(v["ok"] and v["a"] < 24)
    Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print(json.dumps({kk: vv for kk, vv in rec.items() if kk != "verification"}), flush=True)
    if "verification" in rec:
        print("VERIFY", json.dumps({kk: vv for kk, vv in rec["verification"].items() if kk not in ("A", "R")}), flush=True)


if __name__ == "__main__":
    main()
