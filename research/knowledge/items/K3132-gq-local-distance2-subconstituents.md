---
id: K3132
title: "**Coxeter 固定 plane41 の GQ(4,2) 局所・距離2部分グラフ**: 45 tritangent-plane graph SRG(45,12,3,3) で plane41 (lines [9,14,15]) を固定。**local graph (12 neighbors) は 3 個の K4 の disjoint union**: 各 line を通る他の4 planes が1つの K4 をなし、groups は line9→[3,20,39,40], line14→[9,26,35,38], line15→[12,17,30,44]。**距離2 (32 nonneighbors) は連結・9-regular・144 edges・288 triangles**; common-neighbor 分布 {0:16, 2:288, 3:192} で SRG ではない。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "local graph at a tritangent plane in the SRG(45,12,3,3) graph is 3 disjoint K4, one for each of the plane's three lines"
- "the 12 neighbours of plane41 split into [3,20,39,40], [9,26,35,38], [12,17,30,44] for its lines 9,14,15"
- "the distance-2 subconstituent of plane41 has 32 vertices, is 9-regular, connected, 144 edges and 288 triangles"
- "distance-2 common-neighbour distribution at plane41: 16 pairs with 0, 288 with 2, 192 with 3 common neighbours"
relations:
- type: extends
  target: K3131
  note: "SRG(45,12,3,3)=GQ(4,2) point graph の1点 (plane41) の局所・距離2部分グラフ"
- type: extends
  target: K3129
  note: "plane41 (Coxeter fixed plane, lines [9,14,15]) を使用"
- type: related
  target: K3130
  note: "plane41 の固定 incidence; C13 が固定する平面"
- type: related
  target: K3069
  note: "tritangent planes / lines incidence"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gq_local_subconstituent.py
  role: solver
  note: "plane41 の neighbors/nonneighbors 部分グラフ; local 3K4=line groups, distance2 9-regular/connected/144 edges/288 triangles を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq_local_subconstituent.json
  role: data
  note: "local_components, line_groups, local_degrees, distance2_*, common distribution, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq_local_subconstituent.log
  role: log
  note: "実行ログ: local comps/line groups/distance2/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQLOCAL/* ゲート (追加予定)"
---

## 設定

K3131 の tritangent-plane collinearity graph SRG(45,12,3,3) は **GQ(4,2)**
(45 points, 27 lines of size5, 各 point は3 lines) の point graph。
Coxeter 固定 plane41 (K3129; lines **[9,14,15]**) を固定し、その局所・距離2
部分グラフを調べる。

## 結果 (gq_local_subconstituent.py)

- **Local graph (12 neighbors)** は **3 個の K4 の disjoint union**:
  - line **9** を通る他の4 planes: **[3,20,39,40]**
  - line **14**: **[9,26,35,38]**
  - line **15**: **[12,17,30,44]**
  - 各 K4 は4頂点・6辺; 全体 18 edges、各 local degree 3。
- **距離2 (32 nonneighbors)** の誘導部分グラフ:
  - **連結**、**9-regular**、**144 edges**、**288 triangles**。
  - common-neighbor 分布（32頂点の496 pairs）:
    **{0:16, 2:288, 3:192}** ⇒ SRG ではない。
- 検証: plane41 lines, local 3 components of4, local components = line groups,
  distance2 32/9-regular/144 edges, connected/288 triangles, common distribution
  — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3129/K3131 と整合)。

## 検証

- ゲート `GQLOCAL/*` (run.py)、テスト `GQLocalSubconstituentTests`。

## 限界

- 1点 plane41 のみの部分グラフ; W の plane stabilizer による distance2 の
  orbit 分解は未計算。
- 独立検証は未依頼。
