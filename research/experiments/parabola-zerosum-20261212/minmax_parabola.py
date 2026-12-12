"""Hunt for a size-10 maximal zero-sum-free set on the n=32 parabola board
via randomized greedy (random-order maximal sets), tracking the minimum
size found.  Go exhaustive search proved no saturated set of size <=9
exists at n=32 (s(32) >= 10); a size-10 witness would prove s(32) = 10.
Writes output/minimal32.json.
"""

import itertools
import json
import os
import random
import sys
import time

import geom

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
N = 32
TIMEBOX = 900.0
SEED = 20261212


def greedy_maximal(n, rng):
    pts = geom.board_points(n)
    order = pts[:]
    rng.shuffle(order)
    placed = []
    blocked = set()
    chosen = set()
    for s in order:
        if s in blocked or s in chosen:
            continue
        for a, b in itertools.combinations(placed, 2):
            blocked.add(-(a + b + s))
        placed.append(s)
        chosen.add(s)
    return placed


def verify(n, placed):
    for quad in itertools.combinations(placed, 4):
        assert not geom.independent_forbidden(quad), quad
    sset = set(placed)
    for t in range(-n, n + 1):
        if t in sset:
            continue
        assert any(sum(tri) + t == 0 for tri in itertools.combinations(placed, 3)), t


def main():
    rng = random.Random(SEED)
    best = None
    t0 = time.time()
    trials = 0
    while time.time() - t0 < TIMEBOX:
        placed = greedy_maximal(N, rng)
        trials += 1
        if best is None or len(placed) < len(best):
            best = placed
            print(f"trial={trials} new min={len(best)} t={time.time()-t0:.0f}s", flush=True)
            if len(best) == 10:
                break
    result = {
        "n": N,
        "trials": trials,
        "seconds": round(time.time() - t0, 1),
        "min_size_found": len(best),
        "witness_t": sorted(best) if best else None,
    }
    if best is not None:
        verify(N, best)
        result["verified"] = True
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "minimal32.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path, result["min_size_found"], result["trials"])


if __name__ == "__main__":
    main()
