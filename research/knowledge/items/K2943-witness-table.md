---
id: K2943
title: "25 類の明示的 witness 表を一本化 — 25 行 (class, field, coefficients, source; F2 18, F3 4, F4 1, F5 1, F9 1)。全 25 件で #X(F_field)=q²+1+q·trace を再検証 (25/25)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- canonical explicit witness table for all 25 Frobenius classes
relations:
- type: supports
  target: K2922
  note: "25/25 明示式 (K2922) を 1 つの table にまとめ、点数で再検証"
- type: supports
  target: K2940
  note: "総括の一部をなす統合表"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/witness_table.py
  role: solver
  note: "各 witness JSON から 25 行を構成し、各欄で #X(F_field)=q²+1+q·trace を再計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/witness_table.json
  role: data
  note: "25 行: order, cycle_type, trace, field, coefficients (20 個), source, points_F, points_expected, points_ok"
---

## 何を作ったか

25 類の明示的 witness を 1 つの表 `output/witness_table.json` にまとめた。
各行は `(order, cycle_type, trace, size)`・定義体・20 個の係数 (census.MONO 順)・出典・
`#X(F_field)` と期待値 `q²+1+q·trace`。

出典:

- **F2 18**: census_f2 の witness 16 類 + K2901 構成の 2 類 (S6 orbit type (2,2,2) と
  (2,1,1,1,1); 点数列 [7,45,73,369] / [15,45,105,369] から `census.class_table()` で類を同定)。
- **F3 4**: `f3_witness.json` (4,4^6 1^3), `f3_witness_6_4_3.json`, `f3_witness_3_3.json` (K2921),
  `f3_witness_4_2.json` (K2922)。
- **F4 1**: Fermat `x³+y³+z³+w³` (identity class)。
- **F5 1**: `f5_witness_2_2_1_1.json` (K2922)。
- **F9 1**: F3 の (4,4^6 1^3) witness の底変換 → 目標類 `(2, 2^12 1^3, trace −1)` の witness
  (同じ整数係数; F3→F9 で Frobenius が二乗されるため類は二乗前のものではない)。

## 検証

各行について、その定義体 F_q 上で fast_count により #X(F_q) を再計算し、
`#X(F_q) = q²+1+q·trace` を確認した: **25/25 が一致**。
内訳: F2 18, F3 4, F4 1, F5 1, F9 1。例: Fermat over F4 → 45、F9 の (2,2^12 1^3,−1) → 73、
F3 の (4,4^6 1^3,3) → 19、F5 の (2,2^10 1^7,3) → 41。

## 使い方

`output/witness_table.json` の `witnesses` の各行の `coefficients` を `census.MONO` の順の
係数ベクトルとして読めば、そのまま `cubic`/`fast_count` で点数・滑らかさを再検証できる。

## 限界

- 点数による類の確認 (#X1 のみ) で、完全な類の同定は元の各 witness の検証 (K2921/K2922 等) に依る。
  元 witness の類同定は (t1,t2,t3[,t4]) や直線数等で行っている。
