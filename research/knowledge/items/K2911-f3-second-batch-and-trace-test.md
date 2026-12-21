---
id: K2911
title: "第2の F_3 標本 (N=680) は exact formula に整合 (p_tv .409) — 第1標本の q=3 残差 (p=.0097) は再現せず。統合 N=1354 で exact TV .0222 (p .924)、size 比例 .0816 (p 0)。q=7 trace の out-of-sample も整合 (p .126)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the q=3 residual does not replicate; a second F_3 sample fits the exact formula
- out-of-sample trace-level test of the exact formula at q=7
relations:
- type: extends
  target: K2910
  note: "K2910 で残った q=3 の p_tv=.0097 の残差を、第2標本で検定。再現せず"
- type: depends_on
  target: K2902
  note: "第1の F_3 census (N=674)。第2標本は census_f3b.json (N=680)"
- type: depends_on
  target: K2907
  note: "trace レベル census (q=7 の out-of-sample 標本 N=506 はここから)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_f3b.json
  role: data
  note: "第2の F_3 census: samples 1200, seed 888888 → smooth 680, 15/19 接頭辞, 21/25 類"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f3_batch2_test.py
  role: solver
  note: "2 標本の均質性・各標本と統合の exact/比例 検定 → output/f3_batch2_test.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/das_trace_test.py
  role: solver
  note: "trace レベル (9 値) の exact 検定。q=7 (N=506) は out-of-sample → output/das_trace_test.json"
---

## 動機

`K2910` で exact な有限 q 公式は q=2, 4, 5 を説明したが、**q=3 だけ** p_tv .0097 の残差が
残っていた。q=3 の点数は安い（`F_3` 40 点、`F_9` 820 点）ので第2標本を取って検定した。

## 第2の F_3 標本

- `census_f3.run(samples=1200, seed=888888)` → **1200 → 680 滑らか**、15/19 接頭辞、21/25 類。
- 2 標本の均質性: **χ² = 28.40, df 14 (p≈.012)**。主な寄与: `(2,4)` 27 対 53、
  `(3,3)` 34 対 20、`(1,1)` 94 対 119、`(2,2)` 84 対 65、`(0,2)` 155 対 129。
  「同じ分布」というにはやや大きい揺れ。
- exact 予測への当てはめ（19 接頭辞, 3000 MC）:

| 標本 | N | exact TV | exact χ² (df 18) | p_tv | p_χ² |
|---|---|---|---|---|---|
| batch1 (K2910) | 674 | 0.0761 | 20.7 | 0.011 | 0.168 |
| **batch2** | **680** | **0.0488** | **15.1** | **0.409** | **0.408** |
| 統合 | **1354** | **0.0222** | **6.6** | **0.924** | **0.9605** |

- 統合での size 比例: TV 0.0816, p_tv 0.0000（まだ強く棄却）。
- **batch1 の q=3 残差は再現しなかった**（batch2 単独では p_tv .409）。統合で exact に非常によく
  合う。**exact formula は q=3 でも成り立つ**と判断する。
- ただし 2 標本の均質性が p≈.012 なので、統合の p 値 .92 は「揺れが打ち消し合った」面がある。
  個別標本では batch1 がやや外れ、batch2 が整合、という読みが正直。

## trace レベルの exact 検定（q=7 は out-of-sample）

`das_trace_test.py`: trace 分布（`t_1` のみ, 9 値）で exact 予測と size 比例を比べた。
**q=7 (N=506) は exact formula の比較に一度も使っていない out-of-sample**。

| q | N | size 比例 TV / p_tv | exact TV / χ² / p_tv / p_χ² |
|---|---|---|---|
| 2 | 654 | 0.0619 / 0.010 | **0.0430** / 6.5 / **0.122** / 0.416 |
| 3 | 674 | 0.0662 / 0.003 | 0.0596 / 12.9 / 0.009 / 0.112 |
| 4 | 831 | 0.0383 / 0.140 | **0.0266** / 4.3 / **0.468** / 0.693 |
| 5 | 595 | 0.0190 / 0.870 | 0.0238 / 6.9 / 0.732 / 0.408 |
| **7** | **506** | 0.0379 / 0.369 | **0.0497** / 9.1 / **0.126** / 0.244 |

- **q=7 の trace は exact 予測と整合**（p_tv .126, p_χ² .244）。TV は size 比例よりやや大きい
  （.0497 対 .0379）が、どちらも棄却されない。
- exact は trace でも q=2 と q=4 を改善（p .010→.122、.140→.468）。
- q=3 の trace は p .009 で残る（bucket レベルの第2標本は整合だった）。
- q=5 の trace は size 比例のほうがわずかに良い。

## 検証

- ゲート `F3B/*` と `TRACEDAS/*`、テスト `F3SecondBatchTests`, `DasTraceTests`。

## 限界

- 2 標本の均質性 p≈.012 で、統合の p 値は割り引いて読む。q=3 の結論は「batch1 の残差は
  再現しない」であり「q=3 で完全に一致」とまでは言わない。
- q=7 は trace のみ (t_2 は取っていない)。
- 統計のみ。

## 追記（K2912）

- q=3 trace 残差 (batch1 p .007) も第2標本で再現せず: batch2 p_tv .473、統合 N=1354 p_tv .643。
- exact formula の和則から出る「滑らかな三次形式の割合」の予測 |GL4(F_q)|q⁴/q²⁰ も
  q=2..5 の観測（662/2200, 1354/2400, 831/1200, 674/900）と一致 (|z|≤.83)。
