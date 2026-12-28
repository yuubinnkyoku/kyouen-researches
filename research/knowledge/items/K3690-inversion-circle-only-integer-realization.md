---
id: K3690
title: "整数反転による一般化円禁止族の真円のみ実現と全点数版の同時同型"
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: related
  target: K0074
  note: "真円のみと直線のみの規則は固定盤では異なるが、任意部分点盤では反転により真円のみへの同型を構成できる。"
- type: related
  target: K3682
  note: "整数せん断による直線のみ族の実現を本項の反転と合成できる。"
artifacts:
- path: research/experiments/inversion-circle-only-realization-20261229/README.md
  role: proof
  note: "中心選択の候補数、座標幅による一様中心、整数化境界。"
- path: research/experiments/inversion-circle-only-realization-20261229/scripts/verify.py
  role: verifier
  note: "整数化後の非共線性と共円・共線行列式を直接照合する。"
- path: research/experiments/inversion-circle-only-realization-20261229/output/audit.json
  role: data
  note: "21盤42像の全三点・四点照合。"
scope: "任意有限有理点盤。整数化後の部分点盤で全点数q≥3の禁止族を同時保存する。固定正方形全盤の同型ではない。"
evidence: "反転の代数と有限交点の数え上げ、Cramer公式、分母の最小公倍数による全称証明。42像で独立整数検査。"
---

# 一般化円禁止族の真円のみ整数実現

任意の有限有理点盤を整数倍・平行移動して $[0,W]^2$ 内の整数点盤とする。$N$ 点の全三点組が定める一般化円を避ける中心は水平直線 $y=W+1$ 上に必ず取れ、整数横座標 $0\le t\le2\binom N3$ のどれかで十分。さらに固定 $t=W+5W^3+1$ でも必ず避けられる。

この中心の反転により一般化円は一般化円に写り、全三点組の像で共線が起こらない。分母の最小公倍数による共通拡大で整数化すれば、元盤の共円または共線条件は像の真円条件と同値になる。したがって任意 $q\ge3$ の禁止族について同一の像で合法手グラフ、Grundy、最大・極大安全集合を保存する。固定中心を用いた座標ビット長は $O(N\log(W+1))$。

[証明・独立監査](../../experiments/inversion-circle-only-realization-20261229/README.md)。
