---
id: K2967
title: "F2 → F512 底変換: 36 の F2 類は 11 の F512-Frobenius 類 (C1:4, C2:2, C3:4, C4:4, C15:2, C16:4, C17:3, C18:2, C19:3, C20:6, C25:2) に分かれる。F512-Frobenius = g⁹ = (g³)³、クラスは power[3]∘power[3]。t9 = trace(g⁹) から #X(F512)=262145+512·t9 (261633〜265729)、#F512 直線 = c1+3c3+9c9 {0:2,1:9,2:2,3:11,5:2,7:2,15:4,27:4}; 27 直線は C1 の 4 軌道 [66912,67195,70193,72226]。F8⊂F512 より F8-同型 closure (30 類) → 11 ≤ N_F512 ≤ 30 (subagent verifyf512 が全 36 行を 134480385 点の直接評価でも検証)。"
kind: computation
status: computed
topics: [geometry]
aliases:
- "F_512 base change of the 36 cubic-surface classes: 11 F512-Frobenius classes, 11 <= N_F512 <= 30"
- "F512 point counts 261633..265729 and line counts c1+3c3+9c9 by formula"
- "F512 Frobenius = g^9 = (g^3)^3, class via power[3] composed with itself"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の F512 底変換: F512-Frobenius 類 11, 点・直線 (公式)"
- type: related
  target: K2955
  note: "F8 ⊂ F512 (3|9) → F8-同型 (30 類) は F512 でも同型 → 上界 30。F8 は 30 類"
- type: related
  target: K2966
  note: "F256 は F512 に含まれない (8∤9) → 独立; F256 は 6〜22、F512 は 11〜30"
- type: related
  target: K2964
  note: "F128 も F512 に含まれない (7∤9) → 独立"
- type: depends_on
  target: K2948
  note: "F512-Frobenius = g^9 = (g^3)^3; class = power[3][power[3][class]]; t9 = trace of that class"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f512_base_change_geometry.py
  role: solver
  note: "公式による F512 census: cls9=power[3]∘power[3]; t9=trace; 点 262145+512t9; 直線 c1+3c3+9c9; 上界 F8 closure 30; bounds 11..30"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f512_base_change_geometry.json
  role: data
  note: "rows 36 (class_f2, class_f512, t9, n_points_f512, n_lines_f512), f512_frobenius_classes (11), hists, bounds 11..30, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F512BASE/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f512_geometry.json
  role: verifier
  note: "subagent verifyf512 の独立検証: 118 チェック全通過 (W(E6) 群計算・134480385 点の直接点カウント全 36 行)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f512_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (独自 GF(512)=F2[x]/(x^9+x^4+1), 独自 C++ で全 36 行を直接点カウント, W(E6) 51840 元)"
---

## 設定

F512 = F_{2^9}。**F8 を含む** (3|9; F4 2∤9, F16 4∤9, F32 5∤9, F64 6∤9, F128 7∤9, F256 8∤9)。
F512-Frobenius は **g⁹ = (g³)³** なので `cls9[c] = power[3][power[3][c]]`。

- **#X(F512) = 512² + 1 + 512·t9 = 262145 + 512·t9** (t9 = trace(g⁹) = クラスの trace)。
  本計算では式で計算 (t9 は field_spectrum の class trace); **subagent verifyf512 が
  134,480,385 点の直接評価 (26.1 s) で全 36 行一致を確認**。
- **#F512 有理直線** = g⁹ の固定点 = `c1 + 3·c3 + 9·c9` (公式のみ)。
- **上界**: F8 ⊂ F512 → F8-同型 (30 類) は F512 でも同型 → F8-同型 closure = 30 類
  → N_F512 ≤ 30。
- **下界**: F512-Frobenius 類の数。

## 結果

- **F512-Frobenius 類: 11 類** — C1:4, C2:2, C3:4, C4:4, C15:2, C16:4, C17:3,
  C18:2, C19:3, C20:6, C25:2。
  メンバー: C1 [66912,67195,70193,72226], C2 [66921,68125],
  C3 [66913,66920,67194,68121], C4 [67176,68185,68189,70178],
  C15 [69936,73248], C16 [66880,67144,68173,69968], C17 [66881,67145,68169],
  C18 [66882,67920], C19 [66891,69969,70179],
  C20 [66904,67928,68105,68109,70192,78091], C25 [70162,73250]。
- **#X(F512)**: 261633(7), 262145(2), 262657(9), 263169(2), 263681(8),
  264705(4), 265729(4)。t9 ∈ {−1,0,1,2,3,5,7}。
- **#F512 有理直線**: 0(2), 1(9), 2(2), 3(11), 5(2), 7(2), 15(4), **27(4)**。
  **27 直線の 4 軌道 = C1 の 4 軌道** [66912,67195,70193,72226]。
- → **11 ≤ N_F512 ≤ 30** (下界 = F512-Frobenius 類 11; 上界 = F8 同型 closure 30)。

## 検証

- ゲート `F512BASE/*` 2 個、テスト `F512BaseChangeTests` 2 個。
- class の power 合成、t9、点/直線ヒスト、27 直線軌道、bounds 11..30 を assert。
- 独立検証 (subagent verifyf512; verify_f512_geometry.json): **118 チェック全通過**。
  W(E6) 51840 元の群計算で g⁹ のクラス・trace・位数を直接確認 (全 25 類)、
  独自 GF(512)=F2[x]/(x^9+x^4+1) の C++ 評価器で **全 36 行を 134,480,385 点の
  直接点カウント** (26.1 s) し 262145+512t9 と一致、直線・ヒスト・bounds も再現。

## 限界

- 点カウントは subagent verifyf512 が 134,480,385 点の直接評価で全 36 行検証済み。
- F512-同型類の数は **11〜30** の幅のみ (F512 固有の同型・profile は未計算)。
- F512 直線数は公式のみ (直線列挙は未実施)。
- F512 の Aut、F1024 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F512 底変換のみ。
