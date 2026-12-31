---
id: K8274
title: "3xM q=4 comp2: 全偶数 split パターンの Pell 帰結（s²+8 = 2^a·m² は a=3 のみ可、解は x²−2W²=−2 の Pell 家族に限る）+ k ≤ 60 の W_k 完全因数分解表による {4,6}/{2,12} パターンの 1.21e46 全称不在"
kind: proposition
status: proved
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, quadratic-field-zsqrt2, pell-equation, mult-distribution]
aliases: [pell reduction all-even patterns, pell family spans]
relations:
  - {type: depends_on, target: K8269, note: "mult(s)=(D−S)/2、S=1 ⟺ split 指数全偶数、inert 偶数条件"}
  - {type: related, target: K8271, note: "A(S)（全 split 偶数 span 計数、Pell 型 span s²+8=2w²、例 s=48）の一般化: A(S) に属する span の候補族は本項の Pell 家族に限る"}
artifacts:
  - {path: research/experiments/three-row-q4-mult17-20261231/README.md, role: kit-readme-results}
  - {path: research/experiments/three-row-q4-mult17-20261231/scripts/pell46.js, role: pell-reduction-engine}
  - {path: research/experiments/three-row-q4-mult17-20261231/output/pell46_report.json, role: k60-factorization-table}
  - {path: research/experiments/three-row-q4-mult17-20261231/output/pell46_crossval.txt, role: crossval-log}
---

# K8274: 全偶数パターンの Pell 帰結（0330z fast lane）

## 命題（証明済み・全称）

s ≥ 3 とし、n = s²+8 の split 素数（≡ 1 mod 8）指数がすべて偶数で
inert 素数（≡ 3 mod 8）指数もすべて偶数（すなわち n = 2^a·m²）とする。
このとき:

1. a ∈ {0,1,2} は不可能。a = 0 は s²+8 = m² → (m−s)(m+s) = 8 で
   s ≥ 3 の解なし。a = 1 は s² ≡ 2 (mod 4) で不可能。a = 2 は
   s = 2x として x²+2 = m² → (m−x)(m+x) = 2 で解なし。
   v₂(s²+8) ∈ {0,2,3}（s 奇数 / s ≡ 2 mod 4 / s ≡ 0 mod 4）なので
   **a = 3 が唯一**。
2. a = 3 のとき s = 2x、x² − 2W² = −2（W = m）。この負ノルム方程式の
   正整数解はすべて Pell 家族
   x_k + W_k√2 = √2(3+2√2)^k（k ≥ 0）に属する（Q(√2) の単数群）。
   k ≥ 1 では常に x ≡ 0 (mod 4) で s = 2x ≡ 0 (mod 4) となり
   v₂ 条件と整合する。
3. したがって **split 指数パターン {f₁,…,f_r}（全偶数）をもつ span は、
   W_k の split 部分の指数の多重集合がちょうど {f₁/2,…,f_r/2} である
   Pell メンバー s_k = 2x_k でのみ現れる**（p^{f} | s²+8 = 8W² ⟺
   p^{f/2} | W）。逆にそのような W_k をもつ Pell メンバーの
   因数分解レベルの mult は (D−1)/2、D = Π(2g+1)（S=1 は自動）。

## 系（有限計算による全称不在）

k = 1..60（s_60 = 12122640838758863184926859150285827064813674400
≈ 1.21e46）の各 W_k を完全因数分解（試割 + rho + MR、積検証・
残留類検証込み; W の素因数は ≡ 1,3 mod 8 に限ることを確認）した結果:

- split 部分の指数多重集合が {2,3}（→ パターン {4,6}、mult=17）の k は
  **0 個** → mult=17 の {4,6} パターン span は s ≤ 1.21e46 に存在しない。
- {1,6}（→ パターン {2,12}、mult=19）も **0 個** → 同様に不在
  （mult=19 の不在主張の {2,12} 側）。
- Pell メンバーが k ≤ 60 で実現する mult 値 (D−1)/2:
  0 (k=1, s=8), 1, 4, 13 (k=10, s=63977712; K8270 の mult=13 初出と同一の s
  で構造検証済み), 22 (k=34), 40 (k=18), 121, 364, 1093, 9841。
  22/40/121/364/1093/9841 は因数分解レベルの候補値（span 性未検証）。

## 限界

- k > 60（s > 1.21e46）は未調査。W_k の因数分解コストは指数関数的に
  増大し、rho の到達範囲が実質的な上限。
- 「Pell メンバーのうち span であるもの」の割合は未解決（K8271 の
  A(9e7) = 7 vs Pell メンバー 10 の差、すなわち s = 8, 280, 1632 などが
  span でない可能性を含む）。
- 本項の不在主張は「Pell メンバーであること」を必要条件とする側のみを
  使うため、span 性の未解決部分には依存しない（不在証明として健全）。
