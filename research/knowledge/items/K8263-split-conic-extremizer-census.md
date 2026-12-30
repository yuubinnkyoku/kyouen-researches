---
id: K8263
title: 分裂素数p≥13の単一二次曲線に支えられる合同安全なp点・p−1点集合の座標別厳密計数
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: extends
  target: K8262
  note: 二大達成族の形から座標集合そのものを厳密計数。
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
scope: p≡1 mod4、p≥13、単一アフィン二次曲線で合同認証できる座標集合。対称性で割らない。
evidence: 明示二次曲線とVandermonde、次数2の写像の対合、全小有限検査。
---

p点の集合は2p²(p−1)通り、p−1点は2p²(p−1)(2p−1)通り。大きさp−1では極値放物線から一点を消すものと完全な一等方双曲線を分ける。異なる既約二次曲線の共通点は高々4点なので、座標集合として二重に数えない。p=13では4,056と101,400に一致。

[証明・独立全数検査](../../experiments/split-conic-high-capacity-20261231/README.md)
