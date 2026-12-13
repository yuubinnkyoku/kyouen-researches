#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""enum_zero_sum_sets（枝刈りDFS）の naive 全数列挙との交叉検証。"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from min2d_complete_theorem import enum_zero_sum_sets, forbidden_sets, AB, minnorm

def naive(size, s0, c, B):
    out = []
    for combo in combinations(range(-B, B + 1), size):
        if sum(combo) == s0 and sum(t * t for t in combo) == c:
            out.append(tuple(sorted(combo)))
    return sorted(out)

def main():
    fails = 0
    cases = [(6, 0, 34, 5), (6, 0, 42, 6), (6, 0, 70, 8), (4, 0, 14, 3), (4, 0, 20, 4),
             (8, 0, 68, 8), (8, 0, 72, 8), (5, 1, 15, 4), (6, 2, 40, 7)]
    for (size, s0, c, B) in cases:
        a = sorted(tuple(sorted(x)) for x in enum_zero_sum_sets(size, s0, c, B))
        b = naive(size, s0, c, B)
        ok = a == b
        if not ok:
            fails += 1
        print(f"size={size} s0={s0} c={c} B={B}: pruned={len(a)} naive={len(b)} {'OK' if ok else 'MISMATCH'}")
    for d in [2, 3, 4, 5]:
        c = minnorm(d) + 2 * d
        A, B = AB(d)
        fs = forbidden_sets(d, 0, c)
        print(f"d={d} c={c}: {len(fs)} forbidden sets, =={{A,B}}: {set(fs) == {A, B}}")
    print("FAILS:", fails)

if __name__ == '__main__':
    main()
