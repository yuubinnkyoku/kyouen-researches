"""RSA (random sequential adsorption) on the parabola zero-sum board.

Process: repeatedly add a uniformly random still-safe point t in [-n, n]
until the set is maximal zero-sum-free.  A point t is blocked iff some
triple of placed stones sums to -t; maintain the blocked set incrementally
(each new stone s blocks -(a+b+s) for every pair a<b in the placed set).
Deterministic given seed.  Writes output/rsa.json.
"""

import itertools
import json
import os
import random
import statistics

import geom

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SEED = 20261212
NS_TRIALS = {8: 3000, 12: 3000, 16: 2000, 20: 2000, 30: 1500, 40: 1500}


def rsa_run(n, rng):
    pts = geom.board_points(n)
    placed = []
    placed_set = set()
    blocked = set()
    while True:
        choices = [t for t in pts if t not in placed_set and t not in blocked]
        if not choices:
            return placed
        s = rng.choice(choices)
        # new triples {a, b, s} block t = -(a+b+s)
        for a, b in itertools.combinations(placed, 2):
            blocked.add(-(a + b + s))
        placed.append(s)
        placed_set.add(s)
        blocked.discard(s)


def verify_maximal(n, placed):
    sset = set(placed)
    for quad in itertools.combinations(placed, 4):
        assert not geom.independent_forbidden(quad), quad
    for t in range(-n, n + 1):
        if t in sset:
            continue
        assert any(sum(tri) + t == 0 for tri in itertools.combinations(placed, 3)), t


def main():
    rng = random.Random(SEED)
    results = {"seed": SEED, "boards": {}}
    for n, trials in NS_TRIALS.items():
        sizes = []
        for trial in range(trials):
            placed = rsa_run(n, rng)
            if trial < 2:
                verify_maximal(n, placed)
            sizes.append(len(placed))
        ss = sorted(sizes)
        entry = {
            "n": n,
            "trials": trials,
            "mean": statistics.fmean(sizes),
            "stdev": statistics.pstdev(sizes),
            "min": ss[0],
            "p05": ss[int(0.05 * trials)],
            "median": ss[trials // 2],
            "p95": ss[int(0.95 * trials) - 1],
            "max": ss[-1],
            "K_n_plus_2": n + 2,
        }
        results["boards"][str(n)] = entry
        print(
            "n=%2d trials=%d mean=%.2f sd=%.2f min=%d med=%d max=%d (K=n+2=%d)"
            % (n, trials, entry["mean"], entry["stdev"], ss[0], entry["median"], ss[-1], n + 2),
            flush=True,
        )
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "rsa.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
