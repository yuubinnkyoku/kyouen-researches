---
id: K2762
title: "命題 第三次数交差定数 δ の閉形式 [PROVED級導出・60桁]: x*(j) = α*j+c₀−γ/j+d₂/j²+O(j⁻³) の三次補正定数が **δ = (K(c₀)−H′(c₀)γ)/G′(c₀) = −1.2862120714677410069545066397167123518198587146139121…** に確定（K2761 次課題1を解決）。導出: T_lo(j, αj+c) = F+G(c)/j+H(c)/j²+K(c)/j³+O(j⁻⁴) の三次展開（c コンパクト上一様・全剰余は明示的 Taylor）。K(c) = (√2/2)(r₃−r₁r₂−r₁³/6)+2(sA·b₃+a₁·b₂+a₂·b₁+a₃·sB)（r₃ = 2τb²・p₃ = τ(b³+2b²)・q₃ = τ(b³+b²/2)・a₃ = cA·p₃−sA·p₁p₂−cA·p₁³/6・b₃ = cB·q₃−sB·q₁q₂−cB·q₁³/6）。交点方程式の j⁻³ 係数比較で G′d₂+H′(c₀)d₁+K(c₀) = 0・d₂ = (H′(c₀)γ−K(c₀))/G′ = −δ。交叉検証 4件 ALL PASS: (1) K(c) の poly 演算と閉形式の 2 経路一致（b₀±1 で ≤6e-62）(2) 残差 R4·j⁴ が O(1) 安定（j=10⁴/10⁵・c=c₀±2）(3) 60桁 Newton 交点の (γ_j−γ)·j が 6 点（52404…10⁹）で δ に 1/j 収束（K2761 の 5 点観測 −1.286 と一致）(4) 決定性 2 回 byte 一致。副産物: γ_j = γ+δ/j+e4/j²+O(j⁻³) の**四次定数 e4 ≈ +1.9358** [COMPUTED・6点安定]。"
kind: proposition
status: computed
aliases:
- delta3-closed
- third-order-constant
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2761
  note: 次課題1（δ ≈ −1.286 の閉形式化・三次展開 K(c)）を解決。γ_j = γ+δ/j+e4/j² まで確定し、次課題2（窓定数）は K2763 が解決
- type: related
  target: K2759
  note: 発火バンドの端点に d₂/j² 三次補正（edge = γ−ρ−d₂/j）が入り、band 理論の精密化に直結（K2763 で使用）
- type: related
  target: K2756
  note: 一次定数系（t*・α*・c₀）の漸近級数が三次まで揃った（F=1・G(c₀)=0・γ・δ）
artifacts:
- path: research/experiments/delta3-0630z-20261221/README.md
  role: writeup
  note: 主結果・交叉検証4件・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/delta3-0630z-20261221/PROOF.md
  role: proof
  note: §0設定・§1三次展開（r₃/p₃/q₃/a₃/b₃ の明示式）・§2交点方程式の係数比較・§3数値検証・§4エピステミック状態・§5次課題
- path: research/experiments/delta3-0630z-20261221/delta3.py
  role: verification-script
  note: 60 桁 Decimal による導出・検証スクリプト（2 経路一致・残差・Newton 交点・決定的）
- path: research/experiments/delta3-0630z-20261221/outputs/delta3-run1.txt
  role: verification-output
  note: 全出力 run1（md5 104bfe1f6342671d4b87a0bcd52f12df）
- path: research/experiments/delta3-0630z-20261221/outputs/delta3-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2761（gamma-closed 0520z）で COMPUTED 5 点だった第三次数交差定数
δ ≈ −1.286 の閉形式を導出した。T_lo(j, αj+c) の三次漸近展開
F+G(c)/j+H(c)/j²+K(c)/j³+O(j⁻⁴) を多項式係数演算で厳密構築し、
交点方程式 T_lo(j, x*) = 1 の j⁻³ 係数比較で δ = (K(c₀)−H′(c₀)γ)/G′(c₀)
を得る。60 桁 Newton 交点が 6 点で 1/j 収束して閉形式と一致し、
K2761 の観測値 −1.286 が確定値 −1.28621207146774… だったことがわかる。

## 主結果

    δ = (K(c₀) − H′(c₀)γ)/G′(c₀) = −1.2862120714677410069545066397167123518198587146139121…
    x*(j) = α*j + c₀ − γ/j + d₂/j² + O(j⁻³),   d₂ = −δ = +1.28621207146774100…
    γ_j = −j(x*−α*j−c₀) = γ + δ/j + e4/j² + O(j⁻³),   e4 ≈ +1.9358 [COMPUTED]

- K(c₀) = 0.19889009050856194337843304919573134678075715967521821
- H′(c₀) = −H_b(b₀)/α* = 0.10980022525777598164920614144038803442453603376909453
- H_b(b₀) = −0.4813406846418928102221636486401176341244656313783652

## エピステミック状態

- 三次展開と δ 閉形式: PROVED級導出（明示的剰余付き Taylor・手証明可能な
  初等評価・60 桁決定的計算・2 経路一致・2 回実行 byte 一致）。
- x* の O(j⁻³) 剰余の定数は非明示。
- e4 ≈ +1.9358: COMPUTED（6 点・閉形式化は次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 追補（2026-12-21 0715z・別セッション）: 四次定数 e4 の閉形式（K2764）

次課題1が別セッションで解決された（kit:
research/experiments/e4fourth-0715z-20261221/）。

- **次課題1クローズ** [PROVED級導出+60桁検証]:
  **e4 = (−H′(c₀)δ + H″(c₀)γ²/2 − K′(c₀)γ + L(c₀))/G′(c₀)
  = +1.93575851883326132875862449792428372748912616553936551…**。
  四次展開 T_lo = F+G/j+H/j²+K/j³+L(c)/j⁴+O(j⁻⁵) の j⁻⁴ 係数比較
  G′d₃+H′d₂+H″d₁²/2+K′d₁+L₀ = 0（j⁻⁴ で H″d₁²/2・K′d₁ の非線形項が
  初出・H″(c₀) = H_bb(b₀)/α²・K′(c₀) = −K_b(b₀)/α）。本項目の
  e4 ≈ +1.9358 観測が確定値と一致。γ_j = γ+δ/j+e4/j²+O(j⁻³)。
- 副産物: **五次定数 e5 ≈ −3.1301** [COMPUTED・6点安定+独立4点残差整合]。
- 10⁸ 候補スキャン（εj < 3.0・DD 漸化式・2.6秒）で新ドメイン 4 候補が
  すべて非発火・発火センサス {375, 5013, 52404, 2781506} 不変
  （K2759 追補・候補ルート）。技術lesson: DD 定数分割の
  Decimal(repr(hi)) bug（float→Decimal 正確変換で修正・詳細 K2764）。

## 次課題

1. ~~四次定数 e4 の閉形式（四次展開 L(c)）~~ → **クローズ**:
   K2764（e4fourth 0715z）。e4 = (−H′(c₀)δ+H″(c₀)γ²/2−K′(c₀)γ+L(c₀))/G′(c₀)
   = +1.93575851883326132875862449792428372748912616553936551…
   （五次定数 e5 ≈ −3.1301 [COMPUTED]・閉形式化は K2764 次課題）。
2. band 端点への d₂/j² 補正の組み込み（K2763 で edge_hi = γ−d₂/j として使用済み・剛性不等式の明示定数化へ）。
3. 一般次数の漸近級数係数の漸化式。
