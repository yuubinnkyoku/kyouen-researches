#!/usr/bin/env python3
"""Time-limited CP-SAT all-solution enumeration over the anchored free352 model.

Blocks all covers in out/blocked_covers.json so only new anchored covers can be
returned.  Every enumerated solution D is verified and its trade twin profiled.
"""
from __future__ import annotations
import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", default="R", choices=["R", "A"])
    ap.add_argument("--time", type=float, default=15.0)
    ap.add_argument("--blocks", default=str(HERE / "out/blocked_covers.json"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--max-sols", type=int, default=0)
    args = ap.parse_args()
    from ortools.sat.python import cp_model
    geo = common.Geo()
    dat = geo.anchored(args.target)
    free = dat["free"]
    idx = {li: k for k, li in enumerate(free)}
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{k}") for k in range(len(free))]
    for coef, d in dat["rows"]:
        model.Add(sum(x[k] for k in coef) == d)
    B = json.loads(Path(args.blocks).read_text()) if args.blocks else {"block_R": [], "block_A": []}
    for S in B["block_" + args.target]:
        ks = [idx[li] for li in S if li in idx]
        assert len(ks) == 76
        model.Add(sum(x[k] for k in ks) <= 75)
    print("target", args.target, "blocks", len(B["block_" + args.target]), "free", len(free), flush=True)

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.records = []
            self.seen = set()
            self.t0 = time.time()

        def on_solution_callback(self):
            Sfree = [free[k] for k in range(len(free)) if self.Value(x[k]) == 1]
            D = sorted(dat["target"] + Sfree)
            m = geo.mask_hex(D)
            if m in self.seen:
                return
            self.seen.add(m)
            v = geo.verify(D)
            pr = geo.profile(D)
            T = geo.twin(D, args.target)
            vt = geo.verify(T)
            pt = geo.profile(T)
            self.records.append(dict(maskD=m, maskTwin=geo.mask_hex(T), D=D, twin=T,
                                     okD=v["ok"], okTwin=vt["ok"], ovD=geo.overlap_y0(D), ovTwin=geo.overlap_y0(T),
                                     labelD=pr["profile_label"], labelTwin=pt["profile_label"],
                                     profileD=pr["compact"], profileTwin=pt["compact"],
                                     adjHistD=pr["adjacent_common_neighbor_hist"]))
            if len(self.records) <= 10 or len(self.records) % 25 == 0:
                print(f"  sol {len(self.records)} elapsed {time.time()-self.t0:.1f} ov {geo.overlap_y0(D)}/{geo.overlap_y0(T)} "
                      f"D:{pr['profile_label']} T:{pt['profile_label']}", flush=True)
            if args.max_sols and len(self.records) >= args.max_sols:
                self.StopSearch()

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.time
    solver.parameters.num_search_workers = 1
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.cp_model_presolve = True
    cb = CB()
    t0 = time.time()
    status = solver.Solve(model, cb)
    wall = time.time() - t0
    out = Path(args.out) if args.out else HERE / "out" / f"enum_{args.target}.json"
    summary = dict(target=args.target, time_limit=args.time, status=solver.StatusName(status),
                   wall=round(wall, 2), n_solutions=len(cb.records),
                   labels=dict(Counter(r["labelD"] for r in cb.records)),
                   twin_labels=dict(Counter(r["labelTwin"] for r in cb.records)),
                   new_outside_known3=[r for r in cb.records if r["labelD"] == "NEW_profile" or r["labelTwin"] == "NEW_profile"],
                   records=cb.records)
    out.write_text(json.dumps(summary, indent=1) + "\n")
    print("DONE", args.target, solver.StatusName(status), "wall", round(wall, 2), "solutions", len(cb.records),
          "labels", summary["labels"], "twin", summary["twin_labels"], "out", out, flush=True)


if __name__ == "__main__":
    main()
