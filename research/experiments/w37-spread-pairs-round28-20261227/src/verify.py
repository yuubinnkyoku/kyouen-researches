#!/usr/bin/env python3
r"""Independent recheck of the spread-pair census (different graph build).

Builds the full line-meeting matrix directly from the 400 point pencils:
meet[li] is the 400-bit mask of all lines != li meeting li.  For each known
cover mask m the induced graph is adj[li] = meet[li] & m.  This is independent
of census.py's per-point pair-by-pair adjacency construction.

For every one of the 10080 covers this script:
  * checks every selected line has 8 distinct induced neighbours and that the
    adjacency is symmetric (so G is simple 8-regular, 400 edges);
  * computes connected components by bitset flood fill and requires exactly
    one component of size 100;
  * checks non-bipartiteness with networkx (independent BFS colouring);
  * checks the stored odd-cycle witness is a genuine 5-cycle of geometry;
  * checks G is triangle-free, so the odd girth is exactly 5;
  * checks spread-decomposability by an independent bitset 2-colouring:
    a conflict (same-colour edge) is a direct certificate of non-bipartiteness.
Also cross-checks vertex/edge totals and old1428/new8652 split.
"""
import json
import sys
import time
from collections import Counter

import networkx as nx

ROOT = __file__.rsplit("scratch", 1)[0] if "scratch" in __file__ else "."
ROOT = ROOT.rstrip("/\\")
sys.path.insert(0, ROOT + "/research/experiments/w37-3ovoid-plane-20261205")
import wplane  # noqa: E402

CLOSURE = ROOT + "/research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out"
OUT = __file__.rsplit("/src", 1)[0].rsplit("\\src", 1)[0] + "/out"


