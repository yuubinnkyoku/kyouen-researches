#!/usr/bin/env python3
"""Exact residual CP-SAT for third completions of high-overlap known10080 cores.
Scratch only: reads tracked assets, writes only scratch/core-completion-round32.
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

ROOT = Path(__file__).resolve().parents[3]
EXP = ROOT / "research/experiments"
sys.path.insert(0, str(EXP / "w37-quotient-exact-20261206"))
sys.path.insert(0, str(EXP / "w37-drat-a20-round29-20261227"))
import common

LINES = 400
def mask_lines(m): return [l for l in range(LINES) if (m >> l) & 1]

def load_assets():
    pts, lines, through, pop = common.get_geom()
    A = np.zeros((LINES, LINES), dtype=np.uint8)
    for li, L in enumerate(lines):
        for p in L: A[p, li] = 1
    oc = json.loads((EXP / "w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
    masks = [int(h, 16) for h in oc["mask_hex"]]
    wj = json.loads((EXP / "w37-covertrade-catalogue-round31-20261227/witnesses.json").read_text())
    ws = {w["overlap"]: w for w in wj["witnesses"]}
    return A, lines, through, masks, ws

class Collector(cp_model.CpSolverSolutionCallback):
    def __init__(self, xs, cand, r, start, max_solutions):
        super().__init__(); self.xs=xs; self.cand=cand; self.r=r; self.start=start; self.max_solutions=max_solutions; self.sols=[]; self.times=[]; self.limit_hit=False
    def on_solution_callback(self):
        t=time.time()-self.start
        sel=[self.cand[j] for j,v in enumerate(self.xs) if self.Value(v)]
        assert len(sel)==self.r,(len(sel),self.r)
        self.sols.append(sorted(sel)); self.times.append(round(t,3))
        print(f"    solution #{len(self.sols)} t={t:.3f}s lines={sorted(sel)}", flush=True)
        if self.max_solutions is not None and len(self.sols)>=self.max_solutions:
            self.limit_hit=True; self.StopSearch()

def build(c, w, A, lines, through, masks):
    si, ti = w["s_index"], w["t_index"]
    s, t = masks[si], masks[ti]
    C = s & t
    assert C.bit_count() == c == w["overlap"]
    Cl = mask_lines(C)
    incC = A[:, Cl].sum(axis=1).astype(int)
    d = 2 - incC
    assert d.min() >= 0 and d.max() <= 2
    r = 100 - c
    assert incC.sum() == 8*c and d.sum() == 8*r
    sat = d == 0
    bad = A[sat].sum(axis=0) > 0
    cand = [l for l in range(LINES) if not ((C >> l) & 1) and not bad[l]]
    # known residuals (two completions of same core)
    R_s = mask_lines(s & ~C)   # N
    R_t = mask_lines(t & ~C)   # P
    assert len(R_s) == len(R_t) == r and set(R_s) <= set(cand) and set(R_t) <= set(cand)
    assert not (set(R_s) & set(R_t))
    return dict(c=c, si=si, ti=ti, s=s, t=t, C=C, Cl=Cl, incC=incC, d=d, r=r, cand=cand, R_s=R_s, R_t=R_t, sat=sat)

def solve_core(c, w, assets, time_limit, workers, enumerate_all, seed, exclude_known=True, extra_exclusions=(), max_solutions=10):
    A, lines, through, masks, ws = assets
    core = build(c, w, A, lines, through, masks)
    cand, d, r, R_s, R_t = core["cand"], core["d"], core["r"], core["R_s"], core["R_t"]
    model = cp_model.CpModel()
    xs = [model.NewBoolVar(f"x_{l}") for l in cand]
    for p in range(LINES):
        if d[p] > 0:
            vs = [xs[j] for j, l in enumerate(cand) if A[p, l]]
            assert len(vs) >= d[p], (p, len(vs), d[p])
            model.Add(sum(vs) == int(d[p]))
    model.Add(sum(xs) == r)
    if exclude_known:
        # residuals different from both known completions: at least one known member omitted
        model.Add(sum(xs[j] for j, l in enumerate(cand) if l in set(R_s)) <= r - 1)
        model.Add(sum(xs[j] for j, l in enumerate(cand) if l in set(R_t)) <= r - 1)
    for ex in extra_exclusions:
        es = set(ex)
        model.Add(sum(xs[j] for j, l in enumerate(cand) if l in es) <= r - 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = int(workers)
    solver.parameters.random_seed = int(seed)
    solver.parameters.enumerate_all_solutions = bool(enumerate_all)
    # Keep exact status reporting: no solution limit unless enumeration chosen
    start = time.time()
    col = Collector(xs, cand, r, start, max_solutions if enumerate_all else None)
    status = solver.Solve(model, col)
    elapsed = time.time() - start
    st = solver.StatusName(status)
    out = dict(c=c, pair=[core["si"], core["ti"]], r=r, candidates=len(cand),
               known_residuals=[R_s, R_t],
               status=st, elapsed_s=round(elapsed,3), wall_s=round(solver.WallTime(),3),
               branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()),
               solutions=col.sols, solution_times=col.times,
               limit_hit=col.limit_hit, max_solutions=max_solutions,
               enumeration_complete=(status==cp_model.OPTIMAL and not col.limit_hit),
               solver_params=dict(max_time_in_seconds=time_limit,num_search_workers=workers,seed=seed,enumerate_all_solutions=enumerate_all),
               exclude_known=exclude_known)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out["objective"] = solver.ObjectiveValue() if model.Proto().objective else None
        out["best_bound"] = solver.BestObjectiveBound() if model.Proto().objective else None
    return out, core

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cores", required=True)
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--out", required=True)
    ap.add_argument("--enumerate", action="store_true")
    ap.add_argument("--include-known", action="store_true")
    ap.add_argument("--max-solutions", type=int, default=10)
    args = ap.parse_args()
    assets = load_assets()
    cores = [int(x) for x in args.cores.split(",")]
    results = []
    for c in cores:
        print(f"[core c={c}] building", flush=True)
        if args.enumerate and args.workers != 1:
            raise SystemExit('enumerate_all_solutions requires --workers 1')
        out, core = solve_core(c, assets[4][c], assets, args.time, args.workers, args.enumerate, args.seed,
                               exclude_known=not args.include_known, max_solutions=args.max_solutions)
        print(f"[core c={c}] status={out['status']} elapsed={out['elapsed_s']}s solutions={len(out['solutions'])} limit_hit={out['limit_hit']} enumeration_complete={out['enumeration_complete']} branches={out['branches']} conflicts={out['conflicts']}", flush=True)
        results.append(out)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(dict(arguments=vars(args), results=results), indent=1) + "\n")

if __name__ == "__main__":
    main()
