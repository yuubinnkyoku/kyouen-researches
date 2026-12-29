---
id: K8081
title: 誘導P3強制類による多項式時間の半順序証明書ゲート
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K8064
  note: 上限制順序列挙を多項式時間の候補生成と独立証明書確認へ変更。
artifacts:
- path: research/experiments/poset-exception-core-20261230/README.md
  role: proof
  note: 受理時の正確性・計算量・完全性非主張。
- path: research/experiments/poset-exception-core-20261230/verify.js
  role: verifier
  note: 強制類の生成と全三点検証・独立mex。
- path: research/experiments/poset-exception-core-20261230/audit.json
  role: data
  note: 実350根および一手後照合。
scope: 有限二点禁止残余の安全対グラフ。認定時のみ厳密。一般比較可能グラフ認識の完全性・DFPN時間改善は未主張。
evidence: 全推移条件検証、実131認定局面と663子の独立SG一致。
---

残存無向辺の誘導P3が強制する向きの類を繰り返し除去し、元の辺集合上で推移性を厳密に検証する。実装はO(n²m+n³)時間でYES証明書を生成またはUNKNOWNを返す。受理した場合のみK8064のO(n³)区間DPを使用する。実11×11終盤の350根および一手後のうち二点辺のみ153件、認定131件（既存130件）、子663件（既存654件）ですべて独立mexと一致。22件のUNKNOWNを否定と解釈しない。

[証明と監査](../../experiments/poset-exception-core-20261230/README.md)
