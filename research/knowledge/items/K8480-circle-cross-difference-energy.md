---
id: K8480
title: 同一円上の二集合の平行移動交差数と加法エネルギーは対蹠点の個数で厳密に決まる
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: related
  target: K8180
  note: 二円交点の鏡映の利用という共通点。ここでは同一円上の二部分集合の平行移動と差の重複を扱う。
- type: related
  target: K8460
  note: 格子円の算術という接点。整数係数接線の本数とは別の円周点集合の差構造。
artifacts:
- path: research/experiments/circle-cross-difference-energy-20270102/proof.md
  role: proof
  note: 共通弦からの全称証明と自己差の極値。
- path: research/experiments/circle-cross-difference-energy-20270102/check.py
  role: verifier
  note: 全順序差の直接計数、重複差の集合一致、部分集合の最大サイズを検算。
- path: research/experiments/circle-cross-difference-energy-20270102/output.txt
  role: data
  note: 131392部分集合対、712全格子円、2848追加部分集合対、半格子中心と非半格子中心。
scope: 同じ正半径の実平面円に含まれる任意の有限集合A,B。格子点に限らない。非零差を数える。円の全格子点の極値には全円周点の取得が必要。
evidence: 二円の共通弦と対蹠写像による全称証明。独立有限計数。
---

円の中心c、対蹠写像J(x)=2c−x、D=A∩J(B)、k=|D|、m=Dの非順序対蹠対数、t=|A∩B| とする。r(v)=|A∩(B+v)| はv≠0なら2以下。そのうちr(v)=2の差ベクトル集合は、D内の互いに異なる非対蹠点の非順序対{x,z}にただ一つ対応する v=x+z−2c である。二円の交点が高々2個であることが一意性を保証する。

従って r(v)=2 の個数は H₂=binom(k,2)−m、r(v)=1 の個数は H₁=|A||B|−t−2H₂。交差加法エネルギーΣ_v r(v)²=|A||B|+t(t−1)+2H₂。

特にA=B、n=|A|、m₀=A内の対蹠対数なら H₂=2m₀(m₀−1)、E=2n²−n+4m₀(m₀−1)。非零差がすべて異なる Sidon 部分集合の最大サイズはm₀=0ならn（1通り）、m₀≥1ならn−m₀+1（m₀·2^(m₀−1)通り）。全格子円では2c∉Z²なら全点がSidon、2c∈Z²で非空なら対蹠対がn/2組あり最大サイズn/2+1。

x²+y²=25の全12点では最大7点・192通り・E=396。独立Astraの4096部分集合検算と親のPython差の直接計数で一致。学術的初出・他の円にまたがる一般化・ゲーム勝敗や探索の改善は主張しない。

[証明・検算](../../experiments/circle-cross-difference-energy-20270102/proof.md)
