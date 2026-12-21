#!/usr/bin/env python3
"""dc_dp_multiset.py --- DC block counting via MULTISET-CANONICAL column-state DP.

Independent algorithm vs the packed 2-bit-column DP (dc_dp_count.js/.py):
interior columns are exchangeable (all constraints are symmetric under
permuting them), so the DP state is canonicalized to
  (c0, cL, n0, n1, n2, n3)
where c0/cL are the two edge column counts and n_j = number of interior
columns currently at count j (j = 0..3, cap 3). A row transition picks
  delta0, deltaL in {0,1}  (edge columns)  and k_j interior columns at
level j to increment (k_3 = 0 always: cap), with multiplicity
  C(n_0,k_0) * C(n_1,k_1) * C(n_2,k_2).
This counts LABELED matrices exactly (standard exchangeable-process
argument: for every labeled state with the same multiset, the number of
masks realizing a given (delta0,deltaL,k)-profile is the same product).

Python native integers: NO float64 2^53 barrier. Exact for all T.

Final constraints: c0 == 3, cL == 3, n_0 == 0 (every interior col >= 1),
tot == T. Edge rows (i=0, R-1) popcount exactly 3; interior rows 1..3.

Usage: python3 dc_dp_multiset.py Tmin Tmax
Calibration: T=8:9, 9:269, 10:7212, 11:195496, 12:5487222,
             13:161560346, 14:5012085384, 15:164027347192.
"""
import sys
from math import comb
from itertools import product


def count_blocks_multiset(T):
    lo = max(3, 2 + max(1, -(-(T - 6) // 3)))
    hi = T - 4
    by_rs = {}
    total = 0
    for R in range(lo, hi + 1):
        for S in range(lo, hi + 1):
            # state: (c0, cL, n0, n1, n2, n3); counts are Python ints
            cur = {(0, 0, S - 2, 0, 0, 0): 1}
            for i in range(R):
                edge = (i == 0 or i == R - 1)
                nxt = {}
                for s, c in cur.items():
                    c0, cL, n0, n1, n2, n3 = s
                    tot = c0 + cL + n1 + 2 * n2 + 3 * n3
                    rem = R - i  # rows remaining including this one
                    # cheap feasibility: remaining rows can add at most 3 per
                    # col; skip only clearly-dead states (full pruning not
                    # needed: state space is tiny)
                    for d0 in (0, 1):
                        if d0 and c0 == 3:
                            continue
                        for dL in (0, 1):
                            if dL and cL == 3:
                                continue
                            base = d0 + dL
                            # k0+k1+k2 = q; popcount = base + q must be
                            # exactly 3 for edge rows, in [1,3] interior
                            qmax = 3 - base
                            # popcount = base + q must be exactly 3 for edge rows,
                            # in [1,3] for interior rows
                            for q in range(0, qmax + 1):
                                pop = base + q
                                if edge and pop != 3:
                                    continue
                                if not edge and not (1 <= pop <= 3):
                                    continue
                                for k0 in range(0, min(q, n0) + 1):
                                    for k1 in range(0, min(q - k0, n1) + 1):
                                        k2 = q - k0 - k1
                                        if k2 > n2:
                                            continue
                                        mult = comb(n0, k0) * comb(n1, k1) * comb(n2, k2)
                                        if mult == 0:
                                            continue
                                        # budget: after this row, tot' must be
                                        # <= T and reachable min remaining
                                        # (skip heavy pruning; final tot==T check
                                        #  handles correctness; prune only tot'>T)
                                        if tot + pop > T:
                                            continue
                                        # remaining rows after this: R-1-i, each
                                        # col can still grow; lower bound check
                                        # to keep state count small
                                        s2 = (c0 + d0, cL + dL,
                                              n0 - k0,
                                              n1 - k1 + k0,
                                              n2 - k2 + k1,
                                              n3 + k2)
                                        nxt[s2] = nxt.get(s2, 0) + c * mult
                cur = nxt
                if not cur:
                    break
            c_rs = 0
            for s, c in cur.items():
                c0, cL, n0, n1, n2, n3 = s
                if c0 != 3 or cL != 3 or n0 != 0:
                    continue
                tot = c0 + cL + n1 + 2 * n2 + 3 * n3
                if tot != T:
                    continue
                c_rs += c
            if c_rs:
                by_rs[f"{R + 2},{S + 2}"] = by_rs.get(f"{R + 2},{S + 2}", 0) + c_rs
                total += c_rs
    return total, by_rs


def main():
    t1, t2 = int(sys.argv[1]), int(sys.argv[2])
    out = {}
    for T in range(t1, t2 + 1):
        import time
        t0 = time.time()
        n, by = count_blocks_multiset(T)
        out[T] = {"blocks": n, "byRS": by}
        sys.stderr.write(f"T={T}: blocks={n} N({T + 2})={2 * n} ({time.time() - t0:.1f}s)\n")
        sys.stderr.flush()
    import json
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
