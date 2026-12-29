#!/usr/bin/env python3
"""verify_tower_engine.py - unified tower structure vs the raw engine,
per j. Window: n in [1,22], w in [-4, min(70, 2j+14)], y in [0,60].
Usage: verify_tower_engine.py j1,j2,...  Memory-bounded per n."""
import sys
from engine import H
from tower import tower_pred

js = [int(x) for x in sys.argv[1].split(",")]
for j in js:
    bad = 0
    cells = 0
    first = []
    whi = min(70, 2 * j + 14)
    for n in range(1, 23):
        for w in range(-4, whi + 1):
            for y in range(0, 61):
                R = y + w
                if R < 0:
                    continue
                cells += 1
                tv = tower_pred(w, n, y, j)
                exp = H(R, (n,) + (1,) * (j + 1), y)
                if tv != exp:
                    bad += 1
                    if len(first) < 6:
                        first.append((n, w, y, exp, tv))
        H.cache_clear()
    print(f"j={j}: cells={cells} BAD={bad}", flush=True)
    for f in first:
        print("   BAD", f)
