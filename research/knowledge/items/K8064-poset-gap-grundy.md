---
id: K8064
title: 比較可能な安全対による鎖区間Grundy表と実残余認定ゲート
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8056
  note: 同じ27実局面の根・一手後に別構造の認定ゲートを適用。
artifacts:
- path: research/experiments/poset-gap-20261230/README.md
  role: proof
  note: 鎖の区間分解と計算量の条件。
- path: research/experiments/poset-gap-20261230/verify.py
  role: verifier
  note: 推移順序の探索と全安全マスクmexによる照合。
- path: research/experiments/poset-gap-20261230/audit.json
  role: data
  note: 実残余と正例の集計。
scope: 二点禁止残余で安全対の推移向き付け証明書がある場合。
evidence: 区間分解証明および独立mexの有限照合。
---

二点禁止残余の安全対が半順序の比較可能対なら、安全集合は鎖。着手で開区間が上下の独立ゲームに分かれるため、区間長順のmexで根と全初手のGrundy値が証明書取得後O(n³)時間・O(n²)空間で求まる。

実11×11終盤27局面の根・一手後350件中、二点禁止のみ153件、認定130件。認定局面とその654子を独立再帰と照合した。順序列挙上限で16件は未判定。認定外の高速性および全探索の改善は主張しない。
