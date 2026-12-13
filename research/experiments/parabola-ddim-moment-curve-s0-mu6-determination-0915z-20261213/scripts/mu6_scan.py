#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu6 computation via depth-5 capped BFS (exact by K2258: mu6 witness in
P_1..P_5, mu_1..mu_5 witnesses in P_1..P_4, monotone chains)."""
import json, sys, time
from s0_minnorm_theorem import candidate, norm_of
from mu4_closed import mu4_cf
from mu5_closed import mu5_cf
from mu4_final_check import bfs_depth3

def sixth_gap(d, s0, cap, maxdepth=5):
    _, seen = bfs_depth3(d, s0, cap, maxdepth=maxdepth)
    mu1 = norm_of(tuple(candidate(d, s0)))
    norms = sorted(set(norm_of(X) for X in seen))
    if len(norms) < 6:
        return None, seen
    return norms[5] - mu1, seen

def main():
    DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    t0 = time.time()
    rows = []
    fails = 0
    for d in range(2, DMAX + 1):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            g5 = mu5_cf(d, k)
            cap = g5 + 4 * d + 40
            g6, seen = sixth_gap(d, s0, cap)
            if g6 is None:
                print(f"d={d} k={k}: <6 values below cap", flush=True)
                fails += 1
                continue
            g6b, _ = sixth_gap(d, s0, g6)
            if g6b != g6:
                fails += 1
                print(f"SELFFAIL d={d} k={k}: {g6} vs {g6b}", flush=True)
            mu1 = norm_of(tuple(candidate(d, s0)))
            target = mu1 + g6
            depth6 = min((dep for X, dep in seen.items() if norm_of(X) == target), default=None)
            rows.append(dict(d=d, k=k, m=min(k, 2*d-k), g4=mu4_cf(d,k)[0], g5=g5, g6=g6, depth6=depth6))
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    with open("mu6_data.json", "w") as f:
        json.dump(rows, f)
    print(f"rows={len(rows)} self-fails={fails} wall {time.time()-t0:.0f}s")

if __name__ == "__main__":
    main()
