"""q = 3 exact census of the 11-point blocking sets of W(3,3).

Reduction used: fix a spread (10 pairwise disjoint lines covering all 40 points).
Every blocking set C with |C| = 11 = q^2+1+1 meets each spread line, so
|C cap L| >= 1 for 10 lines and sum = 11 forces exactly one doubled class:
C = T u {e} with T a transversal (one point per class, e not in T) and e the extra point.
Completeness: every 11-point blocking set arises this way for *every* spread, since the
spread lines are lines of W(3,3).  We run the census on 3 independent spreads as a check.
"""

from __future__ import annotations

import json
import time
from collections import Counter

from wq import W3

OUT = {}


def collinear_pairs(G):
    pairs = []
    for L in G.lines:
        for x in L:
            for y in L:
                if x < y:
                    pairs.append((x, y))
    return pairs


def double_pencil(G, x, y):
    return G.perp(x) | G.perp(y)


def dp_components(G, x, y):
    """(L minus {x,y}) forced part, U-components through y, W-components through x."""
    L = None
    for li in G.lines_of_point[x]:
        if y in G.lines[li]:
            L = G.lines[li]
            break
    lset = set(L)
    px, py = G.perp(x), G.perp(y)
    U = px - lset
    W = py - lset
    Uc, Wc = [], []
    for li in G.lines_of_point[y]:
        M = G.lines[li]
        if M == L:
            continue
        Uc.append(frozenset((set(M) - {y}) & px))
    for li in G.lines_of_point[x]:
        N = G.lines[li]
        if N == L:
            continue
        Wc.append(frozenset((set(N) - {x}) & py))
    return L, lset, U, W, Uc, Wc


def analyze_double_pencil(G, C, pairs, Ds):
    """Return details for the pairs (x,y) with C subset D(x,y)."""
    hits = []
    for (x, y) in pairs:
        if not C <= Ds[(x, y)]:
            continue
        L, lset, U, W, Uc, Wc = dp_components(G, x, y)
        forced_ok = (C & lset) == (lset - {x, y})
        u_parts = [len(frozenset(C) & comp) for comp in Uc]
        w_parts = [len(frozenset(C) & comp) for comp in Wc]
        u_whole = all(k in (0, len(comp)) for k, comp in zip(u_parts, Uc))
        w_whole = all(k in (0, len(comp)) for k, comp in zip(w_parts, Wc))
        hits.append({
            "xy": [list(G.points[x]), list(G.points[y])],
            "forced_L_minus_xy": forced_ok,
            "U_component_taken": [k > 0 for k in u_parts],
            "W_component_taken": [k > 0 for k in w_parts],
            "U_components_whole": u_whole,
            "W_components_whole": w_whole,
            "component_sizes": sorted([len(c) for c in Uc] + [len(c) for c in Wc]),
        })
    return hits


def run_spread(G, seed, label, t_start):
    t0 = time.perf_counter()
    spread = G.find_spread(seed=seed)
    t1 = time.perf_counter()
    sols = {}
    per_e = Counter()
    for e in range(len(G.points)):
        Ts = G.transversals(spread, forbidden=frozenset({e}))
        per_e[e] = len(Ts)
        for T in Ts:
            C = frozenset(T) | {e}
            assert len(C) == 11, (len(C), sorted(C))
            sols.setdefault(C, []).append((e, T))
    t2 = time.perf_counter()
    # sanity: every candidate is blocking
    bad = [C for C in sols if not G.is_blocking(C)]
    print(f"[{label}] seed={seed} spread={len(spread)} lines, "
          f"found {len(sols)} distinct 11-point sets, non-blocking={len(bad)}, "
          f"spread {t1 - t0:.2f}s enum {t2 - t1:.2f}s")
    return {
        "label": label,
        "seed": seed,
        "spread_size": len(spread),
        "spread_lines": [[list(G.points[p]) for p in sorted(L)] for L in spread],
        "distinct_sets": len(sols),
        "non_blocking": len(bad),
        "transversals_per_extra_point": dict(sorted(per_e.items())),
        "total_transversals": sum(per_e.values()),
        "elapsed_spread_s": round(t1 - t0, 4),
        "elapsed_enum_s": round(t2 - t1, 4),
        "sets": sols,
    }


