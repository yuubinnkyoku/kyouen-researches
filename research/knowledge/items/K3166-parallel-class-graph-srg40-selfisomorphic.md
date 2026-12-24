---
id: K3166
title: "**40 parallel classes は SRG(40,12,2,4) をなし、自然に元の SRG40 と同型**: two classes の 5×5 block-intersection matrix は **type A (540 pairs): rows (1,1,1,2,4)⁴,(1,2,2,2,2)** と **type B (240 pairs): rows (0,0,0,3,6)²,(0,0,3,3,3)³** の2種のみ。**typeB を adjacency** とすると degree12, λ=2, μ=4 の SRG(40,12,2,4)。**class→唯一の40-orbit ovoid** の自然な bijection で、typeB ⇔ 40-orbit ovoids が intersection3、typeA ⇔ intersection1 で、元の SRG40 に一致。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 40 parallel classes of GQ(4,2) ovoids form SRG(40,12,2,4) under the type-B block-intersection relation"
- "two class block-intersection patterns: type A rows (1,1,1,2,4)^4,(1,2,2,2,2) (540 pairs) and type B rows (0,0,0,3,6)^2,(0,0,3,3,3)^3 (240 pairs)"
- "the parallel-class graph is naturally isomorphic to the original SRG(40,12,2,4) via class -> its unique 40-orbit ovoid"
- "type B adjacency corresponds to 40-orbit ovoid intersection 3; type A to intersection 1"
relations:
- type: extends
  target: K3165
  note: "40 parallel classes 同士の intersection pattern と class graph の構造"
- type: extends
  target: K3153
  note: "元の SRG(40,12,2,4)=GQ(3,3) point graph と自然同型"
- type: related
  target: K3152
  note: "40-orbit ovoid intersection1/3 が typeA/typeB に対応"
- type: related
  target: K3160
  note: "Aut(B)=S_40; class graph も同 SRG"
- type: related
  target: K3148
  note: "200 ovoids / 40 classes / 40-orbit bijection"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid_parallel_class_graph.py
  role: solver
  note: "40 classes の 5×5 block-intersection pattern を計算; typeB graph の degree/λ/μ と、class→40-orbit ovoid の自然 bijection と元 SRG の一致を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_parallel_class_graph.json
  role: data
  note: "pattern_counts 540/240, typeA/B rows, degree12, lambda2, mu4, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_parallel_class_graph.log
  role: log
  note: "実行ログ: patterns/deg/lam/mu/rel/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40PARGRAPH/* ゲート (追加予定)"
---

## 設定

K3165 の40 parallel classes (各5 disjoint ovoids で45 planesを分割) の間の
5×5 block-intersection matrix `M_ij=|A_i∩B_j|` を計算し、class graph 構造を調べる。
各 class は40-orbit ovoid を唯一つ含むので、class→40-orbit ovoid の自然な
bijection がある。

## 結果 (ovoid_parallel_class_graph.py)

- pair の pattern は2種のみ:
  - **type A** (540 pairs): rows `(1,1,1,2,4)⁴, (1,2,2,2,2)`
  - **type B** (240 pairs): rows `(0,0,0,3,6)², (0,0,3,3,3)³`
  - 540+240=780=C(40,2)。
- **typeB を adjacency** とする graph: **degree12, λ=2, μ=4** →
  **SRG(40,12,2,4)** (再び GQ(3,3) point graph)。
- 自然 bijection class→40-orbit ovoid により:
  - **typeB ⇔ 元の40-orbit ovoids が intersection3 (adjacent)**
  - **typeA ⇔ intersection1 (nonadjacent)**
  - よって class graph は元の SRG(40) に**自然同型**。
- 検証: two patterns counts, typeB SRG params, typeB↔intersection3,
  natural bijection — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3152/K3153/K3165 と整合)。

## 検証

- ゲート `GQ40PARGRAPH/*` (run.py)、テスト `ParallelClassGraphTests`。

## 限界

- class graph の自己同型/spectrum は SRG から従う; 個別追加計算はなし。
- 独立検証は未依頼。
