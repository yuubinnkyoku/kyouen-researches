---
id: K3146
title: "**tritangent-plane graph の clique 構造**: 45 tritangent planes の line 共有 graph で、**clique 数 K3=270, K4=135, K5=27**。**27 個の K5 はちょうど27 lines に属する5 planes の集合**で、**Bron–Kerbosch による maximal clique はすべて size5 の27個** (K4以下は必ず K5 に拡張); **全 edge 270 はちょうど1個の K5 に含まれる** (GQ(4,2) の line)。K3=27·10, K4=27·5 は line K5 内の subset。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the tritangent-plane graph has K3=270, K4=135, K5=27 triangles/4-cliques/5-cliques"
- "the 27 maximal cliques of size 5 are exactly the 27 lines (each line lies in 5 tritangent planes)"
- "every edge of the tritangent-plane graph lies in a unique K5 (GQ(4,2) line)"
- "all maximal cliques are 27 copies of K5; all triangles and 4-cliques lie inside these lines"
relations:
- type: extends
  target: K3131
  note: "SRG(45,12,3,3)=GQ(4,2) point graph の clique 構造 / 27 lines の回収"
- type: related
  target: K3145
  note: "BBᵀ=5I+A の Gram の対角5と line の5 planes が整合"
- type: related
  target: K3142
  note: "27×45 incidence の各 col 3 lines / 各 row 5 planes; K5=line の5 planes"
- type: related
  target: K3137
  note: "distance-transitive rank3 graph の clique"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tritangent_cliques.py
  role: solver
  note: "全 K3/K4/K5 と Bron–Kerbosch maximal cliques を列挙; K5=line sets, maximal=27 K5, edge in unique K5 を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_cliques.json
  role: data
  note: "clique_counts {3:270,4:135,5:27}, maximal distribution {5:27}, K5_equal_lines, edge unique, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_cliques.log
  role: log
  note: "実行ログ: counts/max/K5=lines/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TRICLIQUE/* ゲート (追加予定)"
---

## 設定

K3131 の tritangent-plane graph (45 planes, line 共有, SRG(45,12,3,3)) の
clique 構造を列挙する: 全 K3,K4,K5; Bron–Kerbosch maximal cliques;
27 lines に対応する5-plane集合との比較。

## 結果 (tritangent_cliques.py)

- **clique 数**: K3=**270**, K4=**135**, K5=**27**。
- **27 個の K5 = 各 line に属する5 planes の集合** (line_set と完全一致)。
- **Bron–Kerbosch maximal cliques**: サイズ分布 {5:27}; maximal clique は
  これら27個の K5 のみ (K4以下は必ず K5 に拡張)。
- **全 edge 270 はちょうど1個の K5 に含まれる** (GQ(4,2) の line)。
- K3=27·10, K4=27·5 は各 K5 内の subset (全 triangle/4-clique が line 内)。
- 検証: counts, K5=line sets, maximal only27 K5, edge unique, all edges,
  K4/K3 subset counts — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3131/K3142/K3145 と整合)。

## 検証

- ゲート `TRICLIQUE/*` (run.py)、テスト `TritangentCliqueTests`。

## 限界

- clique 構造のみ; ovoid / spread 等は未計算。
- 独立検証は未依頼。
