---
id: K8262
title: 分裂素数の単一二次曲線上の合同認証容量はp、p≥13の上位二サイズは等方放物線・一等方双曲線に限る
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: extends
  target: K0096
  note: 等方放物線の既知達成例から、全二次曲線における等号と次点を分類。
- type: related
  target: K8257
  note: 惰性素数の単一二次曲線容量との区別。
artifacts:
- path: research/experiments/split-conic-high-capacity-20261231/README.md
  role: proof
  note: 全証明、文献、適用範囲。
- path: research/experiments/split-conic-high-capacity-20261231/scripts/census13.cpp
  role: verifier
  note: 元の座標で全射影係数を列挙した独立検査。
- path: research/experiments/split-conic-high-capacity-20261231/output/census13.json
  role: data
  note: 402234の方程式、46460924四点検査。
- path: research/experiments/split-conic-high-capacity-20261231/scripts/exception5.py
  role: verifier
  note: p=5の退化含む全3906方程式の例外監査。
- path: research/experiments/split-conic-high-capacity-20261231/output/exception5.json
  role: data
  note: 小素数の最大値の有限検査。
- path: research/experiments/split-conic-high-capacity-20261231/scripts/independent.py
  role: verifier
  note: p=5全数・p=17新規60曲線の独立検査。
- path: research/experiments/split-conic-high-capacity-20261231/output/independent.json
  role: data
  note: p=5全数・p=17新規60曲線の独立検査。
scope: 分裂素数p、単一の非零な次数2以下の方程式。全整数格子やゲームの上界でない。
evidence: 明示二次曲線とVandermonde、次数2の写像の対合、全小有限検査。
---

p≡1 mod4では単一アフィン二次曲線上の四点合同非零認証の最大はp。p≥13でp点なら等方放物線の全点、p−1点ならその一点削除、または等方漸近方向をちょうど一つもつ双曲線の全点に限る。他の滑らかな非等方二次曲線は二点を通る円束を曲線へ制限して得られる次数2写像から (p+7)/2 以下。p=5では全方程式直接検査で最大5、達成形の一般分類は主張しない。

[証明・独立全数検査](../../experiments/split-conic-high-capacity-20261231/README.md)
