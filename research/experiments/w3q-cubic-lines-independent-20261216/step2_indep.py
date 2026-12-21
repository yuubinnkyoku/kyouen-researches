"""Step 2.  Independence polynomial  Z(x) = sum_k c_k x^k  of the GQ(2,4) point graph
srg(27,10,1,5):  c_k = number of k-caps.

Two independent counting algorithms (bitset DFS over the complement graph, and a
brute-force scan of all k-subsets), plus structural cross-checks
c_1 = n, c_2 = number of non-edges, and an inclusion-exclusion formula for c_3.
"""

import time
from itertools import combinations
import graphlib as G

t0 = time.time()
LINE = "-" * 78


def main():
    n = 27
    edgesA = G.load_edges("gq24_routeA_edges.txt", n)
    adjA = G.adj_from_edges(n, edgesA)
    edgesB = G.load_edges("gq24_routeB_edges.txt", n)
    adjB = G.adj_from_edges(n, edgesB)

    print(LINE)
    print("STEP 2 : independence polynomial of the GQ(2,4) point graph (27 points)")
    print(LINE)
    print("edges: Route A =", len(edgesA), " Route B =", len(edgesB))

    print("\n-- verify both constructed graphs are srg(27,10,1,5)")
    for name, adj in (("Route A (dual of H(3,4))", adjA), ("Route B (line model)", adjB)):
        print(" ", name)
        rep = G.srg_check(adj)
        assert rep["n"] == 27 and rep["k"] == 10 and rep["lam"] == 1 and rep["mu"] == 5
        assert rep["srg"] and rep["spectral_poly_annihilates"]

    print("\n-- independence number (max cap size)")
    alphaA = G.indep_number(adjA)
    alphaB = G.indep_number(adjB)
    print("   alpha(Route A) =", alphaA, "  alpha(Route B) =", alphaB,
          "  (classical: an ovoid of GQ(2,4) has st+1 = 6 points)")
    assert alphaA == alphaB == 6

    print("\n-- coefficient list c_0..c_7 by two independent algorithms")
    oA = G.indep_poly(adjA, 7)
    oB = G.indep_poly(adjB, 7)
    print("   c (Route A, bitset DFS)      :", oA["dfs"])
    print("   c (Route A, brute force)     :", oA["bruteforce"])
    print("   c (Route B, bitset DFS)      :", oB["dfs"])
    print("   c (Route B, brute force)     :", oB["bruteforce"])
    print("   methods agree (Route A):", oA["methods_agree"], "  (Route B):", oB["methods_agree"])
    print("   Route A and Route B give the same list:",
          oA["dfs"] == oB["dfs"] == oA["bruteforce"] == oB["bruteforce"])
    assert oA["dfs"] == oA["bruteforce"] == oA["dfs"]
    assert oA["dfs"] == oB["dfs"] == oA["bruteforce"] == oB["bruteforce"]
    assert oA["dfs"][7] == 0, "alpha must be 6, so no 7-caps"

    print("\n-- structural cross-checks")
    print("   number of edges m                :", oA["edges"])
    print("   c_1 vs n = 27                    :", oA["dfs"][1], "vs", 27, "->", oA["check_c1"])
    print("   c_2 vs C(27,2)-m = %d           :" % (27 * 26 // 2 - oA["edges"]),
          oA["dfs"][2], "->", oA["check_c2"])
    print("   c_3 vs inclusion-exclusion formula:", oA["dfs"][3], "vs", oA["c3_formula"],
          "->", oA["check_c3"])
    assert oA["check_c1"] and oA["check_c2"] and oA["check_c3"]

    c = oA["dfs"][:7]
    print("\nZ(x) =", " + ".join("%d*x^%d" % (v, k) for k, v in enumerate(c)))
    print("c_1..c_6 =", c[1:7])
    assert c[6] > 0 and oA["dfs"][7] == 0

    print("\n-- sanity: every 1-cap count equals n and 2-caps = non-edges;")
    print("   the 45 lines (triangles) of GQ(2,4) contribute 45x1 triangles,")
    print("   and each ovoid (6-cap) meets every line in exactly one point:")
    # verify that claim computationally: each 6-cap intersects every triangle in 1 point
    tris = []
    for a, b, cc in combinations(range(n), 3):
        if (adjA[a] >> b) & 1 and (adjA[a] >> cc) & 1 and (adjA[b] >> cc) & 1:
            tris.append((a, b, cc))
    print("   triangles (lines of GQ(2,4))      :", len(tris), "(expect 45)")
    # all 6-caps
    caps6 = []
    for S in combinations(range(n), 6):
        mask = 0
        ok = True
        for v in S:
            if adjA[v] & mask:
                ok = False
                break
            mask |= 1 << v
        if ok:
            caps6.append(set(S))
    print("   number of 6-caps (ovoids)         :", len(caps6), " (must equal c_6 =", c[6], ")")
    assert len(caps6) == c[6]
    hits = {}
    for S in caps6:
        for t in tris:
            hits[len(set(t) & S)] = hits.get(len(set(t) & S), 0) + 1
    print("   |6-cap cap line| over all 6-caps and all 45 lines:", dict(sorted(hits.items())))
    ovoids = [S for S in caps6 if all(len(set(t) & S) == 1 for t in tris)]
    print("   of which ovoids (meet every line in exactly 1 point):", len(ovoids))
    # 6-caps must meet in at most 2 points (mu = 5 > ...) - report the distribution
    from collections import Counter
    dist = Counter(len(S & T) for S, T in combinations(caps6, 2))
    print("   |S cap T| distribution over pairs of 6-caps:", dict(sorted(dist.items())))

    print("\nelapsed %.1fs" % (time.time() - t0))
    with open("gq24_independence_poly.txt", "w") as f:
        f.write("# independence polynomial of the GQ(2,4) point graph srg(27,10,1,5)\n")
        f.write("# c_k = number of k-caps;  c_7 = 0 (alpha = 6)\n")
        for k, v in enumerate(oA["dfs"]):
            f.write("c_%d = %d\n" % (k, v))
    print("wrote gq24_independence_poly.txt")


if __name__ == "__main__":
    main()
