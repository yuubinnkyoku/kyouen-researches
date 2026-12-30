---
id: K8194
title: 固定有理半径の全格子弦を平方和の因数分解で疎列挙できる
kind: proposition
status: proved
topics: [geometry, verification, rectangles]
aliases: []
relations:
- type: related
  target: K8004
  note: 有理中心を固定せず全中心並進類を復元する算術列挙。
artifacts:
- path: research/experiments/fixed-radius-divisor-census-20261231/README.md
  role: proof
  note: 平方完成とGaussian素因数分解、算術操作数評価。
- path: research/experiments/fixed-radius-divisor-census-20261231/divisor_census.py
  role: verifier
  note: 直接平方和と固定半径の全弦列挙との有限照合。
- path: research/experiments/fixed-radius-divisor-census-20261231/audit.json
  role: data
  note: 1200殻と1480半径、巨大半径5件。
scope: 既約半径二乗 T=A/B>0 の真円で相異なる3点以上の格子点、全中心並進類。固定次の窓計数にも適用可。
evidence: 平方完成、Gaussian一意分解、初等的約数関数上界と独立直接列挙。
---

格子弦 v、d=|v|²>0 に対し、半径二乗 T=A/B の有理中心円の弦となることは (Bd−2A)²+E²=(2A)² を満たす整数 E の存在と同値。全 d はノルム (2A)² の Gaussian 整数から候補を取り、各 d の平方和を因数分解で生成して復元できる。3点以上の円で漏れはない。

約数関数の上界から d 候補数・全弦数・中心類への点 incidences は A^{o(1)}。試し割り・分裂素数の平方和走査でも A^{1/2+o(1)} 算術操作で列挙でき、[固定半径窓計数](../../experiments/fixed-radius-window-census-20261231/README.md) の矩形二項モーメント掃引にもそのまま接続される。固定分母で先行 O((1+T)log(2+T)) からの指数改善。B が大きい場合は先行法が有利なこともある。ビット多項式時間、全半径・勝敗判定の改善、学術的初出は主張しない。

1200殻の直接平方和と1480半径の全弦法に完全一致。T=10^12 で長さ候補50、3点以上の89中心類356点を取得した（全走査による巨大半径の独立完全性検査ではない）。

[証明と再現](../../experiments/fixed-radius-divisor-census-20261231/README.md)
