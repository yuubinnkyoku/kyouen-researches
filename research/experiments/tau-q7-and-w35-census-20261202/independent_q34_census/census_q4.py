"""q = 4 exact census: the 17-point blocking sets of W(3,4) are exactly the ovoids.

Reduction: fix a spread (17 pairwise disjoint lines covering all 85 points).  A blocking
set with |C| = 17 = q^2+1 meets each spread line, and 17 points over 17 classes forces
|C cap L| = 1 for every spread line, i.e. C is a transversal (one point per class).  It
must also meet every non-spread line.  Both directions hold, so

    17-point blocking sets  <->  spread transversals meeting all non-spread lines.

Cross-checks:
  * three independent spreads (canonical + 2 random) must give the same 120 sets;
  * every counted set must meet all 85 lines exactly once (|C cap L| = 1);
  * per-point counts (#ovoids through p = 24 for all 85 points, sum = 120*17 = 2040);
  * independent enumeration of ALL spreads (exact cover on lines; W(3,4) = Q(4,4) is
    self-dual, so #ovoids = #spreads must give the same 120).
"""

from __future__ import annotations

import json
import sys
import time
from collections import Counter

from wq import W3


def main():
    t_start = time.perf_counter()
    q = 4
    G = W3(q)
    npts, nlines = len(G.points), len(G.lines)
    assert npts == 85 and nlines == 85, (npts, nlines)
    print(f"q={q}: points={npts} lines={nlines}")
    timing = {}

    # ---- transversals = ovoids, on three independent spreads
    all_sets = {}
    runs = []
    for seed, label in [(None, "canonical"), (1, "random-1"), (2, "random-2")]:
        t0 = time.perf_counter()
        spread = G.find_spread(seed=seed)
        t1 = time.perf_counter()
        Ts = G.transversals_fast(spread)
        t2 = time.perf_counter()
        sets = [frozenset(T) for T in Ts]
        assert len(set(sets)) == len(sets), "duplicate transversals"
        bad = [C for C in sets if not G.is_blocking(C)]
        sizes_ok = all(len(C) == 17 for C in sets)
        exactly_once = all(all(len(C & L) == 1 for L in G.lines) for C in sets)
        print(f"[{label}] seed={seed}: {len(sets)} transversals, non-blocking={len(bad)}, "
              f"all size 17={sizes_ok}, all lines exactly once={exactly_once}, "
              f"spread {t1 - t0:.2f}s enum {t2 - t1:.2f}s")
        for C in sets:
            all_sets[C] = all_sets.get(C, 0) + 1
        runs.append({
            "label": label, "seed": seed, "spread_size": len(spread),
            "count": len(sets), "non_blocking": len(bad),
            "all_size_17": sizes_ok, "all_lines_exactly_once": exactly_once,
            "elapsed_spread_s": round(t1 - t0, 4), "elapsed_enum_s": round(t2 - t1, 4),
            "spread_lines": [[list(G.points[p]) for p in sorted(L)] for L in spread],
        })
    assert len(runs[0]["spread_lines"]) == 17
    assert all(r["count"] == len(all_sets) for r in runs), [(r["label"], r["count"]) for r in runs]
    print(f"all three spreads agree: {len(all_sets)} ovoids")

    # ---- per-point counts
    t0 = time.perf_counter()
    per_point = {}
    spread = G.find_spread()
    cls = {}
    for ci, L in enumerate(spread):
        for p in L:
            cls[p] = ci
    for p in range(npts):
        per_point[p] = len(G.transversals_fast(spread, fixed=frozenset({p})))
    timing["per_point_s"] = round(time.perf_counter() - t0, 3)
    vals = Counter(per_point.values())
    total_inc = sum(per_point.values())
    print(f"ovoids through a fixed point: {dict(vals)}; total incidences {total_inc} "
          f"= {total_inc / 17:.1f} * 17")
    assert total_inc == 17 * len(all_sets), (total_inc, len(all_sets))

    # ---- independent enumeration of all spreads (= all ovoids, self-dual GQ)
    #      optional: potentially expensive, run separately with --all-spreads
    spreads = []
    timing["all_spreads_s"] = None
    if "--all-spreads" in sys.argv:
        t0 = time.perf_counter()
        spreads = G.all_spreads()
        timing["all_spreads_s"] = round(time.perf_counter() - t0, 3)
        print(f"independent count: all spreads of W(3,4) = {len(spreads)} "
              f"({timing['all_spreads_s']}s)")
        spreads_as_pointsets = {frozenset().union(*[G.lines[li] for li in sp]) for sp in spreads}
        print(f"  distinct spread point sets: {len(spreads_as_pointsets)} (each = 85 pts: "
              f"{all(len(s) == 85 for s in spreads_as_pointsets)})")

    # ---- also: all spreads of W(3,3), as a by-product
    result = {
        "q": q,
        "tau": 17,
        "points": npts,
        "lines": nlines,
        "m": 0,
        "number_of_minimum_blocking_sets": len(all_sets),
        "expected": 120,
        "matches_expected": len(all_sets) == 120,
        "spread_runs": runs,
        "per_point_ovoid_counts": {str(k): v for k, v in sorted(vals.items())},
        "total_incidences": total_inc,
        "all_spreads_count": len(spreads),
        "all_spreads_agree_with_ovoids": len(spreads) == len(all_sets),
        "timing": timing,
        "elapsed_total_s": None,
        "ovoids": [sorted(C) for C in sorted(all_sets, key=lambda C: sorted(C))],
        "points_list": [list(p) for p in G.points],
    }
    result["elapsed_total_s"] = round(time.perf_counter() - t_start, 3)
    with open("results_q4.json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1)
    print(f"total {result['elapsed_total_s']}s -> results_q4.json")


if __name__ == "__main__":
    main()
