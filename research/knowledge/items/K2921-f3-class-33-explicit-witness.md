---
id: K2921
title: "F_3 の S_6 類 (3,3) の明示的な三次方程式 — 探索で発見。点数 #X(F_3)=13, #X(F_9)=91, #X(F_27)=919 (t_3=7 ⇒ g³=1 ⇒ 3^9 trace 1 = C9, size 480)。明示式は 22 類・existence-only は 3 類に"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- explicit F_3 cubic for the S_6 class (3,3), cycle type 3^9 trace 1
- realisation of C9 over F_3 by a concrete cubic equation
relations:
- type: extends
  target: K2920
  note: "existence-only だった (3,3) を明示化。explicit 22 類・existence-only 3 類に"
- type: depends_on
  target: K2593
  note: "S_6 類 (3,3) の最小の体は q=3"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/search_class_33.py
  role: solver
  note: "F3 600 標本 → t1=1, t2=1 で絞り #X(F27) の t3 を計算。t3=7 の witness を発見"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f3_witness_3_3.json
  role: certificate
  note: "係数 20 個と counts {3:13, 9:91, 27:919}, t=(1,1,7)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/search_class_33_summary.json
  role: data
  note: "bucket (1,1) 候補 44 の t3 内訳: −2: 25, 1: 18, 7: 1"
---

## 目的

`K2920` の訂正で、明示的な三次方程式がない 4 類のうち **`(3,3)` 型（cycle type `3^9`, trace 1, size 480 = C9）** を
`F_3` で明示化する。`F_3` の bucket レベルの census は (t1,t2)=(1,1) の 3 類
(C9 `3^9` t1 / C23 `6^4 3` t1 / C14 `9^3` t1) を区別できないので、
**t3 = trace(g³)** で分ける。

## 方法（`search_class_33.py`, seed 5555）

- `F_3` のランダム三次形式 600 個 → 542 非ゼロ、**313 滑らか**。
- t1 = (n3−10)/3; t1=1 のものだけ #X(F9) を計算し t2=1 に絞る（bucket (1,1)）。
- bucket (1,1) の候補 44 個について #X(F27) → t3 = (n27−730)/27 を計算。
- **t3 = 7 ⇔ g³ の trace が 7 ⇔ g³ = identity**（trace 7 は identity だけ）⇔ g の位数が 3。
  bucket (1,1) の 3 類の位数は 3, 6, 9 なので、**位数 3 の C9 だけが t3=7**。

## 結果

- bucket (1,1) 候補 44 個の t3 内訳: **−2: 25, 1: 18, 7: 1**。
  （C14, C23, C9 の順。サイズ比の予測 54.5% : 40.9% : 4.5% に対し観測 56.8% : 40.9% : 2.3%。）
- **t3=7 の witness を発見**（`output/f3_witness_3_3.json`）:

```
F = x^3 + x^2 z + x y w + 2 x z^2 + x z w + 2 x w^2 + y^2 w + 2 y z w + z^3 + 2 z^2 w   (mod 3)
```

  係数ベクトル: `[0,0,2,1,0,2,0,1,0,0,2,1,2,1,0,0,0,1,0,1]`（`census.MONO` 順）。

- 独立に再計算: **滑らか**（`smooth_on_surface.is_smooth_on_surface`）、
  **#X(F3)=13, #X(F9)=91, #X(F27)=919** → (t1,t2,t3)=(1,1,7) → C9 = `(3,3)` 類。

## 意味

- 明示的な三次方程式を持つ類が **22 類**に（18 F2 + **3 F3** + 1 F9 底変換）。
- existence-only は **3 類**: `1^6` (min q 4), `2^2 1^2` (min q 4), `4·2` (min q 3)。
- `K2920` の内訳を更新。

## 検証

- ゲート `K2921/*`、`REALSTAT/*`（22/3 に更新）、テスト `F3Class33Tests`。

## 限界

- 探索的な発見（600 標本中 1 個）。ただし点数による類の確認は厳密（t1,t2,t3 の三つ組）。

## 追記 (K2922)

残る 3 類（identity, (4·2), (2^2 1^2)）も明示化され、**25 類すべてに明示的な三次方程式**が揃った
（`K2922`）。existence-only は 0。
