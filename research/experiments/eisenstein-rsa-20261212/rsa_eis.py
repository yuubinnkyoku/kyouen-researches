"""RSA jamming on Eisenstein (triangular) rhombus boards.

Reuses the sibling experiment's geometry (../eisenstein-lattice-20261212/geom.py):
points (i,j), 0<=i,j<n; forbidden quadruples via the integer determinant.
Process: repeatedly add a uniformly random still-safe point until maximal.
A point p is blocked iff some forbidden quadruple {p} u T has T fully placed.
Writes output/rsa.json.  Deterministic given the fixed seed.
"""

import importlib.util
import itertools
import json
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SIBLING = os.path.join(HERE, "..", "eisenstein-lattice-20261212", "geom.py")


def _load():
    spec = importlib.util.spec_from_file_location("eisenstein_geom_eisrsa", SIBLING)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["eisenstein_geom_eisrsa"] = mod
    spec.loader.exec_module(mod)
    return mod


G = _load()
SEED = 20261212
NS_TRIALS = {4: 3000, 5: 3000, 6: 2000, 7: 1500, 8: 1200, 9: 1000, 10: 800}
# anchors from K2181 (rhombus): K_n (max safe), s_n (min maximal)
ANCHORS = {4: (7, 5), 5: (10, 5), 6: (12, 6)}


def rsa_run(n, rng, quads_at):
    m = n * n
    placed = []
    mask = 0
    while True:
        choices = []
        for p in range(m):
            if (mask >> p) & 1:
                continue
            if any(mask & t == t for t in quads_at[p]):
                continue
            choices.append(p)
        if not choices:
            return placed
        s = rng.choice(choices)
        placed.append(s)
        mask |= 1 << s


def verify(n, placed, quads):
    sset = set(placed)
    for q in quads:
        assert not set(q) <= sset, q
    # maximality: every outside point blocked by some quad with 3 placed
    for p in range(n * n):
        if p in sset:
            continue
        ok = any(set(q) - {p} <= sset for q in quads if p in q)
        assert ok, p


def main():
    rng = random.Random(SEED)
    results = {"seed": SEED, "boards": {}}
    for n, trials in NS_TRIALS.items():
        quads = G.forbidden_quads(n, "eisenstein")
        m = n * n
        quads_at = [[] for _ in range(m)]
        for q in quads:
            full = 0
            for p in q:
                full |= 1 << p
            for p in q:
                quads_at[p].append(full & ~(1 << p))
        sizes = []
        for trial in range(trials):
            placed = rsa_run(n, rng, quads_at)
            if trial < 2:
                verify(n, placed, quads)
            sizes.append(len(placed))
        ss = sorted(sizes)
        entry = {
            "n": n,
            "points": m,
            "forbidden": len(quads),
            "trials": trials,
            "mean": statistics.fmean(sizes),
            "stdev": statistics.pstdev(sizes),
            "min": ss[0],
            "p05": ss[int(0.05 * trials)],
            "median": ss[trials // 2],
            "p95": ss[int(0.95 * trials) - 1],
            "max": ss[-1],
        }
        if n in ANCHORS:
            entry["K_known"], entry["s_known"] = ANCHORS[n]
        results["boards"][str(n)] = entry
        print(
            "n=%d pts=%d forb=%d trials=%d mean=%.2f sd=%.2f min=%d med=%d max=%d"
            % (n, m, len(quads), trials, entry["mean"], entry["stdev"], ss[0], entry["median"], ss[-1]),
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
