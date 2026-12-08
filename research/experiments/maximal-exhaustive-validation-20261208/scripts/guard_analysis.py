#!/usr/bin/env python3
"""Guard-stone analysis over complete maximal-safe rows (companion to K1917).

For every orbit representative of every non-empty censused row (n=3..6 all rows,
7x7 k=7/k=8) and every empty point p with tau(p)=1, the guard set
G(p) = intersection of p's blocking triples (nonempty iff tau(p)=1).
Questions answered per orbit:
  - guard_count(p) = |G(p)| distribution
  - does a single stone guard EVERY empty point (universal guard)?
  - if not, how many distinct stones appear in some G(p), and is some stone
    guarding a majority of points?
Aggregates per row: fraction of orbits with a universal guard, distribution of
"points guarded by the most-guarding stone" (coverage), |G(p)| histogram.

Also classifies, for the rho>=2 witnesses' hard points, the intersection
structure of blocking-triple families with no two disjoint triples
(pairwise-intersecting, empty total intersection): the possible stone-set
sizes and family sizes.

Usage: guard_analysis.py            (writes guard_analysis.json, prints summary)
"""
import json
import os
from itertools import combinations

ROWS = [
    (3, 5), (4, 5), (4, 6), (4, 7), (5, 5), (5, 6), (5, 7), (5, 8), (5, 9),
    (6, 6), (6, 7), (6, 8), (6, 9), (6, 10), (6, 11), (7, 7), (7, 8),
]
# Additional DONE row files present in output/ are picked up automatically,
# so harvested rows (e.g. 7x7 k=9) extend the census without editing this list.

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
        out[p] = {"b": len(trips), "guard": sorted(common), "triples": [sorted(t) for t in trips]}
    return out

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    outdir = os.path.join(os.path.dirname(base), "rho")
    outbase = os.path.join(os.path.dirname(base), "output")
    # auto-discover additional DONE rows beyond the hardcoded list
    import glob
    import re as _re
    have = set(ROWS)
    for p in glob.glob(os.path.join(outbase, "maximal_n*_k*.json")):
        m = _re.match(r"maximal_n(\d+)_k(\d+)\.json$", os.path.basename(p))
        if not m:
            continue
        key = (int(m.group(1)), int(m.group(2)))
        if key not in have:
            try:
                d = json.load(open(p))
                if d["done"]["status"] == "DONE" and d.get("witnesses"):
                    have.add(key)
            except Exception:
                pass
    rows = sorted(have)
    result = {"rows": []}
    for N, K in rows:
        path = os.path.join(os.path.dirname(base), "output", f"maximal_n{N}_k{K}.json")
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
        print(f"N={N} K={K} orbits={n_orbits} universal_guard={universal} no_tau1={no_tau1} "
              f"tau1_points={n_points_tau1}/{n_points} |G|hist={r['guard_set_size_hist']}")
    # hard-point family classification for rho>=2 witnesses (from census examples)
    census = json.load(open(os.path.join(outdir, "rho_census_rows_n3_n7.json")))
    fam_stats = {"no_disjoint_pair": {"family_sizes": {}, "union_sizes": {}}}
    for row in census["rows"]:
        for ex in row.get("rho_ge2_examples", []):
            pd = point_data(row["N"], ex["witness"])
            for p, d in pd.items():
                if not d:
                    continue
                trips = d["triples"]
                has_disjoint = any(set(t1).isdisjoint(t2) for t1, t2 in combinations(trips, 2))
                if not has_disjoint:
                    u = set().union(*[set(t) for t in trips])
                    fam = fam_stats["no_disjoint_pair"]
                    fam["family_sizes"][len(trips)] = fam["family_sizes"].get(len(trips), 0) + 1
                    fam["union_sizes"][len(u)] = fam["union_sizes"].get(len(u), 0) + 1
    result["hard_points_without_disjoint_pair"] = fam_stats
    print("hard points w/o disjoint pair:", json.dumps(fam_stats))
    with open(os.path.join(outdir, "guard_analysis.json"), "w") as f:
        json.dump(result, f, indent=1)
    print("written rho/guard_analysis.json")

main()
