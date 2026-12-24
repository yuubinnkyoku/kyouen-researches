---
id: K3147
title: "**GQ(4,2) の ovoid と spread**: 45 tritangent-plane points / 27 lines の GQ(4,2) で **ovoid (各 line と1点で交わる9点集合) は200個**; W(E6) は ovoid に **2 orbit (size 40 と160)** を持つ (stabilizer order 1296 と324); 各 plane は 40-orbit の **8** 個・160-orbit の **32** 個 (計40) の ovoid に含まれる。**spread (9 lines による45点の分割) は存在しない** (line K5 による exact cover を全探索して0)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "GQ(4,2) has 200 ovoids: W(E6) orbits of sizes 40 and 160 with stabilizer orders 1296 and 324"
- "each tritangent plane lies in 40 ovoids: 8 from the 40-orbit and 32 from the 160-orbit"
- "GQ(4,2) has no spread: the 45 tritangent planes cannot be partitioned into 9 of its 27 lines"
- "ovoids are independent sets of size 9 in the tritangent-plane graph SRG(45,12,3,3)"
relations:
- type: extends
  target: K3146
  note: "27 maximal K5=lines を使い、GQ(4,2) の ovoid (9点独立集合) / spread (9 lines exact cover) を計算"
- type: extends
  target: K3131
  note: "SRG(45,12,3,3)=GQ(4,2) point graph の ovoid/spread"
- type: related
  target: K3137
  note: "distance-transitive graph の independent set / ovoid"
- type: related
  target: K3130
  note: "45 planes の W 作用 (transitive); ovoid orbits と比較"
- type: related
  target: K3129
  note: "plane41 は 40-orbit の8個 +160-orbitの32個の ovoid 上"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gq_ovoids_spreads.py
  role: solver
  note: "独立集合 size9 を全列挙 (200 ovoids), 各 line と1点交わることを検証; W orbits [40,160], per-plane counts 8/32; exact cover で spread0 を確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq_ovoids_spreads.json
  role: data
  note: "num_ovoids200, ovoid_examples, W_orbit_sizes [40,160], per_plane 8/32, stabilizers1296/324, num_spreads0, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq_ovoids_spreads.log
  role: log
  note: "実行ログ: ovoids/orbits/per plane/spreads/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQOVOID/* ゲート (追加予定)"
---

## 設定

K3131/K3146 の GQ(4,2) (45 tritangent planes = points, 27 lines = maximal K5s)
について:

- **ovoid** = 9 点集合で各 line とちょうど1点で交わる (collinearity graph の
  independent set of size9);
- **spread** = 9 lines が45点を分割する (line K5 による exact cover)。

## 結果 (gq_ovoids_spreads.py)

- **ovoid は200個**; 全 ovoid が 27 lines 各々と1点で交わることを確認。
- **W(E6) の ovoid への orbits は size 40 と160**:
  - 40-orbit: stabilizer order **1296**;
  - 160-orbit: stabilizer order **324**。
- 各 plane を含む ovoid 数:
  - 40-orbit から **8**; 160-orbit から **32**; 合計 **40** (全 plane で一定)。
- **spread は0個** (line K5 による exact cover を全探索)。
- 検証: ovoid200, line 交差, orbits [40,160], per-plane 8/32, total40,
  stabilizers, spread0 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3131/K3146 と整合)。

## 検証

- ゲート `GQOVOID/*` (run.py)、テスト `GQOvoidSpreadTests`。

## 限界

- 40-orbit の幾何的特徴付け (どの ovoid か) は未同定; orbit size/stabilizer のみ。
- 独立検証は未依頼。
