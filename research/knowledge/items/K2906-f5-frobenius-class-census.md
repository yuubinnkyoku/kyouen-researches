---
id: K2906
title: "F_5 の Frobenius 類分布はサイズ比例と統計的に区別できない — 300 標本 223 滑らか、11/19 接頭辞 (17 類)、TV 0.071・χ² 12.9、モンテカルロ p=0.78/0.71（q=2–4 は p≤0.0123）。q=4 の (1,1) 不足・(1,3) 過剰・t_2=7 の増加は解消"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the F_5 Frobenius class distribution matches the size-proportional prediction
- at q=5 the deviation from size-proportionality is sampling noise
relations:
- type: depends_on
  target: K2904
  note: "F_4 の census（N=406, TV 0.121）。q=2–4 の比較は K2902/K2900 も使う"
- type: depends_on
  target: K2902
  note: "F_3 の census（N=674, TV 0.119, χ² 54.1, p<0.001）"
- type: depends_on
  target: K2900
  note: "F_2 の census（N=654, TV 0.144, χ² 73.5, p<0.001）"
- type: extends
  target: K2904
  note: "K2904 に書いた「t_2=7 対合類が 0→1→3 と増える」「(1,1) の不足・(1,3) の過剰が 3 体で一貫」の読みを q=5 のデータで撤回・更新"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_f5.py
  role: solver
  note: "F_5 の census。300 標本 → 223 滑らか。#X(F_5)=156 点で t_1、#X(F_25)=16276 点で t_2（19 接頭辞）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_f5.json
  role: data
  note: "tried 300, smooth 223, unexpected 0, 11/19 接頭辞・17/25 類"
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_compare.py
  role: solver
  note: "q=2..5 の 19 接頭辞比較（TV・χ²・t_2=7）。output/census_compare.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_null.py
  role: verifier
  note: "サイズ比例の帰無仮説のもとで 4000 回の多項標本を引き、TV と χ² の p 値を求める。output/census_null_pvalues.json"
---

## 方法

`F_5` は素体なので `exact_smooth` の厳密判定がそのまま使える（自己テストで p=5 は 20/20）。
`#X(F_5)` は 156 点、`#X(F_25)` は 16,276 点:

- `t_1 = (#X(F_5) − 26)/5`（`1 + 25 + 5t`）
- `t_2 = (#X(F_25) − 626)/25`（`1 + 625 + 25t`）

300 標本 → **223 が滑らか**（74.3%）→ 19 接頭辞のうち **11**、**17/25 類**を観測。不一致 0。

**帰無仮説の較正**: 「サイズ比例（`#C/|W|`）」を帰無仮説として、N と 19 接頭辞の確率分布を
固定した多項標本を 4,000 回引き、TV と χ² の p 値（観測以上の割合）をモンテカルロで求めた
（`census_null.py`、seed 999）。

## 結果

| q | N | TV | χ² (df 18) | p(TV) | p(χ²) | 接頭辞 |
|---|---|---|---|---|---|---|
| 2 | 654 | 0.144 | 73.5 | 0.0000 | 0.0000 | 13/19 |
| 3 | 674 | 0.119 | 54.1 | 0.0000 | 0.0003 | 15/19 |
| 4 | 406 | 0.121 | 34.6 | 0.0005 | 0.0123 | 14/19 |
| **5** | **223** | **0.071** | **12.9** | **0.7843** | **0.7133** | **11/19** |

**`q=5` の分布はサイズ比例と統計的に区別できない**（p=0.78 / 0.71; 観測 TV 0.071 は帰無分布の
中央値 0.086 より小さい）。q=2, 3, 4 はどれも強く棄却される（p ≤ 0.0123）。

### q=2–4 で見えた特徴は q=5 で消える

- `(1,1)` の不足: 0.75 → 0.68 → 0.64 → **1.08**（q=5）。
- `(1,3)` の過剰: 1.21 → 1.06 → 1.29 → **0.98**。
- `t_2=7`（`U²=1`、対合類の小計）: 0/11.3, 1/11.6, 3/7.0, **0/3.8**。
  q=4 の 3 対 4.2 は q=5 で再現しなかった。`K2904` の「0→1→3 と増える」という読みは
  **撤回**し、標本の揺れとみなす。

### 4 つの体すべてで > 1 のままのもの

- `(3,3)`（サイズ 540 の `(4, 4^6 1^3) t=3` の接頭辞）: 1.32, 1.61, 1.34, **1.43**。
- `(0,2)`（`(10,0)` と `(12,0)`）: 1.17, 1.25, 1.21, **1.17**。

4 つの q で一貫して期待を上回る。TV/χ² の p は q=5 では大きいので分布全体としては
サイズ比例と整合するが、この 2 つの接頭辞は個別には残る（多重比較なので偶然の可能性もある）。

## 検証

- ゲート `CENSUS5/*`、テスト `F5CensusTests`。`census_compare.py` を q=5 まで再生成。

## 限界

- `N=223` は小さく、p 値は帰無仮説の確率を「サイズ比例」と固定したもの。この仮説自体は
  定理ではなく、前の 3 体の結果から残差が小さいという経験。
- 19 接頭辞（`t_1,t_2`）まで。`t_3`（F_125）は 1 形式あたり数分で使っていない。
- 「q=5 で一致」は「一致しない証拠がない」で、有意差の検出力は高くない。
- 一貫した `(3,3)`・`(0,2)` の過剰の原因は不明。
