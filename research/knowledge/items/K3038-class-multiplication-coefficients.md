---
id: K3038
title: "**完全キャラクタ表からクラス構造定数**: N_{ij}^k = |C_i||C_j|/|W| · Σ_ρ χ_ρ(C_i)χ_ρ(C_j)χ_ρ(C_k)/χ_ρ(1) を全 25³ = **15625 組**で計算 → **全て非負整数**。Σ_k |C_k|N_{ij}^k = |C_i||C_j| (全 i,j)、N_{ij}^k=N_{ji}^k、N_{ii}^{C1}=|C_i|、N_{C16,C16}^{C1}=36=|C16| を確認。全表 (flat 15625) 保存。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "class multiplication coefficients of W(E6) from the reconstructed character table: all 15625 nonnegative integers"
- "N_{ij}^k = |C_i||C_j|/|W| sum chi(C_i)chi(C_j)chi(C_k)/chi(1); sum rule holds"
- "N_{C16,C16}^{C1} = 36 = class size of reflections"
relations:
- type: extends
  target: K3036
  note: "完全キャラクタ表 (K3036) からクラス代数の構造定数を計算"
- type: extends
  target: K3037
  note: "直交性・FS=1 の検証済みの表を使用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_multiplication_coefficients.py
  role: solver
  note: "25×25×25 の構造定数を Fraction で計算; 整数性・非負性・和規則・対称性・単位元規則を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_multiplication_coefficients.json
  role: data
  note: "labels 25, N_flat_ijk (15625 ints), selected {N_C16_C16_C1 36, size 36}, checks 5 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_multiplication_coefficients.log
  role: log
  note: "実行ログ: frac 0 neg 0 sumrule True sym True inv True refl 36; checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CLSMULT/* 2 ゲート"
---

## 設定

N_{ij}^k := |C_i||C_j|/|W| · Σ_ρ χ_ρ(C_i)χ_ρ(C_j)χ_ρ(C_k)/χ_ρ(1)
(全て実キャラクタなので χ(C_k^{-1}) = χ(C_k))。
N_{ij}^k = 固定した z ∈ C_k に対する (x,y) ∈ C_i×C_j, xy=z の個数。

## 結果 (class_multiplication_coefficients.py)

- **全 25³ = 15625 個が非負整数** (分母 0 件, 負 0 件)。
- **和規則**: Σ_k |C_k| N_{ij}^k = |C_i||C_j| (全 (i,j))。
- **対称性**: N_{ij}^k = N_{ji}^k。
- **単位元規則**: N_{ii}^{C1} = |C_i| (全 i) — z=1 なら y=x^{-1}。
- 例: **N_{C16,C16}^{C1} = 36 = |C16|** (反射の積が 1 になる対)。
- 最大値 6480。全 flat 表を保存 (86 KB)。
- checks 5 個 all True。

## 検証

- ゲート `CLSMULT/*` 2 個、テスト ClassMultiplicationCoefficientsTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- クラス代数の構造定数の計算であり、群の具体的な積との照合は一部 (単位元・反射) のみ。
- 結合則 (N の 3 重積) の検証は未。
