---
id: K8368
title: 一等方双曲線の外点合同四点入射数の閉式と平方パラメータの厳密最小値
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: extends
  target: K8262
  note: 上位二サイズ分類の一等方双曲線を全点固定し、外点の追加に対する零行列式三点組数を求める。
- type: related
  target: K8266
  note: 等方放物線に対する別の外点入射数公式。
artifacts:
- path: research/experiments/one-isotropic-hyperbola-incidences-20270101/README.md
  role: proof
  note: 対称式、包除、退化分岐、厳密最小の証明。
- path: research/experiments/one-isotropic-hyperbola-incidences-20270101/check.py
  role: verifier
  note: 持ち上げ平面の法線から全外点の三点入射数を独立列挙。
- path: research/experiments/one-isotropic-hyperbola-incidences-20270101/output.txt
  role: data
  note: p=5,13,17,29,37 の全k・77,088外点。
- path: research/experiments/one-isotropic-hyperbola-incidences-20270101/independent.cpp
  role: verifier
  note: 元の直交座標による四点行列式を直接評価。
- path: research/experiments/one-isotropic-hyperbola-incidences-20270101/independent-output.txt
  role: data
  note: 6素数、13,910外点、59,649,072行列式。
scope: p≡1 mod4 の素数p≥5、k≠0、等方座標u=x+iy,v=x−iyの固定双曲線 v=u+k/u の全p−1点と外点。整数格子やゲームではない。
evidence: 三次多項式の係数比較・包除・二重根分岐による証明、独立2実装。
---

外点 P=(r,s) は r(s−r)≠k。n=p−1、λ=(r−s)/k、I は指示関数、χ は二次指標とする。以下の根数は非零の相異なる根を数える。

- A₀=n−I(λ≠0)−I(r≠0)、B₀=n−I(r≠0)−I(r≠0 ∧ rs≠k)、J=1+χ(s²−4k)。
- a,b,H は順に λX²+2X−r、X²−2rX+rs−k、λX³+3X²−3rX+rs−k の根数。
- T=n²−A₀−B₀+pJ、E=n−a−b+pI(s²=4k)。

外点と合同四点行列式が零をなす無順序の相異なる三点組数は N=(T−3E+2H)/6。固定次数の根数を gcd(f,Xᵖ−X) と零根の除外で求めれば一外点につき O(log p) 体算術。

p≥13 で k が平方なら全外点における厳密最小は (p−4)(p−5)/6 であり、達成外点は s²=4k, r∈{0,s,s/4} の6点に限る。k が非平方なら N≥(p−1)(p−6)/6>0（厳密最小は未主張）。よって p≥13 ではどちらも全双曲線を四点行列式非零のまま外点追加できない。p=5に同じ結論を外挿しない。

[証明・独立検査](../../experiments/one-isotropic-hyperbola-incidences-20270101/README.md)
