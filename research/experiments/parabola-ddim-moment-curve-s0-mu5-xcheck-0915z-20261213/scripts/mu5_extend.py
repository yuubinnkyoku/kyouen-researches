#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extend mu5 closed-form verification: direct depth-4 capped BFS d=31..40."""
import time
from s0_minnorm_theorem import candidate, norm_of
from mu4_closed import mu4_cf
from mu4_final_check import bfs_depth3
from mu5_closed import mu5_cf

def fifth_gap(d, s0, cap, maxdepth=4):
    _, seen = bfs_depth3(d, s0, cap, maxdepth=maxdepth)
    mu1 = norm_of(tuple(candidate(d, s0)))
    norms = sorted(set(norm_of(X) for X in seen))
    return (norms[4] - mu1) if len(norms) >= 5 else None

def main():
    t0 = time.time()
    fails = 0
    n = 0
    for d in range(31, 41):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            pred = mu5_cf(d, k)
            g4, _ = mu4_cf(d, k)
            cap = max(pred, g4) + 4 * d + 40
            g5 = fifth_gap(d, s0, cap)
            n += 1
            if g5 is None or g5 != pred:
                fails += 1
                print(f"FAIL d={d} k={k} m={min(k,2*d-k)}: cf={pred} bfs={g5}", flush=True)
            else:
                # self-verification with cap exactly at mu5
                g5b = fifth_gap(d, s0, g5)
                if g5b != g5:
                    fails += 1
                    print(f"SELFFAIL d={d} k={k}: {g5} vs {g5b}", flush=True)
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"mu5 closed form vs depth-4 BFS d=31..40 ({n} residues): fails={fails}")

if __name__ == "__main__":
    main()
