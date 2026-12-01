"""q = 3 structural analysis: the 360 eleven-point blocking sets of W(3,3) are exactly
the equality family of the double-pencil theorem (K1483).

For collinear x != y with L = xy, D(x,y) = perp(x) u perp(y) (|D| = 2q^2+q+1 = 22),
U = perp(x) - L, W = perp(y) - L (|U| = |W| = q^2 = 9), the collinearity graph between
U and W is q disjoint K_{q,q} (here 3 copies).  The theorem's equality sets are

    S(T) = (L - {x,y}) u (u_{t in T} U_t) u (u_{t notin T} W_t),  1 <= |T| <= q-1,

so each double pencil carries 2^q - 2 = 6 of them, of size (q-1) + q*q = 11.
This script verifies that description against the brute-force census in results_q3.json.
"""

from __future__ import annotations

import json
import time
from collections import Counter, defaultdict
from itertools import combinations

from wq import W3


def components_of_bipartite(G, U, W):
    """Connected components of the collinearity graph between U and W (bipartite BFS)."""
    W = set(W)
    adjU = {u: {w for w in W if G.b(G.points[u], G.points[w]) == 0} for u in U}
    adjW = {w: {u for u in U if w in adjU[u]} for w in W}
    seen = set()
    comps = []
    for u0 in sorted(U):
        if u0 in seen:
            continue
        stack, cu, cw = [u0], set(), set()
        seen.add(u0)
        while stack:
            z = stack.pop()
            if z in adjU:
                cu.add(z)
                for w in adjU[z]:
                    if w not in seen:
                        seen.add(w)
                        stack.append(w)
            else:
                cw.add(z)
                for u in adjW[z]:
                    if u not in seen:
                        seen.add(u)
                        stack.append(u)
        comps.append((frozenset(cu), frozenset(cw)))
    return comps, adjU


def main():
    t0 = time.perf_counter()
    G = W3(3)
    q = 3
    data = json.load(open("results_q3.json", encoding="utf-8"))
    sets = {frozenset(s) for s in data["sets_flat"]}
    print(f"census: {len(sets)} eleven-point blocking sets; histograms {data['line_histograms']}")

    pairs = []
    for L in G.lines:
        for x in L:
            for y in L:
                if x < y:
                    pairs.append((x, y, L))
    print(f"collinear pairs: {len(pairs)}")

    per_pair = {}
    membership = defaultdict(list)
    all_generated = set()
    comp_shapes = Counter()
    size_checks = Counter()
    for (x, y, L) in pairs:
        Px, Py = G.perp(x), G.perp(y)
        D = Px | Py
        U = frozenset(Px - set(L))
        W = frozenset(Py - set(L))
        size_checks[(len(Px), len(D), len(U), len(W))] += 1
        comps, adj = components_of_bipartite(G, U, W)
        comp_shapes[tuple(sorted((len(a), len(b)) for a, b in comps))] += 1
        assert len(comps) == q and all(len(a) == q and len(b) == q for a, b in comps)
        # each K_{q,q} component must be a PG-line through y inside perp(x) (and dual)
        for (cu, cw) in comps:
            u0 = next(iter(cu))
            assert cu == (G.projective_line(y, u0) - {y}), (cu, "U component not a PG-line")
            w0 = next(iter(cw))
            assert cw == (G.projective_line(x, w0) - {x}), (cw, "W component not a PG-line")
            assert all(G.b(G.points[u], G.points[w]) == 0 for u in cu for w in cw)
        # generate the theorem's 2^q - 2 equality sets
        forced = frozenset(set(L) - {x, y})
        assert len(forced) == q - 1
        gen = []
        for r in range(1, q):
            for T in combinations(range(len(comps)), r):
                S = set(forced)
                for i, (cu, cw) in enumerate(comps):
                    S |= cu if i in T else cw
                S = frozenset(S)
                assert len(S) == (q - 1) + q * q == 11, len(S)
                assert S <= D
                assert G.is_blocking(S), "theorem set not blocking"
                gen.append((frozenset(T), S))
        assert len(gen) == 2 ** q - 2 == 6
        all_generated |= {s for _, s in gen}
        # every census set inside D must be one of these 6
        inside = [C for C in sets if C <= D]
        per_pair[(x, y)] = {
            "inside": len(inside),
            "generated": len(gen),
            "equal": set(inside) == {s for _, s in gen},
            "hist": [G.line_histogram(C) for C in inside],
        }
        for _, S in gen:
            membership[S].append((x, y))

    print("perp/D/U/W sizes:", dict(size_checks))
    print("K_{q,q} component shapes per double pencil:", dict(comp_shapes))
    bad = [k for k, v in per_pair.items() if not v["equal"] or v["inside"] != 6]
    print(f"double pencils where the census inside D != theorem's 6 sets: {len(bad)}")
    print(f"generated sets: {len(all_generated)}; equal to census: {all_generated == sets}")
    mult = Counter(len(v) for v in membership.values())
    print("double pencils containing a given 11-set:", dict(sorted(mult.items())))
    assert set(membership) == sets
    print(f"240*6 = {240 * 6} = {len(sets)} * {1440 // len(sets)}")

    # line histogram of every set + which lines are the 2-secants
    hist = Counter(G.line_histogram(C) for C in sets)
    print("histogram split:", {f"n1={h[1]},n2={h[2]},n3={h[3]},n4={h[4]}": v for h, v in hist.items()})
    # for one set, show the 2-secant lines
    C0 = min(sets, key=lambda C: sorted(C))
    sec = [(sorted(L), len(L & C0)) for L in G.lines if len(L & C0) > 1]
    print("example set:", sorted(C0))
    print("its multi-secant lines:", sec)

    out = {
        "q": q,
        "census_sets": len(sets),
        "collinear_pairs": len(pairs),
        "double_pencil_size": 22,
        "sets_inside_each_double_pencil": 6,
        "theorem_total_with_multiplicity": 240 * 6,
        "each_set_in_this_many_double_pencils": dict(sorted(mult.items())),
        "all_sets_are_double_pencil_type": all_generated == sets,
        "kqq_components_per_double_pencil": q,
        "component_shape": "q x K_{q,q}",
        "size_checks": {str(k): v for k, v in size_checks.items()},
        "line_histograms": data["line_histograms"],
        "example_set": sorted(C0),
        "example_multisecants": [[sorted(L), len(L & C0)] for L in G.lines if len(L & C0) > 1],
        "elapsed_s": None,
    }
    out["elapsed_s"] = round(time.perf_counter() - t0, 3)
    with open("results_q3_double_pencil.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(f"-> results_q3_double_pencil.json ({out['elapsed_s']}s)")


if __name__ == "__main__":
    main()
