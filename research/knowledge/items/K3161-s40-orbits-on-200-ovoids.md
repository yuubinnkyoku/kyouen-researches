---
id: K3161
title: "**S_40 (ovoid stabilizer, order1296) の200 ovoids への orbits**: 7 orbits; **|O∩O'|, size, stabilizer = (9,1,1296), (3,12,108), (1,27,48), (2,108,12), (6,12,108), (0,4,324), (0,36,36)**。**intersection0 の40個 (160-orbit) だけが 4+36 に split**; 他の intersection strata は single orbit。sum=200。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the ovoid stabilizer S_40 of order 1296 has 7 orbits on the 200 GQ(4,2) ovoids"
- "S_40 orbit distribution by intersection with O: intersect9 size1, intersect3 size12, intersect1 size27, intersect2 size108, intersect6 size12, intersect0 size4+36"
- "the 40 ovoids disjoint from O split into S_40-orbits of sizes 4 and 36; other intersection strata are single orbits"
- "orbit stabilizer orders of S_40: 1296,108,48,12,108,324,36"
relations:
- type: extends
  target: K3160
  note: "Aut(B)=S_40 の200 ovoids 全体への作用"
- type: extends
  target: K3152
  note: "intersection distribution を S_40 orbits に細分; intersection0 が4+36"
- type: extends
  target: K3148
  note: "200 ovoids (W-orbits40,160)"
- type: related
  target: K3155
  note: "intersection1 の27 ovoids = distance2 orbit size27"
- type: related
  target: K3149
  note: "S_40 (order1296) の stabilizer orbit 構造"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid_stabilizer_orbits.py
  role: solver
  note: "S_40 を列挙し200 ovoids への orbits (size, intersection, representative, stabilizer order) を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_stabilizer_orbits.json
  role: data
  note: "7 orbits, distribution, representatives, stabilizer orders, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_stabilizer_orbits.log
  role: log
  note: "実行ログ: orbits/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40S40ORB/* ゲート (追加予定)"
---

## 設定

40-orbit ovoid O の stabilizer **S_40** (order1296, K3149) の200 ovoids 全体への
作用を orbit 分解する。O との intersection size ごとに分類。

## 結果 (ovoid_stabilizer_orbits.py)

| \|O∩O'\| | S_40 orbit size | stabilizer order |
|---:|---:|---:|
| 9 | 1 (O自身) | 1296 |
| 3 | 12 | 108 |
| 1 | 27 | 48 |
| 2 | 108 | 12 |
| 6 | 12 | 108 |
| **0** | **4** | **324** |
| **0** | **36** | **36** |

- **7 orbits**, sum=200。
- **intersection0 の40個だけが 4+36 に split**; 他の intersection strata は
  single orbit。
- orbit stabilizer order = 1296/size。
- 検証: 7 orbits sum200, distribution, split4+36, other single orbits,
  stabilizer orders — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3152/K3160 と整合)。

## 検証

- ゲート `GQ40S40ORB/*` (run.py)、テスト `S40OrbitTests`。

## 限界

- 4-orbit /36-orbit の幾何的特徴付けは未計算。
- 独立検証は未依頼。
