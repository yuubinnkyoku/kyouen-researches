#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₄ 表の生成（d=2..15・全レジッド・層帰属つき・列挙なし構造計算）。"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate
from mu4_hierarchy_check import layers, mus_from_layers
from mu4_closed_check import mu4_gap


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    rows = []
    fails = 0
    print("d\tk\tm\tmu2\tmu3\tmu4\tclosed\tlayers\twit")
    for d in range(2, dmax + 1):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 3)
            m2, m3, m4 = mus_from_layers(Ps, 4)
            closed = mu4_gap(d, k)
            if m4 != closed:
                fails += 1
                print(f"CLOSED FAIL d={d} k={k}: {m4} != {closed}")
            lays = "+".join(str(li + 1) for li, P in enumerate(Ps)
                            if any(v == m4 for v in P.values()))
            wit = sum(1 for P in Ps for v in P.values() if v == m4)
            row = (f"{d}\t{k}\t{min(k, 2*d-k)}\t{m2}\t{m3}\t{m4}\t"
                   f"{closed}\t{lays}\t{wit}")
            print(row)
            rows.append(row)
    print(f"mu4_table: fails={fails} {'ALL PASS' if fails == 0 else 'FAIL'}")
    outdir = os.path.join(os.path.dirname(HERE), "output")
    with open(os.path.join(outdir, "mu4_table.tsv"), "w") as f:
        f.write("d\tk\tm\tmu2\tmu3\tmu4\tclosed\tlayers\twit\n")
        f.write("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
