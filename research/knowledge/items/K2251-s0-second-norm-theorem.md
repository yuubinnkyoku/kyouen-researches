---
id: K2251
title: "第2ノルム定理の s₀ 一般化（全 d≥2・全 s₀∈ℤ・完全証明）: μ₂ − μ₁ = 4d（単一ブロックレジッド s₀≡d mod 2d）, 2d（k=d・s₀≡0 mod 2d・witness ちょうど2組）, 2(2d−1)（k∈{1, 2d−1}・シングルトンブロック側）, 2·min(k, 2d−k)（その他）で、witness は k=d 以外一意。証明 = 正準チェーン（非候補集合は端ブロック交換で ≥4 厳密減少しつつ一意候補 T へ到達）+ 最終ステップの特徴づけ（T への1ステップ手前はすべて pred(T) = 端交換 T∖{x,y}∪{x−1,y+1} に属し norm ≥ μ₁+pred_min）+ チェーン長 ≥2 では総減少量 ≥ pred_min+4。s₀=0 は K2245（gap 2d・鏡像対 A,B）に一致"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, stabilization-length]
aliases:
- second minimal norm for arbitrary s0 (all d, fully proved): mu2 - mu1 = 4d (single-block residue), 2d with exactly two witnesses (k=d, i.e. s0 = 0 mod 2d), 2(2d-1) (singleton-block side k in {1, 2d-1}), 2*min(k, 2d-k) otherwise (unique witness)
- proof: canonical chain (every non-candidate set admits end-block exchanges decreasing norm by >= 4 each, terminating at the unique candidate T); the last step into T comes exactly from pred(T) = end-swaps T∖{x,y}∪{x−1,y+1}; chains of length >= 2 reduce by >= pred_min + 4; hence mu2 = mu1 + pred_min and pred_min is computed from the block structure of T
- K2245 calibration: at s0=0 the two witnesses are exactly K2245's mirror pair A, B (verified element-wise for d=3)
- machine verification M1-M4 ALL PASS: exhaustive per-residue for d=3..7 (35 residues), pred-structure at formula level d=2..12, shifted-s0 spot checks, K2245 calibration
relations:
- type: extends
  target: K2245
  note: "K2245 は s0=0 の第2ノルム（gap 2d・witness 2組）。本項は全 s₀ に拡張。s₀=0 で witness が K2245 の A/B と要素単位一致することを機械確認（M4）"
- type: related
  target: K2250
  note: "μ₁ = N_d(s0) と一意 witness T_d(s0)（K2250）がチェーン論法の基盤"
- type: related
  target: K2246
  note: "μ₃ 以降はレジッドによって pred 第2値でない場合がある（d=6 r=4 は μ₃=μ₁+16 だが pred 第2値 +20・2ステップ構造）ため K2246/K2249 型の一様公式の s₀ 拡張は自明でない（次回課題）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/m2_theorem.py
  role: verifier
  note: "M1: μ₂ 網羅確認 d=3..7 全レジッド・M2: pred 構造 d=2..12・M3: s₀=r±2d スポット・M4: K2245 較正。224 check ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/spectrum_s0.py
  role: verifier
  note: "S1–S4: レジッド別スペクトル列挙・準周期性・鏡映・pred 整合（d=3..6・μ_k データ付き）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/m2_theorem.log
  role: data
  note: "M1–M4 ALL PASS ログ"
---

## 定理

d ≥ 2, s₀ ∈ ℤ とし、μ₁ = N_d(s₀)（K2250・witness T は一意）、
k = (d − s₀) mod 2d とする。μ₂（μ₁ より大きい最小の norm）は:

| レジッド | μ₂ − μ₁ | witness 数 |
|---|---|---|
| s₀ ≡ d (mod 2d)（単一ブロック） | 4d | 1 |
| k = d（s₀ ≡ 0 (mod 2d)） | 2d | 2 |
| k ∈ {1, 2d−1} | 2(2d−1) | 1 |
| その他（2 ≤ k ≤ 2d−2, k ≠ d） | 2·min(k, 2d−k) | 1 |

s₀ = 0 の行は K2245 に一致（witness 2組は K2245 の鏡像対 A, B）。

## 証明

**Step 1（正準チェーン）**: 候補クラス（K2250）に属さない和 s₀ の 2d 相異集合 X は
端ブロック交換（最初のブロック top u・最後のブロック bottom v → u+1, v−1）で
norm が ≥ 4 厳密減少する。反復は有限回で停止し、停止点は和 s₀ の候補 =
一意の T。よって任意の非最小集合にチェーン X = X_ℓ → … → X_1 → T が存在。

**Step 2（最終ステップ）**: X_1 → T が端ブロック交換なら
T = X_1∖{u,v}∪{u+1,v−1} で、u+1 は T のブロック bottom x・v−1 はブロック top y
（u, v ∉ T から）であり、X_1 = T∖{x,y}∪{x−1,y+1}（x≠y・x−1≠y+1）。
逆にそのような組から作られる集合はすべて正当（和保存・2d 相異）で
norm = μ₁ + 2(y−x+1)。これを pred(T) と書く。

**Step 3（チェーン論法）**: チェーン長 1 の集合は pred(T) で norm ≥ μ₁+pred_min。
長さ ≥2 は最終ステップ減少量 ≥ pred_min・他ステップ各 ≥4 なので
norm ≥ μ₁ + pred_min + 4。よって μ₂ = μ₁ + pred_min（pred(T) ≠ ∅ が達成）。

**Step 4（pred_min の決定）**: 単一ブロックは組 (m+1, m+2d) のみで 4d。
2ブロック（第1ブロックサイズ k）は (m+1, m+k): 2k（k≥2 のみ）、
(m+k+2, m+2d+1): 2(2d−k)（2d−k≥2 のみ）、(m+1, m+2d+1): 4d+2（常に）、
(m+k+2, m+k): 衝突で不成立。k=1, 2d−1 は 2(2d−1)、
2 ≤ k ≤ 2d−2 は 2·min(k, 2d−k)（k=d のとき両端ブロック交換が同点で
witness ちょうど2組）。∎

## 機械検証（ALL PASS・224 check）

- **M1**（d=3..7・全 35 レジッド・網羅列挙）: μ₂・witness 数・witness の
  pred 一致がすべて公式どおり。
- **M2**（d=2..12・全レジッド・公式レベル）: pred スペクトル最小値と個数。
- **M3**（s₀ = r ± 2d・12 組・網羅）: 準周期性の下での μ₂ 公式。
- **M4**: s₀=0 で gap 2d・2組（K2245）・d=3 の witness が K2245 の
  A={−4,−2,0,1,2,3}, B={−3,−2,−1,0,2,4} と要素単位一致。

## 限界

- 定理は全称（紙証明+機械検証）。M1 の網羅列挙は d ≤ 7（証明は全 d）。
- μ₃ 以降の s₀ 一般構造は本項の対象外（K2246/K2249 の s₀ 拡張は
  2ステップ構造が現れるため自明でない）。
- 11×11 空盤には無関係。verdicts 不消費。
