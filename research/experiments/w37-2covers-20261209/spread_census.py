"""Complete census of the spreads of W(3,q) and their pairwise intersections.

A spread of W(3,q) is a set of q^2+1 mutually skew lines meeting every point
once.  Under the duality W(3,q)^D = Q(4,q) (q odd) the spreads of W(3,q) are
exactly the ovoids of Q(4,q), and two spreads are disjoint iff the two dual
ovoids are disjoint.

The enumeration is the complete depth-first search of cover_search (k = 1);
it is therefore exhaustive, not sampled.

Usage:
  python spread_census.py --q 7 --out spreads_q7.json
"""

import argparse
import json
import sys
import time

from w37geo import incidence
from cover_search import Search


def enumerate_spreads(q, node_limit):
    s = Search(q, 1, node_limit)
    n = s.run(cap=10 ** 9)
    if s.aborted:
        raise RuntimeError("enumeration aborted: node limit")
    return s, s.solutions, n


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--nodes", type=int, default=6000000)
    ap.add_argument("--out", default="")
    args = ap.parse_args(argv)

    t0 = time.time()
    s, spreads, n = enumerate_spreads(args.q, args.nodes)
    q = args.q
    nl = len(s.lines)

    masks = []
    for sp in spreads:
        m = 0
        for li in sp:
            m |= 1 << li
        masks.append(m)

    # every entry must be a genuine spread
    assert all(len(sp) == q * q + 1 for sp in spreads)
    assert len(set(masks)) == len(masks)

    hist = {}
    min_inter = None
    disjoint = 0
    for i in range(len(masks)):
        mi = masks[i]
        for j in range(i + 1, len(masks)):
            k = (mi & masks[j]).bit_count()
            hist[k] = hist.get(k, 0) + 1
            if k == 0:
                disjoint += 1
            if min_inter is None or k < min_inter:
                min_inter = k

    out = {
        "q": q,
        "num_points": len(s.points),
        "num_lines": nl,
        "spread_size": q * q + 1,
        "num_spreads": len(spreads),
        "exhaustive": not s.aborted,
        "search_nodes": s.nodes,
        "pairs": len(masks) * (len(masks) - 1) // 2,
        "disjoint_pairs": disjoint,
        "min_intersection": min_inter,
        "intersection_histogram": {str(k): hist[k] for k in sorted(hist)},
    }
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"q": q, "spreads": sorted(sorted(sp) for sp in spreads)}, f)
        out["dumped"] = args.out
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
