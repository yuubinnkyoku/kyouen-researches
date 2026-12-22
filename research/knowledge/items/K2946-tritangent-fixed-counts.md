---
id: K2946
title: "tritangent 平面 (45) の固定数による置換指標 — 25 類の値 (恒等 45、(2,2^12 1^3,t=−1) は 13、S6 でも (5,5^5 1^2)・(6,...,t2) は 0)。Σ_g #fix = 45·1152 = 51840 = |G|。#fixed sixers を特徴づけない (S6 ⟺ sixer) が別の指標"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- fixed tritangent-plane counts per W(E6) class (permutation character on the 45 planes)
relations:
- type: related
  target: K2945
  note: "sixer 指標 (72) と並ぶ、45 平面の置換指標。S6 特徴づけは sixer のみ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tritangent_fixed_counts.py
  role: solver
  note: "45 tritangent 平面 (l3 = h − l1 − l2) を列挙し、全 51840 元で #fixed planes・#fixed sixers を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_fixed_counts.json
  role: data
  note: "25 類の fixed_planes, fixed_sixers, n"
---

## 方法

- **tritangent 平面** = 3 本の互いに交わる直線の集合。交わる対 (l1,l2) から第三の直線
  `l3 = h − l1 − l2` (h = −K = (3,−1,...,−1), NS 格子) を求める → **45 平面** を全数列挙。
- W(E6) の全 51840 元で #fixed planes と #fixed sixers (K2945 と同じ) を計算、類ごとに集計。
- 検算: 固定数は類ごとに一定; **Σ_g #fix(planes) = 45 × 1152 = 51840 = |G|**;
  Σ_g #fix(sixers) = 51840。

## 結果 (25 類、fixed planes / fixed sixers)

| 類 (order, cycle type, trace) | planes | sixers |
|---|---|---|
| 1, 1^27, 7 | 45 | 72 |
| 2, 2^12 1^3, −1 | **13** | 0 |
| 2, 2^12 1^3, 1 | 7 | 2 |
| 2, 2^10 1^7, 3 | 5 | 12 |
| 2, 2^8 1^11, 5 | 15 | 30 |
| 3, 3^9, −2 | 9 | 0 |
| 3, 3^9, 1 | 3 | 6 |
| 3, 3^6 1^9, 4 | 6 | 12 |
| 4, 4^5 2^3 1, −1 | 3 | 0 |
| 4, 4^5 2^3 1, 1 | 1 | 2 |
| 4, 4^4 2 1^7, 3 | 3 | 4 |
| 4, 4^6 1^3, 3 | 1 | 0 |
| 5, 5^5 1^2, 2 | **0** | 2 |
| 6, 6 3^3 2^2 2 1^3(t−1), 6^4 3(t−1), 6…, t−1 | 3 / 1 / 1 | 0 |
| 6, 6^4 3, 1 | 1 | 2 |
| 6, 6 3^3 2^2 2 1^3, 2 | **0** | 6 |
| 6, 6^3 2^2 2 1^3?, 0 | 2 | 0 |
| 6, 6^3 2^2 2 1^3, 2 (666222111) | 4 | 0 |
| 6, 6^4 3, 2 | 1 | 0 |
| 8, 8^3 2 1, 1 | 1 | 0 |
| 9, 9^3, 1 | 0 | 0 |
| 10, 10·5·5·5·2, 0 | 0 | 0 |
| 12, 12·12·3, 0 | 1 | 0 |
| 12, 12·6·4·4·1, 2 | 0 | 0 |

(正確な並びは `output/tritangent_fixed_counts.json` の `rows` を参照。上の一部の cycle type 略記は
読みやすさのための省略。)

## 観察

- **#fixed planes は S6 を特徴づけない**: S6 類でも 0 のものがある
  ((5,5^5 1^2,t2) は planes 0 / sixers 2、(6,..,t2) は 0 / 6)。
  逆に非 S6 でも 13 や 9 のものがある ((2,2^12 1^3,t−1) は 13、 (3,3^9,t−2) は 9)。
- S6 ⟺ #fixed sixers > 0 (K2945) が引き続き唯一のきれいな特徴づけ。
- 45 平面の置換指標 (χ_45) の全表が得られた。Σ の検算も通る。

## 検証

- ゲート `TRIT45/*`、テスト `TritangentFixedTests`。
