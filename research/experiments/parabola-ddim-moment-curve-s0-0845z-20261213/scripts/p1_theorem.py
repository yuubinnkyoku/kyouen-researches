#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P1完全特徴づけの検証。

定理候補: W1 = candidate(d, s0) の1ステップ外向き祖先集合 pred(W1) は
  k = (d - s0) mod 2d に対して:
  - k = 0 (単一ブロック): pred = {W1 の外側拡張}, ノルム増加 4d, witness 1
  - k = 1 or 2d-1: 2 exchange のみ有効 (片側のブロックが singleton),
        ノルム増加 {2(2d-1), 2(2d+1)}
  - その他: 3 exchange すべて有効, ノルム増加 {2k, 2(2d-k), 2(2d+1)}
        (k=d のとき 2k = 2(2d-k) = 2d が witness 2 つ)
witness はすべて一意に明示的。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DEV = os.path.join(os.path.dirname(HERE), "scripts")
if os.path.isdir(DEV):
    sys.path.insert(0, DEV)
from s0_minnorm_theorem import candidate, norm_of, blocks_of


def pred_full(T):
    """T の1ステップ外向き祖先 (和保存)。 bottoms×tops 全ペア。"""
    out = {}
    bs = blocks_of(list(T))
    bottoms = set(a for a, _ in bs)
    tops = set(b for _, b in bs)
    for x in sorted(bottoms):
        for y in sorted(tops):
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            if sum(X) != sum(T):
                continue
            out.setdefault(norm_of(X), []).append(X)
    return out


def p1_formula(d, k):
    """公式が予言する pred(W1) のノルム増加集合 (重複度つき)。"""
    if k == 0:
        return {4 * d: 1}
    if k in (1, 2 * d - 1):
        return {2 * (2 * d - 1): 1, 2 * (2 * d + 1): 1}
    incs = [2 * k, 2 * (2 * d - k), 2 * (2 * d + 1)]
    f = {}
    for i in incs:
        f[i] = f.get(i, 0) + 1
    return f


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    fails = 0
    nchk = 0
    for d in range(2, dmax + 1):
        for r in range(0, 2 * d):
            for s0 in (r, r + 2 * d, r - 2 * d):  # 準周期性: 3サンプル
                W1 = tuple(candidate(d, s0))
                mu1 = norm_of(W1)
                k = (d - s0) % (2 * d)
                P1 = pred_full(W1)
                got = {}
                for nrm, ws in P1.items():
                    got[nrm - mu1] = len(ws)
                exp = p1_formula(d, k)
                nchk += 1
                if got != exp:
                    fails += 1
                    print(f"FAIL d={d} s0={s0} k={k}: got={got} exp={exp}")
    print(f"P1 formula check: {nchk} cases, fails={fails} "
          f"{'ALL PASS' if fails == 0 else 'FAIL'}")


if __name__ == "__main__":
    main()
