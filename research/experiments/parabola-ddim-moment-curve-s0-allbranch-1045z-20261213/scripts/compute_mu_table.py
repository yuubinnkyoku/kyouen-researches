#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""全レジッド (d=2..50, k=0..2d) の mu2..mu7 を層別BFS（depth 6・K2258包含で厳密）
で計算して TSV にキャッシュする。K2265 の mu67_spectrum.tsv と同じ形式。
"""
import os
import sys
import time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mu4_hierarchy_check import layers, mus_from_layers


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "mu_all_1045z.tsv")
    t0 = time.time()
    rows = ["d\tk\tm\ts0\tmu2\tmu3\tmu4\tmu5\tmu6\tmu7"]
    n = 0
    for d in range(2, dmax + 1):
        for k in range(0, 2 * d + 1):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, depth=6)
            mus = mus_from_layers(Ps, jmax=7)
            m = min(k, 2 * d - k)
            rows.append(f"{d}\t{k}\t{m}\t{s0}\t" + "\t".join(str(v) for v in mus))
            n += 1
        if d % 10 == 0:
            print(f"d={d} done ({n} rows, {time.time()-t0:.0f}s)", flush=True)
    with open(out_path, "w") as f:
        f.write("\n".join(rows) + "\n")
    print(f"total {n} registers, wall {time.time()-t0:.0f}s -> {out_path}")


if __name__ == "__main__":
    main()
