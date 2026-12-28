---
id: K3708
title: 辺被覆型共円安全複体がマトロイドとなるグラフの完全特徴付けと全局面Grundy公式
kind: proposition
status: proved
topics: [geometry, variants, grundy, maximal-safe, verification]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "直線交点容量の整数共円盤実現。"
- type: extends
  target: K3692
  note: "極大安全面の長さの一様性より強い交換公理を分類する。"
artifacts:
- path: research/experiments/edge-cover-matroid-20261229/README.md
  role: proof
  note: "極小禁止集合と回路消去による全称分類、直和分解およびGrundy値公式。"
- path: research/experiments/edge-cover-matroid-20261229/scripts/verify.py
  role: verifier
  note: "全小グラフの直接交換公理、rankおよび全局面mexの独立検査。"
- path: research/experiments/edge-cover-matroid-20261229/output/audit.json
  role: data
  note: "全n=2..5無孤立単純グラフ、C4対照。"
scope: "有限無孤立単純グラフ全般、幾何実現は最大次数4以下のK3692型既占有固有点付き部分盤。"
evidence: "回路消去による必要条件・一様マトロイド直和による十分条件の全称証明、有限交換・mex監査。"
---

# 辺被覆型共円安全複体のマトロイド分類

無孤立有限単純グラフ $G=(V,E)$ について、$K=\{S\subseteq E:E\setminus S\text{ が辺被覆}\}$ とする。葉に接続する辺を $L$、次数2以上で葉に隣接しない頂点を $A$ とする。

$K$ がマトロイド独立集合族であるための必要十分条件は、$G[A]$ の各辺が $G$ の孤立三角形連結成分に属すること。

このとき $K$ は、ループ集合 $L$、三角形成分の $U_{1,3}$、残りの各 $v\in A$ の辺星 $U_{d(v)-1,d(v)}$、それ以外の辺のコループの直和。孤立三角形成分数を $t$ とすると rank $r=m-|L|-|A|+t$ で、安全面 $S$ のGrundy値は $(r-|S|)\bmod 2$。

C4 は極大安全面のサイズがすべて等しいがマトロイドではない。一般の共円盤・標準全格子盤の分類ではない。

[証明・監査](../../experiments/edge-cover-matroid-20261229/README.md)
