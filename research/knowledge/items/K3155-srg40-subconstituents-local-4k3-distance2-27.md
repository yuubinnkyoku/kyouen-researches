---
id: K3155
title: "**40-orbit SRG(40,12,2,4)=GQ(3,3) point graph の subconstituents**: 1 vertex を固定。**local graph (12 neighbors) = 4 個の K3 の disjoint union** (GQ(3,3) の point を通る4 lines; degrees2; components [[1,8,9],[2,35,36],[5,19,20],[6,26,30]])。**distance2 (27 vertices) は連結・8-regular・108 edges・36 triangles**、common-neighbour 分布 **{0:27, 1:108, 3:216}** (496 pairs; SRG ではない; λ=1, μ∈{0,3})。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "local graph at a vertex of SRG(40,12,2,4)=GQ(3,3) point graph is 4 disjoint triangles (4 lines through a point)"
- "distance-2 subconstituent of SRG(40,12,2,4) has 27 vertices, is connected, 8-regular, 108 edges, 36 triangles"
- "distance-2 common-neighbour distribution in SRG(40,12,2,4): 0:27, 1:108, 3:216"
- "the distance-2 subgraph of the 40-orbit ovoid graph is not strongly regular"
relations:
- type: extends
  target: K3153
  note: "40-orbit SRG(40,12,2,4)=GQ(3,3) point graph の vertex 固定 subconstituents"
- type: related
  target: K3132
  note: "GQ(4,2) point graph の local 3K4 / distance2 と対比 (GQ(3,3) は local 4K3)"
- type: related
  target: K3152
  note: "40-orbit 内 intersection 1/3 の graph"
- type: related
  target: K3149
  note: "40-orbit stabilizer 1296 が vertex stabilizer"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid40_subconstituents.py
  role: solver
  note: "40-orbit SRG を構成し vertex0 の local components, distance2 degree/edges/triangles/common distribution を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_subconstituents.json
  role: data
  note: "local_components, local_degrees, distance2 stats, common distribution, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_subconstituents.log
  role: log
  note: "実行ログ: local/distance2/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40SUB/* ゲート (追加予定)"
---

## 設定

K3153 の SRG(40,12,2,4)=GQ(3,3) point graph (40-orbit ovoids, adjacency |∩|=3)
で1 vertex を固定し、local graph (12 neighbors) と distance2 (27 nonneighbors)
の誘導部分グラフを計算。

## 結果 (ovoid40_subconstituents.py)

- **local graph**: **4 個の K3 の disjoint union** (4 lines through a point of
  GQ(3,3)); degrees2; components:
  `[[1,8,9],[2,35,36],[5,19,20],[6,26,30]]`。
- **distance2 (27 vertices)**:
  - **連結**、**8-regular**、**108 edges**、**36 triangles**;
  - common-neighbour 分布 (496 pairs): **{0:27, 1:108, 3:216}**
    ⇒ SRG ではない (λ=1, μ∈{0,3})。
- 検証: local 4K3, distance2 27/8-regular/108, connected, triangles36,
  common distribution — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3152/K3153 と整合)。

## 検証

- ゲート `GQ40SUB/*` (run.py)、テスト `Ovoid40SubconstituentTests`。

## 限界

- 1 vertex のみ; 全 40 vertex は W 推移的 (40-orbit) なので同型。
- 独立検証は未依頼。
