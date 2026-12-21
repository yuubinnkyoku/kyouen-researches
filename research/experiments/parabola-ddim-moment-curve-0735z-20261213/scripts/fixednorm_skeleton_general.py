#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
固定ノルムゲーム G_d(s0, c)（一般 d）の骨格完全解析。

ゲーム: 盤面 B_n = {-n..n}。禁止 = 2d 点組で sum t = s0 かつ sum t^2 = c。
d=3 は fixednorm_skeleton.py と同一のゲーム（d=3 版の出力と一致することで較正）。
d>=4 は2モーメント族（combinatorial generalization）:
  - d=3 では (t, t^2, t^3+at) の球面ゲームとちょうど一致（c = -2-4a）。
  - d>=4 では球面ゲームは第3不変量 e_3 を持つ（ddim_invariant_ladder.py 参照）ため
    2モーメント族は「e_3 を無視した envelope」であり、幾何的には過大な禁止集合。
    骨格定理はどちらの族にも適用可能。

骨格定理（K2240）: n >= n0(s0,c) で s(n) = 2n+1 - D_inf。
D_inf = max{|D|: D ⊆ droppable, (a) 全禁止 F が D と交わる, (b) 各 q∈D に証人 τ_q ⊆ board∖D}

使い方: python3 fixednorm_skeleton_general.py D [CMAX]
  D=3 CMAX=118 は d=3 版との較正（出力一致を確認）。
"""
import json
import sys
from itertools import combinations
from math import isqrt


def skeleton(s0, c, d):
    """ゲーム G_d(s0,c) の骨格を列挙"""
    B = isqrt(c) + 1  # |t| <= sqrt(c)
    rng = range(-B, B + 1)
    size = 2 * d
    # 禁止 2d 点組 (有界)
    forb = []
    for combo in combinations(rng, size):
        if sum(combo) != s0:
            continue
        if sum(t * t for t in combo) != c:
            continue
        forb.append(combo)
    # 資格 (2d-1) 点組と補完点
    elig = []
    for combo in combinations(rng, size - 1):
        s = sum(combo)
        q = s0 - s
        if q in combo:
            continue
        if sum(t * t for t in combo) + q * q != c:
            continue
        elig.append((combo, q))
    droppable = sorted({q for _, q in elig})
    return forb, elig, droppable, B


def solve_D_infty(s0, c, d):
    forb, elig, droppable, B = skeleton(s0, c, d)
    if not droppable:
        return dict(s0=s0, c=c, d=d, forb=forb, elig=elig, droppable=[],
                    D_infty=0, D_sets=[[]], n0=0,
                    s_formula='s(n) = 2n+1 for all n >= 0 (rigid game)')
    n0 = 0
    for F in forb:
        n0 = max(n0, max(abs(t) for t in F))
    for tau, q in elig:
        n0 = max(n0, max(abs(t) for t in tau), abs(q))
    # 最大の feasible D を全探索
    best = []
    L = len(droppable)
    for r in range(L, 0, -1):
        found = []
        for D in combinations(droppable, r):
            Ds = set(D)
            ok = all(any(t in Ds for t in F) for F in forb)
            if not ok:
                continue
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
    if D_inf == 0:
        formula = f's(n) = 2n+1 for n >= {n0} (rigid); smaller n by census'
    else:
        formula = f's(n) = 2n+1-{D_inf} = 2n+{1-D_inf} for n >= {n0}'
    return dict(s0=s0, c=c, d=d, forb=forb, elig=elig, droppable=droppable,
                D_infty=D_inf, D_sets=best, n0=n0, s_formula=formula)


def main():
    d = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    cmax = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    lines = []
    out = []
    # c は s0 と同じパリティのみ可能 (sum t^2 = c = sum t = s0 mod 2)
    for c in range(2, cmax + 1, 2):
        forb, elig, droppable, B = skeleton(0, c, d)
        if not forb and not elig:
            continue  # rigid
        r = solve_D_infty(0, c, d)
        out.append(r)
        lines.append(f"G{d}(0,{c}): forb={len(forb)} elig={len(elig)} "
                     f"droppable={droppable} D_inf={r['D_infty']} n0={r['n0']} :: {r['s_formula']}")
    print('\n'.join(lines))
    with open(f'skeleton_d{d}_results.json', 'w') as f:
        json.dump(out, f, indent=1, default=list)
    print(f"# fixednorm_skeleton_general d={d} cmax={cmax} done: {len(out)} non-rigid games")


if __name__ == '__main__':
    main()
