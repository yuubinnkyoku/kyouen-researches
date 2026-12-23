---
id: K3026
title: "**sixers_fixed は degree 72 の推移置換キャラクタ**: f(C)=sixers_fixed (C1 で 72, 非負整数) は ⟨f,1⟩=1 (transitive), **‖f‖²=5** (既約 5 成分)。⟨f,χ₆⟩=1, ⟨f,χ₂₀⟩=1, ⟨f,π⟩=3, ⟨f,t⟩=2。ρ:=f−π は **ρ(1)=45, ρ ⊥ 1,χ₆,χ₂₀, ‖ρ‖²=2** → **f = 1 + χ₆ + χ₂₀ + ρ** (ρ は degree 45 の 2 つの相異なる既約の和, 同定は未)。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "sixers_fixed is a transitive permutation character of degree 72 with norm 5"
- "f = 1 + chi_6 + chi_20 + rho, rho degree 45, norm 2"
- "<f,1>=1, <f,f>=5, <f,chi_6>=<f,chi_20>=1, <f,pi>=3"
relations:
- type: extends
  target: K3025
  note: "π=1+χ₆+χ₂₀ (K3025) を使い sixers_fixed を分解: f=1+χ₆+χ₂₀+ρ"
- type: extends
  target: K3022
  note: "χ₆=t−1 (反射表現) との内積 1"
- type: related
  target: K3016
  note: "sixers_fixed は K3016 のクラス関数リストの 1 つ; ここで置換キャラクタとしての性質を検証"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/sixers_perm_character_check.py
  role: solver
  note: "sixers_fixed f の内積 (⟨f,1⟩,‖f‖²,⟨f,χ₆⟩,⟨f,χ₂₀⟩,⟨f,π⟩,⟨f,t⟩), ρ=f−π の次数・ノルム・直交性を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/sixers_perm_character_check.json
  role: data
  note: "inner_products (f_1 1, f_f 5, f_chi6 1, f_chi20 1, f_pi 3, f_t 2, rho_rho 2, rho_1 0), f_values, rho_values, rho_degree 45, checks 11 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/sixers_perm_character_check.log
  role: log
  note: "実行ログ: inner products, rho degree 45, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SIXERCHAR/* 2 ゲート"
---

## 設定

sixers_fixed (field_spectrum) は C1 で 72、非負整数値をとるクラス関数。
「sixers」(6 本の互いに skew な直線の集合; 72 個) への W(E6) の作用の固定点数と解釈できる
(置換キャラクタ)。π, χ₆, χ₂₀ は K3025/K3022 のもの。

## 結果 (sixers_perm_character_check.py)

- f(C1)=72, 非負整数; **⟨f,1⟩=1** (推移的) → 72 元集合への推移作用。
- **‖f‖²=5** (5 既約成分).
- ⟨f,χ₆⟩=1, ⟨f,χ₂₀⟩=1, ⟨f,π⟩=3 (=1+1+1 ✓), ⟨f,t⟩=2.
- ρ := f − π: ρ(1) = 72−27 = **45**; ρ ⊥ 1, χ₆, χ₂₀; **‖ρ‖² = 2**。
  → ρ は degree 45 の 2 つの相異なる既約キャラクタの和 (ノルム 2, 重複なし)。
- よって **f = 1 + χ₆ + χ₂₀ + ρ** (5 成分: 1,6,20,+2)。
- ρ の値: [45,5,−3,−3,1,3,−3,−1,6,0,0,0,0,0,0,15,−1,−1,−1,−1,3,0,2,−1,0]。
- checks 11 個 all True。

## 検証

- ゲート `SIXERCHAR/*` 2 個、テスト SixersPermCharacterTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- ρ の 2 既約成分の同定は未 (W(E6) の完全な既約キャラクタ表を持たないため)。
- 「sixers = 72 個の skew 6 線集合」という幾何学的解釈は既知の用語に依拠 (本計算は f の
  置換キャラクタ性の検証)。


## 追記 (round 82, K3028): 既知クラス関数の内積表

- 9 関数 {1,t,χ₆,π,χ₂₀,f,χ₂,χ₃,χ₄} の 9×9 Gram 行列 (全整数): 行 f=[1,2,1,3,1,5,2,2,3],
  行 χ₂₀=[0,0,0,1,1,1,1,1,1]。


## 追記 (round 85, K3031): sixers_fixed の完全分解

- **f = 1 + χ₆ + χ₁₅' + χ₂₀ + χ₃₀** (1+6+15+20+30=72)。ρ=χ₁₅'+χ₃₀ (χ₁₅'=−abcd[0], χ₃₀=f−π+abcd[0])。
  → K3026 の ρ の 2 既約が同定された (χ₁₅' degree 15, χ₃₀ degree 30)。
