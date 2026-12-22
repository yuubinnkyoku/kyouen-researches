---
id: K2940
title: "総括: 滑らかな三次曲面の Frobenius 類 — 25 類の完全分類・全 25 類の明示式・exact formula (K2910/K2917) の全面的検証 (q=2–5, 11–19; 全残差は揺れと判明)"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "capstone summary of the cubic-surface Frobenius-class thread"
- all 25 classes explicit; exact formula verified on every observable tested
relations:
- type: supports
  target: K2910
  note: "exact formula の全検証を総括"
- type: supports
  target: K2922
  note: "25 類すべての明示的三次方程式"
- type: supports
  target: K2939
  note: "最後の残差 (q=11 trace) も解消"
artifacts:
- path: research/log/2026-12-22-cubic-surface-classes-handover.md
  role: log
  note: "現状の引き継ぎログ (数値・落とし穴・残る問い)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/model.json
  role: manifest
  note: "352 ゲートの結果"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/realisation_status.json
  role: data
  note: "25 類すべて explicit (F2 18, F3 4, F4 1, F5 1, F9 1)"
---

## 何が確定したか

1. **25 類の完全分類**: W(E6) の 25 共役類が、滑らかな三次曲面の Frobenius 類の全体。
   4 個の点数 (t1..t4) で類が決まり、25 類すべてが明示的な三次方程式で実現 (`K2922`)。
2. **exact formula** (`K2910`, arXiv `2002.11183` Table 1 を直接照合 `K2917`):
   `Pr_C(q) = |C|·P_C(q)/(51840 q⁴)`、`P_C(q)=q⁴+a_Cq³+b_Cq²+c_Cq+d_C`。
   size 比例 `|C|/|W|` は q→∞ の leading term にすぎない。
3. **下の全観測量で exact formula と整合**、size 比例は弁別可能な所で一貫して棄却。

## 検証の一覧 (すべて exact と整合)

| 観測量 | q | N | exact p (TV) | size 比例 p (TV) |
|---|---|---|---|---|
| 19 バケット | 2 | 654 | .377 (.0473) | 棄却 |
| 19 バケット | 3 | 1354 | .924 (.0222) | 棄却 |
| 19 バケット | 4 | 831 | .069 (.0596) | — |
| 19 バケット | 5 | 674 | .79 (.0392) | — |
| trace | 7 | 506 | .126 (.0497) | — |
| trace | 13 | 187 | .230 (.0714) | — |
| trace | 17 | 96 | .406 (.0809) | — |
| trace | 19 | 57 | .507 (.0972) | — |
| trace | 11 (8 標本) | 2694 | **.0897 (.0232)** | .162 (.0205) |
| class-level (25 類) | 2 | 654 | .375 (.0539) | 0 (.272) |
| class-level 19 bucket | 3 | 多類 5 | すべて整合 | 弁別可能な所で棄却 |
| class-level 多類 5 bucket | 4 | 509/530/143/135/85 | .098/.116/.338/.498/.890 | すべて棄却 |
| class-level 多類 5 bucket | 5 | 84/88/26/24/96 | .067/.914/1.0/.268/.276 | 検出力低い |
| #有理直線の分布 | 2–5 | — | 整合 | q=2 で p .0003 棄却 |
| 結合 (t1, #lines) | 2,3,4 | 619/570/566 | 整合 | 棄却 |
| 滑らか率 | 2–5 | — | \|z\|≤0.83 | — |

- **残差はすべて解消**: q=3 batch1 (`K2911`)、q=4 (1,1)/C9 (`K2933`、第4標本)、
  q=11 trace (`K2939`、第8標本 N=2694)。
- **落とし穴**は handover log に 10 件 (q=2 の 3 点、F16 部分体埋め込み、停止標本バイアス等)。
- 道具: `fast_count` (F64 435×), `fast_lines` (4 点プローブ)。

## 残っている問い

- **S6 の外の類の一般的構成法** (witness はすべて探索/底変換)。
- q=5 の class-level は検出力が低い (追加標本)。
- より大きい q の class-level など。
