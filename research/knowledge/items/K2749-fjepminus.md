---
id: K2749
title: "定理 F_j ep− 生涯構造と死 [COMPUTED・恒等式は PROVED]: (1) **ep− θ_lo 恒等式** [PROVED・機械照合 1.44e-15] — u = π/(4k−3) として h_r(θ_lo) = cos(2ru)+sin(2ru)+cos((4j+5)u/2)−sin((4j+5)u/2)−cos(2u)−sin(2u)+sin(3u/2)−cos(3u/2)。**共有境界恒等式** [PROVED・4.44e-16]: ep− θ_hi 値 = ep+ θ_lo 値（同一評価点 π/(4k−4)・2窓は1点の両側）。(2) **ep− は ep+ と同じエピソード梯子を持つが linger member は r = j+2**（ep+ の r=j+1 の1つ上・走査 j=0..20・k≤300）で、**linger は有限=死ぬ**: h_{j+2}(θ_lo) ≈ u−(4j²+13j+8)u² より死の閉形式 **k_death(j) ~ π(4j²+13j+8)/4+3/4** [ASYMPTOTIC]・実測死 12/12 ±0.5（j=1..12: 20, 40, 66, 98, 137, 181, 232, 290, 353, 423, 500, 582・j=9..12 は予言→走査で的中）。死後は全家走査で条件付き member ゼロ（j=3: k=67..300・j=5: k=138..300・0 hits）— ep+ r=j+1 の永久性 (K2748 PROVED) と対照。(3) **transit の正体** [12/12 CONTIGUOUS]: ep+ s=2 エピソード終端+1 = ep− linger 開始（j=1..12: 10→11, 19→20, 32→33, 47→48, 66→67, 88→89, 113→114, 142→143, 173→174, 208→209, 245→246, 286→287）。root が共有境界 π/(4k−4) を ep+ 窓から ep− 窓へ横切る。K2748 追補④の k_off(j,2) と本 item の k_death は同一 member (r=j+2) の root の両窓端交叉 — s=2 member の生涯が「ep+ エピソード → transit → ep− linger → 死」と1本の root の窓横断として繋がる。(4) 未特徴化の観察: ep− エピソードには右腕 member（r ≈ k−c・c はゆっくり増大）が同時条件付きになることが多い。j=0 は異常（散発的 r=1 ヒット・別構造・open）。エピステミック状態: 恒等式は PROVED・死/transit/死後空は有限走査検証（12/12・全家スポットチェック）で普遍証明ではない・k_death は2次漸近。"
kind: theorem
status: computed
aliases: []
topics:
- cond-migration
- conditional-forms
- famdrift
- famladder
relations:
- type: extends
  target: K2748
  note: ep+ 生涯構造 (PROVED) の ep− 側対構造。共有境界 π/(4k−4) を介して s=2 member の生涯が1本に繋がる（ep+ エピソード → transit → ep− linger → 死）。ep+ の永久 linger (r=j+1) と ep− の有限 linger (r=j+2) の対照が ep+/ep− 非対称性の実例
- type: related
  target: K2743
  note: famdrift atlas の ep− 行の閉形式化。atlas の「lifetime」観測のうち ep− 側の生涯が k_death の閉形式で予言される
- type: related
  target: K2747
  note: cond-migration 三分類との接続: F_j ep− linger (r=j+2) は有限区間ののち全家消滅する「通過→死」型で、通過型 (famB)・永久型 (famD/famC)・境界型 (F_j ep+ s=1) に続く第4の挙動の実例（分類語彙は未整備・過大主張しない）
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep− 窓 (π/(4k−3), π/(4k−4)) と box = g(2θ)+g(2kθ) の定義・famdrift.js 規約）
artifacts:
- path: research/experiments/fjladder-2125z-20261220/README.md
  role: writeup
  note: addendum 5: ep− 生涯構造・死の閉形式・transit 機構・エピステミック状態の明示
- path: research/experiments/fjladder-2125z-20261220/fjepminus.js
  role: experiment-script
  note: ep− 条件付き member 全走査 (j=0..20・k≤300)・窓端値の構造確認
- path: research/experiments/fjladder-2125z-20261220/outputs/fjepminus-results.txt
  role: experiment-output
  note: 全走査の出力（1483 (j,k) hits・j=1..12 の生涯表・右腕 member の同時出現）
- path: research/experiments/fjladder-2125z-20261220/fjepminus2.js
  role: verification-script
  note: ep− θ_lo 恒等式・共有境界恒等式の機械照合・死の閉形式検証 12/12・transit contiguity 12/12・死後全家空
- path: research/experiments/fjladder-2125z-20261220/outputs/fjepminus2-results.txt
  role: verification-output
  note: 検証実行の出力（恒等式 1.44e-15/4.44e-16・死 12/12 ±0.5・transit 12/12 CONTIGUOUS・全家空 0 hits）
