#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-check mu6: 0845z layered implementation (depth 5) vs this session's
depth-5 capped BFS values, d=2..16."""
import json, time
from mu4_hierarchy_check import layers, mus_from_layers

def main():
    rows = json.load(open("mu6_data.json"))
    dat = {(r["d"], r["k"]): r["g6"] for r in rows}
    t0 = time.time()
    fails = 0
    n = 0
    for d in range(2, 17):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 5)
            ms = mus_from_layers(Ps, 6)
            layered6 = ms[4]
            mine = dat.get((d, k))
            n += 1
            if mine is None or layered6 != mine:
                fails += 1
                if fails <= 10:
                    print(f"FAIL d={d} k={k} m={min(k,2*d-k)}: layered={layered6} mine={mine}")
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"mu6: 0845z layered (depth5) == this session depth-5 capped BFS, "
          f"d=2..16 ({n} residues): fails={fails}")

if __name__ == "__main__":
    main()
