#!/usr/bin/env python3
# verify_sidon_hypercube.py — independent (Python, code-disjoint from the JS tools)
# verification of a claimed Sidon / circle-4-safe set S in the hypercube {0,1}^6.
#
# Two independent safety criteria are checked, both by direct enumeration:
#   C1 (proved Sidon characterization): all pairwise sums p_i + p_j (i<j) are
#      distinct as vectors in Z^6.
#   C2 (geometric, independent of C1): no 4 points of S are coplanar
#      (rank of the 3x6 difference matrix < 3), which by the proved bridge
#      proposition is exactly the forbidden configuration in {0,1}^d
#      (concyclic <=> coplanar <=> axis-parallel rectangle; collinear 4-tuples
#      do not exist in {0,1}^d beyond 2-point lines).
# Also reports: size, pair count, distinct-difference-class count (must equal
# C(size,2)), and the counting bound for d=6.
import json, sys
from itertools import combinations

def coords(x, d=6):
    return [(x >> i) & 1 for i in range(d)]

def rank3(rows):
    # exact integer row rank of up to 3 difference rows (Gaussian elimination)
    m = [list(r) for r in rows]
    nrows = len(m)
    rank = 0
    col = 0
    piv = []
    for col in range(len(m[0])):
        # find pivot
        pr = None
        for r in range(rank, nrows):
            if m[r][col] != 0:
                pr = r
                break
        if pr is None:
            continue
        m[rank], m[pr] = m[pr], m[rank]
        for r in range(nrows):
            if r != rank and m[r][col] != 0:
                f = m[r][col]
                g = m[rank][col]
                m[r] = [a * g - b * f for a, b in zip(m[r], m[rank])]
        piv.append(col)
        rank += 1
        if rank == nrows:
            break
    return rank

def main():
    path = sys.argv[1]
    d = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    with open(path) as f:
        S = json.load(f)
    if isinstance(S, dict):
        S = S["best_set"] if "best_set" in S else S["witness"]
    P = [coords(x, d) for x in S]
    n = len(P)
    assert len(set(S)) == n, "duplicate points"
    assert all(0 <= x < (1 << d) for x in S), "point outside hypercube"

    # C1: pair sums distinct
    sums = {}
    dup = 0
    for i, j in combinations(range(n), 2):
        k = tuple(a + b for a, b in zip(P[i], P[j]))
        if k in sums:
            dup += 1
        sums[k] = (i, j)

    # difference classes up to sign
    classes = set()
    for i, j in combinations(range(n), 2):
        v = tuple(a - b for a, b in zip(P[i], P[j]))
        w = tuple(-a for a in v)
        classes.add(max(v, w))

    # C2: no 4 coplanar (rank of 3 difference vectors >= 3 for every 4-subset)
    coplanar4 = 0
    checked = 0
    for quad in combinations(range(n), 4):
        rows = [tuple(a - b for a, b in zip(P[quad[k]], P[quad[0]])) for k in (1, 2, 3)]
        checked += 1
        if rank3(rows) < 3:
            coplanar4 += 1

    # counting bound for d
    import math
    cb = int((1 + math.sqrt(4 * 3 ** d - 3)) / 2)
    print(json.dumps({
        "file": path,
        "d": d, "size": n,
        "pairs": n * (n - 1) // 2,
        "distinct_pair_sums": len(sums),
        "pair_sum_duplicates": dup,
        "distinct_diff_classes": len(classes),
        "c1_sidon_pass": dup == 0 and len(sums) == n * (n - 1) // 2,
        "quads_checked": checked,
        "coplanar_4subsets": coplanar4,
        "c2_geometry_pass": coplanar4 == 0,
        "counting_bound_d6": cb,
        "overall_pass": dup == 0 and coplanar4 == 0 and len(classes) == n * (n - 1) // 2,
    }, indent=1))

if __name__ == "__main__":
    main()