def main():
    t0 = time.time()
    g = wplane.build(7)
    lines = g["iso_lines"]
    through = g["lines_through"]
    # full meeting matrix from point pencils
    meet = [0] * 400
    for p in range(400):
        pm = 0
        for li in through[p]:
            pm |= 1 << li
        for li in through[p]:
            meet[li] |= pm ^ (1 << li)
    for li in range(400):
        assert (meet[li] >> li) & 1 == 0
        assert meet[li].bit_count() == 56, (li, meet[li].bit_count())
        for lj in range(400):
            if lj != li:
                assert ((meet[li] >> lj) & 1) == ((meet[lj] >> li) & 1)
    closure = json.load(open(CLOSURE + "/orbit_closure.json", encoding="utf-8"))
    hexes = closure["mask_hex"]
    per_cover = json.load(open(OUT + "/census_per_cover.json", encoding="utf-8"))
    assert len(hexes) == len(per_cover) == 10080
    assert [r["mask_hex"] for r in per_cover] == hexes

    bad = 0
    comps_hist = Counter()
    witness_hist = Counter()
    triangle_hist = Counter()
    conflict_cert_hist = Counter()
    old_count = new_count = 0
    total_vertices = total_edges = 0
    sample_cycles = []
    for ci, hx in enumerate(hexes):
        m = int(hx, 16)
        assert m.bit_count() == 100
        rec = per_cover[ci]
        S = [li for li in range(400) if (m >> li) & 1]
        Sset = set(S)
        adj = {}
        edge_count = 0
        for li in S:
            nb = meet[li] & m
            assert nb.bit_count() == 8, (ci, li, nb.bit_count())
            adj[li] = nb
            edge_count += nb.bit_count()
            assert ((nb >> li) & 1) == 0
        assert edge_count == 800
        total_vertices += len(S)
        total_edges += 400
        # symmetry of induced adjacency
        for li in S:
            nb = adj[li]
            while nb:
                lb = nb & -nb
                v = lb.bit_length() - 1
                nb ^= lb
                assert (adj[v] >> li) & 1, (ci, li, v)

        # independent connected-component flood fill (bitsets)
        unseen = m
        comps = []
        while unseen:
            seed = unseen & -unseen
            comp = seed
            frontier = seed
            while frontier:
                nb_all = 0
                f = frontier
                while f:
                    lb = f & -f
                    v = lb.bit_length() - 1
                    f ^= lb
                    nb_all |= adj[v]
                newfront = nb_all & ~comp
                comp |= newfront
                frontier = newfront
            unseen &= ~comp
            comps.append(comp)
        comps_hist[len(comps)] += 1
        assert len(comps) == 1 and comps[0] == m
        assert rec["components"] == 1 and rec["bipartite"] is False

        # independent bitset 2-colouring: a same-colour edge inside a layer
        # is a direct conflict certificate (non-bipartite); all covers must
        # produce a conflict.
        col = {next(iter(S)): 0}
        queue = [next(iter(S))]
        conflict = False
        while queue and not conflict:
            u = queue.pop()
            cu = col[u]
            nb = adj[u]
            while nb:
                lb = nb & -nb
                v = lb.bit_length() - 1
                nb ^= lb
                if v in col:
                    if col[v] == cu:
                        conflict = True
                        break
                else:
                    col[v] = cu ^ 1
                    queue.append(v)
        assert conflict, ("unexpected bipartite cover", ci)
        conflict_cert_hist["nonbipartite"] += 1

        # stored witness is a genuine 5-cycle of geometry
        w = rec["odd_cycle_witness"]
        assert len(w) == 5 and len(set(w)) == 5
        assert set(w) <= Sset
        pts = []
        for i in range(5):
            a, b = w[i], w[(i + 1) % 5]
            assert (meet[a] >> b) & 1
            inter = set(lines[a]) & set(lines[b])
            assert len(inter) == 1
            pts.append(next(iter(inter)))
        # consecutive edges meet in 5 distinct points (since no 3 lines concurrent
        # in a 2-cover and 5 vertices distinct -> points distinct unless adjacent
        # edges share a vertex; adjacent intersections are on common line but distinct)
        assert len(set(pts)) == 5
        witness_hist[len(w)] += 1
        if len(sample_cycles) < 3:
            sample_cycles.append({"cover_idx": ci, "mask_hex": hx,
                                  "cycle_lines": w, "intersection_points": pts})

        # triangle-free check and networkx independent bipartite check
        triangles = 0
        for li in S:
            nb = adj[li] & ~((1 << (li + 1)) - 1)  # neighbours > li
            t = nb
            while t:
                lb = t & -t
                v = lb.bit_length() - 1
                t ^= lb
                triangles += (adj[v] & nb).bit_count()
        # each triangle is counted twice by the loop (once from either non-min
        # endpoint); zero is zero either way
        assert triangles == 0, (ci, triangles)
        triangle_hist[triangles] += 1
        G = nx.Graph()
        G.add_nodes_from(S)
        for li in S:
            nb = adj[li] & ~((1 << (li + 1)) - 1)
            while nb:
                lb = nb & -nb
                v = lb.bit_length() - 1
                nb ^= lb
                G.add_edge(li, v)
        assert G.number_of_nodes() == 100 and G.number_of_edges() == 400
        assert nx.is_connected(G)
        assert not nx.is_bipartite(G)
        if rec["is_old1428"]:
            old_count += 1
        else:
            new_count += 1

    assert old_count == 1428 and new_count == 8652
    assert comps_hist == {1: 10080}
    assert witness_hist == {5: 10080}
    assert triangle_hist == {0: 10080}
    result = {
        "verified_covers": len(hexes),
        "degree_hist": {"8": 1008000},
        "edge_count_each_cover": 400,
        "component_count_hist_bitset": {str(k): v for k, v in comps_hist.items()},
        "witness_length_hist": {str(k): v for k, v in witness_hist.items()},
        "triangle_count_hist": {str(k): v for k, v in triangle_hist.items()},
        "odd_girth": 5,
        "bipartite_covers_bitset_color": 0,
        "bipartite_covers_networkx": 0,
        "old1428_verified_nonbipartite": old_count,
        "new8652_verified_nonbipartite": new_count,
        "sample_verified_cycles": sample_cycles,
        "elapsed_sec": round(time.time() - t0, 2),
    }
    with open(OUT + "/independent_verify.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1)
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
