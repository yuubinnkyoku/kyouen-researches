#!/usr/bin/env python3
"""Deterministic probe for Corollary DIAG-ZEROS (caps m=4 row): the
K8446 DKZ-EXACT structural-zero block, read along the frontier-scan
diagonal a = k + j, gives exact zero statistics for every sweep.

Proved part (from K8446, all integers v >= 1, j >= 6 so a = k+j >= 6):
  with q = floor((j-1)/v):
  (i)   d_k(0)|(k+j, v) = 0 for all 0 <= k <= q
        [k <= q  <=>  k <= T0(k+j, v) = floor((k+j-1)/(v+1))]
  (ii)  d_{q+1}(0)|(q+1+j, v) = NumL_a(q+1+j, q+1, v) > 0
        [the cell k = q+1 is exactly the T0+1 cell of its own board:
         T0(q+1+j, v) = q, then K8446 (ii) collapse + (iii) W*Q > 0]

Finite-observation complement (NOT implied by K8446, which says nothing
about k >= T0+2 on the same board):
  (iii) no zeros at k in [q+2, q+8] on the tested lattice,
  (iv)  the recorded v=3 deep sweeps have zeros exactly [10, floor((j-1)/3)]:
        n_zeros = floor((j-1)/3) - 9, zeros_max = floor((j-1)/3)
        at j in {455, 482, 509} (1330z lane) - recorded data consistency.

Gates (all must report violations 0):
  G1: (i) on lattice v in {1,2,3}, j in [6, 80]
  G2: (ii) collapse equality AND positivity on the same lattice
  G3: (iii) on the same lattice
  G4: sparse extension of G1+G2 at j in {100, 200, 300}, v in {1,2,3}
  G5: (iv) recorded sweep constants

Deterministic, byte-identical on re-run. Writes
output/zerosdiag_census.json."""

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import NumL_a, d_direct


def q_of(j, v):
    return (j - 1) // v


def main():
    t0 = time.time()
    out = {"meta": {"kit": "caps-m4row-zerosdiag-20270101",
                    "engine_sha256_prefix": "f92c0050",
                    "deterministic": True}}

    # G1 + G2 + G3 on the main lattice
    g1 = {"v_range": [1, 3], "j_range": [6, 80], "checks": 0, "violations": 0}
    g2 = {"checks": 0, "violations": 0, "min_pos_value": None}
    g3 = {"window": 8, "checks": 0, "violations": 0}
    for v in (1, 2, 3):
        for j in range(6, 81):
            q = q_of(j, v)
            for k in range(0, q + 1):
                g1["checks"] += 1
                if d_direct(k, j, v) != 0:
                    g1["violations"] += 1
            k = q + 1
            a = k + j
            d = d_direct(k, j, v)
            nl = NumL_a(a, k, v)
            g2["checks"] += 1
            if d != nl or d <= 0:
                g2["violations"] += 1
            if g2["min_pos_value"] is None or d < g2["min_pos_value"]:
                g2["min_pos_value"] = d
            for k2 in range(q + 2, q + 10):
                g3["checks"] += 1
                if d_direct(k2, j, v) == 0:
                    g3["violations"] += 1
    out["g1_zeros_block"] = g1
    out["g2_tplus1_cell"] = g2
    out["g3_no_extra_zeros_window"] = g3

    # G4 sparse extension
    g4 = {"j_points": [100, 200, 300], "checks": 0, "violations": 0}
    for v in (1, 2, 3):
        for j in (100, 200, 300):
            q = q_of(j, v)
            for k in range(0, q + 1):
                g4["checks"] += 1
                if d_direct(k, j, v) != 0:
                    g4["violations"] += 1
            k = q + 1
            g4["checks"] += 1
            d = d_direct(k, j, v)
            if d != NumL_a(k + j, k, v) or d <= 0:
                g4["violations"] += 1
    out["g4_sparse_extension"] = g4

    # G5 recorded sweep constants (1330z lane, v=3, k_lo=10):
    #   j, n_zeros, zeros_max
    recorded = [(455, 142, 151), (482, 151, 160), (509, 160, 169)]
    g5 = {"points": recorded, "checks": 0, "violations": 0}
    for j, n_zeros, zeros_max in recorded:
        q = q_of(j, 3)
        g5["checks"] += 2
        if n_zeros != q - 9:
            g5["violations"] += 1
        if zeros_max != q:
            g5["violations"] += 1
    out["g5_recorded_sweeps"] = g5

    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "output", "zerosdiag_census.json")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", os.path.normpath(dest),
          "violations:",
          g1["violations"], g2["violations"], g3["violations"],
          g4["violations"], g5["violations"],
          "in", round(time.time() - t0, 1), "s")


if __name__ == "__main__":
    main()
