---
id: K3025
title: "**27 直線置換キャラクタの分解**: π(C)=cycle_type_27 の 1-サイクル数 (固定直線数) とすると **π = 1 + χ₆ + χ₂₀** (multiplicity-free)。⟨π,1⟩=1, ⟨π,π⟩=3, ⟨π,χ₆⟩=1, ⟨π,χ₂₀⟩=1, ⟨χ₆,χ₂₀⟩=0; **χ₂₀ := π − t = π − 1 − χ₆ は ⟨χ₂₀,χ₂₀⟩=1・degree 20 の既約キャラクタ** (1+6+20=27)。χ₂₀ の値域 {−2,−1,0,1,2,4,5,10,20}。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "27-line permutation character decomposition pi = 1 + chi_6 + chi_20 (multiplicity-free)"
- "chi_20 = (# fixed lines) - t is an irreducible character of degree 20"
- "<pi,pi>=3, <pi,1>=1, <pi,chi_6>=1, <pi,chi_20>=1, <chi_6,chi_20>=0, <chi_20,chi_20>=1"
relations:
- type: extends
  target: K3022
  note: "χ₆ = t−1 (反射表現) を使い、27 直線置換表現を 1+χ₆+χ₂₀ に分解"
- type: extends
  target: K3024
  note: "χ₆ と χ₂₀ は直交 (⟨χ₆,χ₂₀⟩=0); χ₂₀ は新たな既約 20 次キャラクタ"
- type: related
  target: K3015
  note: "固定直線数 (1-サイクル数) は K3015 の直線数 formula の部品"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/line_perm_character_check.py
  role: solver
  note: "field_spectrum の cycle_type_27 と trace から π, χ₆, χ₂₀ を定義し、内積・ノルム・次数を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/line_perm_character_check.json
  role: data
  note: "inner_products (pi_1 1, pi_pi 3, pi_chi6 1, pi_chi20 1, chi6_chi20 0, chi20_chi20 1), chi20_values, chi20_value_set, checks 11 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/line_perm_character_check.log
  role: log
  note: "実行ログ: inner products, chi20 degree 20, value set, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "LINECHAR/* 2 ゲート"
---

## 設定

W(E6) は 27 直線の置換群として作用する。π(C) := cycle_type_27 の 1-サイクル数
= 固定直線数。χ₆ := t−1 (反射表現キャラクタ, K3022)。
χ₂₀ := π − t = π − 1 − χ₆ と定義。

## 結果 (line_perm_character_check.py)

- ⟨π,1⟩ = 1 (27 直線への作用は推移的), ⟨π,π⟩ = 3 (軌道は 1 つだが内部構造 3 成分)。
- ⟨π,χ₆⟩ = 1, **⟨π,χ₂₀⟩ = 1**, ⟨χ₆,χ₂₀⟩ = 0。
- **⟨χ₂₀,χ₂₀⟩ = 1** (ノルム 1 → 既約 or その負; χ₂₀(C1)=27−7=20>0 → 既約 20 次) → degree **20**。
- 1 + 6 + 20 = 27 (恒等元での次数)。
- **π = 1 + χ₆ + χ₂₀** (multiplicity-free; 3 成分の norm 3 と一致)。
- χ₂₀ の値域: {−2,−1,0,1,2,4,5,10,20}。
- checks 11 個 all True。

## 検証

- ゲート `LINECHAR/*` 2 個、テスト LinePermCharacterTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 置換キャラクタの分解は内積の計算のみ (W(E6) の既約キャラクタ表の全体は未構築)。
- χ₂₀ の他クラスでの意味 (幾何学的) は未解釈。


## 追記 (round 79, K3026): sixers_fixed = degree 72 置換キャラクタ

- f=sixers_fixed: f(1)=72, ⟨f,1⟩=1, ‖f‖²=5, ⟨f,χ₆⟩=⟨f,χ₂₀⟩=1, ⟨f,π⟩=3。
- ρ=f−π: degree 45, ⊥1,χ₆,χ₂₀, norm 2 → f = 1+χ₆+χ₂₀+ρ (ρ は degree 45 の 2 既約の和)。
