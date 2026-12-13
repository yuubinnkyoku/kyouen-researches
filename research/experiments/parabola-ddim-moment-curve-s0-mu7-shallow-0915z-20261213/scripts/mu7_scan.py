#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu7 computation + shallow-hierarchy check.

K2258 bound: mu7 witness in P_1..P_6 (depth <= 6). Shallow pattern observed
for mu4 (depth<=2 vs bound 3), mu5 (<=3 vs 4), mu6 (<=4 vs 5). Test for mu7:
compute the 7th distinct norm with maxdepth=5 and maxdepth=6; equality for
all registries means no depth-6-only value fills in below mu7, i.e. the
shallow pattern (witness depth <= j-2) extends to j=7 in the tested range.
Both runs are exact below their cap (monotone chains)."""
import json, sys, time
from s0_minnorm_theorem import candidate, norm_of
from mu4_final_check import bfs_depth3

def nth_gap(d, s0, cap, maxdepth, n=7):
    _, seen = bfs_depth3(d, s0, cap, maxdepth=maxdepth)
    mu1 = norm_of(tuple(candidate(d, s0)))
    norms = sorted(set(norm_of(X) for X in seen))
    if len(norms) < n:
        return None
    return norms[n - 1] - mu1

def main():
    DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    t0 = time.time()
    rows = []
    fails = 0
    shallow_fail = 0
    for d in range(2, DMAX + 1):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            # first pass: generous cap, depth 6 (the K2258 bound)
            cap = 14 * d + 60
            g7d6 = nth_gap(d, s0, cap, 6)
            if g7d6 is None:
                print(f"d={d} k={k}: <7 values below cap", flush=True)
                fails += 1
                continue
            # self-verification at cap = mu7
            g7d6b = nth_gap(d, s0, g7d6, 6)
            if g7d6b != g7d6:
                fails += 1
                print(f"SELFFAIL d={d} k={k}: {g7d6} vs {g7d6b}", flush=True)
            # shallow check: depth 5
            g7d5 = nth_gap(d, s0, g7d6, 5)
            shallow = (g7d5 == g7d6)
            if not shallow:
                shallow_fail += 1
                if shallow_fail <= 10:
                    print(f"SHALLOW-FAIL d={d} k={k} m={min(k,2*d-k)}: d5={g7d5} d6={g7d6}", flush=True)
            rows.append(dict(d=d, k=k, m=min(k, 2*d-k), g7=g7d6, g7d5=g7d5, shallow=shallow))
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    with open("mu7_data.json", "w") as f:
        json.dump(rows, f)
    print(f"rows={len(rows)} self-fails={fails} shallow-fails={shallow_fail} "
          f"wall {time.time()-t0:.0f}s")

if __name__ == "__main__":
    main()
