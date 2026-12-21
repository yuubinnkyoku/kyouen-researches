"""m = 2 on both sides of the W(3,7) incidence, over every class representative.

Point side: a 2-ovoid of W(3,7), 100 points with |S cap L| = 2.  BLT 2009
Thm 5.1 partitions W(3,q) into 2-ovoids for every odd q, so solutions must
exist: this is the positive control for the m = 2 model.

Line side: a set of 100 lines with every point on exactly two of them.  By the
Klein duality that is a 2-ovoid of Q(4,7), and BLT Table 1 lists m = 2 for
q = 7 among the *unknown* entries.  So a witness here is a cell the literature
does not record, and "none invariant" would be a statement about the group
action rather than about existence.

Every found solution is re-verified by direct counting against the full
geometry; nothing is reported from the search's own bookkeeping.
"""

import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),
                                                "..", "w37-quotient-exact-20261206")))
import quotient as Q


def load_reps():
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(Q.SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]
    return reps


def verify(pts, lines, variables, sol, m, side):
    if side == "points":
        S = {p for k in sol for p in variables[k]}
        bad = sum(1 for L in lines if len(L & S) != m)
        return {"size": len(S), "bad": bad, "expected": m * len(pts) // 8}
    chosen = {li for k in sol for li in variables[k]}
    loads = [0] * len(pts)
    for li in chosen:
        for p in lines[li]:
            loads[p] += 1
    bad = sum(1 for v in loads if v != m)
    return {"size": len(chosen), "bad": bad, "expected": m * len(pts) // 8}


def main():
    reps = load_reps()
    out = {"m": 2, "q": 7, "cells": {}}
    for side in ("points", "lines"):
        out["cells"][side] = {}
        for name in sorted(reps):
            mod, info, geo = Q.model_for(name, reps[name], q=7, m=2,
                                         verbose=False, force=False, side=side)
            sols, stats, capped = mod.solve(node_cap=2_000_000, want_all=False)
            v = None
            if sols:
                v = verify(geo[0], geo[1], geo[2], sols[0], 2, side)
            out["cells"][side][name] = {
                "order": info["order"],
                "variables": mod.nvars,
                "nodes": stats["nodes"],
                "capped": capped,
                "found": bool(sols),
                "verification": v,
            }
            flag = "FOUND" if sols else ("capped" if capped else "none")
            print(f"  m=2 {side:6s} {name:8s} order={info['order']:2d} "
                  f"vars={mod.nvars:3d} nodes={stats['nodes']:7d} capped={capped} -> {flag}"
                  + (f" {v}" if v else ""))

    json.dump(out, open("output/m2_census.json", "w"), indent=1)
    print("wrote output/m2_census.json")


if __name__ == "__main__":
    main()
