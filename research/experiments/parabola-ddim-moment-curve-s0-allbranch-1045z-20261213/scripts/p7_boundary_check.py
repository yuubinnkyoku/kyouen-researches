#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""包含境界チェック: K2258（μ_j witness ∈ P_1..P_{j-1}）の境界の機械検証。
depth=7 で層を構り、P_7 に P_1..P_6 に現れない μ₇ 未満の値がないことを確認する。
（μ₇ 未満の新値が P_7 に出れば K2258 と矛盾 = 実装バグまたは定理誤り。）
usage: p7_boundary_check.py d_from d_to
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mu4_hierarchy_check import layers, mus_from_layers

def main():
    d_from, d_to = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time(); n = 0; errs = 0
    for d in range(d_from, d_to + 1):
        for k in range(0, 2 * d + 1):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, depth=7)
            mus = mus_from_layers(Ps[:6], jmax=7)  # μ2..μ7 exact per K2258
            mu7 = mus[-1]
            vals6 = set(v for P in Ps[:6] for v in P.values())
            bad = sorted(v for v in Ps[6].values() if v < mu7 and v not in vals6)
            if bad:
                errs += 1
                print(f"VIOLATION d={d} k={k} mu7={mu7} new-below-in-P7={bad[:5]}", flush=True)
            n += 1
        print(f"d={d} done ({n} regs, {time.time()-t0:.0f}s)", flush=True)
    print(f"p7_boundary d={d_from}..{d_to}: {n} registers, violations={errs}, wall={time.time()-t0:.0f}s")

if __name__ == "__main__":
    main()
