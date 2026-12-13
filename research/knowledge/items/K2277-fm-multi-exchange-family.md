id: K2277
title: "F(u) 無限 multi-exchange 族（定理W・構成的全称）: 全レジッド（d,k）、m=min(k,2d−k)≥u+4 に対し F(u)=2m(u+2)−4(u+1)（F(2)=8m−12, F(3)=10m−16, F(4)=12m−20, ...、d-自由）が exchange spectrum に属し、明示的 (u+2) ステップ単位交換チェーン（phase1: inc=2m を u 回、phase2: inc=2m−2u−2 を 2 回）で構成的に到達可能。系: F(u)≥F(2)=8m−12>μ₇ かつ μ₈≤8m−24<F(2) より F 族は μ₂..μ₈ に影響しない（μ₉₊ の現象）。補題N: F(2)∈T(m)⟺m∈{2,3,6,9,12,14}（m≥19 でなし）、F(3)∈T(m)⟺m∈{2,4,8,10,16,17,22}（m≥28 でなし）。K2276 観測 92@(13,26)/108@(15,30) と m=7 census の 54 の正体 = F(2)/F(3)。F(p,q) 2パラメータ拡張（左 2k(p+q+1)−2(p+1)(q+1)、右 2j(p+q+1)−4(p+q)、一致は (p−1)(q−1)=0 のときのみ）は set-level+サンプル closure"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- Theorem W (F(u) infinite multi-exchange family, constructive universal): for every register (d,k), 1<=k<=2d-1, with m=min(k,2d-k), and every u with 2<=u<=m-4, the value F(u)=2m(u+2)-4(u+1) belongs to the exchange spectrum via an explicit monotone (u+2)-step unit-exchange chain. Left branch (k<=d, hole H=A+k, window [A,A+2d]): phase 1 (i=1..u) exchanges (x,y)=(A-i+1,H-i) each with inc 2m; phase 2: (A+1,H-u-1),(A,H-u-2) each with inc 2m-2u-2; witness X={A-u,A-1} u [A+2,A+2d]\{H-u-2}. Right branch (k>d, j=2d-k=m): phase 1 (H+i,B+i-1), phase 2 (H+u+1,B-1),(H+u+2,B); witness X={B+1,B+u} u [A,B-2]\{H+u+2}. Constraint u<=m-4 comes from the last step needing block [A+2,H-u-2] nonempty (k>=u+4). Machine: V1 15 sample chains, V2 box u=2..6 x all registers m=u+4..30, d=m..40 both branches = 5455 chains ALL PASS, V3 symbolic Fraction identities (A-free), V4 witness box u=2..8 x m=u+4..40 x d=m..80 = 25116 witnesses ALL PASS
- Corollary (non-interference, universal): F(u) >= F(2) = 8m-12 > 6m >= mu7 and mu8 <= 8m-24 < F(2), so the F family never affects mu2..mu8 (a mu9+ phenomenon). Explains why K2267/K2274/K2276 models passed without F. Machine V6: box d=7..60 all registers m>=7 (2916 registers), 6th and 7th smallest Ehat values < F(2)
- Lemma N (number theory, paper + machine m<=500): F(2)=8m-12 in T(m) iff m in {2,3,6,9,12,14} (never for m>=19; s=5 impossible since 5 does not divide 4m-6, s>=5 excluded for m>=19 by f(s)=s+(4m-6)/s<=m); F(3)=10m-16 in T(m) iff m in {2,4,8,10,16,17,22} (never for m>=28; s=5 impossible, s>=6 excluded for m>=28)
- F(p,q) two-parameter extension (set level + sample closure): remove {A,A+1,H-(p+q+1)}, add {A-p,A-q,H} (p!=q>=1, k>=p+q+3) is sum-preserving with inc 2k(p+q+1)-2(p+1)(q+1) (left branch); right branch (remove {B-1,B,H+(p+q+1)}, add {B+1,B+p+q-1,H}) inc 2j(p+q+1)-4(p+q); the two coincide iff (p-1)(q-1)=0 (window reflection maps witnesses but is not norm-invariant; q=1 coincidence with F(u) is the nontrivial fact). F(u)=F(u,1). Machine V7: 3810 set-level witnesses + pruned-BFS closure membership FOUND at 4 samples (F(2,3)@(18,9)=84, F(2,3)@(26,13)=132, F(3,4)@(26,13)=168, F(2,5)@(34,17)=236). Chain construction for p,q>=2 remains open
relations:
- type: depends-on
  target: K2269
  note: "チェーンの到達集合（witness）がスペクトル値を与える枠組みとしての exchange graph と単位交換の定義。F(u) はÊプール外の multi 値としてÊモデルを拡張する"
