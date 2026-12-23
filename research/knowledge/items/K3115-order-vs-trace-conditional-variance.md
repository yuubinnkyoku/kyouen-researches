---
id: K3115
title: "**order vs trace を条件付けた分散説明力**: η²_order と η²_trace (K3110) を Haar / q=2 で比較; joint (trace,order) は 21 buckets (25類; 衝突 C4/C18, C7/C12/C21, C10/C22)。Haar では **order が trace を上回るのは ds36 (.6076 vs .3127) と tri45 (.6780 vs .3654) のみ**; 残り8 sets は trace 優位 (lines .7729, sixers .5027, int/flags .6628, skew .6737, pairs .7396, sixerline .8853)。q=2 では order 優位が ds36, tri45, int135, flags135 の4つに増える。η²_joint ≥ max(η²_trace, η²_order) 全て; joint 例 lines 299/320, sixerline 239/250, pairs 271/280。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "order and trace as conditioning invariants: Haar eta^2_order exceeds eta^2_trace only for ds36 and tri45; at q=2 also for int135/flags135"
- "joint (trace, order) conditioning has 21 buckets among 25 classes; eta^2_joint >= max(eta^2_trace, eta^2_order)"
- "eta^2_order Haar: lines 553/1320, ds 401/660, tri 179/264, sixers 317/660, int 377/770, skew 437/990, pairs 28/55, sixerline 439/1375"
relations:
- type: extends
  target: K3110
  note: "trace η² と order η² を比較し joint (trace,order) η² を追加"
- type: related
  target: K3065
  note: "π_S(C) / 平均・2次モーメントと分布"
- type: related
  target: K3054
  note: "25 類の trace/order データ"
- type: related
  target: K3085
  note: "X_S の分布と条件付き分散"
- type: related
  target: K3069
  note: "10 集合の class 値"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/trace_order_conditional_variance.py
  role: solver
  note: "Haar/q2 重みで η²_trace, η²_order, η²_joint を Fraction で計算; 21 joint buckets/collisions と大小比較を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_order_conditional_variance.json
  role: data
  note: "per_scheme (Haar/q2: eta2_trace, eta2_order, eta2_joint), trace/order better lists, joint_buckets, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_order_conditional_variance.log
  role: log
  note: "実行ログ: Haar trace/order/joint 表, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ETAORD/* ゲート (追加予定)"
---

## 設定

K3110 の trace 条件付け η²_trace に加え、**order** で条件付けた η²_order と
**joint (trace,order)** の η²_joint を Haar / q=2 重みで計算 (exact Fraction)。
25 類中の (trace,order) は 21 種類 (衝突: C4/C18, C7/C12/C21, C10/C22)。

## 結果 (trace_order_conditional_variance.py)

- **Haar**:
  - order が trace を上回るのは **ds36** (order .6076 = 401/660 vs trace
    8798102/28135107≈.3127) と **tri45** (179/264≈.6780 vs 41123105/112540428≈.3654)
    のみ。
  - 残り8 sets は trace 優位: lines .7729, sixers .5027, int/flags .6628,
    skew .6737, pairs .7396, sixerline/dsline .8853。
- **q=2**: order 優位が **ds36, tri45, int135, flags135** の4つに増える;
  他6 sets は trace 優位。
- **joint (trace,order)**: η²_joint ≥ max(η²_trace,η²_order) が全 scheme×regime で成立。
  Haar joint 例: lines 299/320=.9344, ds 2371/2880=.8233, tri 2419/2880=.8399,
  sixers131/160=.8188, int/flags251/280=.8964, skew331/360=.9194,
  pairs271/280=.9679, sixerline/dsline239/250=.9560。
- 検証: joint≥both, 21 buckets/collisions, Haar order-better only ds/tri,
  q2 order-better ds/tri/int/flags, flags=int, sixerline=dsline — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3110 と整合)。

## 検証

- ゲート `ETAORD/*` (run.py)、テスト `TraceOrderConditionalVarianceTests`。

## 限界

- order と trace の比較のみ; 他の class 不変量 (order only, 中心化群サイズ等) は未計算。
- joint (trace,order) は21 buckets; さらに細かい条件付けは未計算。
- 独立検証は未依頼。
