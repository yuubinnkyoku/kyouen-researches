---
id: K8063
title: 動的交換可能衝突点の枝削減は実11×11残余DAGの大幅縮小を保証しない
kind: computation
status: computed
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K0344
  note: 既証明の交換可能class kernelを各状態で繰り返す有限校正。
- type: related
  target: K8056
  note: 同じ凍結27終盤入力で比較。
artifacts:
- path: research/experiments/dynamic-conflict-twin-20261230/README.md
  role: proof
  note: mex保存と有限観測の限界。
- path: research/experiments/dynamic-conflict-twin-20261230/verify.py
  role: verifier
  note: 独立占有集合mex照合。
- path: research/experiments/dynamic-conflict-twin-20261230/audit.jsonl
  role: data
  note: 27局面の有限比較。
- path: research/experiments/dynamic-conflict-twin-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: K8056の実11×11終盤27局面の全候補subset mex。動的kernelの時間改善や一般DAG上界は主張しない。
evidence: 独立subset mexに全27根SG一致。2334枝削減に対して訪問状態6367から6320へ。
---

全残余clutterを保存する二点交換で互いに同時取得不能な点の代表だけを各状態で選ぶ。既存K0344の特殊な動的適用として正確だが、凍結27実盤で2334枝を省いても転置が残るため記憶された状態数は6367→6320（0.74%減）に留まる。根のみの縮小は1/27。探索枝数の減少をそのまま状態DAGや時間の短縮とみなすことは不適切である。

[監査](../../experiments/dynamic-conflict-twin-20261230/README.md)
