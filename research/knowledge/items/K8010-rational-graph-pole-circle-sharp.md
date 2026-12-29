---
id: K8010
title: 実単純極m個を持つ有理グラフの最大円交点数2m+2と任意mの整数等号構成
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K3664
  note: 双曲線の積条件とは別に有理関数グラフ全体の円交点上限・鋭さを極構造から扱う。
artifacts:
- path: research/experiments/rational-graph-pole-circle-sharp-20261229/README.md
  role: proof
  note: 円多項式の次数、各極区間の中間値、円上の有理補間と符号交代。
- path: research/experiments/rational-graph-pole-circle-sharp-20261229/scripts/verify.py
  role: verifier
  note: Fraction線形代数・Sturm連鎖・整数証人の直接監査。
- path: research/experiments/rational-graph-pole-circle-sharp-20261229/output/audit.json
  role: data
  note: 24補間盤および144大円の根数監査。
scope: "m≥1、実多項式P,Q互いに素、deg Q=m, deg P≤m+1, Qはm個の相異なる実根。整数等号はmごとに別の有理係数P,Qを構成。"
evidence: "次数上界・全実極の各枝における中間値・過剰補間点による共通因子排除・符号交代と次数飽和。精密有理算術監査。"
---

実単純極m個を持つ有理グラフ $y=P(x)/Q(x)$（$deg Q=m,deg P\le m+1$）は実円と高々2m+2点で交わる。任意固定中心に対し十分大きい全半径で上限に達する。直線との交点上限はm+1なので全q≥2m+3点禁止の有限部分盤では全点安全。

さらに任意mに対し、円上の有理点2m+2個をx順にy符号交代で選び、同型の有理関数へ補間するとP,Qは互いに素で全分母根が単純実極となる。整数相似によって2m+2格子点共円の鋭い証人も得られる。

任意の既定有理グラフについて整数等号点が存在するという主張はしない。

[証明・監査](../../experiments/rational-graph-pole-circle-sharp-20261229/README.md)
