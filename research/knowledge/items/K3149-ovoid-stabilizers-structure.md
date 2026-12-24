---
id: K3149
title: "**GQ(4,2) ovoid の2 orbit の stabilizer 構造**: 40-orbit の stabilizer order **1296**、160-orbit は **324**。両方とも9 ovoid points に推移的、27 lines にも推移的。**45 planes への orbits: 40-orbit stabilizer は 9+36、160-orbit stabilizer は 9+9+27**。element-order distributions: 1296 = {1:1,2:117,3:98,4:54,6:450,8:324,9:144,12:108}; 324 = {1:1,2:63,3:44,6:180,9:36}。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 40-orbit ovoid stabilizer has order 1296 and orbits 9+36 on the 45 planes; the 160-orbit ovoid stabilizer has order 324 and orbits 9+9+27"
- "both GQ(4,2) ovoid stabilizers are transitive on the 9 ovoid points and on the 27 lines"
- "stabilizer order distributions: 1296 {1:1,2:117,3:98,4:54,6:450,8:324,9:144,12:108}; 324 {1:1,2:63,3:44,6:180,9:36}"
relations:
- type: extends
  target: K3148
  note: "ovoid の2 orbit (40,160) の stabilizer 構造を計算"
- type: related
  target: K3131
  note: "GQ(4,2) point graph の ovoid"
- type: related
  target: K3130
  note: "45 planes の W 作用; stabilizer orbits 9+36 / 9+9+27"
- type: related
  target: K3146
  note: "ovoid は各 line K5 と1点で交わる; stabilizer は27 lines に推移的"
- type: related
  target: K3141
  note: "plane41 stabilizer W(F4) order1152 との対比 (ovoid stabilizer 1296/324)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid_stabilizers.py
  role: solver
  note: "200 ovoids を列挙し W-orbits の reps を取得; stabilizer の order distribution, 45 planes/27 lines/9 points への orbits を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_stabilizers.json
  role: data
  note: "reps {40,160}: representative, stabilizer_order, order_distribution, orbits_on_45_planes, orbits_on_27_lines, orbits_on_9_ovoid_points, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_stabilizers.log
  role: log
  note: "実行ログ: orders/plane orbits/point orbits/line orbits/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQOVSTAB/* ゲート (追加予定)"
---

## 設定

K3148 の 200 ovoids は W(E6) の2 orbits (size 40,160) をなす。
各 orbit の代表 ovoid O に対し、stabilizer S={g∈W:gO=O} を全列挙し、
order distribution、45 planes への orbits、27 lines への orbits、O の9点への
orbits を計算する。

## 結果 (ovoid_stabilizers.py)

| orbit size | \|S\| | 45 planes orbits | 9 ovoid points | 27 lines | element orders |
|---:|---:|---|---|---|---|
| **40** | **1296** | **9+36** | transitive (9) | transitive (27) | 1:1, 2:117, 3:98, 4:54, 6:450, 8:324, 9:144, 12:108 |
| **160** | **324** | **9+9+27** | transitive (9) | transitive (27) | 1:1, 2:63, 3:44, 6:180, 9:36 |

- 両 stabilizer とも O の9点に推移的、27 lines にも推移的。
- **45 planes への orbits が両 orbit を区別**: 40-orbit は 9+36、
  160-orbit は 9+9+27。
- 検証: orders1296/324, order distributions, plane orbits, 9-point transitive,
  27-line transitive — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3146 と整合)。

## 検証

- ゲート `GQOVSTAB/*` (run.py)、テスト `OvoidStabilizerTests`。

## 限界

- stabilizer の抽象群構造 (1296/324 の同定) は未計算; order distribution のみ。
- 独立検証は未依頼。
