---
id: K3101
title: "**multiset (symmetric-power) schemes も同じ index-2 格子を生成**: 120 個の multiset 固定点数 M_{S,k}(C)=[t^k]∏(1−t^L)^{−1} (k=1..12) を 25 既約に分解すると **rank25, SNF [1²⁴,2]** で、唯一の mod2 relation は K3100 の subset schemes と同一の **R (17 irreps)**, basic 7-dim span に入る 11 個も同一 (10 k=1 + lines27 k=2)。よって subset/multiset が生成する格子は同じ **L={v∈Z²⁵: Σ_{i∈R} v_i≡0 mod2}**。index2 の唯一の非零 class は e_i (i∈R) が代表; **e_2 (6次元既約) は 2-torsion generator** で e_2∉L, 2e_2∈L。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "multiset (symmetric power) schemes of the 10 natural W(E6)-sets yield the same rank-25 index-2 character lattice as the subset schemes"
- "unique mod-2 relation R={2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24} for both subset and multiset k-schemes"
- "index-2 lattice L={v in Z^25: sum_{i in R} v_i =0 mod 2}; e_2 is a 2-torsion generator"
relations:
- type: extends
  target: K3100
  note: "subset scheme lattice (rank25, SNF [1²⁴,2], mod2 relation R) と multiset schemes を比較"
- type: extends
  target: K3094
  note: "k-subset schemes; multiset scheme は generating function ∏(1−t^L)^{−1} 版"
- type: related
  target: K3089
  note: "index-2 parity relation on 17 irreps; basic span 11 = 10 basic π + pairs351"
- type: related
  target: K3096
  note: "basic 10 π_S の rank7 discriminant37 格子との比較"
- type: related
  target: K3097
  note: "25 既約の character lattice Z^25 と standard inner product"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/multiset_scheme_lattice.py
  role: solver
  note: "120 multiset characters を 25 既約に分解; rank/SNF/rank mod p/mod2 relation/basic span; parity description と e_2 2-torsion を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/multiset_scheme_lattice.json
  role: data
  note: "rank25, snf [1^24,2], R identical to subset, in_basic_span 11, lattice_description, e_2 torsion, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/multiset_scheme_lattice.log
  role: log
  note: "実行ログ: rank/SNF/R/inspan/e2/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "MSUBLAT/* ゲート (追加予定)"
---

## 設定

基本 W-set S の g-cycle 長 L に対し、g-不変な k-element **multiset** の数は

    M_{S,k}(C) = [t^k] ∏_{cycles L} (1 − t^L)^{−1}.

10 schemes × k=1..12 の 120 個の multiset characters を 25 既約に分解し、
K3100 の subset-scheme lattice と比較した。

## 結果 (multiset_scheme_lattice.py)

- **rank = 25**, **SNF = [1²⁴, 2]** (index2), rank mod2=24, mod3,5,7=25。
- **唯一の mod2 relation は subset と同一**:
  R = {2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24} (17 irreps)。
- **basic 7-dim span に入る 11 個も同一**:
  10 個の k=1 π_S + **lines27 k=2** (= pairs351; k-subset のときと同じ)。
- したがって subset schemes (K3100) と multiset schemes は **同じ index-2 格子**
  `L = {v∈Z²⁵ : Σ_{i∈R} v_i ≡ 0 (mod 2)}` を生成する。
  (両者とも index2 かつ同じ parity kernel に含まれるので一致。)
- **index2 の唯一の非零 class (torsion Z/2)**: e_i (i∈R) が代表。
  特に **e_2 (6 次元既約) は 2-torsion generator**:
  parity_R(e_2)=1 ⇒ e_2∉L; parity_R(2e_2)=0 ⇒ 2e_2∈L。
- 検証: rank25/SNF, mod p ranks, R same, inspan 11, e2 parity — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3100 と整合)。

## 検証

- ゲート `MSUBLAT/*` (run.py)、テスト `MultisetSchemeLatticeTests`。
- multiset fixed counts は exact integer DP; SNF は K3087 の実装。

## 限界

- k=1..12 の multiset schemes のみ; 他の生成関数 (e.g. exterior powers) は未計算。
- R の表現論的意味、2-torsion class e_2 の幾何的意味は未解明。
- 独立検証は未依頼。
