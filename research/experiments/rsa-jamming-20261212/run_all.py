"""RSA jamming driver: jammed-size distributions for n = 8..20.

Deterministic: a single random.Random(SEED) stream feeds all runs in a fixed
order.  Writes output/results.json (sort_keys).  Records, for n = 8 and
n = 10, the fraction of runs jammed at the known minimum-maximal sizes
s_8 = 8 (K0032) and s_10 = 10 (K0034); verifies maximality of sample runs
with the direct determinant predicate.
"""

import json
import os
import random
import statistics

import rsa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SEED = 20261212
TRIALS = {8: 2000, 10: 2000, 12: 1500, 14: 1200, 16: 1000, 18: 800, 20: 800}
KNOWN_MIN_MAXIMAL = {8: 8, 10: 10}  # K0032, K0034


def main():
    rng = random.Random(SEED)
    results = {"seed": SEED, "boards": {}}
    for n, trials in TRIALS.items():
        sizes = []
        verified = 0
        for t in range(trials):
            placed = rsa.rsa_run(n, rng)
            sizes.append(len(placed))
            if t < 2:
                assert rsa.is_maximal_direct(placed, n), (n, t, placed)
                verified += 1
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
            "mean_over_n": statistics.fmean(sizes) / n,
            "verified_direct": verified,
        }
        if n in KNOWN_MIN_MAXIMAL:
            s = KNOWN_MIN_MAXIMAL[n]
            entry["known_min_maximal"] = s
            entry["frac_at_known_min"] = sum(1 for z in sizes if z == s) / trials
            entry["frac_below_known_min"] = sum(1 for z in sizes if z < s) / trials
        results["boards"][str(n)] = entry
        print(
            "n=%2d trials=%d mean=%.3f (mean/n=%.3f) sd=%.2f min=%d med=%d max=%d"
            % (n, trials, entry["mean"], entry["mean_over_n"], entry["stdev"],
               entry["min"], entry["median"], entry["max"]),
            flush=True,
        )

    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "results.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
