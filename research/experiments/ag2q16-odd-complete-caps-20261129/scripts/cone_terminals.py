#!/usr/bin/env python3
"""Cone-terminal parity test: greedy completions starting from F={(0,0),(1,0),(0,1)}.
q=8 must stay all-even (K1408 cone terminals all even); q=16/32 exhibit odd terminals.
Deterministic seeds."""
import random, json, collections
from ag2 import Plane, greedy_complete, verify_complete

out = {}
for h in (3, 4, 5):
    pl = Plane(h)
    q = pl.q
    Fids = [0, 1, q]  # id = y*q + x: (0,0), (1,0), (0,1)
    dist = collections.Counter()
    odd_wit = None
    rng = random.Random(777)
    trials = 4000
    for t in range(trials):
        S = greedy_complete(pl, rng, start=Fids)
        dist[len(S)] += 1
        if len(S) % 2 == 1 and odd_wit is None:
            odd_wit = sorted(S)
    rec = {"q": q, "trials": trials,
           "dist": {str(k): dist[k] for k in sorted(dist)},
           "all_even": all(k % 2 == 0 for k in dist)}
    if odd_wit:
        v = verify_complete(pl, odd_wit)
        assert v["complete"]
        assert all(p in odd_wit for p in Fids)
        rec["odd_terminal_witness"] = {"ids": odd_wit, "k": len(odd_wit),
                                        "xy": [[p % q, p // q] for p in odd_wit]}
    out[f"h{h}"] = rec
    print("h", h, rec["dist"], "all_even", rec["all_even"],
          ("odd terminal k=" + str(len(odd_wit))) if odd_wit else "")
json.dump(out, open("out/cone_terminals.json", "w"), indent=1)
print("wrote out/cone_terminals.json")
