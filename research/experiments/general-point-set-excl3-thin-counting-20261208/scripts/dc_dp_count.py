#!/usr/bin/env python3
"""dc_dp_count.py --- DC block counting by column-state DP (second implementation,
mirroring dc_dp_count.js in pure Python for cross-language agreement).

State: per-column 1-counts (each 0..3). Row 0 / R-1 popcount 3, interior 1..3.
Total sum T enforced via tot = sum of counts + per-level remaining budgets.
Final: edge cols == 3, interior in [1,3], tot == T.

Usage: python3 dc_dp_count.py Tmin Tmax
Calibration: T=8:9, T=9:269, T=10:7212, T=11:195496, T=12:5672708
"""
import sys
from itertools import combinations

def masks_of(S, k):
    return [sum(1 << c for c in comb) for comb in combinations(range(S), k)]

def count_blocks(T):
    lo = max(3, 2 + max(1, -(-(T - 6) // 3)))
    hi = T - 4
    by_rs = {}
    total = 0
    for R in range(lo, hi + 1):
        # remaining min budget per level
        rem_min = [0] * (R + 1)
        for i in range(R - 1, -1, -1):
            edge = (i == 0 or i == R - 1)
            rem_min[i] = rem_min[i + 1] + (3 if edge else 1)
        for S in range(lo, hi + 1):
            edge_masks = masks_of(S, 3)
            interior_masks = []
            for k in (1, 2, 3):
                interior_masks += masks_of(S, k)
            edge_tr = [(m, sum(3 << (2 * j) for j in range(S) if m >> j & 1),
                        sum(1 << (2 * j) for j in range(S) if m >> j & 1),
                        3) for m in edge_masks]
            int_tr = [(m, sum(3 << (2 * j) for j in range(S) if m >> j & 1),
                       sum(1 << (2 * j) for j in range(S) if m >> j & 1),
                       bin(m).count("1")) for m in interior_masks]
            aa = sum(2 << (2 * j) for j in range(S))
            cur = {0: 1}
            for i in range(R):
                rem_after = R - 1 - i
                rem_from = R - i
                # column lower bounds before placing row i
                lower = []
                for j in range(S):
                    need = 3 if (j == 0 or j == S - 1) else 1
                    lower.append(max(0, need - rem_from))
                b_lo_next = rem_min[i + 1]
                b_hi_next = 3 * rem_after
                is_edge = (i == 0 or i == R - 1)
                trans = edge_tr if is_edge else int_tr
                pop_min = 3 if is_edge else 1
                nxt = {}
                for s, c in cur.items():
                    cols = [(s >> (2 * j)) & 3 for j in range(S)]
                    if any(cols[j] < lower[j] for j in range(S)):
                        continue
                    tot = sum(cols)
                    plo = max(pop_min, T - tot - b_hi_next)
                    phi = min(3, T - tot - b_lo_next)
                    if plo > phi:
                        continue
                    for m, full, inc, pop in trans:
                        if pop < plo or pop > phi:
                            continue
                        # cap 3: skip if ANY mask column already at 3
                        t = s & full
                        if t & (t << 1) & aa:
                            continue
                        s2 = s + inc
                        nxt[s2] = nxt.get(s2, 0) + c
                cur = nxt
            # final
            c_rs = 0
            for s, c in cur.items():
                cols = [(s >> (2 * j)) & 3 for j in range(S)]
                if cols[0] != 3 or cols[S - 1] != 3:
                    continue
                if any(not (1 <= v <= 3) for v in cols[1:S - 1]):
                    continue
                if sum(cols) != T:
                    continue
                c_rs += c
            if c_rs:
                by_rs[f"{R+2},{S+2}"] = c_rs
                total += c_rs
    return total, by_rs

def main():
    t1, t2 = int(sys.argv[1]), int(sys.argv[2])
    out = {}
    for T in range(t1, t2 + 1):
        n, by = count_blocks(T)
        out[T] = {"blocks": n, "byRS": by}
        print(f"T={T}: blocks={n}", flush=True)
    import json
    with open(f"py_dp_{t1}_{t2}.json", "w") as f:
        json.dump(out, f, indent=1)

if __name__ == "__main__":
    main()
