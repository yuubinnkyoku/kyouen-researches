---
id: K3167
title: "**40 parallel classes の SRG(40,12,2,4) は GQ(3,3) line system を持つ**: clique 数 **K3=160, K4=40, K5=0**; Bron–Kerbosch maximal cliques は **40個の K4** のみ。各 vertex は **4 lines** 上、各 edge は **unique K4**、40 K4s が全240 edges を覆う → **GQ(3,3) (40 points, 40 lines of size4)** の point graph と line system。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 40 parallel-class SRG(40,12,2,4) has 40 maximal K4s (GQ(3,3) lines); K3=160, K4=40, no K5"
- "every class (point) lies on 4 lines and every edge lies in a unique line of the GQ(3,3) point graph"
- "the parallel-class graph carries the GQ(3,3) line structure: 40 lines of size4, each point on4 lines"
relations:
- type: extends
  target: K3166
  note: "parallel class graph SRG(40,12,2,4) の line system (40 K4s) を明示"
- type: extends
  target: K3153
  note: "元の SRG(40,12,2,4)=GQ(3,3) の clique/line 構造と一致"
- type: related
  target: K3146
  note: "GQ(4,2) の K5 line system と対比 (GQ(3,3) は K4)"
- type: related
  target: K3165
  note: "40 parallel classes の点集合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid_parallel_class_lines.py
  role: solver
  note: "class graph の K3/K4/K5, maximal cliques (Bron–Kerbosch), vertex/edge の K4 coverage を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_parallel_class_lines.json
  role: data
  note: "clique_counts {3:160,4:40,5:0}, maximal {4:40}, K4s, vertex/edge counts, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid_parallel_class_lines.log
  role: log
  note: "実行ログ: counts/max/coverage/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40PARLINES/* ゲート (追加予定)"
---

## 設定

K3166 の40 parallel classes 上の SRG(40,12,2,4) (typeB adjacency) は GQ(3,3) の
point graph と同型。GQ(3,3) の line は maximal K4 であるはずなので、class graph の
clique を列挙し line system を検証する。

## 結果 (ovoid_parallel_class_lines.py)

- clique 数: **K3=160**, **K4=40**, **K5=0**。
- **Bron–Kerbosch maximal cliques = 40個の K4 のみ** (size 分布 {4:40})。
- 各 vertex (class) は **4 lines** 上; 各 edge は **unique K4** に属す;
  40 K4s が全 **240 edges** を覆う。
- よって **GQ(3,3) (40 points, 40 lines of size4, 各 point 4 lines)** の
  point graph + line system。
- 検証: clique counts160/40/0, maximal40 K4, vertex4, edge unique, edges240 —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3153/K3166 と整合)。

## 検証

- ゲート `GQ40PARLINES/*` (run.py)、テスト `ParallelClassLineTests`。

## 限界

- line system の個別同定 (元の40-orbit ovoids の4-cliques との対応) は数のみ。
- 独立検証は未依頼。
