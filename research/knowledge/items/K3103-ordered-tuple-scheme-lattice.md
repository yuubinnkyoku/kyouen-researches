---
id: K3103
title: "**ordered-tuple (tensor-power) schemes の格子**: ordered k-tuples の fixed count `π_S(C)^k` と distinct ordered tuples `(π_S(C))_k` (k=1..12, 10 schemes, 120 chars each) を 25 既約に分解すると、両者 (および union) は同じ **rank 23** 部分格子を張り、**SNF [1²¹, 3, 30]**, **index 90 = 2·3²·5**。全 25 既約が support に現れるが rank は23 (直交補空間 dim2)。rank mod p = 2:22, 3:21, 5:22, 7:23, 11:23。対照: subset/multiset schemes は rank25・index2 (K3100/K3101)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "ordered-tuple (tensor-power) permutation characters of the 10 natural W(E6)-sets span a rank-23 lattice with SNF [1^21,3,30] and index 90"
- "distinct ordered k-tuples (pi)_k and all ordered k-tuples pi^k give the same rank-23 sublattice"
- "ordered tuple lattice: p-ranks 22,21,22,23,23 for p=2,3,5,7,11; all 25 irreps appear"
relations:
- type: related
  target: K3100
  note: "subset schemes は rank25/index2; ordered tuple schemes は rank23/index90 の対照"
- type: related
  target: K3101
  note: "multiset schemes は rank25/index2; ordered tuple との比較"
- type: related
  target: K3097
  note: "tensor powers of permutation characters / 25 既約 character lattice"
- type: related
  target: K3096
  note: "basic 10 π_S の rank7/discriminant37 格子; その tensor powers の伸び"
- type: related
  target: K3089
  note: "multiplicity matrix と Z^25 character lattice"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ordered_tuple_scheme_lattice.py
  role: solver
  note: "π^k と (π)_k の 120 characters を分解; rank/SNF/rank mod p/support/same-lattice を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ordered_tuple_scheme_lattice.json
  role: data
  note: "rank23, snf [1^21,3,30], index90, ranks_mod_p, support all25, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ordered_tuple_scheme_lattice.log
  role: log
  note: "実行ログ: rank/SNF/index/modp/support/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "OTUPLAT/* ゲート (追加予定)"
---

## 設定

自然 W-set S の g-固定点数を π_S(C) として:
- **all ordered k-tuples**: `T_{S,k}(C)=π_S(C)^k` (tensor power permutation character);
- **ordered distinct k-tuples**: `D_{S,k}(C)=(π_S(C))_k = π(π−1)⋯(π−k+1)`.

10 schemes × k=1..12 = 各 120 characters を 25 既約に分解し、Z²⁵ 内の格子を計算。

## 結果 (ordered_tuple_scheme_lattice.py)

- **rank = 23** (not 25); support union = 全 25 既約 (全既約が現れる)。
- **SNF = [1²¹, 3, 30]**, product = **90 = 2·3²·5** (index 90 部分格子)。
  - distinct ordered tuples と all ordered tuples は **同じ rank23 格子**を生成
    (combined 240 columns の SNF も [1²¹,3,30])。
  - p-divisible counts: 2:1 (30), 3:2 (3,30), 5:1 (30); 他の素数 0。
- **rank mod p**: p=2: **22**, p=3: **21**, p=5: **22**, p=7: **23**, p=11: **23**。
- 直交補空間 dim = 25−23 = 2。
- 対照: **subset schemes (K3100) / multiset schemes (K3101) は rank25・index2**;
  ordered tuple schemes は rank23・index90 でかなり小さい格子。
- 検証: both SNF, combined same, index90, support all25, ranks mod p,
  p-divisible counts — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3100/K3101 と整合)。

## 検証

- ゲート `OTUPLAT/*` (run.py)、テスト `OrderedTupleSchemeLatticeTests`。
- falling factorial / powers は exact integer; SNF は K3087 の実装。

## 限界

- k=1..12, 10 schemes のみ。
- 直交補空間 dim2 の明示 basis / 表現論的意味は未出力。
- 独立検証は未依頼。
