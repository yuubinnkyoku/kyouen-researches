"""Calibration batch for the signed-incidence local search.

The point of the batch is not to attack any open case.  It is to establish the
*scale limit* of the method, because without a calibration curve no negative
result from a heuristic means anything.

Three instances have a known answer and are used as controls:

    q=3, m=2, point side   c = 0    a 2-ovoid exists (20 points)
    q=5, m=3, point side   c = 0    a 3-ovoid exists (78 points)
    q=7, m=4, point side   c = 0    a hemisystem exists (200 points)

All three are the hemisystem value m = (q+1)/2, so all three have c = 0 and are
the "+-1 kernel vector" case.  The open case q=7, m=3 has c = -2 and is not.

Each control is run with a fixed budget so the numbers are comparable.
"""

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
sys.path.insert(0, HERE)

import ising  # noqa: E402

CONTROLS = [
    # (q, m, side, seeds, steps, replicas, answer)
    (3, 2, "point", 3, 12000, 256, "exists"),
    (5, 3, "point", 3, 12000, 256, "exists"),
    (7, 4, "point", 3, 12000, 256, "exists"),
]


def main():
    t0 = time.time()
    rows = []
    for q, m, side, seeds, steps, replicas, answer in CONTROLS:
        pts, lines, n = ising.build(q)
        B, blocks = ising.incidence_blocks(q, lines, n, side)
        c = 2 * m - (q + 1)
        row = {"q": q, "m": m, "side": side, "n": n, "c": c,
               "hemisystem_value": (q + 1) / 2, "known_answer": answer,
               "steps": steps, "replicas": replicas, "runs": []}
        for sd in range(seeds):
            t1 = time.time()
            y, e = ising.anneal(B, c, steps=steps, replicas=replicas, seed=sd)
            bad = ising.exact_check(B, blocks, c, y)
            rec = {"seed": sd, "energy": e, "exact_violations": len(bad),
                   "worst_deficit": max([abs(s - c) for _, s in bad], default=0),
                   "wall_s": round(time.time() - t1, 2)}
            if not bad:
                chosen = ising.decode(y)
                ok, hist, size = ising.verify_object(q, m, side, chosen, lines, n)
                rec["verified"] = bool(ok)
                rec["size"] = size
                rec["histogram"] = {str(k): v for k, v in sorted(hist.items())}
            row["runs"].append(rec)
        row["found"] = any(r.get("verified") for r in row["runs"])
        row["best_energy"] = min(r["energy"] for r in row["runs"])
        rows.append(row)
        print(json.dumps({"q": q, "m": m, "n": n, "found": row["found"],
                          "best_energy": row["best_energy"]}), flush=True)
    out = {"controls": rows,
           "open_case": {"q": 7, "m": 3, "c": -2,
                         "note": "not run in this batch; c = -2 is not the "
                                 "hemisystem case, so the zero-RHS kernel "
                                 "structure of K1689 does not apply"},
           "wall_s": round(time.time() - t0, 2)}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "calibration.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({"wall_s": out["wall_s"], "rows": [
        {k: r[k] for k in ("q", "m", "n", "found", "best_energy")} for r in rows]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