- type: related
  target: K2276
  note: "K2276 が初観測した純レジッドでの multi 侵入 92@(13,26), 108@(15,30) の正体が F(2)=8m−12（m=13: 92, m=15: 108）と判明。観測から全称構成へ昇格"
- type: related
  target: K2274
  note: "K2274 の F_W2/F_W3 は m=2,3 分支の μ₈ 固有族。定理Wの F(u) は全 m≥6 で μ₉₊ に届く独立の無限族（非干渉系で μ₈ 以下に影響しない点も整合）"
- type: related
  target: K2267
  note: "F必要性マップ（m≤5 に F なし）は u≤m−4 制約と整合: F(2) は m≥6、F(3) は m≥7 で初めて存在"
- type: related
  target: K2270
  note: "補題Sの階段構造（slice ブロック順序）は F(u) の位置分析（K2278 侵入マップ）でも再利用される"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/scripts/fm_family_check.py
  description: "定理W検証器 V1..V7（チェーン5455・witness 25116・記号検証・数論・非干渉2916レジッド・F(p,q)）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/output/fm_family_check_output.txt
  description: "V1..V7 全出力（ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/README.md
  description: "定理Wの証明骨子・チェーン明示・系・補題N・F(p,q) の詳細"

## 主張

**定理W。** レジッド (d,k)（1 ≤ k ≤ 2d−1）、m = min(k, 2d−k) とし、u ≥ 2 かつ **u ≤ m−4** とする。このとき値 F(u) = 2m(u+2) − 4(u+1) は exchange spectrum に属し、次の明示的単位交換チェーン（各ステップ increment > 0・単調）で W = candidate(d, s0) から到達できる:

- 左分支（k ≤ d、H = A+k）: phase 1（i = 1..u）: (A−i+1, H−i)（inc = 2m）; phase 2: (A+1, H−u−1), (A, H−u−2)（inc = 2m−2u−2）。witness: {A−u, A−1} ∪ [A+2, A+2d] ∖ {H−u−2}。
- 右分支（k > d、j = 2d−k = m、H = A+k）: phase 1（i = 1..u）: (H+i, B+i−1)（inc = 2m）; phase 2: (H+u+1, B−1), (H+u+2, B)（inc = 2m−2u−2）。witness: {B+1, B+u} ∪ [A, B−2] ∖ {H+u+2}。

## 証明の骨子（紙・詳細はキット README）

チェーンの妥当性は帰納法: phase 1 のステップ i の後でブロックは [A−i], [A+1, H−i−1], [H−i+1, B]（左分支）であり、x = A−i+1 が下端・y = H−i が上端であることが各ステップで確認できる（x−1 は窓外または直前ステップで除去済み、y+1 は同様）。最終ステップ (A, H−u−2) には [A+2, H−u−2] ≠ ∅、すなわち k ≥ u+4 が必要で、これが u ≤ m−4 の由来。increment の合計は u·2m + 2(2m−2u−2) = 2m(u+2)−4(u+1)。witness での和保存・ノルム増分は A の項がキャンセルする直接計算。右分支は窓の右端版として独立に検証（左分支の鏡映ではない: ノルムは窓反射で不変でないため、右端チェーンは右端のブロック構造に対して直接構成した）。

## 機械検証

fm_family_check.py（キット）: V1 サンプル15、V2 box 5455 チェーン、V3 記号検証（Fraction 一次形式で phase 増分・合計・witness 恒等式が A-自由に成立）、V4 witness box 25116、V5 数論（m ≤ 500 + m ≥ 19/28 の除外再確認）、V6 非干渉 2916 レジッド、V7 F(p,q)。ALL PASS。

## エピステミック状態

- 定理W・非干渉系・補題N: **全称・紙証明+機械交叉**（box は有限だが主張の証明は紙）。
- F(p,q)（p,q ≥ 2）: set-level の和保存・増分閉形式は全称（直接計算）だが、**closure 到達可能性は4サンプルの機械検証のみ**（チェーン構成は未解決の open 問題）。
- F(u) の値が μ₉..μ₁₄ のどこに入るかは (m,d) に依存し、K2278 の侵入マップの対象。
