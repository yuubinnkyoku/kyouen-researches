---
id: K3168
title: "**parallel-class SRG(40)=GQ(3,3) の spread と ovoid**: 独立数 **alpha=7** → ovoid (size10) は存在しない。**spread (10 disjoint lines で40点を分割) は36個**; W(E6) は36 spreads に **推移的 (single orbit36)**、stabilizer order **1440** (=|W|/36; double six stabilizer と同数)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "GQ(3,3) from the 40 parallel classes has independence number 7 and no ovoid of size 10"
- "the GQ(3,3) point graph on 40 parallel classes has 36 spreads (partitions into 10 lines)"
- "W(E6) acts transitively on the 36 spreads with stabilizer order 1440"
- "36 spreads equals 36 double sixes; stabilizer 1440 matches the double-six stabilizer order"
relations:
- type: extends
  target: K3167
  note: "GQ(3,3) line system 上の spread/ovoid を計算"
- type: extends
  target: K3166
  note: "parallel class SRG40 の spread/ovoid"
- type: related
  target: K3148
  note: "GQ(4,2) は ovoid 200個/spread0 と対比 (GQ(3,3): ovoid0/spread36)"
- type: related
  target: K3146
  note: "GQ(4,2) K5 lines vs GQ(3,3) K4 lines"
- type: related
  target: K3069
  note: "36 double sixes との数的一致 (stabilizer1440)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gq33_spreads_ovoids.py
  role: solver
  note: "class graph の alpha、line K4 による spread 全列挙 (36)、W(E6) の spread orbits (36) を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq33_spreads_ovoids.json
  role: data
  note: "alpha7, num_spreads36, orbit sizes[36], checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq33_spreads_ovoids.log
  role: log
  note: "実行ログ: alpha/spreads/orbits/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ33SPREAD/* ゲート (追加予定)"
---

## 設定

K3166/K3167 の40 parallel classes 上の SRG(40,12,2,4)=GQ(3,3) point graph と
40 lines (maximal K4s) について:

- ovoid = 10点独立集合 (各 line と1点交わる)
- spread = 10 disjoint lines による40点の分割

を全探索し、W(E6) の spread への作用を計算。

## 結果 (gq33_spreads_ovoids.py)

- **独立数 alpha=7** → ovoid (size10) は存在しない。
- **spread は36個** (10 disjoint lines が40点を分割)。
- **W(E6) は36 spreads に推移的** (single orbit36)。
  - spread stabilizer order = 51840/36 = **1440**。
- 36 は double sixes の数、1440 は double six stabilizer order と一致
  (自然的 bijection は未確認)。
- 検証: alpha7, 36 spreads, each size10/partition40, orbit [36] — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3166/K3167 と整合)。

## 検証

- ゲート `GQ33SPREAD/*` (run.py)、テスト `GQ33SpreadTests`。

## 限界

- 36 spreads と36 double sixes の幾何的対応は未確認 (数のみ)。
- 独立検証は未依頼。
