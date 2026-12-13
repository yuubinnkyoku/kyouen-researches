---
id: K2254
title: "P1 完全特徴づけ（全 d≥2・全 s₀∈ℤ・完全証明）: 最小 witness W₁ の1ステップ外向き祖先集合 pred(W₁) は k=(d−s₀) mod 2d で完全に明示される。k=0（単一ブロック）: 増分 {4d}・witness 1。k∈{1,2d−1}: {2(2d−1), 2(2d+1)}・witness 2。2≤k≤2d−2, k≠d: {2k, 2(2d−k), 2(2d+1)}・witness 3。k=d: {2d (×2), 2(2d+1)}・witness 3。証明 = W₁ のブロック構造（K2250）から有効交換は bottoms×tops の高々3ペア（(a,a+k−1) は k≥2 のみ・(a+k+1,a+k−1) は常に衝突 x−1=y+1 で無効・(a+k+1,a+2d) は k≤2d−2 のみ）で、増分は 2(y−x+1) の直接計算。系として K2251 の μ₂ 公式が構成的に再導出される"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum]
aliases:
- complete characterization of the one-step ancestor set P1 = pred(W1) of the unique minimal-norm witness, all d, all s0: norm increments {4d} (k=0), {2(2d-1), 2(2d+1)} (k in {1, 2d-1}), {2k, 2(2d-k), 2(2d+1)} (generic), {2d x2, 2(2d+1)} (k=d), with explicit unique witnesses
- proof: from K2250's block structure of W1, the valid exchanges are at most the 3 pairs (a, a+k-1) [valid iff k>=2], (a, a+2d) [always], (a+k+1, a+2d) [valid iff k<=2d-2]; the pair (a+k+1, a+k-1) always collides (x-1 = y+1 = a+k); increments computed directly as 2(y-x+1)
- corollary: K2251's mu2 formula re-derived constructively as min of P1 increments
- machine verification: 210 cases ALL PASS (d=2..8, all residues, s0 in {r, r+/-2d})
relations:
- type: extends
  target: K2250
  note: "W1 = W_d(s0) の一意性とブロック構造（単一ブロック or 2d+1 連続から内部1点除去）が前提"
- type: extends
  target: K2251
  note: "μ₂ 公式 = min(P1 増分) として構成的に再導出（K2251 のチェーン証明と独立に整合）"
- type: related
  target: K2256
  note: "P1₂（P1 の第2増分）が μ₃ 公式の一方の候補を与える"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/p1_theorem.py
  role: verifier
  note: "V1′: P1 公式の直接検証（210 ケース・d=2..8 全レジッド×3サンプル）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/p1_theorem.log
  role: output
  note: "V1′ ALL PASS ログ"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu3_final_check.py
  role: verifier
  note: "包括検証器（V1′–V7′）でも P1 公式を再検証"
