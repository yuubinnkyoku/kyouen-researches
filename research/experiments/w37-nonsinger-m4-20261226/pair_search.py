"""Direct unfixed search for a disjoint pair of 100-line 2-covers (A,B).

Variables a_L,b_L in {0,1}; a_L+b_L<=1; for every point sum_{L through p} a_L=2
and sum_{L through p} b_L=2.  Any solution is a split m=4 cover A union B.
Symmetry break: a_0=1.  Justification: if (A,B) is any disjoint pair, swap the
two names so that 0's point? More precisely choose a line in A, apply a
collineation of W(3,7) (PSp transitive on lines) sending it to line 0; then A
contains 0.  No assumption is made about B containing 0 (it cannot).
"""
from __future__ import annotations

import argparse
import json
import time

import common as C
from ortools.sat.python import cp_model


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="pair_free")
    ap.add_argument("--time", type=float, default=240.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--fix-b", default=None, help="optional comma list for fixed B lines (e.g. Y0)")
    ap.add_argument("--log-search", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    G = C.build()
    known = C.load_known_2covers(G)
    model = cp_model.CpModel()
    a = [model.NewBoolVar(f"a_{L}") for L in range(400)]
    b = [model.NewBoolVar(f"b_{L}") for L in range(400)]
    for L in range(400):
        model.Add(a[L] + b[L] <= 1)
    lf = G["lines_through"]
    for p in range(400):
        model.Add(sum(a[L] for L in lf[p]) == 2)
        model.Add(sum(b[L] for L in lf[p]) == 2)
    model.Add(a[0] == 1)
    if args.fix_b:
        for L in (int(x) for x in args.fix_b.split(",") if x.strip()):
            model.Add(b[L] == 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(args.time)
    solver.parameters.num_search_workers = int(args.workers)
    solver.parameters.random_seed = int(args.seed)
    solver.parameters.log_search_progress = bool(args.log_search)
    status = solver.Solve(model)
    st = solver.StatusName(status)
    dur = time.time() - t0
    out = {"experiment": "w37-nonsinger-m4-20261226", "tag": args.tag, "engine": "ortools CP-SAT", "params": vars(args),
           "status": st, "wall_s": round(dur, 3), "solutions": []}
    print(f"[pair {args.tag}] status={st} wall={dur:.2f}s", flush=True)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        A = sorted(L for L in range(400) if solver.Value(a[L]) == 1)
        B = sorted(L for L in range(400) if solver.Value(b[L]) == 1)
        okA, infoA = C.verify_lines_load(G, A, 2, 100)
        okB, infoB = C.verify_lines_load(G, B, 2, 100)
        inter = len(set(A) & set(B))
        Cset = sorted(set(A) | set(B))
        okC, infoC = C.verify_lines_load(G, Cset, 4, 200)
        out["solutions"].append({"A": A, "B": B, "A_ok": okA, "A_info": infoA, "B_ok": okB, "B_info": infoB,
                                 "intersection_AB": inter, "C_union_ok": okC, "C_union_size": len(Cset),
                                 "C_union_hash": C.cover_hash(Cset), "C_union_lines": Cset,
                                 "A_hash": C.cover_hash(A), "B_hash": C.cover_hash(B),
                                 "overlap_A_known2": {k: len(set(A) & set(known[k])) for k in known},
                                 "overlap_B_known2": {k: len(set(B) & set(known[k])) for k in known}})
        print(f"[pair {args.tag}] SOLUTION A={len(A)} ok={okA} B={len(B)} ok={okB} inter={inter} union_ok={okC} hash={C.cover_hash(Cset)}", flush=True)
    C.OUT.mkdir(exist_ok=True)
    with open(C.OUT / f"pair_{args.tag}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
