#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""出版済み compute_mu_table.py（1045z キット）のループを d 範囲指定可能にした
ラッパー。計算ロジック（layers/mus_from_layers・行形式）は出版版と同一
（依存モジュールは 1045z キットから無変更取得）。

usage: fresh_mu_table.py D_FROM D_TO OUT_PATH
"""
import os
import sys
import time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mu4_hierarchy_check import layers, mus_from_layers


def main():
    d_from, d_to = int(sys.argv[1]), int(sys.argv[2])
    out_path = sys.argv[3]
    t0 = time.time()
    rows = []
    n = 0
    for d in range(d_from, d_to + 1):
        for k in range(0, 2 * d + 1):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, depth=6)
            mus = mus_from_layers(Ps, jmax=7)
            m = min(k, 2 * d - k)
            rows.append(f"{d}\t{k}\t{m}\t{s0}\t" + "\t".join(str(v) for v in mus))
            n += 1
        print(f"d={d} done ({n} rows in this chunk, {time.time()-t0:.0f}s)", flush=True)
    with open(out_path, "w") as f:
        f.write("d\tk\tm\ts0\tmu2\tmu3\tmu4\tmu5\tmu6\tmu7\n")
        f.write("\n".join(rows) + "\n")
    print(f"chunk total {n} registers, wall {time.time()-t0:.0f}s -> {out_path}")


if __name__ == "__main__":
    main()
