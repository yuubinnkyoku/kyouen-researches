---
id: K8023
title: 完全グラフ専用葉族による乱貪欲Arc Kaylesの鋭い1/2近似比と母関数
kind: proposition
status: proved
topics: [statistics, variants, strategy-length, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "任意グラフ単位容量の整数共円実現"
- type: related
  target: K8017
  note: "乱貪欲の分布上界とは別の最悪近似比"
artifacts:
- path: research/experiments/random-greedy-pendant-clique-sharp-ratio-20261229/README.md
  role: proof
  note: 全称証明
- path: research/experiments/random-greedy-pendant-clique-sharp-ratio-20261229/scripts/verify.js
  role: verifier
  note: BigInt有理算術による独立有限監査
- path: research/experiments/random-greedy-pendant-clique-sharp-ratio-20261229/output/audit.json
  role: data
  note: 有限監査結果
- path: research/experiments/random-greedy-pendant-clique-sharp-ratio-20261229/MANIFEST.sha256
  role: manifest
  note: SHA256
scope: "一様合法辺乱貪欲マッチング、任意有限単純グラフおよび専用葉完全グラフ族。"
evidence: "極大マッチング充当、閉じた漸化式、母関数・調和数、BigInt監査。"
---

一様乱貪欲の期待手数と最大マッチングサイズの比は任意グラフで1/2以上。完全グラフn頂点に専用葉を付けた族では葉辺数L_nの母関数が( n+1 )P_n=2zP_{n−1}+(n−1)P_{n−2}を満たし、E L_n=log n+γ+log2−1+o(1)。総手数は(n+L_n)/2で、比は期待値・確率ともに1/2へ収束する。

[証明・監査](../../experiments/random-greedy-pendant-clique-sharp-ratio-20261229/README.md)
