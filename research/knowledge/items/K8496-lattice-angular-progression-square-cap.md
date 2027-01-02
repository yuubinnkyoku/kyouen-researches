---
id: K8496
title: 非単位等角格子円周進行の11×11・12×12正方形での鋭い長さ上界
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: depends_on
  target: K8482
  note: 最初の弦のガウス整数整除条件と既約回転の分母ノルムを利用する。
artifacts:
- path: research/experiments/lattice-angular-progression-grid-cap-20270102/proof.md
  role: proof
  note: 鋭い上界と達成例。
- path: research/experiments/lattice-angular-progression-grid-cap-20270102/check.py
  role: verifier
  note: 9〜12の正方形について座標・弦比を直接列挙。
- path: research/experiments/lattice-angular-progression-grid-cap-20270102/output.txt
  role: data
  note: 順序付き列数と座標集合数。
scope: 相異なる整数格子点の一定角回転列。90度の整数倍回転を除く。一般の共円集合には適用しない。
evidence: K8482の整除条件による証明、達成例、有限列挙。
---

非単位等角回転による相異なる格子円周点列は、11×11格子内で最大4点、12×12格子内で最大5点。5点が収まる最小正方形は12×12。

第一弦 d は長さ L に対し d=β^{L−2}t、N(β)=B、B=5または13以上。
11×11に5点なら B³N(t)≤200 なので B=5、tは単元。
β³の座標差は絶対値2と11となり格子幅10に矛盾。
12×12に6点なら 5⁴>242 に矛盾。
達成例は4点 (8,6),(0,0),(0,10),(8,4) と
5点 (3,11),(5,0),(10,10),(0,5),(11,3)。

全始点対・第二弦からの直接列挙では11×11の4点列1040（座標集合520）、
5点列0、12×12の5点列8（座標集合4）。
[証明と検算](../../experiments/lattice-angular-progression-grid-cap-20270102/proof.md)。
任意の共円点集合の上界やゲームの勝敗、探索高速化、初出は主張しない。
