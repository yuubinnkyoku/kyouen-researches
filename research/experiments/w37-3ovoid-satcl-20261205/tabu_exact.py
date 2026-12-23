import argparse
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))

import wplane
from exact_cover_m4 import build_instance


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--fix", default="")
    ap.add_argument("--m", type=int, default=4)
    ap.add_argument("--time", type=float, default=300.0)
    ap.add_argument("--target", type=int, default=0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--sample", type=int, default=64)
    ap.add_argument("--tenure", type=int, default=12)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    fixrec = json.load(open(a.fix))
    fixed = fixrec["solution"]
    if not a.q:
        a.q = fixrec["q"]
    free, demands, rows, col_rowmask, n, nl = build_instance(a.q, a.m, fixed)
    nrows = len(free)
    ncols = len(demands)
    target = a.target if a.target > 0 else (a.m - 2) * n // (a.q + 1)
    rng = random.Random(a.seed)

    t0 = time.time()
    best_cost = 10**9
    best_sel = None
    restarts = 0
    iters = 0
    moves_accepted = 0

    while time.time() - t0 < a.time:
        restarts += 1
        sel = set(rng.sample(range(nrows), target))
        counts = [0] * ncols
        for ri in sel:
            for c in rows[ri]:
                counts[c] += 1
        cur_cost = sum(abs(counts[c] - demands[c]) for c in range(ncols))
        tabu = {}  # move (out,in) -> expiry iter
        iter_local = 0
        while time.time() - t0 < a.time:
            iters += 1
            iter_local += 1
            best_delta = 10**9
            best_move = None
            # sample swaps
            sel_list = list(sel)
            for _ in range(a.sample):
                ri_out = rng.choice(sel_list)
                ri_in = rng.randrange(nrows)
                if ri_in in sel:
                    continue
                if tabu.get((ri_out, ri_in), 0) > iter_local:
                    continue
                # delta
                delta = 0
                for c in rows[ri_out]:
                    old = abs(counts[c] - demands[c])
                    counts[c] -= 1
                    new = abs(counts[c] - demands[c])
                    delta += new - old
                    counts[c] += 1
                for c in rows[ri_in]:
                    old = abs(counts[c] - demands[c])
                    counts[c] += 1
                    new = abs(counts[c] - demands[c])
                    delta += new - old
                    counts[c] -= 1
                if delta < best_delta:
                    best_delta = delta
                    best_move = (ri_out, ri_in)
            if best_move is None:
                break
            ri_out, ri_in = best_move
            # apply
            for c in rows[ri_out]:
                counts[c] -= 1
            for c in rows[ri_in]:
                counts[c] += 1
            sel.discard(ri_out)
            sel.add(ri_in)
            cur_cost += best_delta
            moves_accepted += 1
            tabu[(ri_out, ri_in)] = iter_local + a.tenure
            if cur_cost < best_cost:
                best_cost = cur_cost
                best_sel = set(sel)
                if best_cost == 0:
                    break
            if cur_cost == 0:
                break
        if best_cost == 0:
            break

    # verify
    profile = None
    sol_lines = None
    if best_cost == 0 and best_sel is not None:
        Y = set(fixed) | {free[ri] for ri in best_sel}
        geo = wplane.build(a.q)
        prof = {}
        for p in range(geo["n"]):
            k = sum(1 for li in geo["lines_through"][p] if li in Y)
            prof[k] = prof.get(k, 0) + 1
        profile = {str(k): c for k, c in sorted(prof.items())}
        sol_lines = sorted(Y)

    rec = {"q": a.q, "m": a.m, "fix": a.fix, "fixed_size": len(fixed),
           "method": "tabu search (steepest sampled swaps) on exact-cover instance",
           "target_selected": target, "free_lines": nrows, "columns": ncols,
           "restarts": restarts, "iterations": iters, "moves_accepted": moves_accepted,
           "sample": a.sample, "tenure": a.tenure,
           "best_cost": best_cost, "best_is_solution": best_cost == 0,
           "time_limit_s": a.time, "wall_s": round(time.time() - t0, 2),
           "seed": a.seed}
    if profile is not None:
        rec["profile"] = profile
        rec["size"] = len(sol_lines)
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(rec, open(a.out, "w"), indent=1)
    print(json.dumps({k: rec[k] for k in rec if k not in ("chosen",)}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
