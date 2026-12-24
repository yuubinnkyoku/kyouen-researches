---
id: K3159
title: "**3個の group-preserving distance2 isomorphism は order3 W(E6) 要素 (class C11) の torsor**: K3158 の3 iso の任意の pair の合成 s=iso_j∘iso_i^{-1} は **order3**; 3 pair の合成は **{s,s²}** の2個。s は27 lines に **9個の3-cycle** を持ち、それは **O の9 plane-triangles と完全一致**。s は **O の9 planes を全部固定**し、45 planes 上 **9 fixed +12 3-cycles**; **s∈W(E6)** で 27-line/tri45 cycle type から **class C11** (order3, tri45 fixed9)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 3 group-preserving isomorphisms are a torsor under an order-3 element s of W(E6) in class C11"
- "pairwise compositions of the three distance2 isomorphisms are s and s^2, where s has nine 3-cycles equal to the nine line-triangles of O"
- "s fixes all 9 planes of O and acts on the 45 planes as 9 fixed points plus twelve 3-cycles; class C11"
- "s lies in the ovoid stabilizer of order 1296 and in W(E6)"
relations:
- type: extends
  target: K3158
  note: "3 group-preserving isomorphisms の pair 合成を order3 W(e6) 要素として同定"
- type: extends
  target: K3157
  note: "distance2≅Schläfli−9K3 の iso witness 間の関係"
- type: related
  target: K3149
  note: "s は ovoid (40-orbit) stabilizer 1296 の order3 要素; その plane orbits"
- type: related
  target: K3148
  note: "O の9 planes; s は各 plane の3 lines を cycle"
- type: related
  target: K3069
  note: "class C11 の cycle types (lines 3^9, tri45 9 fixed)"
- type: related
  target: K3119
  note: "C11 の tri45 固定点数9 と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid40_canonical_iso_torsor.py
  role: solver
  note: "3 iso の pair 合成から s を計算; order3, 9 line 3-cycles=O planes, 45-plane action, W 所属, class C11 を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_canonical_iso_torsor.json
  role: data
  note: "s_permutation, line_cycle_type, plane_cycle_type, fixed_plane_count, pair_orders, class_matches, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_canonical_iso_torsor.log
  role: log
  note: "実行ログ: pair orders/line cycles/plane cycles/inW/class/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40TORSOR/* ゲート (追加予定)"
---

## 設定

K3158 の3個の group-preserving distance2 isomorphisms `iso_0,iso_1,iso_2`
(B→S) の間の関係を調べる。任意の pair の合成
`s = iso_j ∘ iso_i^{-1}` は27 lines 上の置換。

## 結果 (ovoid40_canonical_iso_torsor.py)

- 3 pair の合成はすべて **order3**; その集合は **{s, s²}** (2個)。
- `s` の27 lines 上の cycle type = **3⁹**; その **9個の3-cycle は O の9 planes の
  line-triangles と完全一致**。
- `s` は **O の9 planes をすべて固定** (各 plane の3 lines を3-cycle)。
- 45 planes への作用: **9 fixed + 12 3-cycles**。
- **s ∈ W(E6)**; 27-line `3⁹` と tri45 `9 fixed +12 3-cycles` の cycle type から
  **class C11** (order3, tri45 fixed9) と同定。
- したがって3個の iso は **order3 要素 s の torsor** (s が各 iso を cycle)。
- 検証: pair orders [3,3,3] & {s,s²}, line cycles3⁹, cycles=O planes,
  s fixes O planes, s∈W, plane cycle type, class C11 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3158 と整合)。

## 検証

- ゲート `GQ40TORSOR/*` (run.py)、テスト `Ovoid40TorsorTests`。

## 限界

- s の W(E6) 内の具体的な共役位置/幾何的意味は未同定; cycle type からの同定。
- 独立検証は未依頼。
