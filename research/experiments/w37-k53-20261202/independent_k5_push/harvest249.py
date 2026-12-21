"""Harvest many 249-point 5-safe sets and test the 250-extension criterion.

Extension criterion (proved in the report): if S is a 5-safe n-set and S + {q} is 5-safe, then
every line through q has |S cap L| = 4.  For n = 249 the line histogram is forced to
{4: 8, 5: 392}, so S extends iff its EIGHT 4-point lines are concurrent at a point q outside S.
"""
import json
import sys
import numpy as np

import k5core as K
import tabu


def main(seeds, iters):
    L, INC = K.load_board()
    out = []
    best_known = 0
    for sd in seeds:
        r = tabu.run(249, sd, iters, verbose=False)
        pts = r["points"]
        c = K.counts(pts, INC)
        defl = np.flatnonzero(c == 4)
        inter = set(L[defl[0]].tolist())
        for l in defl[1:]:
            inter &= set(L[l].tolist())
        Sset = set(pts)
        outside = sorted(inter - Sset)
        rec = dict(seed=sd, E=r["best_E"], hist=r["stats"]["line_hist"],
                   size=r["stats"]["size"],
                   deficient_lines=defl.tolist(),
                   concurrency=sorted(inter),
                   concurrency_outside=outside,
                   extends_to_250=bool(outside),
                   points=pts if outside else None)
        print(json.dumps({k: v for k, v in rec.items() if k != "points"}), flush=True)
        out.append(rec)
        best_known = max(best_known, r["stats"]["size"])
    with open(f"harvest249_{'_'.join(map(str, seeds))}.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote", f"harvest249_{'_'.join(map(str, seeds))}.json", flush=True)


if __name__ == "__main__":
    seeds = list(range(int(sys.argv[1]), int(sys.argv[2])))
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    main(seeds, iters)
