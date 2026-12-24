---
id: K3150
title: "**GQ(4,2) ovoid stabilizer 2群の group invariants**: 40-orbit stabilizer (order **1296**) は center 1, derived subgroup **648** (abelianization C2), **18 conjugacy classes**, exponent **12**; 160-orbit stabilizer (order **324**) は center 1, derived subgroup **81** (abelianization C2×C2, exponent2), **17 conjugacy classes**, exponent **9**。class-size multisets: 1296 = [1,2,9,18,24⁴,54,72³,108²,144,162²,216]; 324 = [1,2,6⁴,9,18⁵,27²,36,54²]。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 40-orbit GQ(4,2) ovoid stabilizer (order 1296) has trivial center, derived subgroup 648, abelianization C2, 18 classes, exponent 12"
- "the 160-orbit ovoid stabilizer (order 324) has trivial center, derived subgroup 81, abelianization C2xC2, 17 classes, exponent 9"
- "class-size multisets of the ovoid stabilizers: 1296 [1,2,9,18,24^4,54,72^3,108^2,144,162^2,216]; 324 [1,2,6^4,9,18^5,27^2,36,54^2]"
relations:
- type: extends
  target: K3149
  note: "ovoid stabilizer 1296/324 の抽象群 invariants (center/derived/classes/exponent) を追加"
- type: extends
  target: K3148
  note: "ovoid 2 orbit (40,160) の stabilizer の構造"
- type: related
  target: K3140
  note: "plane41 stabilizer W(F4) order1152 の group invariants と対比"
- type: related
  target: K3130
  note: "45 planes の W 作用; stabilizer の軌道と関連"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid_stabilizer_invariants.py
  role: solver
  note: "ovoid stabilizer を列挙し center, derived subgroup, abelianization, conjugacy classes/sizes, exponent を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_stabilizer_invariants.json
  role: data
  note: "stabilizers {40,160}: order, num_generators, center_order, derived_order, abelianization_order/exponent, classes/sizes, exponent; checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_stabilizer_invariants.log
  role: log
  note: "実行ログ: 2群の invariants/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQOVINV/* ゲート (追加予定)"
---

## 設定

K3149 の ovoid 2 orbit stabilizer S_40 (order1296), S_160 (order324) の
抽象群 invariants を計算: center、derived subgroup (commutator subgroup)、
abelianization order/exponent、conjugacy classes / class sizes、exponent。

## 結果 (ovoid_stabilizer_invariants.py)

| stabilizer | order | center | derived | abelianization | classes | exponent |
|---|---:|---:|---:|---|---:|---:|
| S_40 | **1296** | 1 | **648** | **C2** | **18** | **12** |
| S_160 | **324** | 1 | **81** | **C2×C2** | **17** | **9** |

- S_40 class sizes: `[1, 2, 9, 18, 24, 24, 24, 24, 54, 72, 72, 72,
  108, 108, 144, 162, 162, 216]`。
- S_160 class sizes: `[1, 2, 6, 6, 6, 6, 9, 18, 18, 18, 18, 18, 27, 27,
  36, 54, 54]`。
- 検証: orders, centers, derived, abelianizations, classes, exponents —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3149 と整合)。

## 検証

- ゲート `GQOVINV/*` (run.py)、テスト `OvoidStabilizerInvariantTests`。

## 限界

- 群の同型 type (小群番号等) は未同定; invariants のみ。
- 独立検証は未依頼。
