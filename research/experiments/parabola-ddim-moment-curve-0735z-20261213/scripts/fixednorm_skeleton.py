#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
固定ノルムゲーム G_3(s0, c) の骨格 (skeleton) 完全解析。

定理（骨格有限性と完全可解性）:
  禁止 6 点組は sum t = s0, sum t^2 = c => |t| <= sqrt(c) で有界。
  資格 5 点組 tau (block しうるもの) は sumsq(tau) + (s0-sum(tau))^2 = c
  => sumsq(tau) <= c で有界。補完点 q = s0 - sum(tau) も有界。
  よって各ゲームの「落とせる点」の候補は有限集合で、n >= n0(s0,c) で
    s(n) = 2n+1 - D_infty
  が成り立つ。D_infty は有限最適化:
    D ⊆ droppable 候補で
    (a) すべての禁止集合 F が D と交わる (T = board\D の safety)
    (b) 各 q in D に資格 tau_q ⊆ board\D (飽和)
    を満たす最大 |D|。

出力: 各 (s0, c) について禁止集合・資格対・D_infty・n0・s(n) の一般式。
"""
import json
import sys
from itertools import combinations
from math import isqrt


def skeleton(s0, c):
    """ゲーム G_3(s0,c) の骨格を列挙"""
    B = isqrt(c) + 1  # |t| <= sqrt(c)
    rng = range(-B, B + 1)
    # 禁止 6 点組 (有界)
    forb = []
    for combo in combinations(rng, 6):
        if sum(combo) != s0:
            continue
        if sum(t * t for t in combo) != c:
            continue
        forb.append(combo)
    # 資格 5 点組と補完点
    elig = []
    for combo in combinations(rng, 5):
        s = sum(combo)
        q = s0 - s
        if q in combo:
            continue
        if sum(t * t for t in combo) + q * q != c:
            continue
        elig.append((combo, q))
    droppable = sorted({q for _, q in elig})
    return forb, elig, droppable, B


def solve_D_infty(s0, c):
    forb, elig, droppable, B = skeleton(s0, c)
    if not droppable:
        return dict(s0=s0, c=c, forb=forb, elig=elig, droppable=[],
                    D_infty=0, D_sets=[[]], n0=0,
                    s_formula='s(n) = 2n+1 for all n >= 0 (rigid game)')
    # n0: 骨格要素の最大座標
    n0 = 0
    for F in forb:
        n0 = max(n0, max(abs(t) for t in F))
    for tau, q in elig:
        n0 = max(n0, max(abs(t) for t in tau), abs(q))
    # 最大の feasible D を全探索 (droppable が小さいので現実的)
    best = []
    L = len(droppable)
    for r in range(L, 0, -1):
        found = []
        for D in combinations(droppable, r):
            Ds = set(D)
            # (a) safety: 各禁止 F が D と交わる
            ok = all(any(t in Ds for t in F) for F in forb)
            if not ok:
                continue
            # (b) 飽和: 各 q in D に tau_q ⊆ board\D
            ok2 = True
            for q in D:
                if not any(all(t not in Ds for t in tau) for tau, qq in elig if qq == q):
                    ok2 = False
                    break
            if ok2:
                found.append(list(D))
        if found:
            best = found
            break
    D_inf = len(best[0]) if best else 0
    if not best:
        best = [[]]
    # s の一般式
    if D_inf == 0:
        formula = f's(n) = 2n+1 for n >= {n0} (rigid); smaller n by census'
    else:
        formula = f's(n) = 2n+1-{D_inf} = 2n+{1-D_inf} for n >= {n0}'
    return dict(s0=s0, c=c, forb=forb, elig=elig, droppable=droppable,
                D_infty=D_inf, D_sets=best, n0=n0, s_formula=formula)


def main():
    lines = []
    out = []
    # 幾何的動機付き (c ≡ 2 mod 4, s0=0) の範囲 + 参考 (s0, c)
    targets = [(0, c) for c in range(2, 121, 4)]  # c = 2, 6, ..., 118 (a integer)
    targets += [(0, 28), (0, 30), (0, 34), (0, 38)]  # c = 0 mod 4 (a half-integer) 参考
    targets = sorted(set(targets))  # 重複除去
    for (s0, c) in targets:
        forb, elig, droppable, B = skeleton(s0, c)
        if not forb and not elig:
            continue  # 実現不可能 (禁止配置も資格も無い) => 盤面は常に safe, s=2n+1
        r = solve_D_infty(s0, c)
        out.append(r)
        lines.append(f"G3({s0},{c}): forb={len(forb)} elig={len(elig)} droppable={droppable} "
                     f"D_inf={r['D_infty']} n0={r['n0']} :: {r['s_formula']}")
    print('\n'.join(lines))
    with open('skeleton_results.json', 'w') as f:
        json.dump(out, f, indent=1, default=list)
    print("# fixednorm_skeleton done")

if __name__ == '__main__':
    main()