def main():
    t_start = time.perf_counter()
    q = 3
    G = W3(q)
    npts, nlines = len(G.points), len(G.lines)
    assert npts == 40 and nlines == 40, (npts, nlines)
    print(f"q={q}: points={npts} lines={nlines}")

    # m = 0 (17 -> here 10 points): transversals with no extra point = ovoids of W(3,3)
    spread0 = G.find_spread()
    t0 = time.perf_counter()
    ovoids = G.transversals(spread0, forbidden=frozenset())
    t_ovo = time.perf_counter() - t0
    print(f"q=3 transversals with m=0 (would-be ovoids): {len(ovoids)} ({t_ovo:.3f}s)")

    runs = []
    all_sets = {}
    for seed, label in [(None, "canonical"), (1, "random-1"), (2, "random-2")]:
        r = run_spread(G, seed, label, t_start)
        runs.append({k: v for k, v in r.items() if k != "sets"})
        for C in r["sets"]:
            all_sets.setdefault(C, 0)
            all_sets[C] += 1

    for r in runs:
        assert r["distinct_sets"] == len(all_sets), (r["label"], r["distinct_sets"], len(all_sets))
    print(f"all spreads agree: {len(all_sets)} distinct 11-point blocking sets")

    # histograms
    hist = Counter()
    for C in all_sets:
        hist[G.line_histogram(C)] += 1
    hist_str = {}
    for h, k in sorted(hist.items()):
        # h = (n0, n1, n2, n3, n4)
        hist_str[f"n1={h[1]},n2={h[2]},n3={h[3]},n4={h[4]},n0={h[0]}"] = k
    print("line histograms:", hist_str)

    # double pencil analysis
    pairs = collinear_pairs(G)
    Ds = {pr: double_pencil(G, *pr) for pr in pairs}
    print(f"collinear pairs: {len(pairs)}, |D(x,y)| = {len(Ds[pairs[0]])} (expect 2q^2+q+1 = 22)")

    dp_sets = {}
    for C in all_sets:
        hits = analyze_double_pencil(G, C, pairs, Ds)
        if hits:
            dp_sets[C] = hits
    print(f"11-point blocking sets inside some double pencil: {len(dp_sets)}")
    struct_ok = sorted({
        (h["forced_L_minus_xy"], h["U_components_whole"], h["W_components_whole"],
         tuple(h["component_sizes"]))
        for C, hits in dp_sets.items() for h in hits
    })
    print("double-pencil equality structure (forced, U whole, W whole, comp sizes):", struct_ok)
    n_hits = Counter(len(v) for v in dp_sets.values())
    print("number of (x,y) pairs per double-pencil set:", dict(sorted(n_hits.items())))

    # independent brute-force cross-check on a sample: no 10-point blocking set exists
    # (checked exactly by ILP in ilp_q34.py; here: exhaustive over spread transversals with m=0)
    result = {
        "q": q,
        "tau": 11,
        "points": npts,
        "lines": nlines,
        "m": 1,
        "ovoids_m0": len(ovoids),
        "spread_runs": runs,
        "total_11_point_blocking_sets": len(all_sets),
        "line_histograms": hist_str,
        "double_pencil_sets": len(dp_sets),
        "double_pencil_collinear_pair_hits": dict(sorted(n_hits.items())),
        "double_pencil_structures": [list(map(str, s)) for s in struct_ok],
        "elapsed_total_s": None,
        "sets_flat": [sorted(C) for C in sorted(all_sets)],
        "points_list": [list(p) for p in G.points],
    }
    result["elapsed_total_s"] = round(time.perf_counter() - t_start, 3)
    with open("results_q3.json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1)
    print(f"total {result['elapsed_total_s']}s -> results_q3.json")


if __name__ == "__main__":
    main()
