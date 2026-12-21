"""Step 5 (verification only).  Structural checks on the caps of Q(4,3) and W(3,3).

* are the ten-caps of Q(4,3) exactly its ovoids (meeting each of the 40 lines once)?
* alpha re-computed by a branch-and-bound routine that is algorithmically different
  from the plain enumeration of step 4.

Cap lists are produced by DFS enumeration (cliques of the complement graph), not by
scanning all k-subsets, so k up to 10 is cheap.
"""

from itertools import combinations
import graphlib as G
from step4_srg40 import build_W33, build_Q43, clique_list

LINE = "-" * 78


def caps_of_size(adj, k):
    """all independent sets of size exactly k, by DFS over the complement graph"""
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


def main():
    print(LINE)
    print("STEP 5 : structural verification of the cap counts")
    print(LINE)

    ptsW, adjW, _ = build_W33()
    ptsQ, adjQ, _ = build_Q43()

    for name, adj in (("W(3,3)", adjW), ("Q(4,3)", adjQ)):
        print("")
        print("%s" % name)
        lines = clique_list(adj, 4)
        print("   lines (4-cliques):", len(lines))
        for k in range(3, 12):
            caps = caps_of_size(adj, k)
            if not caps:
                print("   k=%2d : no caps" % k)
                break
            ov = 0
            hist = {}
            for S in caps:
                Sset = set(S)
                hits = tuple(sorted({len(Sset & set(L)) for L in lines}))
                hist[hits] = hist.get(hits, 0) + 1
                if all(len(Sset & set(L)) == 1 for L in lines):
                    ov += 1
            print("   k=%2d : %6d caps ; ovoids (meet every line exactly once): %-5d patterns: %s"
                  % (k, len(caps), ov, hist))

    print("")
    print("branch-and-bound independence numbers (algorithmically different from enumeration):")
    print("   alpha(W(3,3)) =", G.indep_number(adjW), "   alpha(Q(4,3)) =", G.indep_number(adjQ))


if __name__ == "__main__":
    main()