---

## 概要

K2748 の未解決③「ep− 側の同構造」に答えた。F_j の ep− 生涯は
ep+ と同じエピソード梯子（debut cluster → s-ladder → linger）を
持つが、2つの決定的な違いがある:

1. **linger member が r = j+2**（ep+ は r = j+1）。
2. **linger が有限=死ぬ**（ep+ の r=j+1 は全称 PROVED で永久）。

死の位置は閉形式 k_death(j) ~ π(4j²+13j+8)/4+3/4 で予言され、
実測 12/12 が ±0.5 以内（j=9..12 は予言→走査で的中）。

## 恒等式（PROVED 部分）

ep− 窓 (famdrift 規約): θ ∈ (π/(4k−3), π/(4k−4))、
box = g(2θ)+g(2kθ)。θ_lo = π/(4k−3) = u では
2kθ_lo = π/2+3u/2（2k = (4k−3)/2+3/2）なので
g(2kθ_lo) = cos(3u/2)−sin(3u/2)、よって
box(θ_lo) = cos(2u)+sin(2u)+cos(3u/2)−sin(3u/2)。
また fi·θ_lo = π/2−(4j+5)u/2（fi = 2k−4−2j = (4k−3)/2−(4j+5)/2）なので
f(fi·θ_lo) = cos((4j+5)u/2)−sin((4j+5)u/2)。合わせて:

    h_r(θ_lo) = cos(2ru)+sin(2ru)+cos((4j+5)u/2)−sin((4j+5)u/2)
                −cos(2u)−sin(2u)+sin(3u/2)−cos(3u/2)

機械照合 1.44e-15（j=0..15・k≤400・r ∈ {j+1, j+2, k/2, k−3}）。
r = j+2 の小 u 展開の主要項は h ≈ u − (4j²+13j+8)u² で、
θ_lo 交叉は u* ≈ 1/(4j²+13j+8)。u = π/(4k−3) より
k_death ≈ (π/u*+3)/4 = π(4j²+13j+8)/4+3/4。

共有境界 θ = π/(4k−4) では 2kθ = π/2+w（w = π/(2k−2)）・2θ = w
なので、ep+ 側 box = f(2kθ)+g(2kθ) = [cos w+sin w]+[cos w−sin w] = 2cos w、
ep− 側 box = g(2θ)+g(2kθ) = [cos w+sin w]+[cos w−sin w] = 2cos w と
両 box が同一点で同じ値を取る。よって ep− の θ_hi 評価と ep+ の
θ_lo 評価は同一の h 値（機械照合 4.44e-16）— 2つの窓は1つの
評価点の両側であり、root の窓横断は h の符号の連続的変化として
意味を持つ。

## 死と transit（有限検証）

- 死: r=j+2 の ep− 条件付きの最終 k が k_death 漸近式と 12/12 で
  ±0.5 以内。死後全家走査（j=3: k=67..300・j=5: k=138..300）で
  条件付き member は 0 件 — F_j ep− の生涯は有限。
- transit: ep+ s=2 エピソードの終端+1 が ep− linger の開始と
  12/12 で一致。root は共有境界を連続的に横切る。
  K2748 追補④の k_off(j,2)（ep+ 側終端）と本 item の k_death
  （ep− 側終端）が同一 root の両端交叉。

## ep+/ep− 非対称性

| | ep+ | ep− |
|---|---|---|
| linger member | r = j+1 | r = j+2 |
| linger の運命 | 永久 [PROVED・全称] | 死 [検証 12/12・漸近] |
| 窓端の主要項 | (log R) 凹性で単一交叉後正 | u − (4j²+13j+8)u² で大 k で正に転じ死 |

s=2 member の生涯は「ep+ エピソード [k_on, k_off] → transit →
ep− linger [k_off+1, k_death] → 死」と1本の root の窓横断として
完全に記述される（k_on/k_off は K2748 追補④・k_death は本 item）。

## 未解決（次課題）

- k_death の普遍証明（j ≥ 13・ep− θ_lo 交叉の一意性・h の窓内
  単調性または凹性の確立）。現状は有限検証 12/12。
- 3次項（k_death ずれ ±0.5 の内訳・k_on ずれ +1..+6 と同種）。
- 右腕 member（r ≈ k−c・c ゆっくり増大）の特徴化: ep− エピソードで
  linger と同時条件付きになる観察。閉形式があるか。
- j=0 の異常構造（散発的 r=1 ヒット・別構造）。
- s ≥ 3 member の ep− エピソード（j=3 の r=6 が k=22..29 など）の
  区間閉形式（ep+ 側の k_on/k_off に対応する ep− 側の式）。
