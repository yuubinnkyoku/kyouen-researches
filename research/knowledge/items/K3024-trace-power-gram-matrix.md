---
id: K3024
title: "**χ_k(g)=χ_refl(g^k) (k=1..4) の Gram 行列**: ⟨χ_i,χ_j⟩ = [[1,0,0,1],[0,3,1,2],[0,1,4,0],[1,2,0,8]]、⟨χ_i,1⟩ = [0,1,0,1] — 全て整数。⟨χ₂,1⟩=1 は χ の Frobenius–Schur indicator (K3023)、**⟨χ₁,χ₄⟩=1** は 4 乗相関、⟨χ₂,χ₃⟩=1 など非自明な相関が現れる。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Gram matrix of chi_k(g)=chi_refl(g^k) for k=1..4: [[1,0,0,1],[0,3,1,2],[0,1,4,0],[1,2,0,8]]"
- "inner products <chi_i,1> = [0,1,0,1]; <chi_1,chi_4>=1; <chi_2,chi_3>=1"
relations:
- type: extends
  target: K3023
  note: "χ_k のノルム (対角) と FS indicator (<χ_2,1>=1) を全 Gram 行列に拡張"
- type: extends
  target: K3022
  note: "χ = t−1 = 反射表現キャラクタ (K3022) を使用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/trace_power_gram.py
  role: solver
  note: "t_prefix と class size から 4×4 Gram 行列と <χ_i,1> を Fraction で計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_power_gram.json
  role: data
  note: "gram_chi_1_to_4 [[1,0,0,1],[0,3,1,2],[0,1,4,0],[1,2,0,8]], inner_chi_i_trivial [0,1,0,1], checks 3 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_power_gram.log
  role: log
  note: "実行ログ: gram, triv, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TRACEGRAM/* 2 ゲート"
---

## 設定

K3022: χ = t − 1 は W(E6) の反射表現キャラクタ (既約 6 次)。
K3023: χ_k(g) = χ(g^k) = t_prefix[k−1] − 1 (k=1..4)。

## 結果 (trace_power_gram.py)

Gram 行列 ⟨χ_i, χ_j⟩ = (1/|W|) Σ_C |C| χ_i(C) χ_j(C):

| | χ₁ | χ₂ | χ₃ | χ₄ |
|---|---|---|---|---|
| χ₁ | 1 | 0 | 0 | **1** |
| χ₂ | 0 | 3 | **1** | 2 |
| χ₃ | 0 | 1 | 4 | 0 |
| χ₄ | 1 | 2 | 0 | 8 |

⟨χ_i, 1⟩ = **[0, 1, 0, 1]**。

- 対角 = K3023 のノルム (1,3,4,8)。
- ⟨χ₂,1⟩ = 1 は χ の Frobenius–Schur indicator (K3023)。
- **⟨χ₁,χ₄⟩ = 1** (4 乗相関)、**⟨χ₂,χ₃⟩ = 1**、⟨χ₂,χ₄⟩ = 2 など非自明な相関。
- 全て整数 (checks all True)。

## 検証

- ゲート `TRACEGRAM/*` 2 個、テスト TracePowerGramTests 1 個。
- lead 計算 (subagent なし)。

## 限界

- k≤4 の情報のみ (t_prefix の範囲)。χ₂, χ₃, χ₄ の既約分解は未同定。


## 追記 (round 78, K3025): χ₂₀ (degree 20) は χ₆ と直交

- π=27 直線置換キャラクタ = 1 + χ₆ + χ₂₀; χ₂₀=π−t, norm 1, degree 20; ⟨χ₆,χ₂₀⟩=0。


## 追記 (round 82, K3028): 9 関数への拡張

- χ_k (k=2,3,4) と 1,t,χ₆,π,χ₂₀,f の 9×9 内積表: ⟨χ₂₀,χ_k⟩=1, ⟨f,χ₂⟩=2 等。


## 訂正 (round 83, K3029): Gram 行列はクラス関数の内積

- χ_k (k≥2) は virtual なので、Gram 行列の非対角・⟨χ_i,1⟩ は「既約の重複度」ではなく
  クラス関数の内積。χ₂ は実キャラクタではない (degree 6 と ⟨χ₂,χ₂₀⟩=1 が矛盾)。
