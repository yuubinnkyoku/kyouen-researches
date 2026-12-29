---
id: K8065
title: 互いに素な二層正多角形の単一マッチング商
kind: proposition
status: proved
topics: [residual-games, search-methods, verification]
aliases: []
relations:
- type: related
  target: K3653
  note: 同次数に対し互いに素な異次数を扱う。
artifacts:
- path: research/experiments/coprime-ring-matching-20261230/README.md
  role: proof
  note: CRTと合法手商による証明。
- path: research/experiments/coprime-ring-matching-20261230/verify.py
  role: verifier
  note: 独立な全局面mex検査。
- path: research/experiments/coprime-ring-matching-20261230/audit.json
  role: data
  note: 有限盤の比較。
- path: research/experiments/coprime-ring-matching-20261230/MANIFEST.sha256
  role: manifest
  note: 実験ファイルのハッシュ。
scope: 異半径の同心正多角形二層で次数が互いに素、共線も禁止する通常プレイ。
evidence: 平行弦の中国剰余条件とmatching占有数によるmex商、有限独立照合。
---

共鳴位相でも二層の共有弦方向はただ一つ。各層の固定頂点・片端占有辺・両端占有辺の個数だけで全安全局面のGrundy値を高々169商状態で厳密に求める。位相の厳密入力を仮定し、整数演算のビットコストや正方格子全盤への速度保証は含まない。
