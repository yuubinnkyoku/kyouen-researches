---
id: K2761
title: "命題 二次交差定数 γ の閉形式 [PROVED級導出・60桁]: x*(j) = α*j + c₀ − γ/j + O(j⁻²) の二次補正定数 γ が閉形式 **γ = H(c₀)/G′(c₀) = −α*H(b₀)/(2τS) = 0.9399008873754018863276660999749214370305777480632493…** に確定（K2759 次課題2を解決）。導出: T_lo(j, αj+c) = F+G(c)/j+H(c)/j²+O(j⁻³)（c コンパクト上一様・明示的 Taylor 剰余）。F = √2/2+2sinA sinB = √2−cos(π/4+2τ) で F = 1 ⟺ τ = t*（K2756 追補2 の一次定数系と整合）。G(c) = 2τ[S(b+5/4)+√2/8]（S = sin(π/4+2t*) = √(2√2−2)・b = (3−4c)/(4α)・一次）で G(c₀) = 0 ⟺ **b₀ = −(10S+√2)/(8S)**・c₀ = 3/4−αb₀ = α+3/4+αsinA cosB/(2S)（K2756 追補2 の c₀ と 2.7e-58 一致）。交点方程式 T_lo(j,x*) = 1 を δ = c−c₀ で解いて γ = H(c₀)/G′(c₀)（G′ = −2τS/α）。交叉検証 4件全部 PASS: (1) c₀ 2形式一致（60桁・G(c₀) = 3.4e-59）(2) 展開残差 R·j³ が j = 10⁴/10⁵・c = c₀±2 で O(1) 安定（G・H 係数の検証）(3) 60桁 Newton 交点の γ_j = −j(x*−αj−c₀) が閉形式に 1/j 収束（j = 52404…10⁹ の5点で γ_j−γ = −1.286/j 一定・**第三次数定数 δ ≈ −1.286** [COMPUTED]）(4) K2759 §4 の9点 float 測定の「非収束」は float 桁落ちノイズと判明（60桁値は完全収束・K2759 の観察 γ ≈ 0.9399 は正しかった）。"
kind: proposition
status: computed
aliases:
- gamma-closed
- second-order-constant
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2759
  note: 次課題2（γ = 0.9399 の閉形式・二次展開 H(c₀)/G′(c₀)）を解決。§4 の経験定数 γ ≈ 0.9399 が閉形式で確定し、9点 float 測定の非収束は桁落ちノイズと判明
- type: extends
  target: K2756
  note: 追補2 の一次定数系（t*・α*・c₀）が F = 1 条件として再導出され、c₀ 閉形式と 60 桁一致。二次定数 γ と第三次数 δ ≈ −1.286 を追加
- type: related
  target: K2760
  note: 同一セッション（0520z）の tail 厳密値確定と対をなす漸近構造の成果。γ は発火バンド（K2759 §4）の中心定数で、tail 被覆の reqC/reqS の漸近挙動とも整合
artifacts:
- path: research/experiments/gamma-closed-0520z-20261221/README.md
  role: writeup
  note: 主結果・導出骨子・交叉検証4件・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/gamma-closed-0520z-20261221/PROOF.md
  role: proof
  note: §0設定（ju = τ(1+b/j+…)）・§1 T_lo 二次展開（F・G・H の明示式）・§2 F = 1 と t*・§3 c₀ 閉形式・§4 γ 閉形式・§5 交叉検証・§6エピステミック状態・§7次課題
- path: research/experiments/gamma-closed-0520z-20261221/gamma.py
  role: verification-script
  note: 60 桁 Decimal による導出・検証スクリプト（c₀ 2形式・残差・Newton 交点・float 対比・決定的・2回実行 byte 一致）
- path: research/experiments/gamma-closed-0520z-20261221/outputs/gamma-run1.txt
  role: verification-output
  note: 全交叉検証出力 run1（md5 b551ee27）
- path: research/experiments/gamma-closed-0520z-20261221/outputs/gamma-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2759 §4 で発火バンド理論の中心定数として測定された二次補正定数
γ ≈ 0.9399（x*(j) = α*j+c₀−γ/j+o(1/j)）の閉形式を導出した。
T_lo(j, αj+c) の c コンパクト上一様な二次漸近展開
F+G(c)/j+H(c)/j²+O(j⁻³) を明示的に計算し、F = 1 が K2756 追補2 の
t* を再生し、G(c₀) = 0 が c₀ を再生し、残る H(c₀)/G′(c₀) が γ である
という構成。一次定数系が K2756 と完全に整合することと、60 桁 Newton
交点が 1/j で閉形式に収束することが独立の検証になる。

## 主結果

    γ = H(c₀)/G′(c₀) = −α*H(b₀)/(2τS)
      = 0.9399008873754018863276660999749214370305777480632493…

- τ = t* = 0.17915978850248609…・α* = 4.38378594863405866…
- S = sin(π/4+2t*) = √(2√2−2) = 0.91017972112445468…
- b₀ = −(10S+√2)/(8S)・c₀ = 3/4−αb₀ = 7.08115900013084562103…
- G(c) = 2τ[S(b+5/4)+√2/8]（一次・G′ = −2τS/α）
- H(c) = (√2/2)(r₂−r₁²/2) + 2[sinA(cosB q₂−sinB q₁²/2)+(cosA p₁)(cosB q₁)
  +(cosA p₂−sinA p₁²/2)sinB]（A = π/4+τ・B = τ・p₁ = τ(b+2)・
  q₁ = τ(b+1/2)・p₂ = τ(b²+2b)・q₂ = τ(b²+b/2)・r₁ = 2τ・r₂ = 2τb）

第三次数: γ_j = γ+δ/j+O(j⁻²) の **δ ≈ −1.286** [COMPUTED・5点]。

## 意味

- K2759 の発火バンド（発火 ⟺ frac(α*j+c₀)·j ∈ (γ−w, γ)）の中心定数 γ が
  閉形式で確定し、バンド理論が「経験定数」から「閉形式定数 + 残る窓定数
  w_c・w_s の命題化」という形に前進した（K2759 次課題4 への素材）。
- K2756 追補2 の一次定数系が、独立の経路（T_lo の二次展開の F = 1 条件）
  から再導出された（c₀ は 2.7e-58 一致）。
- float 測定の限界（K2759 §4 の γ_j が 0.936〜0.940 に散らばる「非収束」）
  は桁落ちノイズであり、60 桁 Newton 交点は完全収束する。

## エピステミック状態

- 展開と γ 閉形式: PROVED級導出（明示的剰余付き Taylor・手証明可能な
  初等評価・60桁決定的計算・2 回実行 byte 一致）。
- x*(j) = α*j+c₀−γ/j+O(j⁻²) の O 定数は非明示。
- δ ≈ −1.286: COMPUTED（5 点・閉形式化は次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. 第三次数定数 δ の閉形式（三次展開 K(c)）。
2. 発火バンドの窓定数 w_c・w_s の閉形式化（K2759 次課題4・本展開で
   表現可能）。
3. γ を用いた対数則の有限 j 補正（K2759 次課題3 のスキャン 10⁸ 予測精密化）。
