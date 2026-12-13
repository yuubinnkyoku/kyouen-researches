#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu8 computation + shallow-hierarchy check at j=8.

K2258 bound: mu8 witness depth <= 7. Shallow conjecture: depth <= 6.
Compare 8th distinct at maxdepth 6 vs 7."""
import json, sys, time
from s0_minnorm_theorem import candidate, norm_of
from mu4_final_check import bfs_depth3

def nth_gap(d, s0, cap, maxdepth, n=8):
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
            cap = 16 * d + 80
            g8d7 = nth_gap(d, s0, cap, 7)
            if g8d7 is None:
                print(f"d={d} k={k}: <8 values below cap", flush=True)
                fails += 1
                continue
            g8d7b = nth_gap(d, s0, g8d7, 7)
            if g8d7b != g8d7:
                fails += 1
                print(f"SELFFAIL d={d} k={k}: {g8d7} vs {g8d7b}", flush=True)
            g8d6 = nth_gap(d, s0, g8d7, 6)
            shallow = (g8d6 == g8d7)
            if not shallow:
                shallow_fail += 1
                if shallow_fail <= 10:
                    print(f"SHALLOW-FAIL d={d} k={k} m={min(k,2*d-k)}: d6={g8d6} d7={g8d7}", flush=True)
            rows.append(dict(d=d, k=k, m=min(k, 2*d-k), g8=g8d7, g8d6=g8d6, shallow=shallow))
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    with open("mu8_data.json", "w") as f:
        json.dump(rows, f)
    print(f"rows={len(rows)} self-fails={fails} shallow-fails={shallow_fail} "
          f"wall {time.time()-t0:.0f}s")

if __name__ == "__main__":
    main()
