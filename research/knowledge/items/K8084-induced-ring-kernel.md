---
id: K8084
title: 共鳴二層正多角形は各層8g点以下の誘導部分盤へ縮約できる
kind: proposition
status: proved
topics: [geometry, grundy, residual-games, verification]
aliases: []
relations:
- type: related
  target: K8083
  note: 共有弦方向による状態商に対し実際の点集合の部分盤を構成。
artifacts:
- path: research/experiments/induced-ring-kernel-20261230/README.md
  role: proof
  note: 匿名成分の三コピー打切りの双方向手対応。
- path: research/experiments/induced-ring-kernel-20261230/verify.py
  role: verifier
  note: 元盤と部分盤の直接mex。
- path: research/experiments/induced-ring-kernel-20261230/audit.json
  role: data
  note: 八盤の全保持局面を照合。
scope: 四点共線または共円が禁手となる異半径の同心二層正多角形・共鳴位相。gは二次数の最大公約数。
evidence: 頂点ラベルの付け替えによる双方向の合法手対応、有限表の独立照合。
---

各層で匿名成分を高々3個と例外成分を残すと各層8g点以下の誘導部分盤になる。占有済み成分を優先して残せば任意安全局面のSGが完全に保存される。
