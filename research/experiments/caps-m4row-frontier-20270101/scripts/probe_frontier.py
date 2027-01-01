#!/usr/bin/env python3
"""FRONTIER probe (census, NOT a universal theorem).

Near-diagonal sign frontier of the t=0 column: for each (j, v) with
j = a - k (diagonal offset) and v (multiplicity), find the first k in
[KLO, KHI] with d_k(0)|(k+j, v) < 0, and verify monotonicity (once
negative along the diagonal, never positive again within the range).

Definitions follow the caps m4 series (K8428 T10-EXACT .. K8437 T13-EXACT):
  NumL_a(a, t, v) = 4 t1 + 2 t2 - 2 t3 - t4 - 2 t5 - t6
  d_k(t0)|(a, v)  = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a, t0+j, v)

Probe range: k in [10, 80], j in [1, 24], v in [1, 8].
Output: JSON with the frontier table, sign sequences summary, and stats.
Deterministic: pure integer arithmetic, no randomness.
"""
import json
import sys
import time
from math import comb

KLO, KHI = 10, 80
JMAX, VMAX = 24, 8

def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))

def sign(x):
    return -1 if x < 0 else (1 if x > 0 else 0)

def main():
    t0 = time.time()
    # sign grid: signs[(k - KLO)][j - 1][v - 1]
    signs = []
    n_cells = 0
    n_neg = 0
    for k in range(KLO, KHI + 1):
        row = []
        for j in range(1, JMAX + 1):
            a = k + j
            sv = []
            for v in range(1, VMAX + 1):
                s = sign(diff(k, 0, a, v))
                sv.append(s)
                n_cells += 1
                if s == -1:
                    n_neg += 1
            row.append(sv)
        signs.append(row)

    # frontier: first k with sign -1 for each (j, v)
    frontier = {}
    for j in range(1, JMAX + 1):
        for v in range(1, VMAX + 1):
            for k in range(KLO, KHI + 1):
                if signs[k - KLO][j - 1][v - 1] == -1:
                    frontier[f"({j},{v})"] = k
                    break

    # monotonicity: after first -1, no +1 (zeros allowed? record if any)
    mono_violations = []
    zero_after_neg = []
    for j in range(1, JMAX + 1):
        for v in range(1, VMAX + 1):
            key = f"({j},{v})"
            if key not in frontier:
                continue
            kf = frontier[key]
            for k in range(kf, KHI + 1):
                s = signs[k - KLO][j - 1][v - 1]
                if s == 1:
                    mono_violations.append([j, v, kf, k])
                elif s == 0:
                    zero_after_neg.append([j, v, k])
    # zeros anywhere in the near-diagonal grid?
    zero_cells = []
    for k in range(KLO, KHI + 1):
        for j in range(1, JMAX + 1):
            for v in range(1, VMAX + 1):
                if signs[k - KLO][j - 1][v - 1] == 0:
                    zero_cells.append([k, j, v])

    # band width w(k): max j with any negative v
    w = {}
    for k in range(KLO, KHI + 1):
        mx = 0
        for j in range(1, JMAX + 1):
            if any(signs[k - KLO][j - 1][v - 1] == -1 for v in range(VMAX)):
                mx = j
        w[k] = mx

    # per-row negative v-sets per k (compact summary)
    rowsets = {}
    for k in range(KLO, KHI + 1):
        rs = {}
        for j in range(1, JMAX + 1):
            vs = [v for v in range(1, VMAX + 1) if signs[k - KLO][j - 1][v - 1] == -1]
            if vs:
                rs[j] = vs
        rowsets[k] = rs

    report = {
        "theorem": "FRONTIER-CENSUS",
        "kind": "finite_census_not_universal",
        "kit": "caps-m4row-frontier-20270101",
        "range": {"k_lo": KLO, "k_hi": KHI, "j_max": JMAX, "v_max": VMAX},
        "frontier": frontier,
        "monotonicity_violations": mono_violations,
        "zeros_after_negative": zero_after_neg,
        "zero_cells_total": len(zero_cells),
        "negative_cells_total": n_neg,
        "cells_total": n_cells,
        "band_width_w": w,
        "row_negative_vsets": {str(k): rowsets[k] for k in rowsets},
        "seconds": round(time.time() - t0, 3),
    }
    out = sys.argv[1] if len(sys.argv) > 1 else "output/frontier_results.json"
    with open(out, "w") as f:
        json.dump(report, f, sort_keys=True, indent=1)
    print(json.dumps({k2: report[k2] for k2 in
                      ["theorem", "cells_total", "negative_cells_total",
                       "zero_cells_total", "seconds"]}, sort_keys=True))

if __name__ == "__main__":
    main()
