---
id: K8085
title: 双対極大面交叉DPの27実11×11終盤での有限状態数校正
kind: computation
status: computed
topics: [residual-games, grundy, search-methods, verification, statistics]
aliases: []
relations:
- type: related
  target: K8032
  note: 既存全称定理の実終盤有限校正。
- type: related
  target: K8056
  note: 同じ凍結27入力を使用。
artifacts:
- path: research/experiments/facet-late11-calibration-20261230/README.md
  role: proof
  note: 既存式の適用と列挙費用の限界。
- path: research/experiments/facet-late11-calibration-20261230/verify.js
  role: verifier
  note: raw SGとBigInt facet交叉商の全状態照合。
- path: research/experiments/facet-late11-calibration-20261230/audit.json
  role: data
  note: 27局面の状態数とnimber。
- path: research/experiments/facet-late11-calibration-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: K8056の凍結27実終盤残余。極大面発見費用を除いた商メモ状態数の有限観測。
evidence: 全6367安全集合の直接SGと独立BigInt facet商一致。853極大面、3742商メモ。
---

K8032の交叉商を凍結実11×11終盤27件へ再実装し、全6367安全状態を3742商キーへ圧縮（41.23%減）。最大110極大面なので固定32-bitの極大面maskでは不足する。極大面列挙はraw oracleを使っており、全経路の速度改善ではない。

[再現・監査](../../experiments/facet-late11-calibration-20261230/README.md)
