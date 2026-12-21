#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-check: 0845z's layered implementation (fetched verbatim) vs this
session's mu5 closed form.

X-D: layers(d, s0, 4) + mus_from_layers(Ps, 5) [0845z implementation]
     == mu5_cf(d, k) [this session's closed form], d=2..12 (their range).
X-E: extend their layered implementation to d=13..16 vs closed form
     (beyond their published structural range).
"""
import time
from mu4_hierarchy_check import layers, mus_from_layers
from mu5_closed import mu5_cf

def main():
    t0 = time.time()
    fails = 0
    n = 0
    for d in range(2, 17):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 4)
            ms = mus_from_layers(Ps, 5)
            layered5 = ms[3]  # mu5 - mu1 from their layer code
            cf = mu5_cf(d, k)
            n += 1
            if layered5 != cf:
                fails += 1
                if fails <= 10:
                    print(f"FAIL d={d} k={k} m={min(k,2*d-k)}: layered={layered5} cf={cf}")
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"X-D+E (0845z layered mu5 == closed form, d=2..16, {n} residues): fails={fails}")

if __name__ == "__main__":
    main()
