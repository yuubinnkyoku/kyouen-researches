---
id: K3157
title: "**SRG(40,12,2,4) の distance2 graph は Schläfli graph から O の9 line-triangles を除いたもの**: 40-orbit ovoid O の27 distance2 vertices (|O∩O'|=1) は intersection plane p ごとに3個ずつ9 groups に分かれる。**明示的 graph isomorphism B ≅ A_Schläfli − (9 disjoint line-triangles from planes in O)** を witness で検証; groups は9 plane-triangles に置換され (witness の plane 置換は 8-cycle+fixed point)、B は degree8, **108 edges, 36 triangles**, traces **0,216,216** (Schläfli−9K3 と一致、spectrum 8¹,2¹²,(−1)⁸,(−4)⁶)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the distance-2 subgraph of SRG(40,12,2,4) is isomorphic to the Schlafli graph on 27 lines with the nine line-triangles of the ovoid's planes removed"
- "27 distance2 ovoids split into 9 triples by their intersection plane with O; an isomorphism maps them to the nine removed plane line-triangles"
- "distance2 graph of the 40-orbit ovoid graph: degree8, 108 edges, 36 triangles, traces 0,216,216; spectrum 8^1,2^12,(-1)^8,(-4)^6"
- "Schlafli minus 9 disjoint triangles has degree8, 108 edges, 36 triangles and is the distance2 graph at an ovoid"
relations:
- type: extends
  target: K3155
  note: "SRG40 distance2 27-vertex graph を Schläfli−9K3 と同定"
- type: related
  target: K3152
  note: "40-orbit O と distance2 ovoid の intersection は1 (27個); 9 groups"
- type: related
  target: K3148
  note: "40-orbit ovoid O は9 planes で27 lines を分割 → 9 line-triangles"
- type: related
  target: K3131
  note: "Schläfli graph SRG(27,10,1,5) と tritangent graph の双対"
- type: related
  target: K3146
  note: "line の K5; O の9 planes が誘導する line-triangles"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid40_distance2_schlafli_minus_triangles.py
  role: solver
  note: "40-orbit O の distance2 graph B と Schläfli−9 line-triangles を構成; explicit bijection witness と group→plane 置換, stats/traces を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_distance2_schlafli_minus_triangles.json
  role: data
  note: "iso_witness, groups_by_plane, group_to_plane_permutation, removed_triangles, stats/traces, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_distance2_schlafli_minus_triangles.log
  role: log
  note: "実行ログ: iso/stats/groups/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40D2SCHLAFLI/* ゲート (追加予定)"
---

## 設定

K3155 の SRG(40,12,2,4) の vertex O を40-orbit ovoid (9 tritangent planes,
27 lines を分割) とする。distance2 の27 ovoids は `|O∩O'|=1` で、
intersection plane p∈O により3個ずつ9 groups に分割される。

B = distance2 graph (27 vertices)。一方、27 lines の Schläfli graph A から
O の9 planes の line-triangles (3 lines ずつ、9 disjoint K3) を除いた graph S を
構成し、**explicit graph isomorphism B ≅ S** を検証する。

## 結果 (ovoid40_distance2_schlafli_minus_triangles.py)

- B: **degree8, edges108, triangles36**, traces **0,216,216**。
- S = Schläfli − 9 line-triangles: **degree8, edges108, triangles36**,
  traces 0,216,216 (B と一致)。
- **explicit bijection witness** (27→27) が B の全 edge を S の edge に保存する
  ことを全 entry で検証 (bijective & iso_edges True)。
- 27 distance2 ovoids の9 groups (intersection plane p) は、witness により
  **O の9 plane-triangles に置換**される。witness の plane 置換は
  `0→0, 44→28, 18→10, 24→38, 38→40, 40→6, 28→18, 6→44, 10→24`
  (8-cycle + fixed point)。各 group の3 ovoid は1つの plane の3 lines に対応。
- spectra (Schläfli−9K3 から): **8¹,2¹²,(−1)⁸,(−4)⁶** (tracesと整合)。
- 検証: bijection/iso edges, deg/edges/tri, traces, groups→plane triangles,
  9 groups, 9 removed triangles — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3152/K3155 と整合)。

## 検証

- ゲート `GQ40D2SCHLAFLI/*` (run.py)、テスト `Ovoid40Distance2SchlafliTests`。

## 限界

- witness は1つの explicit bijection; 自然な canonical bijection (p→plane を
  identity にできるか) は未確認 (witness は8-cycle+fixed)。
- 独立検証は未依頼。
