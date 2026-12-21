---
id: K1664
title: "2w点円のコードタプル パラメータ化定理 — w×m の 2w 点共円は同一パリティ・2階差 −8 の正整数列 (c_0..c_{w−1}) と一対一、各タイプはちょうど m−C 個の円を生成(全 w・全 m・証明付き)、放物線形式 s_y = s_0+δy−4y²"
kind: proposition
date: 2026-12-04
experiment: research/experiments/q2w-boundary-census-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [chord tuple theorem, コードタプル定理, 2w点円パラメータ化, chord parametrization]
relations:
- type: related
  target: K0317
  note: "w=4・q=8 の既存 chord census の一般化された理論的基盤。本定理は全 w で 2w 点円とコードタプルの一対一対応と多重度 m−C を与える"
- type: related
  target: K1658
  note: "K1658 の行フル計数の安全条件(カタログ円)の生成原理を全 w に一般化。q=2w 境界では違反円は 2w 点円に限られるため本定理でカタログが閉じる"
- type: related
  target: K0446
  note: "w=4 の 15 タイプ分類(C ≤ 10⁸)は本定理の w=4 特殊ケース"
artifacts:
- path: research/experiments/q2w-boundary-census-20261204/README.md
  role: proof
  note: "定理Aの完全証明(行ごと2点・2階差 −8・逆構成・多重度 m−C・放物線形式)"
- path: research/experiments/q2w-boundary-census-20261204/scripts/census.js
  role: verifier
  note: "3独立反復順序によるタイプリスト生成器(定理の機械的実装)"
- path: research/experiments/q2w-boundary-census-20261204/output/reconstruction_verification.json
  role: data
  note: "タイプから再構成した円集合と from-scratch 幾何列挙の集合レベル一致(w=3 m=10,16 / w=4 m=12,16)"
status: proved
---

# 2w点円のコードタプル パラメータ化定理

## 主張(全 w ≥ 3, m ≥ 2)

w×m グリッド上でちょうど 2w 個のグリッド点を通る円は、次と一対一:

1. **コードタプル** (c_0,...,c_{w−1}): 各 c_y ≥ 1、全て同一パリティ、
   c_y² − 2c_{y+1}² + c_{y+2}² = −8 (0 ≤ y ≤ w−3)、C = max c_y ≤ m−1。
2. 列和 s ∈ [C, 2(m−1)−C](s ≡ C mod 2)。タイプあたり**ちょうど m−C 個**の円。
   円は中心 (s/2, (4−c_0²+c_1²)/8)、行 y の点は ((s∓c_y)/2, y)。

したがって円の個数関数は N(w,m) = Σ_τ (m−C_τ)₊。

## 証明の骨子

円と水平線の交点 ≤ 2 → 2w 点は各行ちょうど 2 点 → 行 y の点対は
x = h ± √(R²−(y−k)²) と対称。c_y = 2√(R²−(y−k)²) は正整数で、
c_y² = 4(R²−(y−k)²) の2階差分が −8。(s∓c_y)/2 ∈ ℤ が同一パリティを強制。
逆は k = (4−c_0²+c_1²)/8 で構成、漸化式が行間整合の必要十分。
多重度は s の parity 固定個数 m−C。実験 README に完全証明。

## 帰結

- **放物線形式**: s_y = c_y² とおくと s_y = s_0 + δy − 4y²。
  タイプ存在 ⟺「w 個の同一パリティ正整数の平方が2階差 −8 の数列に乗る」。
  w=4 の最小タイプ (1,3,3,1) は平方 1,9,9,1。w=5 は「5 平方の問題」(K1665 の未解決)。
- q=2w 境界では違反(共円・同線の 2w 点)は「行に 2w 点」または「2w 点円」の
  いずれか(非水平直線は w 行を各 ≤1 回しか通らない)なので、
  本定理により安全条件のカタログが有限かつ完全に閉じる(K1666 の基盤)。

## 範囲と限界

- 定理は全 w ≥ 3・全 m で証明済み(有限計算ではない)。
- 個々の w についてのタイプリストの完全性は別途 census が必要(K1665)。
