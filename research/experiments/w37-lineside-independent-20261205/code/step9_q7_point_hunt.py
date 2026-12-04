"""Supplementary hunt for q=7 point-side m-ovoids with m in {3,4,5,6}.

The only WLOG valid restriction is x[p0] = 1 (Sp(4,q) is transitive on points),
so a complete search with forced_in = [p0] is a complete decision procedure; the
other `forced_in` lists are heuristic restrictions that can only remove
solutions (so any solution found is a genuine m-ovoid, but failure proves
nothing).  Results are written to outputs/q7_point_hunt.json.
"""
from __future__ import annotations
import json
import time
from pathlib import Path
import numpy as np
from w37lib import W3, verify_point_side
from exactcover_fast import m_exact_cover_fast

OUT = Path(__file__).resolve().parent.parent / "outputs"


def main():
    G = W3(7)
    A = G.A
    p1 = G.line_points[G.point_lines[0][0]][1]
    p2 = G.line_points[G.point_lines[0][1]][1]
    cfgs = [(3, [0], 600, 6_000_000), (3, [0, p1], 600, 6_000_000),
            (4, [0], 300, 2_000_000), (5, [0], 300, 2_000_000),
            (6, [0], 300, 2_000_000)]
    out = []
    for m, fixed, tlim, nmax in cfgs:
        r = m_exact_cover_fast(G.line_points, G.point_lines, m,
                               max_solutions=1, max_nodes=nmax,
                               time_limit=tlim, forced_in=fixed)
        rec = {"m": m, "forced_in": list(fixed), "count": r.count,
               "complete": r.complete, "hit_cap": r.hit_cap, "nodes": r.nodes,
               "seconds": round(r.seconds, 1)}
        if r.solutions:
            v = np.zeros(A.shape[1], dtype=np.int64)
            v[r.solutions[0]] = 1
            rec["verification"] = verify_point_side(A, v, m, 7)
            rec["solution"] = r.solutions[0]
        out.append(rec)
        print(f"q=7 point m={m} forced={fixed}: count={r.count} "
              f"complete={r.complete} cap={r.hit_cap} nodes={r.nodes} "
              f"{r.seconds:.0f}s valid={(rec.get('verification') or {}).get('valid')}",
              flush=True)
    with open(OUT / "q7_point_hunt.json", "w", encoding="utf-8") as fh:
        json.dump({"runs": out}, fh, indent=2)


if __name__ == "__main__":
    main()
