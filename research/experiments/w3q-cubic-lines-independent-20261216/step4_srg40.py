"""Step 4.  Build W(3,3) and Q(4,3) from scratch, verify both are srg(40,12,2,4),
compute their independence polynomials (caps) and find the least k at which they differ.

W(3,3): the 40 points of PG(3,3) with the symplectic form
        B(x,y) = x1 y2 - x2 y1 + x3 y4 - x4 y3 ;  x ~ y  <=>  B(x,y) = 0, x != y.
Q(4,3): the 40 points of the parabolic quadric Q(x) = x1^2+x2^2+x3^2+x4^2+x5^2 = 0
        in PG(4,3);  x ~ y  <=>  polar form  b(x,y) = x1y1+...+x5y5  vanishes.

Exact integer arithmetic only.
"""

import time
from itertools import product, combinations
import graphlib as G

LINE = "-" * 78
t0 = time.time()


def canon(v, p=3):
    for c in v:
        if c % p:
            inv = pow(c, p - 2, p)
            return tuple((inv * x) % p for x in v)
    raise ValueError("zero vector")


# ------------------------------------------------------------------ W(3,3)
def build_W33():
    p = 3
    pts = sorted({canon(v) for v in product(range(p), repeat=4) if any(v)})
    assert len(pts) == 40, len(pts)

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p

    # alternating + nondegenerate (the radical is trivial)
    assert all(B(x, x) == 0 for x in pts)
    for x in pts:
        assert sum(1 for y in pts if B(x, y) == 0) == 13   # perp hyperplane: 13 points
    n = len(pts)
    adj = [0] * n
    for i, j in combinations(range(n), 2):
        if B(pts[i], pts[j]) == 0:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    return pts, adj, B


# ------------------------------------------------------------------ Q(4,3)
def build_Q43():
    p = 3
    seen = set()
    pts = []
    for v in product(range(p), repeat=5):
        if not any(v):
            continue
        c = canon(v)
        if c in seen:
            continue
        seen.add(c)
        if sum(x * x for x in c) % p == 0:      # Q(x) = sum x_i^2  (char 3: x^2 in {0,1})
            pts.append(c)
    pts.sort()
    assert len(pts) == 40, len(pts)

    def b(x, y):
        return sum(x[i] * y[i] for i in range(5)) % p

    n = len(pts)
    adj = [0] * n
    for i, j in combinations(range(n), 2):
        if b(pts[i], pts[j]) == 0:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    return pts, adj, b


def clique_list(adj, size):
    n = len(adj)
    out = []

    def rec(cand, cur):
        if len(cur) == size:
            out.append(tuple(cur))
            return
        c = cand
        while c:
            low = c & -c
            v = low.bit_length() - 1
            c ^= low
            rec(c & adj[v], cur + [v])

    rec((1 << n) - 1, [])
    return out


