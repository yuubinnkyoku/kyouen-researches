---
id: K2964
title: "F2 → F128 底変換: 36 の F2 類は 18 の F128-Frobenius 類 (F2 クラスラベルと同じ 18 類; g⁷ は全ての出類で g と同クラス) に分かれる。#X(F128)=16385+128·t7 を 2113665 点の直接評価 (C++ エンジン) で全 36 行計算 (16129〜17025 点; t7∈{−2,…,5})、t7 と cycle type から g⁷ のクラスを同定 (order≤6 の 20 行は power map と 20/20 一致)。#F128 有理直線 = c1+7c7: 0(14),1(11),2(2),3(5),5(2),9(1),15(1); 27 直線の軌道はなし。18 が F128-同型類の下界。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_128 base change of the 36 cubic-surface classes: 18 F128-Frobenius classes"
- "F128 point counts 16129..17025 via direct evaluation at 2113665 points"
- "F128-rational lines = c1 + 7 c7; no split orbit at F128"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の F128 底変換: F128-Frobenius 類 18, 点 (直接全数評価), 直線 (公式)"
- type: extends
  target: K2960
  note: "F64 は 6 類 (19≤N≤21); F128 は F4/F8/F16/F32/F64 を含まないので独立 (部分体は F2 のみ)。F128-Frobenius 類 18"
- type: extends
  target: K2958
  note: "F32 は 17 Frobenius 類; F128 は 18 類 (F2 クラスラベルと同じ)"
- type: depends_on
  target: K2948
  note: "F128-Frobenius = g^7。g^7 のクラスは (t7, cycle type) で同定 (7 がどの元の位数も割らないので cycle type は g と同じ)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f128_point_engine.cpp
  role: solver
  note: "C++ エンジン: PG(3,128) 2113665 点で F を直接評価し #X(F128) を数える (36 代表, 4.8 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f128_base_change_geometry.py
  role: solver
  note: "フィールド表・点生成・コンパイル・実行; t7=(#X−16385)/128; (t7, cycle type) で g⁷ のクラス同定; power map crosscheck; 直線式 c1+7c7"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f128_base_change_geometry.json
  role: data
  note: "rows 36 (class_f2, class_f128, t7, n_points_f128, n_lines_f128), f128_frobenius_classes (18), hists, summary, checks, power_map_crosscheck"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F128BASE/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f128_geometry.json
  role: verifier
  note: "subagent verifyf128 の独立検証: all_checks_pass true, discrepancies [] (別 GF(128) モデルで点全数再計算, W(E6) 51840 元による g^7 直接検証)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f128_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (GF(128)=F2[x]/(x^7+x^3+1), 独自 C++ 点カウント, W(E6) group check)"
---

## 設定

F128 = F_{2^7}。F2, F4, F8, F16, F32, F64 のうち F128 の部分体なのは **F2 だけ**
(2,3,4,5,6 ∤ 7)。F128-Frobenius は **g^7**。

- **#X(F128) = 16385 + 128·t7** (q²+1+q·t; t7 = trace(g^7))。
  t7 は field_spectrum に無いので **PG(3,128) の 2113665 点すべてで F を直接評価**して
  数えた (C++ エンジン `f128_point_engine.cpp`; 36 代表, 4.8 s)。t7=(#X−16385)/128。
- **g^7 のクラス同定**: W(E6) の元の位数は 1..12 で 7 を割り切るものは無い
  → g^7 の 27 直線上の cycle type は g と同じ。field_spectrum の 25 類は
  (trace, cycle type) で一意にラベルされるので、(t7, cycle type(g)) で g^7 の
  クラスが決まる (位数も保存されることを確認)。
  位数 ≤6 のクラスでは power map (7 mod ord) と直接比較: **20/20 一致**
  (位数 8,9,10,12 の 16 行は power map 外なので (t7, cycle type) のみ)。
- **#F128 有理直線** = g^7 の固定点 = `c1 + 7·c7` (27 直線型の 1-サイクル・7-サイクル数;
  公式のみ, 直線列挙はしていない)。

## 結果

- **F128-Frobenius 類: 18 類**。サイズ:
  C6:1, C7:3, C8:2, C11:1, C12:1, C13:4, C14:2, C15:2, C16:1, C17:1, C18:2,
  C19:1, C20:6, C21:1, C22:2, C23:2, C24:2, C25:2。
  全ての出類で **class_f2 → class_f128 は同じラベル** (g^7 は g と同クラス) →
  F128-Frobenius 類は F2-Frobenius 類 (18 個) と一致。
- **#X(F128)** (直接評価): 16129(1), 16257(3), 16385(8), 16513(11), 16641(9),
  16769(2), 16897(1), 17025(1)。t7 値: {−2,−1,0,1,2,3,4,5}。
- **#F128 有理直線**: 0(14), 1(11), 2(2), 3(5), 5(2), 9(1), **15(1)**。
  **27 直線を持つ軌道は無し** (F128 で split する軌道なし)。
  24 軌道が F128 直線を持つ。
- → **18 ≤ #F128-同型類** (F128-Frobenius 類の数が下界)。

## 検証

- ゲート `F128BASE/*` 2 個、テスト `F128BaseChangeTests` 2 個。
- #X(F128): 2113665 点の直接評価と 16385+128·t7 の整合 (定義)、
  位数保存・cycle type 一致・power map 20/20 一致を assert。
- 独立検証 (subagent verifyf128; verify_f128_geometry.json): **all_checks_pass true, discrepancies []**。
  別既約多項式 GF(128)=F2[x]/(x^7+x^3+1) の独自 C++ で全 36 行の #X(F128) を再計算 (一致)、
  (t7, cycle type) lookup 36/36、位数・cycle type 保存、order≤6 の power map 20/20、
  W(E6) 51840 元の群計算で g^7 の trace/class/cycle type を直接確認 (位数 8,9,10,12 も)。
  直線式 c1+7c7 のヒストグラム・下界 18 も再現。

## 限界

- F128-同型類の数は **18 以上** のみ (上界なし; F128 接平面プロファイルは未計算)。
- F128 直線数は公式のみ (直線列挙は未実施; xpts ~16000 でペア ~1.3 億/代表)。
- F128 の Aut、F256 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F128 底変換のみ。
