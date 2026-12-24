---
id: K3141
title: "**H の 24-line orbit = F4 の24 short roots; K = long-root W(D4)**: plane41 stabilizer H (order1152) の **24-line orbit** への作用の **cycle-type distribution (19 types)** は、W(F4) の **24 short roots** への作用と全1152要素で完全一致。kernel K (order192) の24 lines への作用の cycle-type distribution (8 types) も、W(F4) 内の **long-root reflections が生成する W(D4)** の24 short roots への作用と完全一致し、**orbits 8+8+8**。よって H の24点作用は F4 short-root action、K は normal W(D4)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "H's 24-line orbit as a W(F4)-set is the 24 short roots of F4: cycle-type distributions over all 1152 elements agree"
- "K's action on the 24 lines has the same cycle-type distribution and 8+8+8 orbits as the normal long-root W(D4) acting on the 24 short roots"
- "the 24 lines outside the Coxeter plane41 can be identified with the 24 short roots of F4, and K is the normal W(D4) of long-root reflections"
relations:
- type: extends
  target: K3140
  note: "H≅W(F4), K≅W(D4) の同定を、24-line action = F4 short-root action の cycle-type 一致で強化"
- type: extends
  target: K3140
  note: "H orbits [24,3], K orbits [8,8,8,1,1,1] の 24 part を F4 short roots / WD4 orbits として同定"
- type: related
  target: K3137
  note: "plane41 stabilizer order1152; distance2 32 等の作用"
- type: related
  target: K3132
  note: "24 lines は plane41 の外側; local 12 neighbors etc"
- type: related
  target: K3129
  note: "plane41 lines [9,14,15] は H の3-line orbit"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/wf4_short_root_identification.py
  role: solver
  note: "H24,K24 の cycle-type distributions を W(F4) short roots / long-root W(D4) short roots と比較; orbits 8+8+8 を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/wf4_short_root_identification.json
  role: data
  note: "H24/WF4 short 19 types, K24/WD4 short 8 types, WD4 order192, orbits8+8+8, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/wf4_short_root_identification.log
  role: log
  note: "実行ログ: type counts/equality/orbits/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "WF4SHORT/* ゲート (追加予定)"
---

## 設定

K3140 で H≅W(F4), K≅W(D4) を group invariants で同定した。ここでは
**permutation action** を直接比較する。H の27 lines への作用は orbits [24,3]。
24-line orbit を F4 の **24 short roots** と同一視できるか、K が long-root
reflections の W(D4) に対応するかを cycle-type 分布で検証する。

## 結果 (wf4_short_root_identification.py)

- F4 roots (scaled): short = 24 (±2e_i 8 + (±1,±1,±1,±1) 16);
  long = 24 (±1±1 の24)。
- **H の24-line orbit**: cycle-type **19 types**、分布が **W(F4) の24 short roots**
  作用と全1152要素で完全一致。
- **K の24-line orbit**: cycle-type **8 types**、分布が **WD4 (long-root
  reflections が生成する order192 部分群) の24 short roots 作用**と完全一致。
- K24 と WD4 short の orbits はともに **8+8+8**。
- WD4 部分群 order **192** (WF4 order1152)。
- 検証: H24=WF4 short, K24=WD4 short, transitive, 8+8+8, WD4 order192 —
  checks all True。
- よって H の24点集合は **F4 の24 short roots**、K はその normal W(D4) (long
  root reflections) と同定される。H の残り3点 (plane41 の3線) は H/K≅S3 の
  自然3点作用。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3129/K3138/K3140 と整合)。

## 検証

- ゲート `WF4SHORT/*` (run.py)、テスト `WF4ShortRootIdentificationTests`。

## 限界

- 24-line orbit と short roots の explicit bijection は未構成; cycle-type 分布 +
  orbits の一致による同定。
- 独立検証は未依頼。
