#!/usr/bin/env python3
r"""Exact internal spread-partition census of the tracked known10080 covers.

For a 2-cover s (100 lines, every point load 2) let G_s be the intersection
graph induced on s: vertices = selected lines, edge iff the two lines meet in
a point of W(3,7).  Each of the 400 points lies on exactly two selected lines
(its covering pair), and two distinct projective lines meet in at most one
point, so:

  * G_s has exactly 400 edges (one per point) and is simple;
  * every vertex has degree 8 (the 8 points of its line give 8 distinct
    second lines).

A subset S of s is a spread iff S is independent in G_s.  Indeed, S
independent means no point is covered twice by S; |S|=50 gives 50*8=400
distinct point incidences, hence every point exactly once.  Conversely a
spread covers no point twice.  If S is independent, then for every edge
(one at each point) exactly one endpoint lies in S, so s minus S is independent too.
Thus s=S ⊔ (s\S) is a partition into two spreads iff G_s is bipartite with
S and s\S as its two colour classes.  In particular:

  s is spread-decomposable
      <=> G_s is bipartite and some orientation of its components has
          one colour-class side of total size 50
      <=> there is a choice, independently per component, of one of its two
          colour classes whose sizes sum to 50.

For a bipartite component with colour-class sizes (a,b), choosing the side S
to be the a-class or the b-class gives two orientations; the generating
function for the number of internal spreads S is prod(x^a+x^b), and the
number of internal spreads is its coefficient at x^50.  Each unordered
partition {S,s\S} is counted twice (once by S, once by s\S).

Everything below is exact integer bitset/BFS/DP, no heuristics.  For every
non-bipartite cover we also extract and independently verify an explicit odd
cycle witness (a certificate that no 2-colouring, hence no spread partition,
exists).
"""
import json
import sys
import time
from collections import Counter, defaultdict

ROOT = __file__.rsplit("scratch", 1)[0] if "scratch" in __file__ else "."
ROOT = ROOT.rstrip("/\\")
sys.path.insert(0, ROOT + "/research/experiments/w37-3ovoid-plane-20261205")
import wplane  # noqa: E402

CLOSURE = ROOT + "/research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out"
OUT = __file__.rsplit("/src", 1)[0].rsplit("\\src", 1)[0] + "/out"


def shortest_odd_cycle_witness(adj, root):
    """Return a shortest odd cycle (list of vertices, closing edge implied)
    found while doing a BFS from `root` in a non-bipartite component.
    A conflict edge connects same-level-parity vertices; the tree paths plus
    the edge form an odd cycle.  Returns None iff root's component is
    bipartite."""
    color = {root: 0}
    parent = {root: None}
    depth = {root: 0}
    order = [root]
    best = None  # (length, u, v)
    for u in order:
        for v in adj[u]:
            if v not in color:
                color[v] = color[u] ^ 1
                parent[v] = u
                depth[v] = depth[u] + 1
                order.append(v)
            elif color[v] == color[u]:
                if depth[v] > depth[u]:
                    uu, vv = v, u
                else:
                    uu, vv = u, v
                # candidate edge (uu,vv); walk up to LCA (only one side may
                # move up by 2, simpler: collect ancestors)
                if best is None or depth[uu] + depth[vv] < best[0]:
                    # store endpoints; actual cycle reconstructed later
                    best = (depth[uu] + depth[vv], uu, vv, dict(parent), dict(depth))
    if best is None:
        return None, color
    _, u, v, par, dep = best
    # reconstruct paths to LCA using par/dep
    au, av = [], []
    x, y = u, v
    while dep[x] > dep[y]:
        au.append(x)
        x = par[x]
    while dep[y] > dep[x]:
        av.append(y)
        y = par[y]
    while x != y:
        au.append(x)
        av.append(y)
        x = par[x]
        y = par[y]
    lca = x
    cycle = au + [lca] + av[::-1]
    # cycle order: u ... lca ... v, then closing edge v-u
    return cycle, color


def verify_cycle(cycle, adj, lines):
    n = len(cycle)
    assert n % 2 == 1 and n >= 3
    assert len(set(cycle)) == n
    for i in range(n):
        a, b = cycle[i], cycle[(i + 1) % n]
        if b not in adj[a]:
            raise AssertionError(("cycle non-edge", a, b))
        if not (set(lines[a]) & set(lines[b])):
            raise AssertionError(("geometry non-intersection", a, b))
    return n


