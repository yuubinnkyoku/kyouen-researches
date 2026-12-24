---
id: K3121
title: "**configuration counts の高次 cumulants の正値性**: 10 自然集合 S について single κ3,κ4 (Haar, q=2) はすべて正; Haar κ3=[8,9,10,42,151,446,2076,151,2990,2990], κ4=[59,91,133,1104,9249,54464,392273,9249,811530,811530]。さらに **全220 mixed third cumulants κ(X_S,X_T,X_U)=E[XYZ]−E[X]E[YZ]−E[Y]E[XZ]−E[Z]E[XY]+2E[X]E[Y]E[Z] が Haar と q=2 の両方で厳密に正** (zeros/negatives 0)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "all univariate third and fourth cumulants of X_S are positive at Haar and q=2"
- "all 220 mixed third cumulants of the 10 configuration counts are strictly positive at Haar and q=2"
- "Haar kappa3 8,9,10,42,151,446,2076,151,2990,2990; kappa4 59,91,133,1104,9249,54464,392273,9249,811530,811530"
relations:
- type: extends
  target: K3054
  note: "trace/fixed-count moments; K3085 distribution から single cumulants を計算"
- type: related
  target: K3070
  note: "E[X_S X_T], E[tX] 等の2次モーメントと整合"
- type: related
  target: K3110
  note: "同じ Haar/q=2 weights; higher-cumulant positivity"
- type: related
  target: K3115
  note: "同 round の条件付き分散; cumulants は別の高次構造"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/higher_cumulants.py
  role: solver
  note: "Haar/q=2 重みで single moments/cumulants κ3,κ4 と全220 mixed third cumulants を exact Fraction で計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/higher_cumulants.json
  role: data
  note: "singles (Haar/q2 m1..m4, κ3,κ4), mixed_third_cumulants (220 each), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/higher_cumulants.log
  role: log
  note: "実行ログ: single/mixed positivity, min/max, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CUMUL/* ゲート (追加予定)"
---

## 設定

10 自然集合の X_S=π_S(C) について、Haar 重み |C|/|W| と q=2 重み
|C|P_C(2)/(16|W|) で:

- single moments m1..m4, cumulants κ3=m3−3m1m2+2m1³,
  κ4=m4−4m1m3−3m2²+12m1²m2−6m1⁴;
- 全 220 mixed third cumulants
  κ(X_S,X_T,X_U)=E[XYZ]−E[X]E[YZ]−E[Y]E[XZ]−E[Z]E[XY]+2E[X]E[Y]E[Z]
  (S≤T≤U, 10 集合の multiset).

## 結果 (higher_cumulants.py)

- **single κ3,κ4 は Haar / q=2 ともに全て正**。
  - Haar κ3: lines 8, ds 9, tri 10, sixers 42, int 151, skew 446,
    pairs 2076, flags 151, sixerline 2990, dsline 2990。
  - Haar κ4: 59, 91, 133, 1104, 9249, 54464, 392273, 9249, 811530, 811530。
- **mixed third cumulants は全220 が Haar・q=2 両方で厳密に正**:
  - Haar: 220 positive, 0 zero, 0 negative; min≈5.0, max≈2990.0。
  - q=2: 220 positive, 0 zero, 0 negative; min≈1.21875, max≈389.125。
- flags=int, sixerline=dsline の対称性も成立。
- 検証: Haar κ3/κ4 expected, single positivity both, mixed220 positive both,
  counts220, symmetry — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3070/K3085 と整合)。

## 検証

- ゲート `CUMUL/*` (run.py)、テスト `HigherCumulantsTests`。

## 限界

- 正値性は有限計算 (Haar / q=2); 一般 q や一般の S に対する証明は未着手。
- mixed fourth cumulants は未計算。
- 独立検証は未依頼。
