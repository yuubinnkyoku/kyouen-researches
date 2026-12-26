#!/usr/bin/env python3
"""Round21 C4 balanced slice CP-SAT solver.

Actual order-4 element data: points 4^100; lines 2^4 4^98, so the short line
pool has 8 lines (four size-2 orbits) and there are C(8,2)=28 short choices.

For a fixed short choice {a,b}: choose exactly 1 line from each of the 98
size-4 orbits (98 lines) plus the 2 short lines = 100 lines.  Model: 392
Boolean variables x_l for long-orbit lines; 98 exact-one equations (one per
size-4 orbit); 400 point equations sum_{long l ni p} x_l = 2 - short_load_p.

Independent validation in the parent process for every found solution.
"""
import argparse
import gzip
import itertools
import json
import sys
import time
import traceback
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

HERE = __import__("pathlib").Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "src"))
from common_c4 import (  # noqa: E402
    KNOWN_PROFILES, OUT, ROOT, load_all_verified, load_geo, load_known_masks,
)

DATA = None


def init_worker(data):
    global DATA
    DATA = data


def solve_one(task):
    from ortools.sat.python import cp_model
    ci, choice, tl, nw, seed, maxsol, symbreak, params_extra = task
    t0 = time.time()
    d = DATA
    residual = [2 - d["choice_loads"][ci][p] for p in range(400)]
    if any(r < 0 for r in residual):
        return dict(choice_index=ci, choice=list(choice), status="PRUNED_NEG_RESIDUAL",
                    elapsed=0.0, solutions=[], model_stats={})
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{i}") for i in range(len(d["long_lines"]))]
    for o in d["long_orbs"]:
        model.Add(sum(x[i] for i in o) == 1)
    for p in range(400):
        ls = d["long_inc"][p]
        if residual[p] > len(ls):
            return dict(choice_index=ci, choice=list(choice), status="PRUNED_INSUFFICIENT",
                        elapsed=0.0, solutions=[], model_stats={})
        if residual[p] == 1:
            model.AddExactlyOne(x[i] for i in ls)
        elif residual[p] == 2:
            model.Add(sum(x[i] for i in ls) == 2)
        elif residual[p] == 0:
            model.Add(sum(x[i] for i in ls) == 0)
        else:
            model.Add(sum(x[i] for i in ls) == residual[p])
    o0 = d["o0_seq"]  # local variable indices of l0, t l0, t^2 l0, t^3 l0
    symbreak_flags = []
    if symbreak in ("tau", "full"):
        # tau=t^2 swaps l0<->t^2 l0 inside every short choice; x_l0 >= x_t2l0
        # keeps at least one representative of every tau-pair.  Valid per choice.
        model.Add(x[o0[0]] >= x[o0[2]])
        symbreak_flags.append("tau:x_l0>=x_t2l0")
    if symbreak == "full" and d["t_choice_perm"][ci] == ci:
        # t fixes this short choice (two lines of one size-2 orbit); each
        # t-orbit of solutions rotates l0..t^3 l0, so fix l0 selected.
        model.Add(x[o0[0]] == 1)
        symbreak_flags.append("fixed_choice:x_l0=1")
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(tl)
    solver.parameters.num_search_workers = int(nw)
    solver.parameters.random_seed = int(seed)
    solver.parameters.log_search_progress = False
    for key, val in (params_extra or {}).items():
        setattr(solver.parameters, key, val)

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
    try:
        status = solver.Solve(model, cb)
        sn = solver.StatusName(status)
    except Exception as e:
        return dict(choice_index=ci, choice=list(choice), status="ERROR", error=repr(e),
                    elapsed=round(time.time() - t0, 3), solutions=[], model_stats={})
    elapsed = time.time() - t0
    stats = {}
    try:
        stats = dict(conflicts=int(solver.NumConflicts()), branches=int(solver.NumBranches()),
                     wall=float(solver.WallTime()), deterministic=float(solver.DeterministicTime()),
                     status_name=sn)
    except Exception:
        pass
    return dict(choice_index=ci, choice=list(choice), status=sn, elapsed=round(elapsed, 3),
                solutions=cb.sols, model_stats=stats, symbreak=symbreak_flags)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time-limit", type=float, default=10.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--max-solutions", type=int, default=1)
    ap.add_argument("--choices", default="all", help="all or comma separated choice indices")
    ap.add_argument("--tag", default="e0")
    ap.add_argument("--output", default=None, help="output JSON path (relative to scratch root or absolute)")
    ap.add_argument("--element-index", type=int, default=0)
    ap.add_argument("--symbreak", choices=["none", "tau", "full"], default="none")
    ap.add_argument("--params-json", default=None, help="extra CP-SAT parameters as JSON object")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    tstart = time.time()
    geo = load_geo()
    metas, datas = load_all_verified(geo, [args.element_index])
    meta, data = metas[0], datas[0]
    choices = data["choices"]
    if args.choices != "all":
        idxs = [int(s) for s in args.choices.split(",")]
    else:
        idxs = list(range(len(choices)))
    params_extra = json.loads(args.params_json) if args.params_json else {}
    tasks = [(ci, choices[ci], args.time_limit, args.workers, args.seed + ci * 17,
              args.max_solutions, args.symbreak, params_extra) for ci in idxs]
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
    elapsed = round(time.time() - tstart, 2)
    print("TOTAL", args.tag, "elapsed", elapsed, "statuses", dict(Counter(r["status"] for r in results)), flush=True)

    # Independent validation.
    known10080, known1428 = load_known_masks()
    known_set = set(known10080)
    known1428_set = set(known1428)
    allsol = []
    for r in results:
        for S_long in r["solutions"]:
            short_sel = [data["short_lines"][j] for j in r["choice"]]
            S = sorted(list(S_long) + short_sel)
            ld = geo.loads(S)
            ok = len(S) == 100 and len(set(S)) == 100 and all(v == 2 for v in ld)
            ws_long = [sum(1 for l in o if l in set(S)) for o in data["long_orbs_lines"]]
            nshort_sel = sum(1 for l in data["short_lines"] if l in set(S))
            balanced = all(w == 1 for w in ws_long) and nshort_sel == 2
            profile = geo.profile(S) if ok else None
            lab = "INVALID"
            if ok:
                lab = "NEW"
                for kk, v in KNOWN_PROFILES.items():
                    if profile == v:
                        lab = kk
            mask = sum(1 << l for l in S)
            rec = dict(element_index=args.element_index, tag=args.tag, choice_index=r["choice_index"],
                       choice_lines=short_sel, lines=S, mask_hex=f"{mask:0100x}", valid=bool(ok),
                       load_hist=dict(sorted(Counter(ld).items())), balanced=bool(balanced),
                       long_orbit_weights=ws_long, profile=profile, profile_label=lab,
                       in_known10080=mask in known_set, in_known1428=mask in known1428_set,
                       symbreak=r.get("symbreak", []))
            allsol.append(rec)
            print("SOLUTION element", args.element_index, "choice", r["choice_index"], "short lines", short_sel,
                  "valid", ok, "balanced", balanced, "profile", lab,
                  "known10080", rec["in_known10080"], "known1428", rec["in_known1428"], flush=True)

    default_name = f"c4_{args.tag}_results.json"
    outp = __import__("pathlib").Path(args.output) if args.output else OUT / default_name
    if not outp.is_absolute():
        outp = HERE / outp
    outp.write_text(json.dumps(dict(
        tag=args.tag, element_index=args.element_index, seed=args.seed,
        time_limit=args.time_limit, workers=args.workers, procs=args.procs,
        max_solutions=args.max_solutions, symbreak=args.symbreak,
        extra_params=params_extra, elapsed=elapsed,
        element_meta=meta,
        statuses=dict(Counter(r["status"] for r in results)),
        results=results, solutions_validated=allsol,
    ), indent=1) + "\n")
    print("wrote", outp, flush=True)
    if allsol:
        solpath = OUT / f"c4_solutions_e{args.element_index}.jsonl"
        with open(solpath, "a") as f:
            for rec in allsol:
                f.write(json.dumps(rec) + "\n")
        print("appended", len(allsol), "solutions to", solpath, flush=True)


if __name__ == "__main__":
    main()
