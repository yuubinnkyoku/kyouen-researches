#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
列挙器 all_sets_norm_le の naive 全数列挙との交叉検証（検証器の検証）。

all_sets_norm_le は一般化最小ノルム定理の機械検証（V1/V6）とスペクトル解析
（spectrum_s0・m2_theorem）の核心。枝刈り DFS 実装にバグがあると主張全体が
崩れるため、小さい (d, s0, cap) で combinations 全数列挙と要素単位で比較する。
"""
import sys
import time
from itertools import combinations
from math import isqrt

from s0_minnorm_theorem import all_sets_norm_le


def main():
    t0 = time.time()
    fails = 0
    lines = []
    cases = [(2, 0, 30), (2, 3, 40), (2, -2, 28),
             (3, 0, 50), (3, 1, 45), (3, 2, 44), (3, 3, 40), (3, -2, 44),
             (3, 5, 47), (4, 0, 80), (4, 4, 70), (4, 2, 75), (4, -1, 72),
             (5, 0, 130), (5, 3, 115)]
    for d, s0, cap in cases:
        B = isqrt(cap) + 1
        vals = list(range(-B, B + 1))
        naive = []
        for combo in combinations(vals, 2 * d):
            if sum(combo) == s0 and sum(t * t for t in combo) <= cap:
                naive.append((sum(t * t for t in combo), tuple(sorted(combo))))
        naive.sort()
        fast = all_sets_norm_le(d, s0, cap)
        ok = naive == fast
        fails += 0 if ok else 1
        lines.append(f"X d={d} s0={s0} cap={cap}: naive={len(naive)} "
                     f"fast={len(fast)} {'OK' if ok else 'MISMATCH'}")
    verdict = "ALL PASS" if fails == 0 else "FAIL"
    lines.append(f"# cross_check_naive: fails={fails} {verdict} "
                 f"(wall {time.time()-t0:.1f}s)")
    print("\n".join(lines))
    with open("naive_cross.log", "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
