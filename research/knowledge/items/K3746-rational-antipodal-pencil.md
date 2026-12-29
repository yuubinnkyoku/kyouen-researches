---
id: K3746
title: "共通元を持つ射影鉛筆対蹠倍化の整数共円実現と容量"
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations: []
artifacts:
- path: research/experiments/rational-antipodal-pencil-20261229/README.md
  role: proof
  note: "有理大円パラメータ、非零行列式、有限格子回避、有理立体射影、容量。"
- path: research/experiments/rational-antipodal-pencil-20261229/scripts/verify.py
  role: verifier
  note: "有理球面生成と整数像の行列式による検査。"
- path: research/experiments/rational-antipodal-pencil-20261229/output/audit.json
  role: data
  note: "固定種の有限監査。"
scope: "共通元oと互いに素な群A_jの各元を二点に倍化する整数部分盤。全q≥4で同一盤。一般の射影配置の整数化は未保証。"
evidence: "有理大円の一変数非零性と有限格子回避。有理Householder・立体射影・共通分母倍による整数化。"
---

任意の正整数列 m_j に対し、共通元oと互いに素な群A_j（各m_j元）を各元二点に倍化した整数共円部分盤を実現できる。相異q点（q≥4）が共円 iff 元が高々2種類、又は一つの {o}∪A_j に属する。共線三点なし。同一の盤で全q≥4。

共通対蹠点±eを通る有理大円の開弧をパラメータ化し、非意図三方向従属・四元符号の共面を多項式格子で一括回避。有理極と有理Householderにより立体射影・整数化できる。

q4容量は二石元なし、共通元二石、群jの一元二石の最大候補を比較する厳密式を得る（証明参照）。

[対蹠倍化の一般実座標定理](K3741-projective-antipodal-circle-realization.md) の整数性未保証部分の特殊鉛筆族を解決したもの。任意射影配置には拡張していない。

[証明と独立監査](../../experiments/rational-antipodal-pencil-20261229/README.md)