def self_tests():
    """validate the counting routines on graphs whose independence polynomial is known"""
    print("-- self-tests of the independent-set counters on tiny known graphs")
    # C5: 1 + 5x + 5x^2
    n = 5
    e = [(i, (i + 1) % n) for i in range(n)]
    adjC5 = G.adj_from_edges(n, e)
    a = G.indep_counts_dfs(adjC5, 3)
    b = G.indep_counts_bruteforce(adjC5, 3)
    print("   C5  : DFS %s  brute %s  (true [1,5,5,0])" % (a, b))
    assert a == b == [1, 5, 5, 0]
    # K4: 1 + 4x
    adjK4 = G.adj_from_edges(4, list(combinations(range(4), 2)))
    a = G.indep_counts_dfs(adjK4, 2)
    b = G.indep_counts_bruteforce(adjK4, 2)
    print("   K4  : DFS %s  brute %s  (true [1,4,0])" % (a, b))
    assert a == b == [1, 4, 0]
    # K3,3: 1 + 6x + 6x^2 + 2x^3   (independent pairs lie inside a part: 2*C(3,2) = 6)
    e = [(i, 3 + j) for i in range(3) for j in range(3)]
    adjK33 = G.adj_from_edges(6, e)
    a = G.indep_counts_dfs(adjK33, 4)
    b = G.indep_counts_bruteforce(adjK33, 4)
    print("   K33 : DFS %s  brute %s  (true [1,6,6,2,0])" % (a, b))
    assert a == b == [1, 6, 6, 2, 0]
    # Petersen graph: independence polynomial 1 + 10x + 30x^2 + 30x^3 + 5x^4  (alpha 4)
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
             (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
             (0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]
    adjP = G.adj_from_edges(10, edges)
    a = G.indep_counts_dfs(adjP, 5)
    b = G.indep_counts_bruteforce(adjP, 5)
    print("   Petersen: DFS %s  brute %s  (true [1,10,30,30,5,0])" % (a, b))
    assert a == b == [1, 10, 30, 30, 5, 0]
    print("   all counter self-tests passed")


def main():
    print(LINE)
    print("STEP 4 : W(3,3) and Q(4,3) -- both srg(40,12,2,4) point graphs of GQ(3,3)")
    print(LINE)
    self_tests()

    ptsW, adjW, BW = build_W33()
    print("")
    print("W(3,3): %d points of PG(3,3); symplectic form alternating, nondegenerate (13 pts in each perp)"
          % len(ptsW))
    ptsQ, adjQ, bQ = build_Q43()
    print("Q(4,3): %d points of the parabolic quadric x1^2+...+x5^2 = 0 in PG(4,3)" % len(ptsQ))

    for name, adj in (("W(3,3)", adjW), ("Q(4,3)", adjQ)):
        print("")
        print("-- %s" % name)
        rep = G.srg_check(adj)
        assert rep["n"] == 40 and rep["regular"] and rep["k"] == 12
        assert rep["lam"] == 2 and rep["mu"] == 4 and rep["srg"]
        assert rep["spectral_poly_annihilates"]
        lines = clique_list(adj, 4)
        five = clique_list(adj, 5)
        through = [0] * 40
        for L in lines:
            for v in L:
                through[v] += 1
        edge_in = {}
        for L in lines:
            for e in combinations(L, 2):
                edge_in[e] = edge_in.get(e, 0) + 1
        print("   4-cliques (= lines of the GQ(3,3)): %d (expect 40);  5-cliques: %d (expect 0)"
              % (len(lines), len(five)))
        print("   lines through each point: %s (expect [4])" % sorted(set(through)))
        print("   edges: %d ; every edge in exactly one line: %s"
              % (len(G.edges_of(adj)), len(edge_in) == 240 and set(edge_in.values()) == {1}))
        assert len(lines) == 40 and len(five) == 0 and set(through) == {4}
        assert len(edge_in) == 240 and set(edge_in.values()) == {1}

    print("")
    print("-- exhaustive cap counts c_k, k = 0..12  (plain enumeration, no pruning)")
    capcount = {}
    for name, adj in (("W(3,3)", adjW), ("Q(4,3)", adjQ)):
        cnt = G.indep_counts_dfs(adj, 12)
        capcount[name] = cnt
        alpha = max(k for k, v in enumerate(cnt) if v)
        print("   %s : %s" % (name, cnt))
        print("   %s : alpha = %d   (Hoffman bound 40*4/16 = 10)" % (name, alpha))

    print("")
    print("-- independent corroboration by brute force over all k-subsets, k <= 6")
    for name, adj in (("W(3,3)", adjW), ("Q(4,3)", adjQ)):
        bf = G.indep_counts_bruteforce(adj, 6)
        agree = bf == capcount[name][:7]
        print("   %s : brute force c_0..c_6 = %s   agrees with enumeration: %s"
              % (name, bf, agree))
        assert agree
    print("   (also spot-checked by the c_3 inclusion-exclusion formula below)")
    for name, adj in (("W(3,3)", adjW), ("Q(4,3)", adjQ)):
        o = G.indep_poly(adj, 3, check_bruteforce=False)
        print("   %s : c_1 = n ? %s   c_2 = #non-edges ? %s   c_3 = formula ? %s  (m = %d)"
              % (name, o["check_c1"], o["check_c2"], o["check_c3"], o["edges"]))
        assert o["check_c1"] and o["check_c2"] and o["check_c3"]

    cW, cQ = capcount["W(3,3)"], capcount["Q(4,3)"]
    print("")
    print("-- comparison: k, c_k(W(3,3)), c_k(Q(4,3))")
    first6 = None
    first_any = None
    for k in range(13):
        tag = "same" if cW[k] == cQ[k] else "DIFFER"
        print("   %2d : %-14d %-14d %s" % (k, cW[k], cQ[k], tag))
        if cW[k] != cQ[k]:
            if first_any is None:
                first_any = k
            if first6 is None and k <= 6:
                first6 = k
    print("")
    print("   LEAST k in the required range 1..6 with different counts: k = %s" % first6)
    if first6 is not None:
        print("      W(3,3): c_%d = %d     Q(4,3): c_%d = %d"
              % (first6, cW[first6], first6, cQ[first6]))
    print("   LEAST k over the whole range 0..12: k = %s  (W: %d, Q: %d)"
          % (first_any, cW[first_any], cQ[first_any]))
    print("   => the two graphs are NOT isomorphic (a differing cap count is an isomorphism invariant)")
    print("   degrees 1..6 of W(3,3):", cW[1:7])
    print("   degrees 1..6 of Q(4,3):", cQ[1:7])

    with open("srg40_independence_polys.txt", "w") as f:
        f.write("# caps of W(3,3) and Q(4,3), both srg(40,12,2,4)\n")
        f.write("W(3,3) c_0..c_12 = %s\n" % cW)
        f.write("Q(4,3) c_0..c_12 = %s\n" % cQ)
        f.write("least differing k in 1..6 = %s\n" % first6)
        f.write("least differing k in 0..12 = %s\n" % first_any)
    print("")
    print("elapsed %.1fs ; wrote srg40_independence_polys.txt" % (time.time() - t0))


if __name__ == "__main__":
    main()
