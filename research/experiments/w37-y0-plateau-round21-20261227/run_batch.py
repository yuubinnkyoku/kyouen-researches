#!/usr/bin/env python3
"""Batch runner for cpsat_local runs (thread pool; each job gets its own solver)."""
import argparse
import json
import random
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import cpsat_local as C
from geom import Geom, HERE

g = Geom()
LOCK = threading.Lock()


def resolve_seed(hex_or_alias):
    ex = json.loads((HERE / "explore_seeds.json").read_text())
    e16 = [x["hex"] for x in ex["e16"]]
    if hex_or_alias.startswith("E16:"):
        return e16[int(hex_or_alias.split(":")[1])]
    if hex_or_alias == "E24_REPORT":
        return "8204a0a241140910988d00908502826220149041440c8481822109219022114025240a410520131109029104c28422502250"
    if hex_or_alias.startswith("E24_R18:"):
        return ex["e24_round18"][int(hex_or_alias.split(":")[1])]["hex"]
    assert len(hex_or_alias) == 100, hex_or_alias
    return hex_or_alias


def build_F(rec, spec, k, seed):
    touch = sorted({i for p in rec["low"] + rec["high"] for i in g.inc[p]} & set(rec["key"]))
    if spec == "touch":
        F = touch
    elif spec.startswith("touch+extras:"):
        n = int(spec.split(":")[1])
        pool = sorted(set(rec["key"]) - set(touch))
        rng = random.Random(seed * 7919 + 17)
        F = sorted(set(touch) | set(rng.sample(pool, n)))
    elif spec.startswith("ids:"):
        F = [int(x) for x in spec[4:].split(",") if x]
    elif spec.startswith("lowonly"):
        F = []
    else:
        raise ValueError(spec)
    if k is not None and len(F) != k:
        raise ValueError(f"F size {len(F)} != k {k} ({spec})")
    return F


def do_job(job):
    hexs = resolve_seed(job["hex"])
    rec = C.parse_hex(hexs)
    kind = job.get("kind", "exchange")
    seed = job.get("seed", 1)
    F = None
    k = job.get("k")
    if kind == "fixedF":
        F = build_F(rec, job.get("F", "touch"), k, seed)
        if k is None:
            k = len(F)
    out = C.run(rec, kind, k, bound=job.get("bound"), optimize=job.get("optimize", False),
                F=F, hint=job.get("hint", True), workers=job.get("workers", 4),
                time_limit=job.get("time", 30.0), log=job.get("log", False),
                seed=seed, tag=job.get("tag", ""), quiet=True)
    out["job"] = job
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jobs")
    ap.add_argument("--out", required=True)
    ap.add_argument("--parallel", type=int, default=4)
    a = ap.parse_args()
    jobs = json.loads(Path(a.jobs).read_text())
    outpath = Path(a.out)
    t0 = time.time()
    results = []
    lock = threading.Lock()

    def write(r):
        with lock:
            with open(outpath, "a", encoding="utf-8") as f:
                f.write(json.dumps(r) + "\n")

    with ThreadPoolExecutor(max_workers=a.parallel) as ex:
        futs = {ex.submit(do_job, j): j for j in jobs}
        for fut in as_completed(futs):
            j = futs[fut]
            try:
                r = fut.result()
                write(r)
                results.append(r)
                brief = {k: r.get(k) for k in ["tag", "model", "k", "bound", "status", "objective", "best_bound", "wall_s", "E", "is_seed", "hex"] if k in r}
                if "seed_removed" in r:
                    brief["diff"] = len(r["seed_removed"])
                print(json.dumps(brief), flush=True)
            except Exception as e:
                r = {"tag": j.get("tag"), "error": repr(e)}
                write(r)
                print("ERROR", j.get("tag"), repr(e), flush=True)
    print(f"done {len(results)} jobs in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
