---
id: K8030
title: 残余禁止超グラフの境界制約和集合によるGrundy計算の指数的状態圧縮
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, variants, verification]
aliases: []
relations:
- type: extends
  target: K8008
  note: 同一型の個数圧縮から異なる型の活性化制約和集合へ。
- type: related
  target: K0622
  note: 頂点被覆による極大配置計数と区別。
- type: related
  target: K0348
  note: 二点禁止の整数共円残余実現。
artifacts:
- path: research/experiments/boundary-clause-union-grundy-20261229/README.md
  role: proof
  note: 全称証明と適用範囲。
- path: research/experiments/boundary-clause-union-grundy-20261229/scripts/verify.js
  role: verifier
  note: 直接探索との独立照合。
- path: research/experiments/boundary-clause-union-grundy-20261229/output/audit.json
  role: data
  note: 実測状態数、時間は参考値。
- path: research/experiments/boundary-clause-union-grundy-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "通常プレイ有限残余禁止超グラフ、全辺が核X外に高々1点、rank q固定。"
evidence: "圧縮mex帰納証明、480盤全38664安全状態の照合、大規模構成族。"
---

各禁止辺が外部に高々一点を持つ核X（k点）と相異なる境界制約b個に対し、核占有集合Cと活性化制約の和集合Bの戦略状態は高々2^(k+b)。自由手は偶奇で処理。二点禁止は3^k。三点禁止k=5,b=10で外部型1023種の1028点族を、直接全探索の安全状態下界2^1023に対し12,625戦略状態で厳密解。固定11×11の高速化は未検証。

[証明・再現監査](../../experiments/boundary-clause-union-grundy-20261229/README.md)
