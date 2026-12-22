---
id: K2966
title: "F2 → F256 底変換: 36 の F2 類は 6 の F256-Frobenius 類 (C1:11, C6:9, C9:4, C11:6, C14:2, C15:4) に分かれる。F256-Frobenius = g⁸ = (g⁴)²、クラスは power[2]∘power[4]。t8 = trace(g⁸) から #X(F256)=65537+256·t8 (65025〜67329) を全 16843009 点の直接評価 (C++ エンジン) で全 36 行検証。#F256 直線 = c1+2c2+4c4+8c8: {0:12,2:4,9:9,27:11}; 27 直線は C1 の 11 軌道。F16⊂F256 より F16-同型 closure (22 類) → 6 ≤ N_F256 ≤ 22。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_256 base change of the 36 cubic-surface classes: 6 F256-Frobenius classes, 6 <= N_F256 <= 22"
- "F256 point counts 65025..67329 via direct evaluation at 16843009 points"
- "F256-rational lines c1+2c2+4c4+8c8; the 27-line orbits are the 11 C1 orbits"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の F256 底変換: F256-Frobenius 類 6, 点 (直接全数評価), 直線 (公式)"
- type: related
  target: K2962
  note: "F16 ⊂ F256 (4|8) なので F16-同型 (22 類) は F256 でも同型 → 上界 22。F16 は 22 類、F256 は 6〜22"
- type: related
  target: K2960
  note: "F64 は F256 に含まれない (6∤8) → 独立; F4・F16 は含まれる"
- type: related
  target: K2964
  note: "F128 は F256 を含まない (7∤8) → 独立。F128 は 18 以上、F256 は 6〜22"
- type: depends_on
  target: K2948
  note: "F256-Frobenius = g^8 = (g^4)^2; class = power[2][power[4][class]]; t8 = trace of that class"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f256_point_engine.cpp
  role: solver
  note: "C++ エンジン: PG(3,256) 16843009 点で F を直接評価 (36 代表, 22.2 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f256_base_change_geometry.py
  role: solver
  note: "点生成 (67MB) → g++ → 実行; class は power[2]∘power[4]; t8=trace; 直線式 c1+2c2+4c4+8c8; bounds 6..22"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f256_base_change_geometry.json
  role: data
  note: "rows 36 (class_f2, class_f256, t8, n_points_f256, n_lines_f256), f256_frobenius_classes (6), hists, bounds 6..22, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F256BASE/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f256_geometry.json
  role: verifier
  note: "subagent verifyf256 の独立検証: 92 チェック全通過, failures [] (別既約多項式 GF(256), 独自 C++ エンジンで 16843009 点を直接再計算)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f256_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (GF(256)=F2[x]/(x^8+x^4+x^3+x^2+1), 独自 C++ 点カウント, W(E6) 51840 元の g^8 確認)"
---

## 設定

F256 = F_{2^8}。F4・F16 を含む (2|8, 4|8); F8 (3∤8)・F32 (5∤8)・F64 (6∤8) は含まない。
F256-Frobenius は **g⁸ = (g⁴)²** なので、クラスは
`cls8[c] = power[2][power[4][c]]` で求まる (新たな群計算は不要)。

- **#X(F256) = 65537 + 256·t8** (t8 = trace(g⁸) = cls8 の trace; field_spectrum から)。
  これを **PG(3,256) の 16843009 点すべてで F を直接評価** (C++ エンジン,
  `f256_point_engine.cpp`, 22.2 s) して全 36 行検証 (点生成 6.9 s + コンパイル 3.6 s)。
- **#F256 有理直線** = g⁸ の固定点 = `c1 + 2·c2 + 4·c4 + 8·c8`
  (27 直線型の 1,2,4,8-サイクル数; 公式のみ)。
- **上界**: F16 ⊂ F256 なので F16-同型 (22 類) は F256 でも同型 →
  F16-同型 closure = 22 類 → N_F256 ≤ 22。
- **下界**: F256-Frobenius 類の数。

## 結果

- **F256-Frobenius 類: 6 類** — サイズ C1:11, C6:9, C9:4, C11:6, C14:2, C15:4。
  メンバー:
  C1 [66880,66881,66882,66891,66904,67920,67928,68105,68109,70192,78091],
  C6 [66912,66913,66920,66921,68121,68125,69968,69969,70179],
  C9 [67144,67145,68169,68173], C11 [67176,67194,67195,68185,68189,70178],
  C14 [70193,72226], C15 [69936,70162,73248,73250]。
- **#X(F256)** (直接評価): 65025(6), 65793(6), 66049(4), 66561(9), **67329(11)**。
  t8 ∈ {−2,1,2,4,7}。
- **#F256 有理直線**: 0(12), 2(4), 9(9), **27(11)**。
  27 直線の 11 軌道 = C1 の 11 軌道 (g⁸=1 の split):
  [66880,66881,66882,66891,66904,67920,67928,68105,68109,70192,78091]。
  → 9 軌道が新しい split (F32 では 2 軌道、F64 では 15 軌道、F128 では 0、F256 では 11)。
- → **6 ≤ N_F256 ≤ 22** (下界 = F256-Frobenius 類 6; 上界 = F16 同型 closure 22)。

## 検証

- ゲート `F256BASE/*` 2 個、テスト `F256BaseChangeTests` 2 個。
- #X(F256) の直接評価 (16843009 点) と公式の一致、class の power 合成、
  直線数式・ヒストグラム・27 直線軌道・bounds を assert。
- 独立検証 (subagent verifyf256; verify_f256_geometry.json): **92 チェック全通過**,
  failures []。別既約多項式 GF(256)=F2[x]/(x^8+x^4+x^3+x^2+1) の独自 C++ で
  16843009 点を直接再計算 (全 36 行一致)、F256-Frobenius 分割・直線数・ヒスト・
  t8 値・bounds 6..22 を再現; W(E6) 51840 元の群計算で g^8 のクラスも確認。

## 限界

- F256-同型類の数は **6〜22** の幅のみ (F256 固有の同型・profile は未計算)。
- F256 直線数は公式のみ (直線列挙は xpts ~66000 でペア ~2×10⁹/代表 → 未実施)。
- F256 の Aut、F512 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F256 底変換のみ。
