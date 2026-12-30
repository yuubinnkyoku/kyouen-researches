---
id: K8137
title: 連続incidenceとクリーク完全memoの実盤比較
kind: computation
status: computed
topics: [residual-games, search-methods, grundy, verification]
aliases: []
relations:
- type: related
  target: K8136
  note: 完全アドレス原理の基本クリーク版を計時。
- type: related
  target: K8132
  note: 4KiB閾値方式との比較。
artifacts:
- path: research/experiments/clique-radix-memo-20261230/README.md
  role: proof
  note: 固定アドレス・実測設計・限界。
- path: research/experiments/clique-radix-memo-20261230/clique.cpp
  role: verifier
  note: 原始mexとクリーク全アドレス照合。
- path: research/experiments/clique-radix-memo-20261230/flat.inc
  role: source
  note: 連続CSRと三種のmemo。
- path: research/experiments/clique-radix-memo-20261230/flatbench.cpp
  role: verifier
  note: 同一順序・配置の比較。
- path: research/experiments/clique-radix-memo-20261230/reuse.cpp
  role: verifier
  note: 初期化再利用の分離比較。
- path: research/experiments/clique-radix-memo-20261230/verify.sh
  role: verifier
  note: 入力ピン・O2・UBSan。
- path: research/experiments/clique-radix-memo-20261230/verify-extra.sh
  role: verifier
  note: 追加圧縮とreset再利用。
- path: research/experiments/clique-radix-memo-20261230/new36.txt
  role: data
  note: 事前条件固定後の第三独立seed。
- path: research/experiments/clique-radix-memo-20261230/new36.json
  role: data
  note: 生成証跡。
- path: research/experiments/clique-radix-memo-20261230/transfer-plan.txt
  role: data
  note: 事前固定recipe。
- path: research/experiments/clique-radix-memo-20261230/summary.txt
  role: data
  note: paired中央値の範囲。
- path: research/experiments/clique-radix-memo-20261230/integration.txt
  role: data
  note: 親再現の時間範囲。
- path: research/experiments/clique-radix-memo-20261230/MANIFEST.sha256
  role: manifest
  note: 全記録のSHA-256。
scope: 固定順Boolean探索、n≤20、各盤新規memo、135凍結/独立seedの小残余。実時間は共有CPUの有限観測、本番・11×11未検証。
evidence: 7020小clutter116416状態と135盤21661状態63283遷移、O2三process・非回復UBSan、親タイミング再実行。
---

静的orderのまま全禁止辺のincidenceをCSR連続列に直接コンパイルし、クリーク完全アドレス・通常subset・4KiB完全タグの比較を行う。旧3標本と新seed4620261230、36盤で配列構築・割当・探索・破棄込み。

新36盤、総枠3,467,648→94,801。Phase44閾値方式からflat cliqueへの全変更は根1.944–2.021倍、根+全初手1.637–1.677倍。配置を同一にしたflat bounded→flat cliqueのみ1.052–1.065倍、1.128–1.158倍。nested clique→flat clique自体が1.867–1.957倍、1.550–1.572倍で主要な改善は配置と準備。従来速度比の乗算不可。

初期化と破棄を除きmemo reset込みの独立比較ではmatched flatBound→flatClique 1.243–1.257倍/1.228–1.277倍。小盤や4KiB超の割当には限界あり。クリーク対の追加coalescingは計時対象ではない。

[実装・再現](../../experiments/clique-radix-memo-20261230/README.md)
