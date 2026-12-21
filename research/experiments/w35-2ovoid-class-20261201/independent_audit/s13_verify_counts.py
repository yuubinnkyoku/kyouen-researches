"""Final count verification (fast parts only).

* brute-force validation of the enumerator on tiny boards
* doily and W(3,3) full spectra
* W(3,4) m = 0, 1, 4, 5 (m = 2, 3 are cited from independent_w34: the
  recomputation-based enumerator needs >>10 min for 28,800 solutions)
* small boards of the K1472 table
* W(3,3) hemisystem vs plane intersections ({5, 8} claim in K1473)
Writes counts.json.
"""
from __future__ import annotations

import itertools
import json
import os
import time

from s09_enum import enumerate_sets, spectrum
from s10_recompute import (GF4, PrimeField, ag2, agn2_planes, cube12, pg2, rook3,
                           symplectic)

HERE = os.path.dirname(os.path.abspath(__file__))


def brute_force(npoints, blocks, t):
    cnt = 0
    for mask in range(1 << npoints):
        ok = True
        for blk in blocks:
            c = bin(mask & sum(1 << p for p in blk)).count("1")
            if c != t:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def main():
    out = {}

    # ---- brute-force validation -----------------------------------------
    val = {}
    for name, (v, blocks, k) in {
            "doily": (15, symplectic(PrimeField(2))[1], 3),
            "rook": (9, rook3(), 3),
            "cube": (8, cube12(), 4),
            "PG(2,2)": (7, pg2(2), 3),
            "AG(2,2)": (4, ag2(2), 2)}.items():
        spec = spectrum(v, k, blocks, budget_s=120.0)
        bf = {str(t): brute_force(v, blocks, t) for t in range(k + 1)}
        val[name] = {
            "enum": {t: x["count"] for t, x in spec.items()},
            "bruteforce": bf,
            "agree": all(spec[str(t)]["count"] == bf[str(t)] for t in range(k + 1)),
        }
    out["validation_vs_bruteforce"] = val
    print("validation:", json.dumps(val), flush=True)

    # ---- doily / W(3,3) --------------------------------------------------
    for q, key in ((2, "doily"), (3, "W(3,3)")):
        F = PrimeField(q)
        pts, lines, _ = symplectic(F)
        v = len(pts)
        spec = spectrum(v, q + 1, lines, budget_s=300.0)
        out[key] = {
            "v": v, "b": len(lines), "k": q + 1,
            "cis": {t: {"count": x["count"], "complete": x["complete"],
                        "nodes": x["nodes"], "size": x["size"]}
                    for t, x in spec.items()},
        }
        print(key, {t: x["count"] for t, x in spec.items()}, flush=True)

    # ---- W(3,4): m = 0, 1, 4, 5 -----------------------------------------
    F = GF4()
    pts, lines, _ = symplectic(F)
    w34 = {}
    for m in (0, 1, 4, 5):
        t0 = time.time()
        sols, nodes, timed = enumerate_sets(len(pts), lines, m, 17 * m, 180.0)
        w34[str(m)] = {"count": len(sols), "nodes": nodes, "complete": not timed,
                       "seconds": round(time.time() - t0, 2)}
        print("W(3,4) m=", m, w34[str(m)], flush=True)
    out["W(3,4)"] = {"v": len(pts), "b": len(lines), "m_counts": w34,
                     "m2_m3_source": "independent_w34/result.json (complete DFS, 28800 each)"}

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
    print("small:", json.dumps(small), flush=True)

    # ---- W(3,3) hemisystem vs planes (K1473 L73 claim {5, 8}) -----------
    F = PrimeField(3)
    pts, lines, B = symplectic(F)
    index = {p: i for i, p in enumerate(pts)}
    planes = [(index[r], {index[p] for p in pts if B(r, p) == 0}) for r in pts]
    spec = spectrum(len(pts), 4, lines, budget_s=300.0)
    sols, _, _ = enumerate_sets(len(pts), lines, 2, 20, 300.0)
    S = {i for i in sols[0]}
    ph = {}
    for rad, pl in planes:
        c = len(S & pl)
        ph[str(c)] = ph.get(str(c), 0) + 1
    inside = {}
    for rad, pl in planes:
        if rad in S:
            c = len(S & pl)
            inside[str(c)] = inside.get(str(c), 0) + 1
    out["W(3,3)_hemisystem_planes"] = {
        "plane_size": sorted({len(pl) for _, pl in planes}),
        "planes_total": len(planes),
        "plane_histogram": dict(sorted(ph.items())),
        "plane_histogram_radical_in_S": dict(sorted(inside.items())),
        "sum_intersections": sum(len(S & pl) for _, pl in planes),
        "20_times_13": 20 * 13,
    }
    print("W(3,3) hemisystem planes:", out["W(3,3)_hemisystem_planes"], flush=True)

    with open(os.path.join(HERE, "counts.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("WROTE counts.json", flush=True)


if __name__ == "__main__":
    main()
