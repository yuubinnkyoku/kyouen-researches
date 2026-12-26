"""Exact-load repair CP-SAT: find valid W(3,7) 2-cover (100 lines, load2 at all
400 points) among all 400 isotropic lines, minimizing Hamming distance to a
near-half assignment H0 (a 100-line subset of C).  A FEASIBLE result is an
immediately verified 2-cover; OPTIMAL additionally proves minimum distance.
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idx", type=int, required=True)
    ap.add_argument("--hint-json", required=True)
    ap.add_argument("--hint-key", default="fixed100")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--maxdist", type=int, default=-1, help="optional upper bound on Hamming distance")
    ap.add_argument("--out", default="repair_cpsat.jsonl")
    args = ap.parse_args()
    from ortools.sat.python import cp_model
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    lines = [tuple(L) for L in wplane.build(7)["iso_lines"]]
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    recs = json.loads((HERE / args.hint_json).read_text())
    H0 = None
    for r in recs:
        if r["idx"] == args.idx:
            H0 = set(r[args.hint_key]["H"])
            break
    assert H0 is not None and len(H0) == 100
    h0mask = sum(1 << l for l in H0)
    t0 = time.time()
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{l}") for l in range(400)]
    m.Add(sum(x) == 100)
    for p in range(400):
        m.Add(sum(x[l] for l in pt_lines[p]) == 2)
    dist = []
    for l in range(400):
        if l in H0:
            dist.append(1 - x[l])
        else:
            dist.append(x[l])
    D = sum(dist)
    if args.maxdist >= 0:
        m.Add(D <= args.maxdist)
    m.Minimize(D)
    for l in range(400):
        m.AddHint(x[l], 1 if l in H0 else 0)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = args.workers
    solver.parameters.max_time_in_seconds = args.time
    solver.parameters.random_seed = args.seed
    status = solver.Solve(m)
    name = solver.StatusName(status)
    rec = dict(kind="repair_cpsat", idx=args.idx, hint_file=args.hint_json, hint_key=args.hint_key,
               workers=args.workers, timelimit=args.time, status=name, wall_s=round(time.time() - t0, 3),
               dist_bound=float(solver.BestObjectiveBound()))
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [l for l in range(400) if solver.Value(x[l])]
        cnt = Counter()
        for l in sel:
            for p in lines[l]:
                cnt[p] += 1
        assert len(sel) == 100 and all(cnt[p] == 2 for p in range(400)), Counter(cnt.values())
        smask = sum(1 << l for l in sel)
        rec.update(valid_2cover=True, dist=int(solver.ObjectiveValue()),
                   dist_bound=float(solver.BestObjectiveBound()),
                   n=len(sel), H=sorted(sel), H_hex=hex(smask),
                   overlap_H0=len(H0 & set(sel)), overlap_C=(smask & int(recs[args.idx]["mask_hex"], 16)).bit_count() if "mask_hex" in recs[args.idx] else None,
                   in_C_added=len(set(sel) - {l for l in range(400) if (int(recs[args.idx]["mask_hex"], 16) >> l) & 1}) if "mask_hex" in recs[args.idx] else None)
        assert rec["overlap_H0"] == 100 - rec["dist"] // 2, (rec["overlap_H0"], rec["dist"])
        print("FOUND_2COVER", json.dumps({k: v for k, v in rec.items() if k != "H"}), flush=True)
    else:
        rec.update(valid_2cover=False)
        print("NO_WITNESS", json.dumps(rec), flush=True)
    with (HERE / args.out).open("a") as f:
        f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()
