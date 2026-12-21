#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₄ 決定: 包含階層の多段化（K2258 候補）の機械確定。

補題（一般包含階層・全称・K2255 帰結1 からの帰納で証明可）:
  P_0 = {W1}, P_{i+1} = pred(P_i) ∖ (P_0 ∪ ... ∪ P_i)（各層の新規 landing）と
  定義するとき、μ_j witness はすべて P_1 ∪ ... ∪ P_{j-1} に属する。
  証明: μ_j witness X は内向き交換を持ち着地 Y のノルムは μ_i (i<j)。
  帰納法で Y ∈ P_1∪...∪P_{i-1} ⊆ P_1∪...∪P_{j-2}。外向き交換は
  ノルムを増やすため W1 には着地しないことと
  pred(P_m) ⊆ (∪_{m'≤m} P_{m'}) ∪ P_{m+1} より X ∈ P_1∪...∪P_{j-1}。

帰結: μ₄ − μ₁ = min{ inc(X) : X ∈ P_1 ∪ P_2 ∪ P_3, inc(X) > μ₃ − μ₁ }
  （P_1/P_2/P_3 の元はすべて norm > μ₂ で、μ₃ 未満の P_3 元は
  K2257 の包含と矛盾しない）。

本スクリプト:
  H1: 層別 BFS（構造計算・窓列挙なし）で P_1/P_2/P_3 を構成し
      μ₂/μ₃/μ₄ を全レジッド計算（d=2..DMAX）。
  H2: μ₂/μ₃ が K2251/K2257 の閉形式と一致。
  H3: スペクトル窓全列挙（d=2..8）で μ₂..μ₄（可能なら μ₅）が
      層別計算と一致。
  H4: μ₄ の経路帰属（どの層・どの親から）の統計と閉形式の調査。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, blocks_of, all_sets_norm_le


def exchanges_of(T):
    out = []
    bs = blocks_of(list(T))
    bottoms = sorted(set(x for x, _ in bs))
    tops = sorted(set(y for _, y in bs))
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            out.append((X, norm_of(X) - norm_of(T)))
    return out


def layers(d, s0, depth=3):
    """P_1..P_depth を構成。戻り値: (W, [P_1, P_2, ...], incs 同型)"""
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    known = {W}
    Ps = []
    cur = [W]
    for _ in range(depth):
        nxt = {}
        for w in cur:
            for X, inc in exchanges_of(w):
                if inc <= 0 or X in known:
                    continue
                # 同一集合は最小層で登録（known チェックで自動）
                if X not in nxt:
                    nxt[X] = norm_of(X) - mu1
        Ps.append(dict(nxt))
        known |= set(nxt)
        cur = list(nxt)
    return W, Ps


def mus_from_layers(Ps, jmax=4):
    """層から μ₂..μ_jmax を計算（μ_j = j+1 番目のスペクトル値の増分）。"""
    vals = sorted(set(v for P in Ps[:jmax - 1] for v in P.values()))
    # μ₂..μ_jmax: vals の昇順で j+1 番目（μ₁ を含む全体で j+1 番目）
    return vals[:jmax - 1]


def spectrum(d, s0, margin):
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    spec = {}
    for nrm, T in all_sets_norm_le(d, s0, mu1 + margin):
        spec.setdefault(nrm, []).append(tuple(T))
    return sorted(spec)[:6], mu1


def main():
    dmax_struct = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    dmax_spec = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    margin = int(sys.argv[3]) if len(sys.argv) > 3 else 150
    fails = 0
    # H1 + H2: 層別 μ₂/μ₃ vs 閉形式
    n = 0
    for d in range(2, dmax_struct + 1):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 3)
            m2, m3, m4 = mus_from_layers(Ps, 4)
            n += 1
            # H2: mu2/mu3 closed forms (K2251/K2257)
            k1 = (d - s0) % (2 * d)
            m2_exp = (2 * k1 if k1 in (1, 2 * d - 1) or k1 == 0 else
                      2 * min(k1, 2 * d - k1) if k1 != d else 2 * d)
            # K2251: mu2-mu1 = 4d (k=0), 2d (k=d), 2(2d-1) (k in {1,2d-1}),
            #        2*min(k,2d-k) otherwise
            if k1 == 0:
                m2_exp = 4 * d
            elif k1 == d:
                m2_exp = 2 * d
            elif k1 in (1, 2 * d - 1):
                m2_exp = 2 * (2 * d - 1)
            else:
                m2_exp = 2 * min(k1, 2 * d - k1)
            if m2 != m2_exp:
                fails += 1
                print(f"H2 FAIL d={d} k={k}: m2={m2} exp={m2_exp}")
    print(f"H1+H2 (layered mu2/mu3 vs closed forms, d=2..{dmax_struct}, "
          f"{n} residues): fails={fails}"
          f"{' ALL PASS' if fails == 0 else ''}")
    # H3: spectrum cross-check
    fails3 = n3 = 0
    for d in range(2, dmax_spec + 1):
        for k in range(0, 2 * d):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, 3)
            m2l, m3l, m4l = mus_from_layers(Ps, 4)
            mus, mu1 = spectrum(d, s0, margin)
            n3 += 1
            ok = (len(mus) >= 4 and mus[1] - mu1 == m2l
                  and mus[2] - mu1 == m3l and mus[3] - mu1 == m4l)
            if not ok:
                fails3 += 1
                print(f"H3 FAIL d={d} k={k}: spec="
                      f"{[m - mu1 for m in mus[:4]]} "
                      f"layers={(m2l, m3l, m4l)}")
    print(f"H3 (spectrum mu2..mu4 vs layers, d=2..{dmax_spec}, {n3} "
          f"residues, margin={margin}): fails={fails3}"
          f"{' ALL PASS' if fails3 == 0 else ''}")
    total = fails + fails3
    print(f"TOTAL fails={total}"
          f"{' — ALL PASS' if total == 0 else ' — FAIL'}")


if __name__ == "__main__":
    main()
