---
id: K2942
title: "q=23 の trace 検定 (out-of-sample) — N=146 で exact TV .0448 (p .773, χ² p .878)、size 比例 .0417 (p .813) も整合。大きい q の trace に q=23 を追加"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- trace-level census over F_23 adds one more large-q out-of-sample point
relations:
- type: extends
  target: K2918
  note: "大きい q の trace 検定に q=23 を追加 (既存: 11,13,17,19)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_trace_q23.py
  role: solver
  note: "150 標本 (seed 2323) → 146 滑らか; #X(F23)=530+23*t1 (PG(3,23) は 12720 点)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_trace_q23.json
  role: data
  note: "hist と exact/prop 統計"
---

## 方法

q=23 のランダム三次形式 150 個 (seed 2323) → **146 滑らか**。
`#X(F_23) = 1 + 529 + 23 t1 = 530 + 23 t1` (PG(3,23) は 12,720 点)。

## 結果

hist: `{−1: 13, 0: 31, 1: 61, 2: 33, 3: 7, 4: 1}`。

| | TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|
| **exact** | **0.0448** | 2.4 | **0.7727** | **0.878** |
| size 比例 | 0.0417 | 2.2 | 0.8127 | 0.905 |

- exact と整合 (p .773)。 size 比例も整合 (この q では両者はほぼ同じ)。
- 大きい q の trace データは q=11 (8 標本 N=2694; `K2939`)、13 (187)、17 (96)、19 (57) に続き
  **q=23 を追加** → q=11 の緊張解消後、大きい q は一貫して exact と整合。
- この一帯 (q≥11) は exact と size 比例の差が O(1/q) で小さいため、主に「整合性の確認」の意味。

## 検証

- ゲート `Q23/*`、テスト `Q23TraceTests`。
