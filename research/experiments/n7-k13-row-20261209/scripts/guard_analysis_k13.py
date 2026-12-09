#!/usr/bin/env python3
"""Guard-stone analysis, k=13-row limited edition (companion to K1917/K1918).

Same definitions as guard_analysis.py but restricted to the 7x7 k=13 row
(244 orbits) so it finishes well under the 300s bash limit on 2 shared cores.
For every orbit representative and every empty point p with tau(p)=1, the
guard set G(p) = intersection of p's blocking triples. Reports per-row:
orbits with a universal guard, |G(p)| histogram, best-guard coverage.

Additionally classifies hard points (tau>=2, no guard) of the rho>=2 orbits of
this row from the row census file: blocking-triple families with no two
disjoint triples (pairwise-intersecting, empty total intersection) -
family sizes and union sizes.

Usage: guard_analysis_k13.py   (reads ../output/maximal_n7_k13.json and
                               ../output/rho_n7k13.json, writes
                               ../output/guard_k13.json, prints summary)
"""
import json
import os
from itertools import combinations

ROWS = [(7, 13)]

def curve_through(xs, ys, a, b, c):
    x1, y1, x2, y2, x3, y3 = xs[a], ys[a], xs[b], ys[b], xs[c], ys[c]
    d = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
    if d == 0:
        return ("line", (y2 - y1, x1 - x2, x2 * y1 - x1 * y2))
    t = x2 * x2 + y2 * y2 - (x1 * x1 + y1 * y1)
    u = x3 * x3 + y3 * y3 - (x1 * x1 + y1 * y1)
    Bc = -t * (y3 - y1) + u * (y2 - y1)
    Cc = -(x2 - x1) * u + (x3 - x1) * t
    E = -d * (x1 * x1 + y1 * y1) - Bc * x1 - Cc * y1
    return ("circle", (d, Bc, Cc, E))

def on_curve(cur, xs, ys, sq, p):
    kind, co = cur
    x, y = xs[p], ys[p]
    if kind == "line":
        A, B, C = co
        return A * x + B * y + C == 0
    d, B, C, E = co
    return d * sq[p] + B * x + C * y + E == 0

def point_data(N, stones):
    NP = N * N
    xs = [i % N for i in range(NP)]
    ys = [i // N for i in range(NP)]
    sq = [xs[i] * xs[i] + ys[i] * ys[i] for i in range(NP)]
    S = set(stones)
    blockers = {p: [] for p in range(NP) if p not in S}
    for T in combinations(sorted(S), 3):
        cur = curve_through(xs, ys, *T)
        for s in S:
            if s not in T and on_curve(cur, xs, ys, sq, s):
                raise AssertionError("unsafe")
        for p in blockers:
            if on_curve(cur, xs, ys, sq, p):
                blockers[p].append(frozenset(T))
    out = {}
    for p, trips in blockers.items():
        if not trips:
            out[p] = None
            continue
        common = set.intersection(*[set(t) for t in trips]) if trips else set()
        out[p] = {"b": len(trips), "guard": sorted(common),
                  "triples": [sorted(t) for t in trips]}
    return out

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    outdir = os.path.join(os.path.dirname(base), "output")
    result = {"rows": []}
    for N, K in ROWS:
        path = os.path.join(outdir, f"maximal_n{N}_k{K}.json")
        row = json.load(open(path))
        assert row["N"] == N and row["K"] == K and row["done"]["status"] == "DONE"
        wits = row["witnesses"]
        n_orbits = len(wits)
        universal = 0
        no_tau1 = 0
        cover_hist = {}
        gsize_hist = {}
        n_points_tau1 = 0
        n_points = 0
        for stones in wits:
            pd = point_data(N, stones)
            guards = {}
            any_tau1 = False
            for p, d in pd.items():
                if d is None:
                    continue
                n_points += 1
                if d["guard"]:
                    any_tau1 = True
                    n_points_tau1 += 1
                    gsize_hist[len(d["guard"])] = gsize_hist.get(len(d["guard"]), 0) + 1
                    for s in d["guard"]:
                        guards[s] = guards.get(s, 0) + 1
            if not any_tau1:
                no_tau1 += 1
                continue
            best = max(guards.values())
            n_empty = sum(1 for d in pd.values() if d)
            cover_hist[best * 1000 // n_empty] = cover_hist.get(best * 1000 // n_empty, 0) + 1
            if best == n_empty:
                universal += 1
        result["rows"].append({
            "N": N, "K": K, "orbits": n_orbits,
            "orbits_with_universal_guard": universal,
            "orbits_with_no_tau1_point": no_tau1,
            "points_with_tau1": n_points_tau1, "points_total": n_points,
            "guard_set_size_hist": dict(sorted(gsize_hist.items())),
            "best_guard_coverage_permille_hist": dict(sorted(cover_hist.items())),
        })
        r = result["rows"][-1]
        print(f"N={N} K={K} orbits={n_orbits} universal_guard={universal} "
              f"no_tau1={no_tau1} tau1_points={n_points_tau1}/{n_points} "
              f"|G|hist={r['guard_set_size_hist']}")
    # hard-point family classification for this row's rho>=2 orbits
    census_path = os.path.join(outdir, f"rho_n{N}k{K}.json")
    fam_stats = {"no_disjoint_pair": {"family_sizes": {}, "union_sizes": {}},
                 "with_disjoint_pair": 0}
    if os.path.exists(census_path):
        census = json.load(open(census_path))
        examples = list(census.get("rho_ge2_examples", []))
        for ex in examples:
            pd = point_data(N, ex["witness"])
            for p, d in pd.items():
                if not d:
                    continue
                trips = d["triples"]
                has_disjoint = any(set(t1).isdisjoint(t2)
                                   for t1, t2 in combinations(trips, 2))
                if not has_disjoint:
                    u = set().union(*[set(t) for t in trips])
                    fam = fam_stats["no_disjoint_pair"]
                    fam["family_sizes"][len(trips)] = fam["family_sizes"].get(len(trips), 0) + 1
                    fam["union_sizes"][len(u)] = fam["union_sizes"].get(len(u), 0) + 1
                else:
                    fam_stats["with_disjoint_pair"] += 1
        result["rho_ge2_orbits_examined"] = len(examples)
    result["hard_points_without_disjoint_pair"] = fam_stats
    print("hard points w/o disjoint pair:", json.dumps(fam_stats))
    with open(os.path.join(outdir, f"guard_n{N}_k{K}.json"), "w") as f:
        json.dump(result, f, indent=1)
    print(f"written output/guard_n{N}_k{K}.json")

main()
