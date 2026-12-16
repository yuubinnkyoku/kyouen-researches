"""Step 6 (verification only).  A third, structurally different way to get c_6:

    sum over all 5-caps S of  # { v : v is non-adjacent to every point of S }  =  6 * c_6

because every 6-cap has exactly six 5-subsets.  This uses the 5-cap list and the
adjacency bitsets only; it shares no code path with either enumeration of step 2/4.
The same identity is checked downwards (5 from 4-caps, etc.) for extra safety.
"""

from itertools import combinations
import graphlib as G

LINE = "-" * 78


def caps_of_size(adj, k):
    n = len(adj)
    comp = G.complement(adj)
    out = []

    def rec(cand, cur):
        if len(cur) == k:
            out.append(tuple(cur))
            return
        c = cand
        while c:
            low = c & -c
            v = low.bit_length() - 1
            c ^= low
            rec(c & comp[v], cur + [v])

    rec((1 << n) - 1, [])
    return out


def check(adj, name, maxk):
    print("")
    print("%s (n = %d)" % (name, len(adj)))
    caps = {k: caps_of_size(adj, k) for k in range(1, maxk + 1)}
    # exact counts straight from these lists
    c = [1] + [len(caps[k]) for k in range(1, maxk + 1)]
    print("   counts from cap lists :", c)
    for k in range(2, maxk + 1):
        # upward identity: each k-cap has exactly k (k-1)-subsets
        total = 0
        for S in caps[k - 1]:
            mask = 0
            for v in S:
                mask |= 1 << v
            # vertices non-adjacent to all of S and not in S
            allowed = G.complement(adj)
            cand = ~mask
            m = mask
            for v in S:
                cand &= (G.complement(adj)[v] | (1 << v))
            cand &= ~mask
            total += bin(cand).count("1")
        lhs = total
        rhs = k * c[k]
        print("   extend (k-1)-caps: k=%d  sum of extensions = %-10d   k*c_k = %-10d  %s"
              % (k, lhs, rhs, "OK" if lhs == rhs else "MISMATCH"))
        assert lhs == rhs, (k, lhs, rhs)
    return c


def main():
    print(LINE)
    print("STEP 6 : third counting route via (k-1)-cap extensions")
    print(LINE)

    n = 27
    adjA = G.adj_from_edges(n, G.load_edges("gq24_routeA_edges.txt", n))
    cA = check(adjA, "GQ(2,4) point graph (Route A)", 6)
    print("   => c_1..c_6 =", cA[1:], " (step 2 gave [27, 216, 720, 1080, 648, 72])")
    assert cA[1:] == [27, 216, 720, 1080, 648, 72]

    from step4_srg40 import build_W33, build_Q43
    ptsW, adjW, _ = build_W33()
    ptsQ, adjQ, _ = build_Q43()
    cW = check(adjW, "W(3,3)", 7)
    print("   => c_1..c_7 =", cW[1:])
    assert cW[1:] == [40, 540, 3240, 9450, 13824, 10080, 2880]
    cQ = check(adjQ, "Q(4,3)", 7)
    print("   => c_1..c_7 =", cQ[1:])
    assert cQ[1:] == [40, 540, 3240, 9450, 13824, 10800, 5400]

    print("")
    print("all extension identities hold; c_6(W(3,3)) = %d, c_6(Q(4,3)) = %d" % (cW[6], cQ[6]))


if __name__ == "__main__":
    main()
