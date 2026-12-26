#!/usr/bin/env python3
"""Round19 C8 balanced slice: choose exactly 2 lines from each of 49 size-8
line orbits (98 lines) + exactly 2 lines from the 8 short-orbit lines = 100.
For every short choice (C(8,2)=28) solve the residual exact 2-cover system with
OR-Tools CP-SAT.  Save every found solution, validate independently.
"""
import argparse, itertools, json, os, sys, time, traceback
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))

DATA = None  # populated in initializer


def init_worker(data):
    global DATA
    DATA = data


def solve_one(task):
    """task = (choice_index, choice_tuple, time_limit, workers, seed, max_solutions)"""
    from ortools.sat.python import cp_model
    ci, choice, tl, nw, seed, maxsol = task
    t0 = time.time()
    data = DATA
    long_orbs = data["long_orbs"]
    inc = data["long_inc"]  # dict point -> list long-line local indices
    choice_load = data["choice_loads"][ci]
    long_lines = data["long_lines"]
    # residual per point
    residual = [2 - choice_load[p] for p in range(400)]
    if any(r < 0 for r in residual):
        return dict(choice_index=ci, choice=choice, status="PRUNED_NEG_RESIDUAL",
                    elapsed=0.0, solutions=[], model_stats={})
    model = cp_model.CpModel()
    # x indexed by position in long_lines (392)
    x = [model.NewBoolVar(f"x{i}") for i in range(len(long_lines))]
    # orbit cardinality == 2
    for o in long_orbs:
        model.Add(sum(x[i] for i in o) == 2)
    # point equations: sum of long selected through p == residual[p]
    for p in range(400):
        ls = inc[p]
        if residual[p] > len(ls):
            return dict(choice_index=ci, choice=choice, status="PRUNED_INSUFFICIENT",
                        elapsed=0.0, solutions=[], model_stats={})
        model.Add(sum(x[i] for i in ls) == residual[p])
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(tl)
    solver.parameters.num_search_workers = int(nw)
    solver.parameters.random_seed = int(seed)
    solver.parameters.log_search_progress = False
    # optional deterministic time cap? no

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.sols = []

        def on_solution_callback(self):
            sel = [long_lines[i] for i in range(len(long_lines)) if self.Value(x[i])]
            self.sols.append(sorted(sel))
            if maxsol and len(self.sols) >= maxsol:
                self.StopSearch()

    cb = CB()
    try:
        status = solver.Solve(model, cb)
        sn = solver.StatusName(status)
    except Exception as e:
        return dict(choice_index=ci, choice=choice, status="ERROR", error=repr(e),
                    elapsed=time.time() - t0, solutions=[], model_stats={})
    elapsed = time.time() - t0
    stats = {}
    try:
        stats = dict(conflicts=solver.NumConflicts(), branches=solver.NumBranches(),
                     wall=solver.WallTime(), deterministic=solver.DeterministicTime())
    except Exception:
        pass
    return dict(choice_index=ci, choice=list(choice), status=sn, elapsed=round(elapsed, 3),
                solutions=cb.sols, model_stats=stats)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time-limit", type=float, default=10.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--max-solutions", type=int, default=1)
    ap.add_argument("--choices", default="all", help="all or comma separated indices")
    ap.add_argument("--tag", default="pilot")
    ap.add_argument("--output", default=None)
    ap.add_argument("--element-index", type=int, default=0)
    args = ap.parse_args()

    sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))
    import symlib
    geo = symlib.Geo()
    el = json.loads((OUT / "element_and_calibration.json").read_text())
    if args.element_index == 0:
        lorbs = el["line_orbits_all"]
    else:
        tsel = np.array(el["elements_found"][args.element_index]["M"], dtype=int)
        assert np.all((tsel.T @ symlib.J @ tsel) % 7 == symlib.J)
        lorbs = symlib.orbit_partition(symlib.apply_matrix(geo, tsel)[0])
        assert sorted(len(o) for o in lorbs) == sorted([8] * 49 + [2] * 3 + [1] * 2)
    long_orbs_lines = [o for o in lorbs if len(o) == 8]
    short_lines = sorted(l for o in lorbs if len(o) < 8 for l in o)
    assert len(long_orbs_lines) == 49 and len(short_lines) == 8
    long_lines = sorted(l for o in long_orbs_lines for l in o)
    assert len(long_lines) == 392
    pos = {l: i for i, l in enumerate(long_lines)}
    long_orbs = [[pos[l] for l in o] for o in long_orbs_lines]
    long_inc = [[] for _ in range(400)]
    for i, l in enumerate(long_lines):
        for p in geo.lines[l]:
            long_inc[p].append(i)
    # short line incidence
    short_inc = {l: list(geo.lines[l]) for l in short_lines}
    choices = list(itertools.combinations(range(8), 2))
    choice_loads = []
    for ch in choices:
        ld = [0] * 400
        for j in ch:
            for p in short_inc[short_lines[j]]:
                ld[p] += 1
        choice_loads.append(ld)
    data = dict(long_orbs=long_orbs, long_inc=long_inc, long_lines=long_lines,
                short_lines=short_lines, choices=[list(c) for c in choices],
                choice_loads=choice_loads)
    if args.choices != "all":
        idxs = [int(s) for s in args.choices.split(",")]
    else:
        idxs = list(range(len(choices)))
    tasks = [(ci, choices[ci], args.time_limit, args.workers, args.seed + ci * 17, args.max_solutions) for ci in idxs]
    t0 = time.time()
    results = []
    if args.procs <= 1:
        init_worker(data)
        for task in tasks:
            r = solve_one(task)
            results.append(r)
            print(r["choice_index"], task[1], r["status"], r["elapsed"], "nsol", len(r["solutions"]), flush=True)
    else:
        with ProcessPoolExecutor(max_workers=args.procs, initializer=init_worker, initargs=(data,)) as ex:
            for r in ex.map(solve_one, tasks):
                results.append(r)
                print(r["choice_index"], r["choice"], r["status"], r["elapsed"], "nsol", len(r["solutions"]), flush=True)
    elapsed = round(time.time() - t0, 2)
    print("TOTAL", args.tag, "elapsed", elapsed, "statuses", dict(Counter(r["status"] for r in results)), flush=True)

    # validate solutions independently
    KNOWN_PROFILES = {"H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
                      "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
                      "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16}}
    known10080 = [int(s, 16) for s in __import__("gzip").open(OUT / "known_orbit_masks.txt.gz", "rt").read().split()]
    known_set = set(known10080)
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
            nshort_sel = sum(1 for l in short_lines if l in set(S))
            balanced = all(w == 2 for w in ws_long) and nshort_sel == 2
            profile = geo.profile(S) if ok else None
            lab = "INVALID"
            if ok:
                lab = "NEW"
                for k, v in KNOWN_PROFILES.items():
                    if profile == v:
                        lab = k
            mask = sum(1 << l for l in S)
            rec = dict(choice_index=r["choice_index"], choice_lines=[short_lines[j] for j in r["choice"]],
                       lines=S, mask_hex=f"{mask:0100x}", valid=ok,
                       load_hist=dict(sorted(Counter(ld).items())), balanced=balanced,
                       profile=profile, profile_label=lab,
                       in_known10080=mask in known_set, in_known1428=mask in known1428)
            allsol.append(rec)
            print("SOLUTION choice", r["choice_index"], "valid", ok, "balanced", balanced, "profile", lab,
                  "known10080", rec["in_known10080"], "known1428", rec["in_known1428"], flush=True)
    outp = Path(args.output) if args.output else OUT / f"c8_{args.tag}_results.json"
    outp.write_text(json.dumps(dict(tag=args.tag, element_index=args.element_index, time_limit=args.time_limit, workers=args.workers,
                                       procs=args.procs, seed=args.seed, elapsed=elapsed,
                                       statuses=dict(Counter(r["status"] for r in results)),
                                       results=results, solutions_validated=allsol), indent=1) + "\n")
    print("wrote", outp, flush=True)
    # append solutions to jsonl for accumulated distinct collection
    if allsol:
        with open(OUT / "c8_solutions.jsonl", "a") as f:
            for rec in allsol:
                f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()
