#!/usr/bin/env python3
"""Independent audit of the all-k=1 result by a second, purely incidence-based method.

No use of the 400-bit line adjacency bitsets: for sampled pairs build the bipartite
graph on P,D directly from wplane point-line incidences (edge for every P-N pair
sharing a point p), then NetworkX connected_components + balance. Compare exact
component count and sorted component sizes to the bitset BFS. Also audit all
small-|P| pairs of B-B (the strongest candidates for disconnected trades).
"""
from __future__ import annotations
import gzip, json, random, sys, time
from collections import Counter
from pathlib import Path
import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hyb_common as HC
from analyze_pairs import components


def point_incidence_components(P, N, lines):
    """Second implementation: group P,N lines by shared points, union via points."""
    # point -> list of P-side lines, N-side lines
    ptP = {}
    ptN = {}
    x = P
    while x:
        b = x & -x
        l = b.bit_length() - 1
        x ^= b
        for p in lines[l]:
            ptP.setdefault(p, []).append(l)
    x = N
    while x:
        b = x & -x
        l = b.bit_length() - 1
        x ^= b
        for p in lines[l]:
            ptN.setdefault(p, []).append(l)
    G = nx.Graph()
    G.add_nodes_from(HC.mask_lines(P), side="P")
    G.add_nodes_from(HC.mask_lines(N), side="N")
    for p in set(ptP) & set(ptN):
        for a in ptP[p]:
            for b in ptN[p]:
                G.add_edge(a, b)
    comps = list(nx.connected_components(G))
    out = []
    for C in comps:
        a = sum(1 for v in C if (P >> v) & 1)
        b = len(C) - a
        out.append((a, b))
    assert sum(a for a, b in out) == P.bit_count()
    return sorted(out), G.number_of_edges()


def bitset_comp_sizes(P, N, adj):
    cs = components(P, N, adj)
    return sorted((a, b) for a, b, _, _ in cs)


def main():
    t0 = time.time()
    lines = HC.geometry()
    adj, _ = HC.build_adj(lines)
    pools = json.load(gzip.open(HERE / "pools.json.gz", "rt", encoding="utf-8"))
    A = [int(r["hex"], 16) for r in pools["A"]]
    B = [int(r["hex"], 16) for r in pools["B"]]
    E = [int(r["hex"], 16) for r in pools["E"]]
    rng = random.Random(20261226)
    samples = []
    # 200 random A-A pairs (all 17205 already bitset k=1)
    for _ in range(200):
        i, j = sorted(rng.sample(range(len(A)), 2)); samples.append(("A-A", A[i], A[j]))
    # random B-B pairs
    for _ in range(200):
        i, j = sorted(rng.sample(range(len(B)), 2)); samples.append(("B-B", B[i], B[j]))
    # all B-B pairs with |P| <= 33 (includes every a24 trade pair) -- strongest trade tests
    small = 0
    for i in range(len(B)):
        for j in range(i + 1, len(B)):
            P = B[i] & ~B[j]
            if P.bit_count() <= 33:
                samples.append(("B-B-small", B[i], B[j])); small += 1
    # all B-E pairs (9996 include 4 a24 trade edges)
    for b in B:
        for e in E:
            samples.append(("B-E", b, e))
    # all A-E and E-E
    for a in A:
        for e in E:
            samples.append(("A-E", a, e))
    for i in range(len(E)):
        for j in range(i + 1, len(E)):
            samples.append(("E-E", E[i], E[j]))
    stats = Counter()
    bad = []
    edges_hist = Counter()
    for grp, D1, D2 in samples:
        x = D1 & ~D2
        y = D2 & ~D1
        assert x.bit_count() == y.bit_count()
        ref = bitset_comp_sizes(x, y, adj)
        got, edges = point_incidence_components(x, y, lines)
        if ref != got:
            bad.append((grp, x.bit_count(), ref, got))
        stats[grp] += 1
        if len(got) != 1 or got[0][0] != got[0][1]:
            bad.append((grp, "NOT SINGLE BALANCED", x.bit_count(), ref, got))
        edges_hist[edges] += 1
    dt = time.time() - t0
    res = dict(samples_total=len(samples), by_group=dict(stats), mismatches=len(bad), bad_examples=bad[:5],
               all_single_balanced_component=(len(bad) == 0), edge_count_range=[min(edges_hist), max(edges_hist)],
               edge_count_hist={str(k): v for k, v in sorted(edges_hist.items())}, elapsed_s=round(dt, 2),
               note="A-A only random sample of 200 of 17205 (all 17205 covered by bitset scan); B-B random 200 plus ALL |P|<=33; B-E/A-E/E-E all; NetworkX 3.7 incidence construction independent of bitset adjacency")
    (HERE / "audit_connectivity.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"audited {len(samples)} pairs vs bitset BFS + balance: mismatches={len(bad)} all_single_balanced={len(bad)==0} elapsed={dt:.2f}s")
    print("by group:", dict(stats), "P-N edge counts range:", min(edges_hist), max(edges_hist))
    if bad:
        print("BAD:", bad[:5])


if __name__ == "__main__":
    main()
