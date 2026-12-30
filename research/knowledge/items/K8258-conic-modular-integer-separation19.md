---
id: K8258
title: p=19の同じ20点集合で合同非零認証の最大10と整数安全集合の最大17が厳密に異なる
kind: computation
status: computed
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K8257
  note: 合同認証上界を全整数格子上界に外挿できない有限証人。
artifacts:
- path: research/experiments/inert-prime-conic-modular-capacity-20261231/lift19.md
  role: proof
  note: 三つの頂点素禁止四点と唯一の三点削除証人。
- path: research/experiments/inert-prime-conic-modular-capacity-20261231/scripts/lift19.py
  role: verifier
  note: 24項Leibniz行列式・1140削除候補全検査。
- path: research/experiments/inert-prime-conic-modular-capacity-20261231/output/lift19.json
  role: data
  note: 4845四点中整数禁止16、唯一の17点最大集合。
scope: p=19でノルム1トーラスをb=1+iで変形した20点の最小非負整数代表のみ。19×19全盤の最大は主張しない。
evidence: 独立厳密4×4整数行列式、互いに頂点素な三禁止四点、全三点削除。
---

同一の20点集合で合同非零認証の厳密容量10に対し、整数座標の四点行列式で安全な最大集合は17。4845四点中の整数禁止組は16、(10,4),(13,15),(9,15)の削除で全てを被覆し、頂点素な禁止四つ組3つより18以上不可能。1140通りの削除候補ではこの三点が唯一。合同認証が整数安全性の十分条件に留まることの具体的な有限証拠であり、盤全体の上界ではない。

[証明と再現](../../experiments/inert-prime-conic-modular-capacity-20261231/lift19.md)
