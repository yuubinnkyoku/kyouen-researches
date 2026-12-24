---
id: K3165
title: "**200 GQ(4,2) ovoids は40個の parallel classes (5 disjoint ovoids ずつ) に分解**: 40-orbit O の disjoint 4-orbit (S_40 orbit size4, K3161) と O を合わせた **{O}+4 ovoids が45 planes を分割**。W(E6) で移すと **40 distinct classes**; 各 class は **40-orbit から1個 +160-orbit から4個**; **200 ovoids の各々がちょうど1 class に属する** (40·5=200, 40·1=40, 40·4=160)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 200 ovoids of GQ(4,2) form 40 parallel classes of 5 pairwise disjoint ovoids"
- "each parallel class has one 40-orbit ovoid and four 160-orbit ovoids and partitions the 45 tritangent planes"
- "every GQ(4,2) ovoid lies in exactly one of 40 ovoidal parallel classes"
- "the 4-orbit of ovoids disjoint from O plus O is a parallel class"
relations:
- type: extends
  target: K3161
  note: "S_40 orbits: intersection0 の4-orbit + O が parallel class; 36-orbit は別"
- type: extends
  target: K3148
  note: "200 ovoids (W-orbits40,160) の細分"
- type: related
  target: K3152
  note: "intersection0 の40 ovoids (160-orbit) が4-orbitに属する"
- type: related
  target: K3149
  note: "S_40 (order1296) の disjoint ovoid orbits"
- type: related
  target: K3131
  note: "GQ(4,2) point graph の ovoidal resolution"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid_parallel_classes.py
  role: solver
  note: "40-orbit O の S40 disjoint 4-orbit + O で base class; W-orbit で40 classes を列挙; 分割/disjoint/membership/orbit型を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_parallel_classes.json
  role: data
  note: "num_classes40, base_class, class_orbit_type, occurs_once_each, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_parallel_classes.log
  role: log
  note: "実行ログ: base/classes/good/all_once/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40PAR/* ゲート (追加予定)"
---

## 設定

K3161 で S_40 の200 ovoids への orbits は7個あり、intersection0 の40個
(160-orbit) が size4 と size36 に split した。40-O の size4 orbit の4 ovoids
と O を合わせると **5個の pairwise disjoint ovoids (9点ずつ) =45 planes の分割**,
すなわち **ovoidal parallel class** になるかを検証し、W(E6) で全 classes を
数える。

## 結果 (ovoid_parallel_classes.py)

- base class: 40-orbit O + S_40 disjoint 4-orbit = **5 ovoids**;
  pairwise intersection0; union = **45 planes**。
- W(E6) で移して **40 distinct parallel classes**。
- 各 class: **40-orbit から1個 + 160-orbit から4個**。
- **200 ovoids の各々がちょうど1 class に属する** (sum incidences 200)。
- 検証: base partition45, 40 classes, each class5 disjoint union45,
  orbit type, each ovoid once, incidences200 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3161 と整合)。

## 検証

- ゲート `GQ40PAR/*` (run.py)、テスト `OvoidParallelClassesTests`。

## 限界

- classes の幾何的解釈 (ovoidal spread/resolution) の詳細は未計算。
- 独立検証は未依頼。
