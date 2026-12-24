---
id: K3152
title: "**GQ(4,2) ovoid 200個の intersection numbers**: 40-orbit O は same40 (39個) と {1×27, 3×12}、other160 と {0×40, 2×108, 6×12}; 160-orbit O は same160 (159個) と {0×21, 1×81, 3×30, 4×27}、other40 と {0×10, 2×27, 6×3}。全 C(200,2)=19900 pairs の intersection 分布は **0:3280, 1:7020, 2:4320, 3:2640, 4:2160, 6:480** (5,7,8 なし)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "ovoid intersection distribution splits by W-orbit: 40-orbit same intersections 1 (27) and 3 (12); 160-orbit same intersections 0 (21),1 (81),3 (30),4 (27)"
- "40-orbit vs 160-orbit ovoid intersections: 0 (40),2 (108),6 (12) for one direction and 0 (10),2 (27),6 (3) for the other"
- "global intersection numbers of the 200 GQ(4,2) ovoids: 0:3280,1:7020,2:4320,3:2640,4:2160,6:480"
- "no two GQ(4,2) ovoids meet in 5, 7 or 8 points"
relations:
- type: extends
  target: K3148
  note: "ovoid 200個 (2 orbits 40,160) の相互 intersection 分布"
- type: extends
  target: K3149
  note: "orbit/stabilizer 構造と整合; 40-orbit O の same/other 分布"
- type: related
  target: K3131
  note: "GQ(4,2) point graph の独立集合 (ovoid) の交差"
- type: related
  target: K3146
  note: "line K5s; ovoid は各 line と1点で交わる"
- type: related
  target: K3150
  note: "ovoid stabilizer invariants と合わせた2 orbit の区別"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid_intersections.py
  role: solver
  note: "200 ovoids を列挙し W-orbit labels を計算; 40/160 代表の same/other intersection 分布と global pair distribution を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_intersections.json
  role: data
  note: "splits_by_orbit, same_other, global_pair_intersections, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_intersections.log
  role: log
  note: "実行ログ: 40/160 splits/global/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQOVINT/* ゲート (追加予定)"
---

## 設定

K3148 の200 GQ(4,2) ovoids (W(E6)-orbits 40,160) の相互 intersection の
大きさ `|O∩O'|` の分布を、O の orbit と O' の orbit (same/other) に分けて計算。

## 結果 (ovoid_intersections.py)

- **O in 40-orbit**:
  - same 40-orbit (39個): **1×27, 3×12**
  - other 160-orbit: **0×40, 2×108, 6×12**
- **O in 160-orbit**:
  - same 160-orbit (159個): **0×21, 1×81, 3×30, 4×27**
  - other 40-orbit: **0×10, 2×27, 6×3**
- **全 C(200,2)=19900 pairs の分布**:
  **0:3280, 1:7020, 2:4320, 3:2640, 4:2160, 6:480**
  (intersection 5,7,8 は現れない)。
- 検証: 4 split distributions, row sums199, global distribution, pairs19900,
  no 5/7/8 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3149 と整合)。

## 検証

- ゲート `GQOVINT/*` (run.py)、テスト `OvoidIntersectionTests`。

## 限界

- 2 orbit 間 intersection と global 分布; 3つ以上の ovoid の triple intersection は未計算。
- 独立検証は未依頼。