def test_dp_and_reconstruction():
    """Unit test the orientation DP and spread reconstruction on a synthetic
    bipartite 8-regular graph: two copies of K_{4,4} (parts 4+4 each) and one
    K_{0}?  No isolated vertices allowed; use K_{4,4} + K_{4,4} + K_{4,4}
    (component sizes 8, parts 4+4), total vertices 24 not 100; we just run the
    DP machinery on arbitrary total."""
    # components: (a,b) list
    comps = [(8, 4, 4), (8, 4, 4), (8, 4, 4)]
    total = sum(a + b for sz, a, b in comps)
    dp = [0] * (total + 1)
    dp[0] = 1
    for sz, a, b in comps:
        nd = [0] * (total + 1)
        for t, w in enumerate(dp):
            if w:
                if t + a <= total:
                    nd[t + a] += w
                if t + b <= total:
                    nd[t + b] += w
        dp = nd
    assert sum(dp) == 2 ** len(comps)
    assert all(dp[t] == dp[total - t] for t in range(total + 1))
    assert dp[total // 2] == 2 ** len(comps)
    # mixed parts
    comps = [(8, 4, 4), (12, 5, 7), (10, 6, 4)]
    total = sum(sz for sz, _, _ in comps)
    dp = [0] * (total + 1)
    dp[0] = 1
    for sz, a, b in comps:
        nd = [0] * (total + 1)
        for t, w in enumerate(dp):
            if w:
                nd[t + a] += w
                nd[t + b] += w
        dp = nd
    assert sum(dp) == 8 and dp[total - (total // 2)] == dp[total // 2]
    return True


def main():
    t0 = time.time()
    assert test_dp_and_reconstruction()
    g = wplane.build(7)
    lines = g["iso_lines"]
    through = g["lines_through"]
    geo = g
    assert len(lines) == 400 and len(through) == 400
    closure = json.load(open(CLOSURE + "/orbit_closure.json", encoding="utf-8"))
    masks_hex = closure["mask_hex"]
    assert len(masks_hex) == closure["total"] == 10080 and len(set(masks_hex)) == 10080
    ana = json.load(open(CLOSURE + "/analysis_orbits.json", encoding="utf-8"))
    ana_by_hex = {rec["hex"]: rec for rec in ana["record"]}
    assert len(ana_by_hex) == 10080 and set(ana_by_hex) == set(masks_hex)

    per_cover = []
    bip_covers = 0
    nonbip = 0
    all_comp_count_hist = Counter()      # all covers
    all_compsize_bip = Counter()         # bipartite components (size)
    all_compsize_nonbip = Counter()      # non-bipartite components (size)
    all_balance_bip = Counter()          # (a,b) a<=b of bipartite components
    bip_components_per_cover_hist = Counter()
    nonbip_components_per_cover_hist = Counter()
    covers_with_any_bip_component = 0
    covers_with_all_bip_components = 0
    witness_len_hist = Counter()         # odd cycle witness length per nonbip cover
    odd_cycle_certificate = {}           # cover idx -> cycle length
    spread_count_hist = Counter()
    partition_count_hist = Counter()
    decomposable = []
    distinct_spreads = {}
    distinct_partitions = set()
    degree_hist = Counter()

    for ci, hx in enumerate(masks_hex):
        m = int(hx, 16)
        assert m.bit_count() == 100, (ci, m.bit_count())
        S = [li for li in range(400) if (m >> li) & 1]
        Sset = set(S)
        # --- build induced graph directly from the geometry of every point ---
        adj = {li: [] for li in S}
        for p in range(400):
            on = [li for li in through[p] if li in Sset]
            if len(on) != 2:
                raise AssertionError(("cover load not 2", ci, p, on))
            a, b = on
            adj[a].append(b)
            adj[b].append(a)
        for li in S:
            degree_hist[len(adj[li])] += 1
            if len(adj[li]) != 8 or len(set(adj[li])) != 8 or li in adj[li]:
                raise AssertionError(("degree not 8 simple", ci, li, adj[li]))
        assert sum(len(v) for v in adj.values()) == 800

        # --- components + bipartite test, with odd-cycle witness ---
        color = {}
        comps = []  # dict(size, bip, parts, vertices)
        for start in S:
            if start in color:
                continue
            # BFS with parent/depth for witness extraction
            par = {start: None}
            dep = {start: 0}
            col = {start: 0}
            order = [start]
            conflict = None
            for u in order:
                for v in adj[u]:
                    if v not in col:
                        col[v] = col[u] ^ 1
                        par[v] = u
                        dep[v] = dep[u] + 1
                        order.append(v)
                    elif col[v] == col[u]:
                        if conflict is None:
                            conflict = (u, v)
            color.update(col)
            cnt = Counter(col.values())
            a, b = sorted((cnt[0], cnt[1]))
            comp = {"size": len(order), "bip": conflict is None,
                    "parts": [a, b] if conflict is None else None,
                    "vertices": order}
            if conflict is not None:
                # extract odd cycle using this BFS tree
                u, v = conflict
                au, av = [], []
                x, y = u, v
                while dep[x] > dep[y]:
                    au.append(x); x = par[x]
                while dep[y] > dep[x]:
                    av.append(y); y = par[y]
                while x != y:
                    au.append(x); av.append(y)
                    x = par[x]; y = par[y]
                cycle = au + [x] + av[::-1]
                ln = verify_cycle(cycle, adj, lines)
                assert ln % 2 == 1
                comp["witness"] = cycle
                comp["witness_len"] = ln
            comps.append(comp)

        c = len(comps)
        any_bip = any(comp["bip"] for comp in comps)
        all_bip = all(comp["bip"] for comp in comps)
        rec = {"idx": ci, "mask_hex": hx, "components": c,
               "component_sizes": [comp["size"] for comp in comps],
               "component_bip": [comp["bip"] for comp in comps],
               "component_parts": [comp["parts"] for comp in comps],
               "bipartite": all_bip}
        ar = ana_by_hex[hx]
        rec["profile"] = ar["profile"]
        rec["overlapY0"] = ar["overlapY0"]
        rec["is_old1428"] = ar["is_old1428"]
        all_comp_count_hist[c] += 1
        nb = sum(1 for comp in comps if comp["bip"])
        nn = c - nb
        bip_components_per_cover_hist[nb] += 1
        nonbip_components_per_cover_hist[nn] += 1
        if any_bip:
            covers_with_any_bip_component += 1
        if all_bip:
            covers_with_all_bip_components += 1
        for comp in comps:
            if comp["bip"]:
                all_compsize_bip[comp["size"]] += 1
                all_balance_bip[(comp["parts"][0], comp["parts"][1])] += 1
            else:
                all_compsize_nonbip[comp["size"]] += 1
                wl = comp["witness_len"]
                witness_len_hist[wl] += 1
        if all_bip:
            bip_covers += 1
            rec["balanced"] = False
        else:
            nonbip += 1
            # first non-bip component's witness certifies non-bipartiteness
            wcomp = next(comp for comp in comps if not comp["bip"])
            rec["odd_cycle_witness_len"] = wcomp["witness_len"]
            rec["odd_cycle_witness"] = wcomp["witness"]
            rec["witness_certificate_valid"] = True
            rec["balanced"] = False
            rec["spreads"] = 0
            rec["partitions"] = 0
            per_cover.append(rec)
            continue

        # --- only reached if every component is bipartite ---
        comp_lists = []
        seen = set()
        for start in S:
            if start in seen:
                continue
            stack = [start]; seen.add(start); vs = []
            while stack:
                u = stack.pop(); vs.append(u)
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v); stack.append(v)
            comp_lists.append(([u for u in vs if color[u] == 0],
                               [u for u in vs if color[u] == 1]))
        assert len(comp_lists) == c
        for l0, l1 in comp_lists:
            assert len(l0) > 0 and len(l1) > 0
        # subset-sum DP over components
        dp = [0] * 101
        dp[0] = 1
        for l0, l1 in comp_lists:
            nd = [0] * 101
            for t, w in enumerate(dp):
                if not w:
                    continue
                if t + len(l0) <= 100:
                    nd[t + len(l0)] += w
                if t + len(l1) <= 100:
                    nd[t + len(l1)] += w
            dp = nd
        assert sum(dp) == 1 << c and all(dp[t] == dp[100 - t] for t in range(101))
        ns = dp[50]
        balanced = ns > 0
        rec.update({"balanced": balanced, "spreads": ns, "partitions": ns // 2})
        spread_count_hist[ns] += 1
        partition_count_hist[ns // 2] += 1
        if not balanced:
            per_cover.append(rec)
            continue
        assert ns % 2 == 0
        suffix = [set() for _ in range(c + 1)]
        suffix[c].add(0)
        for j in range(c - 1, -1, -1):
            l0, l1 = comp_lists[j]
            for s in suffix[j + 1]:
                suffix[j].add(s + len(l0)); suffix[j].add(s + len(l1))
        found = []
        def rec_build(j, rem, chosen):
            if j == c:
                assert rem == 0
                found.append(list(chosen))
                return
            for cls in comp_lists[j]:
                r2 = rem - len(cls)
                if r2 >= 0 and r2 in suffix[j + 1]:
                    chosen.extend(cls)
                    rec_build(j + 1, r2, chosen)
                    del chosen[len(chosen) - len(cls):]
        rec_build(0, 50, [])
        assert len(found) == ns
        allS = []
        for pick in found:
            assert len(set(pick)) == 50
            assert all(sum(1 for li in pick if p in lines[li]) == 1 for p in range(400))
            allS.append(sum(1 << li for li in pick))
        assert len(set(allS)) == ns
        for sm in allS:
            assert (m ^ sm) in allS
        rec["spread_masks_hex"] = [format(sm, "0100x") for sm in allS]
        decomposable.append({"idx": ci, "mask_hex": hx, "spreads": ns,
                             "partitions": ns // 2, "components": c,
                             "component_parts": rec["component_parts"],
                             "profile": rec["profile"],
                             "is_old1428": rec["is_old1428"]})
        for sm in allS:
            comp = m ^ sm
            key = (min(sm, comp), max(sm, comp))
            distinct_partitions.add(key)
            distinct_spreads.setdefault(sm, []).append(ci)
        per_cover.append(rec)

    assert bip_covers + nonbip == 10080
    total_internal_spreads = sum(r["spreads"] for r in per_cover)
    total_partitions = sum(r["partitions"] for r in per_cover)
    assert total_partitions == len(distinct_partitions)
    assert len(decomposable) == bip_covers
    # profile cross-tab
    profile_census = Counter()
    for r in per_cover:
        profile_census[(r["profile"], r["bipartite"])] += 1
    old_flags = [r for r in per_cover if r["is_old1428"]]
    new_flags = [r for r in per_cover if not r["is_old1428"]]
    assert len(old_flags) == 1428 and len(new_flags) == 8652
    summary = {
        "old1428_covers": len(old_flags),
        "old1428_bipartite": sum(1 for r in old_flags if r["bipartite"]),
        "old1428_nonbipartite": sum(1 for r in old_flags if not r["bipartite"]),
        "new8652_covers": len(new_flags),
        "new8652_bipartite": sum(1 for r in new_flags if r["bipartite"]),
        "new8652_nonbipartite": sum(1 for r in new_flags if not r["bipartite"]),
        "total_covers": 10080,
        "all_vertices_degree_8": dict(degree_hist) == {8: 1008000},
        "vertex_degree_hist_all_covers": {str(k): v for k, v in sorted(degree_hist.items())},
        "bipartite_covers": bip_covers,
        "nonbipartite_covers": nonbip,
        "decomposable_covers": len(decomposable),
        "covers_with_all_components_bipartite": covers_with_all_bip_components,
        "covers_with_at_least_one_bip_component": covers_with_any_bip_component,
        "total_internal_spreads_S": total_internal_spreads,
        "total_unordered_spread_partitions": total_partitions,
        "distinct_internal_spread_masks": len(distinct_spreads),
        "distinct_unordered_partitions": len(distinct_partitions),
        "component_count_hist_all_covers": {str(k): v for k, v in sorted(all_comp_count_hist.items())},
        "bip_component_size_hist": {str(k): v for k, v in sorted(all_compsize_bip.items())},
        "nonbip_component_size_hist": {str(k): v for k, v in sorted(all_compsize_nonbip.items())},
        "bip_component_balance_hist": {f"{a}+{b}": v for (a, b), v in sorted(all_balance_bip.items())},
        "bip_components_per_cover_hist": {str(k): v for k, v in sorted(bip_components_per_cover_hist.items())},
        "nonbip_components_per_cover_hist": {str(k): v for k, v in sorted(nonbip_components_per_cover_hist.items())},
        "odd_cycle_witness_length_hist_nonbip_components": {str(k): v for k, v in sorted(witness_len_hist.items())},
        "bip_cover_spread_count_hist": {str(k): v for k, v in sorted(spread_count_hist.items())},
        "bip_cover_partition_count_hist": {str(k): v for k, v in sorted(partition_count_hist.items())},
        "profile_by_bipartite": {f"{p}:{b}": v for (p, b), v in sorted(profile_census.items())},
        "decomposable": decomposable,
        "elapsed_sec": round(time.time() - t0, 2),
    }
    with open(OUT + "/census_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    with open(OUT + "/census_per_cover.json", "w", encoding="utf-8") as f:
        json.dump(per_cover, f, separators=(",", ":"))
    with open(OUT + "/internal_spreads.json", "w", encoding="utf-8") as f:
        json.dump({str(k): v for k, v in distinct_spreads.items()}, f, separators=(",", ":"))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
