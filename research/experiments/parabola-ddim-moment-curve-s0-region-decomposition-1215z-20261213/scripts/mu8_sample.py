#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""純境界線 d=2m におけるフルスペクトラム μ₈（7番目）・μ₉（8番目）と multi 侵入の直接検査（μ_j 規約は K2274 の off-by-one 修正に従う: μ₈ = increment の7番目の distinct）。

Ê 側（単一交換全列挙）の全称議論から期待される値（VH と同型の引数）:
  d=2m, m>=13: μ₈ = 8m-24 (T(m) slice-4 最小 2*4*(m-3)),
               μ₉ = 8m-16 (T(m) slice-4 次値 2*4*(m-2))。
フルスペクトラム（BFS 閉包・depth 8/9/10 自己安定検査）でこの2値を確認し、
μ₁₀以降に現れる multi-exchange 侵入値（Ê に存在しない値）を観測する。

注意: 当初の素朴予測「μ₁₀以降 = 8m-8, 8m-4, 8m」は FALSIFIED。
実際は (13,26) で 90 (=2*5*9, T(m) slice-5) と 92 (multi-exchange 値・Ê なし)、
(15,30) で 108 (multi-exchange 値・Ê なし) が μ₁₀ に侵入する。
m>=5 の純単一交換性（F 必要性マップの観測）は第6最小までの現象である。
"""
import sys
from mu4_hierarchy_check import layers
from model_check import type_A_values, type_BC_values, cap

def distinct(Ps):
    return sorted(set(v for P in Ps for v in P.values()))

for m, d in [(13, 26), (14, 28), (15, 30)]:
    s0 = (d - m) % (2 * d)
    v8 = distinct(layers(d, s0, depth=8)[1])
    v9 = distinct(layers(d, s0, depth=9)[1])
    if (m, d) == (13, 26):
        # depth-10 安定追加検査（第8値の depth 依存性の保険）
        v10 = distinct(layers(d, s0, depth=10)[1])
        print(f"          depth10[:11]={v10[:11]}", flush=True)
        print(f"  -> depth9==depth10[:11]: {'OK' if v9[:11] == v10[:11] else 'DIFF'}", flush=True)
    ehat = sorted(type_A_values(d, m, cap(d)) | type_BC_values(d, m, cap(d)))
    p7, p8 = 8 * m - 24, 8 * m - 16
    checks = {
        "depth8==depth9[:11]": v8[:11] == v9[:11],
        "mu8==8m-24 (7th smallest)": v8[6] == p7,
        "mu9==8m-16 (8th smallest)": v8[7] == p8,
        "ehat mu8,mu9 match": ehat[6] == p7 and ehat[7] == p8,
    }
    # multi 侵入値: フルスペクトラムにあり Ê にない値（先頭11値の範囲）
    mult = [v for v in v8[:11] if v not in set(ehat[:11])]
    print(f"m={m} d={d}: depth8[:11]={v8[:11]}", flush=True)
    print(f"          depth9[:11]={v9[:11]}", flush=True)
    print(f"          ehat[:11]={ehat[:11]}", flush=True)
    print(f"  -> {'; '.join(f'{k}: {chr(79)*2 if ok else chr(68)*4}' for k, ok in checks.items())}",
          flush=True)
    print(f"  -> full-spectrum values missing from Ehat (depth8, first 11): {mult}",
          flush=True)
