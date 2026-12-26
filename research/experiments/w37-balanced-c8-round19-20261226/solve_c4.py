#!/usr/bin/env python3
"""Round19 C4 balanced slice: t point-semiregular projective order4 with line
type 2^4 4^98 (found: 4 size-2 orbits + 98 size-4 orbits).  Choose exactly 1
line from each size-4 orbit (98 lines) + exactly 2 lines from the 8 short-orbit
lines = 100.  Enumerate all C(8,2)=28 short choices with CP-SAT."""
import argparse, itertools, json, sys, time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))
DATA = None


def init_worker(data):
    global DATA
    DATA = data


def solve_one(task):
    from ortools.sat.python import cp_model
    ci, choice, tl, nw, seed, maxsol = task
    t0 = time.time()
    d = DATA
    residual = [2 - d["choice_loads"][ci][p] for p in range(400)]
    if any(r < 0 for r in residual):
        return dict(choice_index=ci, choice=list(choice), status="PRUNED_NEG_RESIDUAL", elapsed=0.0, solutions=[])
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{i}") for i in range(len(d["long_lines"]))]
    for o in d["long_orbs"]:
        model.Add(sum(x[i] for i in o) == 1)
    for p in range(400):
        ls = d["long_inc"][p]
        if residual[p] > len(ls):
            return dict(choice_index=ci, choice=list(choice), status="PRUNED_INSUFFICIENT", elapsed=0.0, solutions=[])
        model.Add(sum(x[i] for i in ls) == residual[p])
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(tl)
    solver.parameters.num_search_workers = int(nw)
    solver.parameters.random_seed = int(seed)
    solver.parameters.log_search_progress = False

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.sols = []

        def on_solution_callback(self):
            sel = sorted(d["long_lines"][i] for i in range(len(d["long_lines"])) if self.Value(x[i]))
            self.sols.append(sel)
            if maxsol and len(self.sols) >= maxsol:
                self.StopSearch()

    cb = CB()
    status = solver.Solve(model, cb)
    sn = solver.StatusName(status)
    stats = {}
    try:
        stats = dict(conflicts=solver.NumConflicts(), branches=solver.NumBranches())
    except Exception:
        pass
    return dict(choice_index=ci, choice=list(choice), status=sn, elapsed=round(time.time() - t0, 3),
                solutions=cb.sols, model_stats=stats)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time-limit", type=float, default=10.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--max-solutions", type=int, default=1)
    ap.add_argument("--element-index", type=int, default=0)
    ap.add_argument("--tag", default="pilot")
    args = ap.parse_args()
    import symlib
    geo = symlib.Geo()
    els = json.loads((OUT / "order4_elements.json").read_text())
    e = els[args.element_index]
    lorbs = [list(map(int, o)) for o in e["line_orbits"]]
    assert Counter(len(o) for o in lorbs) == Counter({4: 98, 2: 4})
    long_orbs_lines = [o for o in lorbs if len(o) == 4]
    short_lines = sorted(l for o in lorbs if len(o) < 8 for l in o)
    long_lines = sorted(l for o in long_orbs_lines for l in o)
    pos = {l: i for i, l in enumerate(long_lines)}
    long_orbs = [[pos[l] for l in o] for o in long_orbs_lines]
    long_inc = [[] for _ in range(400)]
    for i, l in enumerate(long_lines):
        for p in geo.lines[l]:
            long_inc[p].append(i)
    choices = list(itertools.combinations(range(8), 2))
    choice_loads = []
    for ch in choices:
        ld = [0] * 400
        for j in ch:
            for p in geo.lines[short_lines[j]]:
                ld[p] += 1
        choice_loads.append(ld)
    data = dict(long_orbs=long_orbs, long_inc=long_inc, long_lines=long_lines,
                short_lines=short_lines, choice_loads=choice_loads)
    tasks = [(ci, choices[ci], args.time_limit, args.workers, args.seed + ci * 17, args.max_solutions) for ci in range(len(choices))]
    t0 = time.time()
    results = []
    with ProcessPoolExecutor(max_workers=args.procs, initializer=init_worker, initargs=(data,)) as ex:
        for r in ex.map(solve_one, tasks):
            results.append(r)
            print(r["choice_index"], r["choice"], r["status"], r["elapsed"], "nsol", len(r["solutions"]), flush=True)
    elapsed = round(time.time() - t0, 2)
    print("TOTAL", args.tag, "elapsed", elapsed, "statuses", dict(Counter(r["status"] for r in results)), flush=True)
    KNOWN_PROFILES = {"H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
                      "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
                      "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16}}
    known_set = set(int(s, 16) for s in gzip.open(OUT / "known_orbit_masks.txt.gz", "rt").read().split())
    known1428 = set(int(s, 16) for s in (OUT / "known1428_masks.txt").read_text().split())
    allsol = []
    for r in results:
        for S in r["solutions"]:
            ld = [0] * 400
            for l in S:
                for p in geo.lines[l]:
                    ld[p] += 1
            ok = len(S) == 100 and len(set(S)) == 100 and all(v == 2 for v in ld)
            ws_long = [sum(1 for l in o if l in set(S)) for o in long_orbs_lines]
            balanced = all(w == 1 for w in ws_long) and sum(1 for l in short_lines if l in set(S)) == 2
            profile = geo.profile(S) if ok else None
            lab = "INVALID"
            if ok:
                lab = "NEW"
                for kk, v in KNOWN_PROFILES.items():
                    if profile == v:
                        lab = kk
            mask = sum(1 << l for l in S)
            rec = dict(choice_index=r["choice_index"], choice_lines=[short_lines[j] for j in r["choice"]],
                       lines=S, mask_hex=f"{mask:0100x}", valid=ok,
                       load_hist=dict(sorted(Counter(ld).items())), balanced=balanced,
                       profile=profile, profile_label=lab,
                       in_known10080=mask in known_set, in_known1428=mask in known1428)
            allsol.append(rec)
            print("SOLUTION choice", r["choice_index"], "short lines", rec["choice_lines"], "valid", ok, "balanced", balanced,
                  "profile", lab, "known10080", rec["in_known10080"], "known1428", rec["in_known1428"], flush=True)
    outp = OUT / f"c4_{args.tag}_results.json"
    outp.write_text(json.dumps(dict(tag=args.tag, element_index=args.element_index, time_limit=args.time_limit,
                                       workers=args.workers, procs=args.procs, seed=args.seed, elapsed=elapsed,
                                       statuses=dict(Counter(r["status"] for r in results)),
                                       results=results, solutions_validated=allsol), indent=1) + "\n")
    print("wrote", outp, flush=True)
    if allsol:
        with open(OUT / "c4_solutions.jsonl", "a") as f:
            for rec in allsol:
                f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()
