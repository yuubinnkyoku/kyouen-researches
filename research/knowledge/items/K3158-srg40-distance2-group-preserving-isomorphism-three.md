---
id: K3158
title: "**distance2 graph ≅ Schläfli−9K3 の group-preserving isomorphism はちょうど3個**: K3157 の witness は9 intersection planes を8-cycle+fixed に置換したが、**各 group p (O∩O'={p} の3 ovoids) を同じ plane p の3 lines に写す** graph isomorphism が存在し、pure-Python backtracking (9 groups × 6 perms) で **ちょうど3個** 列挙。3個とも全 edge 保存・group-preserving・bijection を検証。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "there are exactly 3 group-preserving isomorphisms from the SRG(40) distance2 graph to the Schlafli graph minus the nine line-triangles of O"
- "each group of 3 distance2 ovoids sharing intersection plane p can be mapped to the 3 lines of the same plane p (not a permuted plane)"
- "group-preserving isomorphism witnesses: 3 permutations of 27 distance2 ovoids to 27 lines"
relations:
- type: extends
  target: K3157
  note: "distance2 ≅ Schläfli−9K3 の witness を group-preserving (plane p→lines of p) に強化; 3個存在"
- type: extends
  target: K3155
  note: "distance2 27-vertex graph と 40-orbit 9 groups の構造"
- type: extends
  target: K3152
  note: "40-orbit 内 intersection1 (27個) は plane p ごと3個"
- type: related
  target: K3148
  note: "40-orbit ovoid O の9 planes partition"
- type: related
  target: K3146
  note: "O の plane の3 lines = line-triangle"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid40_canonical_isomorphism.py
  role: solver
  note: "group-preserving isomorphism を backtracking で全列挙; 3個, 全 edge/group/bijection を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_canonical_isomorphism.json
  role: data
  note: "count3, isomorphisms (3 mappings), groups_by_plane, plane_lines, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_canonical_isomorphism.log
  role: log
  note: "実行ログ: count3/3 mappings/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40CANON/* ゲート (追加予定)"
---

## 設定

K3157 で distance2 graph B ≅ S = Schläfli − O の9 line-triangles を
explicit witness で示したが、その witness は plane 置換が8-cycle+fixed だった。
ここでは **group-preserving** isomorphism:

    各 group G_p = {O' : O∩O'={p}} (3 vertices)  →  plane p の3 lines

を要求し、9 groups に対する6通りの置換の backtracking で全列挙する。

## 結果 (ovoid40_canonical_isomorphism.py)

- **group-preserving isomorphism はちょうど3個**。
- 3個とも:
  - 27→27 の bijection;
  - B の全 edge を S の edge に保存 (全 entry 一致);
  - 各 group p の像が plane p の3 lines と一致。
- 3 mappings を JSON に保存。
- 検証: `exactly_3_group_preserving_isomorphisms`, `all_are_group_preserving_and_edge_isos`,
  `three_bijections`, `nine_groups_of_three` — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3155/K3157 と整合)。

## 検証

- ゲート `GQ40CANON/*` (run.py)、テスト `Ovoid40CanonicalIsomorphismTests`。

## 限界

- group-preserving なものだけを数えた; 全 graph isomorphisms の総数は未計算。
- 3個の間の関係 (S3 action 等) は未解析。
- 独立検証は未依頼。
