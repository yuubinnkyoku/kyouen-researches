#!/usr/bin/env python3
"""Collect witnesses for every odd complete-cap size found (q=16, 32),
plus greedy size-distribution statistics for q=4,8,16,32.
Impl-A verification of every witness. Deterministic (fixed seeds)."""
import random, json, collections
from ag2 import Plane, greedy_complete, verify_complete

out = {}
for h in (2, 3, 4, 5):
    pl = Plane(h)
    q = pl.q
    if h == 2:
        rng = random.Random(20261129)
        trials = 2000
    elif h == 3:
        rng = random.Random(20261130)
        trials = 2000
    else:
        rng = random.Random(20261129)
        trials = 6000
    dist = collections.Counter()
    odd_wit = {}
    for t in range(trials):
        S = greedy_complete(pl, rng)
        k = len(S)
        dist[k] += 1
        if h >= 4 and k % 2 == 1 and k not in odd_wit:
            odd_wit[k] = sorted(S)
    rec = {"q": q, "mod_poly": pl.mod, "trials": trials,
           "dist": {str(k): dist[k] for k in sorted(dist)},
           "all_even": all(k % 2 == 0 for k in dist),
           "odd_sizes": sorted(odd_wit) if h >= 4 else [],
           "witnesses": {}}
    for k in sorted(odd_wit):
        w = odd_wit[k]
        v = verify_complete(pl, w)
        assert v["complete"] and v["k"] == k, (k, v)
        rec["witnesses"][str(k)] = {
            "ids": w,
            "xy": [[p % q, p // q] for p in w],
            "implA_verify": {"k": v["k"], "lines_over2": v["lines_over2"],
                              "unattacked_external_count": len(v["unattacked_external"]),
                              "complete": v["complete"]},
        }
    out[f"h{h}"] = rec
    print("h", h, "dist", rec["dist"], "all_even", rec["all_even"], "odd", rec["odd_sizes"])
json.dump(out, open("out/witnesses.json", "w"), indent=1)
print("wrote out/witnesses.json")
