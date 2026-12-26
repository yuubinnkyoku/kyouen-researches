"""Parallel heuristic defect scan for canonical835 (fixed100 swaps, or free).

Output jsonl per cover with best found D/E/loads/H. These are upper bounds on
the true min defect unless separately proven optimal by an exact solver.
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import Counter
from pathlib import Path
import multiprocessing as mp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import local_defect as LD

G = {}


def init_worker():
    lines = LD.get_lines()
    pmask = []
    for l in range(400):
        m = 0
        for p in lines[l]:
            m |= 1 << p
        pmask.append(m)
    G["lines"] = lines
    G["pmask"] = pmask


def work(task):
    idx, mask, mode, restarts, steps, T0, T1, seed = task
    lines, pmask = G["lines"], G["pmask"]
    C = [l for l in range(400) if (mask >> l) & 1]
    rec = dict(idx=idx, mask_hex=hex(mask))
    if mode in ("fixed100", "both"):
        best = None
        for r in range(restarts):
            res = LD.anneal_fixed100(C, lines, pmask, seed=seed + 1000 * idx + r, steps=steps, T0=T0, T1=T1)
            if best is None or res["E"] < best["E"]:
                best = res
        rec["fixed100"] = best
    if mode in ("free", "both"):
        best = None
        for r in range(restarts):
            res = LD.anneal_free(C, lines, pmask, seed=seed + 1000 * idx + r, steps=steps, T0=T0, T1=T1)
            if best is None or res["D"] < best["D"]:
                best = res
        rec["free"] = best
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--which", default="canonical835")
    ap.add_argument("--mode", choices=["fixed100", "free", "both"], default="fixed100")
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--restarts", type=int, default=2)
    ap.add_argument("--steps", type=int, default=120000)
    ap.add_argument("--T0", type=float, default=2.0)
    ap.add_argument("--T1", type=float, default=0.05)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", default="canonical835_sa_fixed.jsonl")
    args = ap.parse_args()
    t0 = time.time()
    masks = LD.load_covers(args.which)
    if args.limit:
        masks = masks[:args.limit]
    outpath = HERE / args.out
    done = set()
    if outpath.exists():
        for line in outpath.read_text().splitlines():
            if line.strip():
                done.add(json.loads(line)["idx"])
    tasks = [(i, m, args.mode, args.restarts, args.steps, args.T0, args.T1, args.seed)
             for i, m in enumerate(masks) if i not in done]
    print(f"which={args.which} total={len(masks)} done={len(done)} to_run={len(tasks)} procs={args.procs}", flush=True)
    n = 0
    with outpath.open("a", encoding="utf-8") as fout, mp.Pool(args.procs, initializer=init_worker) as pool:
        for rec in pool.imap_unordered(work, tasks, chunksize=1):
            fout.write(json.dumps(rec, sort_keys=True) + "\n")
            fout.flush()
            n += 1
            if n % 20 == 0:
                print(f"progress {len(done)+n}/{len(masks)} elapsed={time.time()-t0:.1f}s", flush=True)
    print(f"DONE n={len(done)+n} elapsed={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
