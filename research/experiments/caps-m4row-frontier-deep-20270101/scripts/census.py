#!/usr/bin/env python3
"""FRONTIER-DEEP census driver (finite, NOT universal).

Deep frontier scans with the O(j)-per-cell exact evaluator:
  v=1: j in [1,150]   -> CONJ-FRONT1 check (ceil(13j/3)+1, j>=5)
  v=2: j in [1,150]   -> frontier series + dip structure
  v=3: j in [1,100]   -> CONJ-FRONT3 check (ceil((33j+29)/2))
  v=4..8: small j, deep k (bounded scans; None = nonneg up to k_hi)
All exact integer arithmetic; every scan records frontier, zeros,
monotonicity violations, cell count. Deterministic."""

import json
import sys
import time
from math import ceil
from multiprocessing import Pool

sys.path.insert(0, ".")
from fastfront import scan

SLOPE0 = {1: 4.5, 2: 7.0, 3: 17.5, 4: 45.0, 5: 70.0, 6: 100.0, 7: 140.0, 8: 190.0}
KCAP = {1: 1200, 2: 1400, 3: 2200, 4: 8000, 5: 10000, 6: 12000, 7: 10000, 8: 10000}


def one(task):
    v, j = task
    k_hi = max(60, int(SLOPE0[v] * j) + 40)
    while True:
        r = scan(j, v, k_hi)
        if r["frontier"] is not None or k_hi >= KCAP[v]:
            break
        k_hi = min(2 * k_hi, KCAP[v])
    out = {"j": j, "v": v, "frontier": r["frontier"], "k_hi": r["k_hi"],
           "n_cells": r["n_cells"], "zeros": r["zeros"],
           "mono_violations": r["mono_violations"]}
    if v == 1 and j >= 5:
        out["conj_front1_pred"] = ceil(13 * j / 3) + 1
        out["conj_front1_match"] = (r["frontier"] == out["conj_front1_pred"])
    if v == 3:
        out["conj_front3_pred"] = ceil((33 * j + 29) / 2)
        out["conj_front3_match"] = (r["frontier"] == out["conj_front3_pred"])
    return out


def main():
    t0 = time.time()
    tasks = []
    for j in range(1, 151):
        tasks.append((1, j))
    for j in range(1, 151):
        tasks.append((2, j))
    for j in range(1, 101):
        tasks.append((3, j))
    for v in (4, 5, 6):
        for j in range(1, 5):
            tasks.append((v, j))
    for v in (7, 8):
        for j in range(1, 3):
            tasks.append((v, j))
    with Pool(2) as pool:
        results = pool.map(one, tasks, chunksize=4)
    # summary
    by_v = {}
    for r in results:
        by_v.setdefault(r["v"], []).append(r)
    report = {"theorem": "FRONTIER-DEEP", "kind": "census_not_universal",
              "kit": "caps-m4row-frontier-deep-20270101", "scans": results}
    for v, rows in sorted(by_v.items()):
        fr = {r["j"]: r["frontier"] for r in rows}
        js = sorted(fr)
        ks = [fr[j] for j in js if fr[j] is not None]
        n_none = sum(1 for x in fr.values() if x is None)
        total_zeros = sum(len(r["zeros"]) for r in rows)
        total_mono = sum(len(r["mono_violations"]) for r in rows)
        line = f"v={v}: {len(ks)} frontiers, {n_none} None, zeros={total_zeros}, mono_viol={total_mono}"
        if ks:
            intervals = [ks[i+1]-ks[i] for i in range(len(ks)-1)]
            line += f", k_max={max(ks)}"
            if v in (1, 2, 3):
                line += f", intervals={sorted(set(intervals))}"
        print(line)
        if v == 1:
            mism = [r["j"] for r in rows if not r.get("conj_front1_match", True)]
            print("  CONJ-FRONT1 mismatches (j>=5):", mism)
        if v == 3:
            mism = [r["j"] for r in rows if not r.get("conj_front3_match", True)]
            print("  CONJ-FRONT3 mismatches:", mism)
    out = sys.argv[1] if len(sys.argv) > 1 else "output/deep_results.json"
    with open(out, "w") as f:
        json.dump(report, f, sort_keys=True)
    print(f"total {len(results)} scans in {round(time.time()-t0,1)}s -> {out}")


if __name__ == "__main__":
    main()
