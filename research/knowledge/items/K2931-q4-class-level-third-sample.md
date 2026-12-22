---
id: K2931
title: "q=4 class-level 第3標本 (N=707 滑らか) — (1,1) 統合 N=320 で exact は p .020 (prop p .24) のまま軽い緊張が残る (C9 9 対 4.42)。他 3 bucket は exact を強く支持 ((0,2) N=337 exact p .32 prop p .0001; (-1,1) N=86 p .26; (2,4) N=86 p .22)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "third q=4 class-level sample: (1,1) tension persists at N=320; other buckets support exact"
relations:
- type: extends
  target: K2930
  note: "q=4 class-level の第3標本と 3 標本統合"
- type: related
  target: K2929
  note: "q=4 class-level の最初の 2 標本"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets3.py
  role: solver
  note: "1000 標本 (seed 44444) → 707 滑らか → (1,1) 136, (0,2) 127, (-1,1) 40, (2,4) 43"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q4_buckets3.json
  role: data
  note: "t3 ヒストグラム"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets3_summary.py
  role: verifier
  note: "第3標本と 3 標本統合 → output/class_level_q4_buckets3_summary.json"
---

## 第3標本 (q=4, seed 44444)

1000 標本 → **707 滑らか** → (1,1) 136、(0,2) 127、(-1,1) 40、(2,4) 43。

| bucket | N | obs | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|
| (1,1) | 136 | [2, 55, 79] | 1.71 / **.444** | 3.15 / .209 |
| (0,2) | 127 | [57, 70] | 0.22 / **.655** | 4.78 / .032 |
| (-1,1) | 40 | [29, 11] | 1.27 / **.323** | 8.10 / .007 |
| (2,4) | 43 | [10, 33] | 0.14 / **.731** | 12.30 / .0008 |

- **第3標本単独では全 4 bucket が exact と整合**（(1,1) も p .44）。

## 3 標本統合

| bucket | N | obs | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|
| (1,1) | **320** | [9, 126, 185] | **7.96 / .0203** | **2.92 / .2386** |
| (0,2) | 337 | [149, 188] | 1.04 / .321 | 14.51 / .0001 |
| (-1,1) | 86 | [60, 26] | 1.27 / .264 | 13.44 / .0004 |
| (2,4) | 86 | [17, 69] | 1.63 / .219 | 31.44 / 0.0 |

- **(1,1) の軽い緊張は残る** (exact p .020、size 比例は p .24)。3 標本中の C9 (3^9):
  観測 **9** 対 期待 **4.42** (z ≈ +2.2)。第3標本は C9=2 と期待どおり (1.88) だったが、
  第1+第2の C9 過剰 (7 対 2.54) を打ち消すには至らず。
- (0,2), (-1,1), (2,4) は統合で exact を強く支持 (size 比例は強く棄却)。

## 解釈

- q=4 では 4 つの多類 bucket のうち **(1,1) だけが exact と合わない**（3 標本 N=320 で p .02）。
  標本は毎回無作為 (seeds 22222, 33333, 44444) で、第3標本はむしろ整合的。
- q=3 の (1,1) (N=110) は exact 支持、q=2 では C9 は P_C=0 で検定力なし。**q=4 の C9 でのみ
  ずれている**。P_C9 の値そのもの (論文 Table 1 の (3^2) 行) が怪しい可能性もあるが、
  和則は満たしており、単純な誤りでは説明しにくい。引き続き「要追試の軽い異常」。

## 検証

- ゲート `QC4B3/*`、テスト `Q4ThirdSampleTests`。

## 追記 (K2933)

第4標本 (N=189) を追加 → 4 標本統合 (1,1) N=509: exact χ² 4.56 p .098、size 比例 10.87 p .0045。以前の p .020 は揺れと判明。q=4 の 4 bucket すべて exact 支持。
