---
id: K2255
title: "唯一アトラクター定理（全 d≥2・全 s₀∈ℤ・完全証明）: W₁ は和 s₀ の 2d 点集合の中で唯一の局所最小（ノルム減少交換を持たない集合）。補題1（分類）: 減少交換なし ⟺ 単一ブロック or（2ブロックかつ唯一のギャップがちょうど1）〔減少交換は (top u, bottom v) ペアで v−u≥3 のときちょうど存在・v−u=2 は衝突 u+1=v−1 で不成立・b≥3 なら (u₁,v₃) が常に成立〕。補題2（和固定性）: 和 s₀ の単一ブロック集合は高々1つ（k=0 のみ・W₁）・2ブロックgap-1 集合は i≡k (mod 2d) のときちょうど1つ（=W₁）。帰結1: W₁ 以外の任意の集合は減少量 ≥4（偶数）のノルム減少交換を持ち、チェーンは必ず W₁ で終端（交換グラフの W₁ の盆地面 = 全集合）。帰結2（μ₃ 包含）: μ₃ witness はすべて P1 ∪ pred(P1) に属する〔着地ノルム ∈ {μ₁, μ₂}（K2251 ギャップ定理）・着地先が W₁ なら X∈P1・μ₂ witness は K2251 により P1 内〕"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, exchange-graph]
aliases:
- unique attractor theorem: W1 is the unique local minimum of the sum-preserving exchange graph on 2d-point sets with sum s0 (all d, all s0, fully proved)
- lemma 1 (classification): no decreasing exchange iff single block or (2 blocks with the unique gap exactly 1); a decreasing exchange exists iff some top u and bottom v satisfy v - u >= 3 (v - u = 2 collides u+1 = v-1); for b >= 3 blocks the pair (u1, v3) always works
- lemma 2 (sum fixity): single-block sets with sum s0: at most one (exists iff k=0, equals W1); 2-block gap-1 sets [A, A+2d] minus {A+i}: A integer iff i = k mod 2d, hence exactly one, equal to W1
- corollary 1: every set other than W1 admits a norm-decreasing exchange (decrease >= 4, even); all chains terminate at W1 (basin of W1 = everything)
- corollary 2 (mu3 containment): every mu3 witness lies in P1 (K2254) union pred(P1); proof: inward landing norm lies in {mu1, mu2} by K2251's gap theorem and mu3 being the third spectrum value
- note: P1 members are NOT local minima (they reduce back to W1 by construction); the only local minimum is W1 itself
- machine verification: V6' 424 sets (d=3..5, all residues, window mu1+40): classification + all 24 local minima equal W1, ALL PASS; V7' mu3 witnesses in P1 union pred(P1) (d=2..8), ALL PASS
relations:
- type: extends
  target: K2250
  note: "W₁ の一意性（大域最小）が前提。本定理はそれを局所最小レベルに強化"
- type: extends
  target: K2251
  note: "μ₂ ギャップ定理が μ₃ 包含の証明に必須"
- type: related
  target: K2256
  note: "μ₃ 包含系が K2256 の決定問題を有限計算に帰着させる基盤"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu3_final_check.py
  role: verifier
  note: "V6′: 局所最小分類 + W₁ 唯一性（424 集合・24 局所最小すべて W₁）・V7′: μ₃ witness ∈ P1 ∪ pred(P1)、ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu3_final_check.log
  role: output
  note: "V1′–V7′ ALL PASS ログ"
