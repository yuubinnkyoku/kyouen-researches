"""Local search on the exact-cover (XCC) instance for m=4.

State = a set of `target` free lines (100 for m=4).  Cost = sum over the 800
columns (400 points + 400 planes) of |count - demand|, demand = m-2.  A
solution has cost 0.  Moves are swaps (remove one selected line, add one
unselected line); a move is accepted on improvement or with simulated-annealing
probability.  Random restarts, wall-clock limit.

    python local_search_exact.py --fix output/dual_q7_m2.json --m 4 --time 120
"""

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
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--target", type=int, default=0)
    ap.add_argument("--seed", type=int, default=0)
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

    while time.time() - t0 < a.time:
        restarts += 1
        # random initial selection
        sel = set(rng.sample(range(nrows), target))
        counts = [0] * ncols
        for ri in sel:
            for c in rows[ri]:
                counts[c] += 1
        cost = sum(abs(counts[c] - demands[c]) for c in range(ncols))

        # current state
        cur_sel = set(sel)
        cur_counts = list(counts)
        cur_cost = cost
        T = 2.0
        no_improve = 0
        while time.time() - t0 < a.time:
            iters += 1
            # random swap
            ri_out = rng.choice(list(cur_sel))
            ri_in = rng.randrange(nrows)
            if ri_in in cur_sel:
                continue
            # apply tentatively
            # update counts
            delta = 0
            # remove ri_out
            for c in rows[ri_out]:
                old = abs(cur_counts[c] - demands[c])
                cur_counts[c] -= 1
                new = abs(cur_counts[c] - demands[c])
                delta += new - old
            # add ri_in
            for c in rows[ri_in]:
                old = abs(cur_counts[c] - demands[c])
                cur_counts[c] += 1
                new = abs(cur_counts[c] - demands[c])
                delta += new - old
            new_cost = cur_cost + delta
            accept = False
            if new_cost <= cur_cost:
                accept = True
            else:
                if rng.random() < pow(2.71828, -(new_cost - cur_cost) / max(T, 1e-6)):
                    accept = True
            if accept:
                cur_sel.discard(ri_out)
                cur_sel.add(ri_in)
                cur_cost = new_cost
                if cur_cost < best_cost:
                    best_cost = cur_cost
                    best_sel = set(cur_sel)
                    if best_cost == 0:
                        # solution found
                        break
                no_improve = 0
            else:
                # undo
                for c in rows[ri_in]:
                    cur_counts[c] -= 1
                for c in rows[ri_out]:
                    cur_counts[c] += 1
            T *= 0.99999
            no_improve += 1
            if no_improve > 5000:
                break
        if best_cost == 0:
            break
        if cur_cost < best_cost:
            best_cost = cur_cost
            best_sel = set(cur_sel)

    # verify if solution
    sol_lines = None
    profile = None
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
           "method": "local search (simulated annealing) on exact-cover instance",
           "target_selected": target, "free_lines": nrows, "columns": ncols,
           "restarts": restarts, "iterations": iters,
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
