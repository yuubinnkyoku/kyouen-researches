"""CP-SAT search for W(3,7) line-side m=4 covers in the fixed wplane indexing.

Usage examples:
  python -u cpsat_search.py --tag free_seed1 --time 60 --workers 8 --seed 1
  python -u cpsat_search.py --tag block12 --time 300 --workers 8 --seed 2 --block-singer
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter

import common as C
from ortools.sat.python import cp_model


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--block-singer", action="store_true", help="forbid the 12 mapped Singer covers")
    ap.add_argument("--block-hashes-file", default=None)
    ap.add_argument("--fix-lines", default=None, help="comma separated lines forced to 1")
    ap.add_argument("--exclude-lines", default=None, help="comma separated lines forced to 0")
    ap.add_argument("--hint-file", default=None, help="JSON cover to hint the search")
    ap.add_argument("--max-sols", type=int, default=20, help="max distinct solutions to collect")
    ap.add_argument("--log-search", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    G = C.build()
    S = C.load_singer(G)
    known = C.load_known_2covers(G)
    known_keys = {tuple(c["lines"]): c["id"] for c in S["covers"]}
    known_hashes = {C.cover_hash(c["lines"]): c["id"] for c in S["covers"]}
    model = cp_model.CpModel()
    y = [model.NewBoolVar(f"y_{L}") for L in range(400)]
    lf = G["lines_through"]
    for p in range(400):
        model.Add(sum(y[L] for L in lf[p]) == 4)
    # y0 = 1: PSp(4,7) is transitive on isotropic lines
    model.Add(y[0] == 1)
    if args.block_singer:
        for cov in S["covers"]:
            s = set(cov["lines"])
            model.AddBoolOr([y[L].Not() if L in s else y[L] for L in range(400)])
    if args.block_hashes_file:
        for h in json.load(open(args.block_hashes_file, encoding="utf-8")):
            # stored covers as explicit line lists
            pass
    for L in (int(x) for x in args.fix_lines.split(",") if x.strip()) if args.fix_lines else []:
        model.Add(y[L] == 1)
    for L in (int(x) for x in args.exclude_lines.split(",") if x.strip()) if args.exclude_lines else []:
        model.Add(y[L] == 0)
    if args.hint_file:
        h = json.load(open(args.hint_file, encoding="utf-8"))
        hs = set(h["lines"])
        for L in range(400):
            model.AddHint(y[L], 1 if L in hs else 0)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(args.time)
    solver.parameters.num_search_workers = int(args.workers)
    solver.parameters.random_seed = int(args.seed)
    solver.parameters.log_search_progress = bool(args.log_search)

    found = []
    runs = []
    total_t0 = time.time()
    while len(found) < args.max_sols:
        remaining = args.time - (time.time() - total_t0)
        if remaining <= 0.2:
            break
        solver.parameters.max_time_in_seconds = float(remaining)
        rt = time.time()
        status = solver.Solve(model)
        st = solver.StatusName(status)
        dur = time.time() - rt
        rec = {"run": len(runs), "status": st, "wall_s": round(dur, 3), "wall_from_start_s": round(time.time() - total_t0, 3)}
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            lines = [L for L in range(400) if solver.Value(y[L]) == 1]
            ok, info = C.verify_lines_load(G, lines, 4, 200)
            h = C.cover_hash(lines)
            ov = {k: len(set(lines) & set(known[k])) for k in known}
            rec.update({"ok": ok, "load_hist": info["load_hist"], "hash": h, "known_match": known_hashes.get(h), "overlap_known2": ov})
            runs.append(rec)
            print(f"[{args.tag}] run {len(runs)-1}: {st} in {dur:.2f}s lines={len(lines)} ok={ok} hash={h} known={known_hashes.get(h)} ov={ov}", flush=True)
            if ok and h not in [f["hash"] for f in found]:
                found.append({"hash": h, "lines": lines, "overlap_known2": ov, "run": rec})
            # no-good clause excluding this exact line set
            ls = set(lines)
            model.AddBoolOr([y[L].Not() if L in ls else y[L] for L in range(400)])
            if not ok:
                break
            if status == cp_model.OPTIMAL and len(found) and False:
                pass
        else:
            runs.append(rec)
            print(f"[{args.tag}] run {len(runs)-1}: {st} in {dur:.2f}s total={time.time()-total_t0:.2f}s", flush=True)
            break

    out = {
        "experiment": "w37-nonsinger-m4-20261226",
        "tag": args.tag,
        "engine": "ortools CP-SAT " + cp_model.__name__,
        "params": vars(args),
        "wall_s": round(time.time() - t0, 3),
        "solve_wall_s": round(time.time() - total_t0, 3),
        "num_distinct_found": len(found),
        "runs": runs,
        "found": found,
    }
    C.OUT.mkdir(exist_ok=True)
    with open(C.OUT / f"cpsat_{args.tag}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(f"[{args.tag}] DONE found={len(found)} runs={len(runs)} wall={time.time()-t0:.2f}s -> cpsat_{args.tag}.json", flush=True)


if __name__ == "__main__":
    main()
