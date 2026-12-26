#!/usr/bin/env python3
"""Round18 CP-SAT worker: exact-2-of-8 feasibility with random linear objectives,
random seeds/hints, incremental no-goods over found models (and optional pool).
Scratch only. Single search worker per process so the portfolio can run in parallel.
"""
from __future__ import annotations
import argparse, json, random, sys, time
from collections import Counter
from pathlib import Path
from ortools.sat.python import cp_model
from common import HERE, load_geometry, load_pools, validate_mask, profile_of, profile_label


def log(lf, *xs):
    lf.write(" ".join(str(x) for x in xs) + "\n"); lf.flush()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--mode", choices=["random_obj", "feas", "random_hint"], default="random_obj")
    ap.add_argument("--poll", default="none")
    ap.add_argument("--maxtime", type=float, default=1300.0)
    ap.add_argument("--per_attempt", type=float, default=45.0)
    ap.add_argument("--wrange", type=int, default=100)
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args()
    outdir = HERE / "models"; logdir = HERE / "logs"; logdir.mkdir(exist_ok=True)
    jsonpath = outdir / f"{a.tag}.models.jsonl"
    lf = open(logdir / f"{a.tag}.log", "a", encoding="utf-8", buffering=1)
    t0 = time.time()
    lines, pt_lines = load_geometry()
    pools = load_pools()
    rng = random.Random(a.seed ^ 0xC95A7D1E)
    masks = pools.get(a.poll, [])
    log(lf, f"START tag={a.tag} mode={a.mode} seed={a.seed} pool={a.poll}({len(masks)}) maxtime={a.maxtime} per_attempt={a.per_attempt} wrange={a.wrange} workers={a.workers}")
    n = 400
    found = []
    idx = 0
    attempt = 0
    status_all = []
    while True:
        elapsed = time.time() - t0
        remaining = a.maxtime - elapsed
        if remaining <= 2.0:
            log(lf, f"DEADLINE elapsed={elapsed:.2f} models={idx}"); break
        model = cp_model.CpModel()
        x = [model.NewBoolVar(f"x{l}") for l in range(n)]
        for p in range(n):
            model.Add(sum(x[l] for l in pt_lines[p]) == 2)
        for m in masks:
            ls = [l for l in range(n) if (m >> l) & 1]
            model.Add(sum(x[l] for l in ls) <= 99)
        for m in found:
            ls = [l for l in range(n) if (m >> l) & 1]
            model.Add(sum(x[l] for l in ls) <= 99)
        seed_i = rng.randrange(1, 2**31 - 1)
        weights = None
        if a.mode == "random_obj":
            weights = [rng.randint(-a.wrange, a.wrange) for _ in range(n)]
            model.Maximize(sum(weights[l] * x[l] for l in range(n)))
        elif a.mode == "random_hint":
            # random complete hint: random 100-line subset (generally infeasible; hint only guides)
            hint = set(rng.sample(range(n), 100))
            for l in range(n):
                model.AddHint(x[l], 1 if l in hint else 0)
        solver = cp_model.CpSolver()
        sp = solver.parameters
        sp.num_search_workers = a.workers
        sp.random_seed = seed_i
        sp.max_time_in_seconds = min(remaining - 1.0, a.per_attempt)
        sp.stop_after_first_solution = True
        sp.randomize_search = True
        sp.log_search_progress = False
        ts = time.time()
        status = solver.Solve(model)
        solve_elapsed = time.time() - ts
        attempt += 1
        stname = solver.StatusName(status)
        status_all.append([attempt, stname, round(solve_elapsed, 3)])
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            H = sorted(l for l in range(n) if solver.Value(x[l]))
            loads = [0] * n
            for l in H:
                for p in lines[l]:
                    loads[p] += 1
            ok = len(H) == 100 and len(set(H)) == 100 and all(v == 2 for v in loads)
            m = sum(1 << l for l in H)
            rec = {"tag": a.tag, "solver": "cpsat", "mode": a.mode, "seed": a.seed, "attempt": attempt, "solver_seed": seed_i,
                   "wrange": a.wrange, "pool": a.poll, "idx": idx, "time": time.time(), "solve_elapsed": round(solve_elapsed, 3),
                   "total_elapsed": round(time.time() - t0, 3), "hex": format(m, "0100x"), "lines": H, "valid": bool(ok),
                   "loads_hist": {str(k): v for k, v in sorted(Counter(loads).items())}, "profile": profile_of(H, lines) if ok else None}
            with open(jsonpath, "a", encoding="utf-8") as jf:
                jf.write(json.dumps(rec, separators=(",", ":")) + "\n")
            log(lf, f"MODEL idx={idx} attempt={attempt} status={stname} valid={ok} solve_elapsed={solve_elapsed:.2f} total_elapsed={time.time()-t0:.2f} hex=0x{rec['hex']}")
            found.append(m); idx += 1
            # try to block duplicates by mask (found list unique); if duplicate returned, add until new
            if len(set(found)) != len(found):
                log(lf, "DUPLICATE_BLOCKED_RETRY")
                found = sorted(set(found))
        else:
            log(lf, f"ATTEMPT {attempt} status={stname} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}")
        if status == cp_model.INFEASIBLE and not found:
            # blockers might be inconsistent only if pool itself covers everything unlikely; stop.
            log(lf, "INFEASIBLE_WITH_POOL_OR_NO_SOLUTION"); break
    (HERE / "out" / f"{a.tag}.status.json").write_text(json.dumps({"tag": a.tag, "models": idx, "attempts": attempt, "statuses": status_all, "elapsed": round(time.time() - t0, 2)}, indent=1))
    log(lf, f"DONE models={idx} attempts={attempt} total={time.time()-t0:.2f}")


if __name__ == "__main__":
    main()
