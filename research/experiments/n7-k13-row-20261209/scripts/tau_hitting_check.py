#!/usr/bin/env python3
"""Independent tau verification for the 7x7 k=13 row (K1924 addendum).

Recomputes tau(p) for every empty point of every witness as a brute-force
minimum hitting set size of the blocking-triple family (r = 1..5 tried by
increasing size over the union of stones), completely independent of
rho_census.js's tau computation. Prints the histogram (must match the
census tau_over_empty_points) and dumps the tau=5 points and the b-max
point with their structure.

Usage: tau_hitting_check.py   (reads ../output/maximal_n7_k13.json and
                               ../output/rho_n7k13.json, writes
                               ../output/tau5_points_k13.json)
"""
import json
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guard_analysis_k13 as ga  # point_data (also runs its main; harmless)


def hitting_number(trips):
    U = sorted(set().union(*[set(t) for t in trips]))
    for r in range(1, 6):
        for HS in combinations(U, r):
            if all(set(HS) & set(t) for t in trips):
                return r, list(HS)
    return 6, None


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    outdir = os.path.join(os.path.dirname(base), "output")
    row = json.load(open(os.path.join(outdir, "maximal_n7_k13.json")))
    hist = {}
    tau5 = []
    bmax = None
    maxb = 0
    for wi, stones in enumerate(row["witnesses"]):
        pd = ga.point_data(row["N"], stones)
        for p, d in pd.items():
            if not d:
                continue
            trips = d["triples"]
            hn, hs = hitting_number(trips)
            hist[hn] = hist.get(hn, 0) + 1
            if hn == 5:
                dp = any(set(t1).isdisjoint(t2)
                         for t1, t2 in combinations(trips, 2))
                tau5.append({"witness_index": wi, "point": p, "b": len(trips),
                             "tau": hn, "min_hitting_set": hs,
                             "has_disjoint_pair": dp})
            if len(trips) > maxb:
                maxb = len(trips)
                bmax = {"witness_index": wi, "point": p, "b": len(trips),
                        "tau": hn}
    census = json.load(open(os.path.join(outdir, "rho_n7k13.json")))
    ctau = {int(k): v for k, v in census["tau_over_empty_points"].items()}
    match = (ctau == hist)
    out = {"independent_tau_histogram": dict(sorted(hist.items())),
           "census_tau_histogram": census["tau_over_empty_points"],
           "match": match,
           "tau5_points": tau5, "b_max_point": bmax}
    with open(os.path.join(outdir, "tau5_points_k13.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("independent tau histogram:", dict(sorted(hist.items())))
    print("census tau:", census["tau_over_empty_points"])
    print("MATCH" if match else "MISMATCH")
    print("tau=5 points:", len(tau5), "b_max:", bmax)
    print("written output/tau5_points_k13.json")


main()
