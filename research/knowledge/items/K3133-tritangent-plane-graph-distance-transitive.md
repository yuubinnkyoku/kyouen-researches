---
id: K3133
title: "**tritangent plane graph は distance-transitive (rank 3)**: W(E6) を e6.generators() から全列挙 (order51840) し、plane41 の stabilizer (order **1152**) の 45 planes への orbit を計算。orbits は **{plane41} (1), neighbors (12), distance2 (32)** の3つで、stabilizer は 12 neighbors に推移的、32 distance2 にも推移的 → graph は **distance-transitive, rank3**, intersection array **{12,8;1,3}** (b0=12,b1=8,c1=1,c2=3,a1=3,a2=9)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the tritangent-plane collinearity graph SRG(45,12,3,3) is distance-transitive of rank 3"
- "the stabilizer of plane41 has order 1152 and has orbits 1, 12, 32 on the 45 tritangent planes"
- "point stabilizer is transitive on both the 12 neighbours and the 32 distance-2 vertices"
- "intersection array of the tritangent-plane graph is {12,8;1,3}"
relations:
- type: extends
  target: K3132
  note: "plane41 の local/distance2 部分グラフを、stabilizer (order1152) の推移性として強化"
- type: extends
  target: K3131
  note: "SRG(45,12,3,3)=GQ(4,2) point graph の distance-transitive 性"
- type: related
  target: K3129
  note: "plane41 (Coxeter 固定平面) の stabilizer を明示列挙"
- type: related
  target: K3130
  note: "plane stabilizer order 1152 = |W|/45; 固定 incidence と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tritangent_distance_transitive.py
  role: solver
  note: "W(E6) 51840 を列挙、plane41 stabilizer 1152 の orbit sizes 1/12/32、distance-transitivity、intersection array を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_distance_transitive.json
  role: data
  note: "group_order, stabilizer_order, orbit sizes, intersection_array {b0,b1,c1,c2,a1,a2}, rank3, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_distance_transitive.log
  role: log
  note: "実行ログ: G/stab/orbits/intersection/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TRIDIST/* ゲート (追加予定)"
---

## 設定

K3131/K3132 の tritangent-plane graph (SRG(45,12,3,3)=GQ(4,2) point graph) に
ついて、plane41 の point stabilizer を e6.generators() からの W(E6) 全列挙
(51840 perms) で計算し、distance-transitivity を調べる。

## 結果 (tritangent_distance_transitive.py)

- W(E6): **51840 elements**; plane41 stabilizer: **1152** (= |W|/45)。
- stabilizer の 45 planes への orbits:
  - **{plane41} (size1)**, **neighbors (size12)**, **distance2 (size32)**。
- stabilizer は neighbors 上に推移的、distance2 上にも推移的 →
  **rank 3, distance-transitive**。
- **intersection array {12,8;1,3}**:
  b0=12, b1=8, c1=1, c2=3, a1=3, a2=9。
- 検証: group/stab orders, orbit sizes [1,12,32], N transitive, M transitive,
  rank3, intersection array — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3129/K3131/K3132 と整合)。

## 検証

- ゲート `TRIDIST/*` (run.py)、テスト `TritangentDistanceTransitiveTests`。

## 限界

- stabilizer の内部構造 (1152 の群) は未同定; orbit 推移性まで。
- 独立検証は未依頼。
