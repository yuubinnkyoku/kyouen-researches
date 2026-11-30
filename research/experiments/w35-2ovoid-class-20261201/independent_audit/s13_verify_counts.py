"""Validate the simple enumerator, then recount every board of the K1472 table
plus W(3,4) and W(3,3)/doily, and write counts.json.
"""
from __future__ import annotations

import itertools
import json
import os

from s09_enum import enumerate_sets, spectrum
from s10_recompute import (GF4, PrimeField, ag2, agn2_planes, cube12, pg2, rook3,
                           symplectic)

HERE = os.path.dirname(os.path.abspath(__file__))


def brute_force(npoints, blocks, t):
    cnt = 0
    for mask in range(1 << npoints):
        ok = True
        for blk in blocks:
            c = 0
            for p in blk:
                if (mask >> p) & 1:
                    c += 1
                    if c > t:
                        break
            if c != t:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def main():
    out = {}

    # ---- validation on small boards -------------------------------------
    val = {}
    boards = {
        "doily": (15, symplectic(PrimeField(2))[1], 3),
        "rook": (9, rook3(), 3),
        "cube": (8, cube12(), 4),
        "PG(2,2)": (7, pg2(2), 3),
        "AG(2,2)": (4, ag2(2), 2),
    }
    for name, (v, blocks, k) in boards.items():
        spec = spectrum(v, k, blocks, budget_s=120.0)
        bf = {str(t): brute_force(v, blocks, t) for t in range(k + 1)}
        agree = all(spec[str(t)]["count"] == bf[str(t)] for t in range(k + 1))
        val[name] = {"enum": {t: x["count"] for t, x in spec.items()}, "bruteforce": bf,
                     "agree": agree}
    out["validation_vs_bruteforce"] = val

    # ---- doily and W(3,3) ------------------------------------------------
    for q, key in ((2, "doily"), (3, "W(3,3)")):
        F = PrimeField(q)
        pts, lines, _ = symplectic(F)
        v = len(pts)
        spec = spectrum(v, q + 1, lines, budget_s=600.0)
        out[key] = {
            "v": v, "b": len(lines), "k": q + 1,
            "cis": {t: {"count": x["count"], "complete": x["complete"],
                        "nodes": x["nodes"], "size": x["size"]}
                    for t, x in spec.items()},
            "total_solutions": sum(x["count"] for x in spec.values()),
        }

    # ---- W(3,4) full spectrum ------------------------------------------
    F = GF4()
    pts, lines, _ = symplectic(F)
    out["W(3,4)"] = {
        "v": len(pts), "b": len(lines), "k": 5,
        "cis": {t: {"count": x["count"], "complete": x["complete"],
                    "nodes": x["nodes"], "size": x["size"]}
                for t, x in spectrum(len(pts), 5, lines, budget_s=600.0).items()},
    }

    # ---- small boards ----------------------------------------------------
    small = {}
    for name, (v, blocks, k) in {
            "PG(2,2)": (7, pg2(2), 3),
            "PG(2,3)": (13, pg2(3), 4),
            "AG(2,2)": (4, ag2(2), 2),
            "AG(2,3)": (9, ag2(3), 3),
            "AG(3,2) 4-point": (8, agn2_planes(3), 4),
            "AG(4,2) 4-point": (16, agn2_planes(4), 4),
            "3x3 rook": (9, rook3(), 3),
            "2x2x2 cube (12 planes)": (8, cube12(), 4)}.items():
        spec = spectrum(v, k, blocks, budget_s=300.0)
        small[name] = {t: x["count"] for t, x in spec.items()}
    out["small_boards"] = small

    with open(os.path.join(HERE, "counts.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
