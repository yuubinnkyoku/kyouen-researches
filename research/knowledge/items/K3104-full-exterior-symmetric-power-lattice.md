---
id: K3104
title: "**full exterior / symmetric power schemes (全 k=1..|S|) も同じ index-2 格子**: K3100/K3101 の k=1..12 を全 k に拡張し、10 schemes の ∧^k C[S] (subset counts) と Sym^k C[S] (multiset counts)、各 **1881 characters** (k=1..|S|, |S|=27..432) を 25 既約に分解。どちらも **rank25, SNF [1²⁴,2]**, rank mod2=24 (mod3,5=25), 同一の R-parity index2 格子 L のまま。**より高次の exterior/symmetric power は 2-torsion を消さない**。対照: ordered tensor powers (K3103) は rank23, index90。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "all exterior powers Lambda^k C[S] and symmetric powers Sym^k C[S] (k=1..|S|, 1881 characters each) still generate the index-2 character lattice with SNF [1^24,2]"
- "higher exterior/symmetric powers do not kill the 2-torsion of the subset/multiset scheme lattice"
- "exterior/symmetric full families rank25 index2 vs ordered tensor powers rank23 index90"
relations:
- type: extends
  target: K3100
  note: "subset schemes k=1..12 を全 k=1..|S| (exterior powers) に拡張しても同じ index2 格子"
- type: extends
  target: K3101
  note: "multiset schemes k=1..12 を全 k=1..|S| (symmetric powers) に拡張しても同じ index2 格子"
- type: related
  target: K3102
  note: "index2 格子の parity 条件 R は全 exterior/symmetric powers でも成立"
- type: related
  target: K3103
  note: "ordered tensor powers は rank23/index90; exterior/symmetric との対照"
- type: related
  target: K3097
  note: "∧^k / Sym^k の character 計算は representation ring の λ-ring 演算"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/full_exterior_symmetric_lattice.py
  role: solver
  note: "全 k=1..|S| の subset/multiset fixed count polynomials を作り 25 既約に分解; rank/SNF/rank mod p/R-parity を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/full_exterior_symmetric_lattice.json
  role: data
  note: "exterior/symmetric each num1881, rank25, snf [1^24,2], rank_mod_2_3_5, R_parity_zero_all; checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/full_exterior_symmetric_lattice.log
  role: log
  note: "実行ログ: rank/SNF/modp/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "FULLEXT/* ゲート (追加予定)"
---

## 設定

K3100/K3101 では subset/multiset schemes を k=1..12 (max cycle length) で計算した。
ここでは **全 k=1..|S|** に拡張し、exterior powers ∧^k C[S] (subset fixed counts
[t^k]∏(1+t^L)) と symmetric powers Sym^k C[S] (multiset counts
[t^k]∏(1−t^L)^{−1}) を 25 既約に分解する。

- 10 schemes, sizes 27..432; 各家族 **1881 characters**。
- 格子 rank/SNF/rank mod p と R-parity 条件を確認。

## 結果 (full_exterior_symmetric_lattice.py)

- exterior (all k=1..|S|): **1881 characters**, **rank25**, **SNF [1²⁴,2]**,
  rank mod2=24, mod3=25, mod5=25; R-parity zero on all 1881。
- symmetric (all k=1..|S|): 同じく **1881 characters**, **rank25**,
  **SNF [1²⁴,2]**, rank mod2=24, mod3=25, mod5=25; R-parity zero。
- ⇒ K3100/K3101 の index2 格子 L (K3102 の R-parity 条件) は **全 exterior/
  symmetric powers でも不変**; 高次の exterior/symmetric power は 2-torsion を
  消さない。
- 対照: ordered tensor powers (K3103) は rank23, SNF [1²¹,3,30], index90。
- 検証: num1881, rank25/SNF [1²⁴,2], mod2=24/mod3,5=25, R-parity — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3100–K3103 と整合)。

## 検証

- ゲート `FULLEXT/*` (run.py)、テスト `FullExteriorSymmetricLatticeTests`。
- fixed count polynomials は exact integer DP; SNF は K3087 の実装。

## 限界

- k=1..|S| の exterior/symmetric powers のみ; Schur functors 一般は未計算。
- 対称群の character (Schur-Weyl) 分解との関係は未整理。
- 独立検証は未依頼。
