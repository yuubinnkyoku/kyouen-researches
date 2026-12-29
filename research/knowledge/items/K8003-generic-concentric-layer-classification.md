---
id: K8003
title: 任意有理方向の多層同心円盤における強制共円・共線四点の完全分類と大層Grundy値
kind: proposition
status: proved
topics: [geometry, variants, grundy, maximum-safe, maximal-safe, verification]
aliases: []
relations:
- type: extends
  target: K3653
  note: 二層正多角形の弦共鳴を任意方向・多層に拡張し、三層以上の退化型を分類
- type: extends
  target: K3696
  note: 一般位置方向だけでなく、固定された任意方向の平行弦・反対方向の強制辺を許す
artifacts:
- path: research/experiments/generic-concentric-layer-20261229/README.md
  role: proof
  note: 多項式恒等性分類、有界半径構成、大層延長定理
- path: research/experiments/generic-concentric-layer-20261229/scripts/verify.py
  role: verifier
  note: 有理点の直接行列式と合法集合の検査
- path: research/experiments/generic-concentric-layer-20261229/output/audit.json
  role: data
  note: 有限監査
- path: research/experiments/generic-concentric-layer-20261229/MANIFEST.sha256
  role: manifest
  note: 実験内容ハッシュ
scope: "有限k層、層ごとに任意の相異なる単位方向、正で相異なる一般位置半径。円および直線禁止。"
evidence: "四点 determinant の非零係数による全称証明、延長の個数上界と有限独立監査。"
---

各層の単位方向集合を固定し、層半径のみ選ぶ。強制禁止四点は (i) 同一層、(ii) 二層から二点ずつかつ平行弦、(iii) 三層以上で原点を通る同一直線上、に限る。有限格子の正整数半径で非強制辺を一括除去でき、有理単位方向なら整数部分盤にできる。q≥5では禁止q集合は一層または同一放射軸に限る。

標準q=4通常プレイでは k≥2 かつ各層8k−5点以上なら全安全局面が全層3点まで延長でき、全局面のGrundy値は (3k−|S|) mod 2。k=1では3点以上で同様。これは十分条件であり鋭さは主張しない。一般位置を欠く特定半径や固定全格子盤にも拡張しない。

[証明・再現監査](../../experiments/generic-concentric-layer-20261229/README.md)
