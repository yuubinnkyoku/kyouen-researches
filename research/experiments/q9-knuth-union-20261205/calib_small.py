"""Calibration of the exact-cover spread search against known facts.

Known (Ball-Storme-Govaerts; and the repo's earlier exhaustive work): for q prime
no two spreads of W(3,q) are disjoint.  We re-derive that here at q=3 and q=5 for
one explicit spread, which simultaneously validates `search_spread.find_spread`
(if it were buggy it would either find a spread where none exists, or hang).

Usage: python calib_small.py
"""
import json
import time

import geom
import search_spread
import util


def main():
    out = {}
    for q in (3, 5):
        W = util.load_W(q)
        masks = search_spread.line_masks(W)
        t0 = time.time()
        S1, st1 = search_spread.find_spread(W, time_limit=60, masks=masks)
        assert S1 is not None and geom.is_spread(W, S1), "no spread found"
        S2, st2 = search_spread.find_spread(W, frozenset(S1), time_limit=120, masks=masks)
        rec = {
            "q": q,
            "points": len(W["pts"]),
            "lines": len(W["lines"]),
            "first_spread_size": len(S1),
            "first_spread_nodes": st1["nodes"],
            "disjoint_partner_found": S2 is not None,
            "partner_search_nodes": st2["nodes"],
            "partner_search_exhausted": st2["exhausted"],
            "partner_search_seconds": st2["seconds"],
            "expected": "no disjoint partner (q prime: BSG)",
            "seconds": round(time.time() - t0, 2),
        }
        rec["matches_known"] = rec["disjoint_partner_found"] is False
        out[str(q)] = rec
        print(json.dumps(rec, indent=1))
    with open("output/calib_small.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("all calibrations match known facts:",
          all(r["matches_known"] for r in out.values()))


if __name__ == "__main__":
    main()
