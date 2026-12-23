---
id: K3030
title: "**χ₂ の virtual 分解**: χ₂ = 1 + χ₂₀ − ψ₁₅。ここで **ψ₁₅ := 1 + χ₂₀ − χ₂ は degree 15 の既約キャラクタ** (norm 1, 整数値, ψ₁₅(1)=15>0 → 既約; 値 [15,−1,−1,3,−1,3,−1,−1,0,2,6,2,0,0,0,5,−3,1,1,−1,−1,2,0,1,0])。既知 9 関数の span で norm 1 の整数結合を探索 → 既約は 1, χ₆, χ₂₀, ψ₁₅ の **4 種のみ** (重複表現を除く)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "chi_2 = 1 + chi_20 - psi_15, where psi_15 is an irreducible character of degree 15"
- "new irreducible character psi_15 = 1 + chi_20 - chi_2 (values 15,-1,-1,3,...)"
- "norm-1 search in span of 9 known class functions finds only degrees 1,6,15,20"
relations:
- type: extends
  target: K3029
  note: "χ₂ は virtual (K3029) → 実際の分解 χ₂ = 1 + χ₂₀ − ψ₁₅ を与える"
- type: extends
  target: K3028
  note: "9×9 内積表の ⟨χ₂,1⟩=1, ⟨χ₂,χ₂₀⟩=1 を使って ψ₁₅ を構成"
- type: related
  target: K3022
  note: "既知の既約: 1, χ₆ (K3022), χ₂₀ (K3025), 新規 ψ₁₅ (本項目)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/chi2_virtual_decomposition.py
  role: solver
  note: "ψ₁₅=1+χ₂₀−χ₂ の norm/degree/整数値と χ₂ 再構成を検査; 9 関数の span で norm-1 整数結合 (≤4 項, ±1,±2) を全探索"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/chi2_virtual_decomposition.json
  role: data
  note: "psi15_values, psi15_degree 15, norm1_search (degrees [1,6,15,20], n_distinct_functions 4, by_degree), checks 5 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/chi2_virtual_decomposition.log
  role: log
  note: "実行ログ: psi15 values, degree 15, norm 1, norm1 search degrees, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CHI2DEC/* 2 ゲート"
---

## 結果 (chi2_virtual_decomposition.py)

K3029: χ₂(g)=χ_refl(g²) は virtual。その実際の分解:

- **ψ₁₅ := 1 + χ₂₀ − χ₂** とおく。
  - ψ₁₅(1) = 1 + 20 − 6 = **15**。
  - ‖ψ₁₅‖² = **1**、値は整数。
  - 既約キャラクタは正規直交基底なので、norm 1・degree 15>0 → **ψ₁₅ は degree 15 の既約キャラクタ**。
- よって **χ₂ = 1 + χ₂₀ − ψ₁₅** (符号付き重複度: +1, +1, −1)。
- ψ₁₅ の値 (25 クラス): [15,−1,−1,3,−1,3,−1,−1,0,2,6,2,0,0,0,5,−3,1,1,−1,−1,2,0,1,0]。

**norm 1 の整数結合の探索** (9 関数 {1,t,χ₆,π,χ₂₀,f,χ₂,χ₃,χ₄} の span;
≤4 非零項, 係数 ±1,±2): norm 1・正次数の関数として現れるのは
**1, χ₆, χ₂₀, ψ₁₅ の 4 種のみ** (重複表現を除く)。degree は [1,6,15,20]。
例: ψ₁₅ = {1:1, χ₂₀:1, χ₂:−1}; χ₆ = {χ₆:1}; χ₂₀ = {χ₂₀:1}; 1 = {1:1}。

## 検証

- ゲート `CHI2DEC/*` 2 個、テスト Chi2VirtualDecompositionTests 2 個; checks 5 個 all True。
- lead 計算 (subagent なし)。

## 限界

- 探索は ≤4 項・係数 ±1,±2 の範囲。より長い combos での新既約は未探索。
- ψ₁₅ の幾何学的意味は未解釈; W(E6) の完全キャラクタ表は未構築。


## 追記 (round 85, K3034): 新しい既約 (abcd 係数)

- a=abcd[0]: −a=χ₁₅' (degree 15 既約; ψ₁₅ とは別), b=abcd[1]: χ₈₁ (degree 81), χ₃₀=f−π+a (degree 30)。
- 13 関数 span の norm-1 探索で既約 7 個 (degrees 1,6,15,15,20,30,81)。
