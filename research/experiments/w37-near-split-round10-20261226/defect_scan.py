"""Round10 near-defect scan: min L1 split defect D(C) of round9 new m4 covers.

For each 200-line cover C in the tracked round9 set, solve CP-SAT over binary
h_l (l in C):
    z_p >= |sum_{l in C, p in l} h_l - 2|   (AddAbsEquality)
    minimize sum_p z_p
in two variants: unconstrained |H|, and |H|=100.  A valid split of C into two
2-covers is exactly D(C)=0 with |H|=100 (then C\\H is automatically the other
2-cover).  All values are independently recomputed from the returned H.

Outputs one jsonl line per (cover, variant). Resumable: existing keys skipped.
"""
from __future__ import annotations
import argparse, gzip, json, os, sys, time
from collections import Counter
from pathlib import Path
import multiprocessing as mp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226/output"
ALL400 = (1 << 400) - 1


def init_worker():
    global LINES, PT_LINES
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    LINES = [tuple(L) for L in wplane.build(7)["iso_lines"]]
    PT_LINES = [[] for _ in range(400)]
    for l, L in enumerate(LINES):
        for p in L:
            PT_LINES[p].append(l)


def load_covers(which):
    masks = []
    if which in ("canonical835", "canonical835-complements"):
        with gzip.open(R9 / "new_covers_canonical835.jsonl.gz", "rt") as f:
            for line in f:
                if not line.strip():
                    continue
                r = json.loads(line)
                m = int(r["canonical_hex"], 16)
                if which == "canonical835-complements":
                    m = ALL400 ^ m
                masks.append(m)
        assert len(masks) == 835
    elif which == "all1670":
        with gzip.open(R9 / "new_covers_all1670_masks.txt.gz", "rt") as f:
            masks = sorted({int(x.strip(), 16) for x in f if x.strip()})
        assert len(masks) == 1670
    elif which == "all1670-unsorted":
        with gzip.open(R9 / "new_covers_all1670_masks.txt.gz", "rt") as f:
            masks = [int(x.strip(), 16) for x in f if x.strip()]
        assert len(masks) == 1670
    else:
        raise SystemExit(which)
    assert len(set(masks)) == len(masks)
    return masks


def solve_one(mask, fix_size, timelimit, seed, workers=1):
    from ortools.sat.python import cp_model
    t0 = time.time()
    C = [l for l in range(400) if (mask >> l) & 1]
    assert len(C) == 200
    model = cp_model.CpModel()
    h = {l: model.NewBoolVar(f"h{l}") for l in C}
    if fix_size:
        model.Add(sum(h.values()) == 100)
    zs = []
    loads = []
    for p in range(400):
        inc = [h[l] for l in PT_LINES[p] if l in h]
        assert len(inc) == 4, (p, len(inc))
        y = sum(inc)
        loads.append(y)
        z = model.NewIntVar(0, 2, f"z{p}")
        model.AddAbsEquality(z, y - 2)
        zs.append(z)
    model.Minimize(sum(zs))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = workers
    solver.parameters.max_time_in_seconds = timelimit
    solver.parameters.random_seed = seed
    status = solver.Solve(model)
    name = solver.StatusName(status)
    rec = dict(fix_size=fix_size, status=name, wall_s=round(time.time() - t0, 4),
               timelimit=timelimit, seed=seed)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [l for l in C if solver.Value(h[l])]
        # independent recomputation
        count = Counter()
        for l in sel:
            for p in LINES[l]:
                count[p] += 1
        dev = [abs(count[p] - 2) for p in range(400)]
        D = sum(dev)
        assert len(sel) == solver.Value(sum(h.values()))
        assert D == solver.Value(sum(zs)), (D, solver.Value(sum(zs)))
        rec.update(D=int(D), best_bound=float(solver.BestObjectiveBound()),
                   n_selected=len(sel), loads=dict(sorted(Counter(count[p] for p in range(400)).items())),
                   deviations=dict(sorted(Counter(dev).items())),
                   defect_points=[p for p in range(400) if count[p] != 2],
                   H_in_C_hex=hex(sum(1 << l for l in sel)))
    else:
        rec.update(best_bound=float(solver.BestObjectiveBound()))
    return rec


def work(task):
    idx, mask, kind, fix_sizes, timelimit, seed = task
    out = []
    for fix_size in fix_sizes:
        rec = solve_one(mask, fix_size, timelimit, seed + idx)
        rec.update(idx=idx, kind=kind, mask_hex=hex(mask))
        out.append(rec)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--which", default="canonical835")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--timelimit", type=float, default=20.0)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--mode", choices=["both", "free", "fixed100"], default="both")
    ap.add_argument("--out", default="defect_results.jsonl")
    ap.add_argument("--stride", type=int, default=1)
    ap.add_argument("--offset", type=int, default=0)
    args = ap.parse_args()
    t0 = time.time()
    masks = load_covers(args.which)
    outpath = HERE / args.out
    done = set()
    if outpath.exists():
        for line in outpath.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                done.add((args.which, r["idx"], r["fix_size"]))
    fix_sizes = {"both": [False, True], "free": [False], "fixed100": [True]}[args.mode]
    tasks = []
    for idx in range(args.offset, len(masks), args.stride):
        if args.limit and len(tasks) >= args.limit:
            break
        if all((args.which, idx, fs) in done for fs in fix_sizes):
            continue
        tasks.append((idx, masks[idx], args.which, fix_sizes, args.timelimit, args.seed))
    print(f"which={args.which} total={len(masks)} to_solve={len(tasks)} done_before={len(done)} procs={args.procs} timelimit={args.timelimit}", flush=True)
    n = 0
    with outpath.open("a", encoding="utf-8") as fout, mp.Pool(args.procs, initializer=init_worker) as pool:
        for res in pool.imap_unordered(work, tasks, chunksize=1):
            for r in res:
                fout.write(json.dumps(r, sort_keys=True) + "\n")
                fout.flush()
                n += 1
            if n % 20 == 0:
                print(f"progress records={n}/{len(tasks)*len(fix_sizes)} elapsed={time.time()-t0:.1f}s", flush=True)
    print(f"DONE records={n} elapsed={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
