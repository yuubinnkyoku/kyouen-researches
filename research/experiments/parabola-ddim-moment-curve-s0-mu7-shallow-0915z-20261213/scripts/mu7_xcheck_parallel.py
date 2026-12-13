#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-check mu7: 0845z layered implementation (depth 6) vs this session's
depth-6 capped BFS, d=2..12."""
import json, time
from mu4_hierarchy_check import layers, mus_from_layers

def main():
    rows = json.load(open("mu7_data.json"))
    dat = {(r["d"], r["k"]): r["g7"] for r in rows}
    t0 = time.time()
    fails = 0
    n = 0
    for d in range(2, 13):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 6)
            ms = mus_from_layers(Ps, 7)
            layered7 = ms[5]
            mine = dat.get((d, k))
            n += 1
            if mine is None or layered7 != mine:
                fails += 1
                if fails <= 10:
                    print(f"FAIL d={d} k={k} m={min(k,2*d-k)}: layered={layered7} mine={mine}")
        print(f"d={d} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"mu7: 0845z layered (depth6) == this session depth-6 capped BFS, "
          f"d=2..12 ({n} residues): fails={fails}")

if __name__ == "__main__":
    main()
