---
id: K8028
title: 一般化円禁止の安全集合がマトロイドとなる完全幾何分類
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: depends_on
  target: K3709
  note: 分割対を横断する四点担い手の七点七禁止四点障害。
- type: related
  target: K3711
  note: 次数容量のマトロイドとは異なる実平面点盤の安全族分類。
artifacts:
- path: research/experiments/circle-safety-matroid-classification-20261229/README.md
  role: proof
  note: 回路除去と劣モジュラ性、七点障害による証明。
- path: research/experiments/circle-safety-matroid-classification-20261229/scripts/verify.py
  role: verifier
  note: 整数行列式、回路除去、増大公理の独立照合。
- path: research/experiments/circle-safety-matroid-classification-20261229/output/audit.json
  role: data
  note: 717盤の2151閾値条件監査。
- path: research/experiments/circle-safety-matroid-classification-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "任意有限相異実平面点盤、q≥4、真円または直線のq点を禁止。"
evidence: "回路除去公理、rank劣モジュラ性、一般化円三点一意性、既証七点上限、グラフマトロイド。"
---

q≥5 では安全集合族がマトロイドである必要十分条件は q 点以上を含む全担い手が互いに素であること。q=4 では担い手の交差連結成分が単一担い手、または m≥3 個の互いに素な二点対 P_i の全合併 P_i∪P_j (i≠j) からなる型に限る。前者は一様 U_(q−1,N)、後者は K_(2,m) のグラフマトロイド、残りの点は自由。安全集合 S の Grundy 値は (rank−|S|) mod 2。

[証明・再現](../../experiments/circle-safety-matroid-classification-20261229/README.md)
