"""Genetic algorithm on the exact-cover (XCC) instance for m=4.

Population of 100-line subsets of the 300 free lines.  Fitness = L1 deviation
sum_c |count_c - demand_c| (0 = solution).  Selection by tournament, crossover
by union-then-trim, mutation by random swaps.  Elitism keeps the best.  Run for
a wall-clock budget.

    python ga_exact.py --fix output/dual_q7_m2.json --m 4 --time 120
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


def cost_of(sel, rows, demands, ncols):
    counts = [0] * ncols
    for ri in sel:
        for c in rows[ri]:
            counts[c] += 1
    return sum(abs(counts[c] - demands[c]) for c in range(ncols)), counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--fix", default="")
    ap.add_argument("--m", type=int, default=4)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--pop", type=int, default=40)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    fixrec = json.load(open(a.fix))
    fixed = fixrec["solution"]
    if not a.q:
        a.q = fixrec["q"]
    free, demands, rows, col_rowmask, n, nl = build_instance(a.q, a.m, fixed)
    nrows = len(free)
    ncols = len(demands)
    target = (a.m - 2) * n // (a.q + 1)
    rng = random.Random(a.seed)

    t0 = time.time()
    # initial population
    pop = []
    for _ in range(a.pop):
        sel = set(rng.sample(range(nrows), target))
        c, _ = cost_of(sel, rows, demands, ncols)
        pop.append((c, sel))
    pop.sort(key=lambda x: x[0])
    best_cost = pop[0][0]
    best_sel = set(pop[0][1])
    generations = 0

    def tournament():
        a1 = rng.randrange(len(pop))
        a2 = rng.randrange(len(pop))
        return pop[a1] if pop[a1][0] <= pop[a2][0] else pop[a2]

    while time.time() - t0 < a.time:
        generations += 1
        newpop = [pop[0]]  # elitism
        while len(newpop) < a.pop and time.time() - t0 < a.time:
            p1 = tournament()
            p2 = tournament()
            # crossover: union then trim/pad
            union = set(p1[1]) | set(p2[1])
            if len(union) >= target:
                child = set(rng.sample(list(union), target))
            else:
                child = set(union)
                remaining = [i for i in range(nrows) if i not in child]
                child |= set(rng.sample(remaining, target - len(child)))
            # mutation: a few swaps
            for _ in range(3):
                if rng.random() < 0.5:
                    out = rng.choice(list(child))
                    inn = rng.randrange(nrows)
                    if inn not in child:
                        child.discard(out)
                        child.add(inn)
            c, _ = cost_of(child, rows, demands, ncols)
            newpop.append((c, child))
            if c < best_cost:
                best_cost = c
                best_sel = set(child)
                if best_cost == 0:
                    break
        pop = sorted(newpop, key=lambda x: x[0])[:a.pop]
        if best_cost == 0:
            break

    # verify solution
    profile = None
    total_size = None
    if best_cost == 0:
        Y = set(fixed) | {free[ri] for ri in best_sel}
        geo = wplane.build(a.q)
        prof = {}
        for p in range(geo["n"]):
            k = sum(1 for li in geo["lines_through"][p] if li in Y)
            prof[k] = prof.get(k, 0) + 1
        profile = {str(k): c for k, c in sorted(prof.items())}
        total_size = len(Y)

    rec = {"q": a.q, "m": a.m, "fix": a.fix, "fixed_size": len(fixed),
           "method": "genetic algorithm on exact-cover instance",
           "target_selected": target, "free_lines": nrows, "columns": ncols,
           "population": a.pop, "generations": generations,
           "best_cost": best_cost, "best_is_solution": best_cost == 0,
           "time_limit_s": a.time, "wall_s": round(time.time() - t0, 2),
           "seed": a.seed}
    if profile is not None:
        rec["profile"] = profile
        rec["total_size"] = total_size
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(rec, open(a.out, "w"), indent=1)
    print(json.dumps(rec, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
