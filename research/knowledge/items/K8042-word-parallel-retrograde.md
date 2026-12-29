---
id: K8042
title: 共円残余勝敗のビット並列後退固定点と3ビットブロック表による厳密評価
kind: proposition
status: proved
topics: [residual-games, search-methods, verification, grundy, statistics]
aliases: []
relations:
- type: depends_on
  target: K0002
  note: 通常プレイのP/N再帰。
- type: depends_on
  target: K0108
  note: 極小残余禁止辺による安全集合の表現。
- type: related
  target: K0496
  note: 既存共有memo短絡ソルバーとは異なる全部分集合ビット評価。
- type: related
  target: K8039
  note: 同じ凍結終盤で証明移送とは別に比較する。
artifacts:
- path: research/experiments/word-parallel-retrograde-20261230/README.md
  role: proof
  note: 後退固定点とブロック表の全称証明、計算量と実測の限界。
- path: research/experiments/word-parallel-retrograde-20261230/scripts/verify.py
  role: verifier
  note: 全安全状態の独立SG比較、31回の順序交互測定。
- path: research/experiments/word-parallel-retrograde-20261230/scripts/stress.py
  role: verifier
  note: 自由立方体と全二点禁止族のメモリ規模検査。
- path: research/experiments/word-parallel-retrograde-20261230/output/audit.json
  role: data
  note: 凍結18局面と乱数120例の監査・計測。
- path: research/experiments/word-parallel-retrograde-20261230/output/stress.json
  role: data
  note: n16–22のストレス検査。
- path: research/experiments/word-parallel-retrograde-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限禁止集合による一点追加通常プレイ。全称定理と小終盤Python有限実測を区別。標準11×11早期勝敗は対象外。
evidence: 局面高さ帰納、ビット表の逆順計算、120乱数超グラフと18凍結11×11終盤の独立全SG監査。
---

安全subsetビット集合A、Pへの一手前集合predを用い、P_0=N_0=空から N_k=A∩pred(P_{k−1}), P_k=A\pred(A\N_k) と更新する。両集合は単調・排反・正しい。最大追加手数hならh+1回以内に全確定し、問い合わせが確定すれば途中停止可能。ランクr、禁止辺数m、合法残余点n、word幅wで O((rm+n(h+1))ceil(2^n/w)) word演算（マスク構築を除く）。指数メモリの制約あり。18凍結11×11終盤と120乱数超グラフで全安全状態のSGと一致。Python raw memo比の実測は別途有限観測でありC++既存最適化や全格子空盤の速度・勝敗を主張しない。

[証明・実測・再現](../../experiments/word-parallel-retrograde-20261230/README.md)
