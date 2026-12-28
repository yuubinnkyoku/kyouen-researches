---
id: K3674
title: "Miquelian反転平面の6点安全局面数：ノルム平方類による三円項の閉式"
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: related
  target: K1253
  note: "小さい反転平面の全局面探索に対し、6点層の安全局面数を全素数冪で閉式化。"
- type: related
  target: K1058
  note: "反転平面盤の定義を用いる。"
artifacts:
- path: research/experiments/inversive-six-point-safe-census-20261229/README.md
  role: proof
  note: "円イベント包除とMöbius正規化後のノルム平方類による三円項の数え上げ。"
- path: research/experiments/inversive-six-point-safe-census-20261229/scripts/verify.py
  role: verifier
  note: "有限体独立構築、円交差全検査、六点集合の列挙。"
- path: research/experiments/inversive-six-point-safe-census-20261229/output/audit.json
  role: data
  note: "q=2,3,4,5,7,8の監査結果。"
scope: "全素数冪qのMiquelian反転平面の六点部分集合。非Miquelianデザインや他の層に閉式を主張しない。"
evidence: "Steiner性と一般化円のノルム方程式に基づく全称証明。小さい6つの体で全円三点性と円対・三円項を照合し、q≤5で全六点集合を独立探索。"
---

# Miquelian反転平面の6点安全局面数

$v=q^2+1,k=q+1,b=qv$ とする。六点集合の悪円（4点以上を含む円）は高々3個であり、安全集合数は

$$S_6(q)=\binom v6-b\sum_{j=4}^6\binom{k}{j}\binom{v-k}{6-j}+\binom v2\binom{q+1}2\binom{q-1}2^2-\binom v2(v-2)H/12$$

となる。ここで $H=q(q-2)^2/2$（偶数 $q$）、$H=(q-1)(q^2-3q+1)/2$（奇数 $q$）。

三円項では六点が3対に分かれ、各二対の和集合が相異なる円になる。Möbius変換で一つ目の対を $\{0,\infty\}$ に固定し、二つ目を $\{1,t\}$ とする。三つ目の対は別方向の $\{uz,wz\}$ であり、共円条件が $uw=t/N(z)$ に等価になる。方向ごとの平方類で閉式を得る。

$q=2,3,4,5,7,8$ で安全局面数は $0,0,0,5200,1254400,9434880$。

[証明と独立検算](../../experiments/inversive-six-point-safe-census-20261229/README.md)。
