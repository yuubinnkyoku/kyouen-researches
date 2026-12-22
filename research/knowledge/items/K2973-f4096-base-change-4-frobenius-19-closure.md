---
id: K2973
title: "F2 → F4096 底変換: 36 の F2 類は 4 の F4096-Frobenius 類 (C1:24, C3:6, C11:2, C15:4) に分かれる。F4096-Frobenius = g¹² = (g⁶)²、クラスは power[2]∘power[6]。t12 = trace(g¹²) から #X(F4096)=16777217+4096·t12 (16769025〜16805889)、#F4096 直線 = c1+2c2+3c3+4c4+6c6+12c12 {0:2,2:4,3:6,27:24}; 27 直線の 24 軌道。F16 同型 (22 類) と F64 同型 (21 成分) の closure は 19 成分 → **4 ≤ N_F4096 ≤ 19** (公式のみ)。"
kind: computation
status: computed
topics: [geometry]
aliases:
- "F_4096 base change of the 36 cubic-surface classes: 4 F4096-Frobenius classes, 4 <= N_F4096 <= 19"
- "F4096 Frobenius = g^12 = (g^6)^2; cls12 = power[2] o power[6]"
- "closure of F16- and F64-isomorphisms over F4096: 19 components"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の F4096 底変換: F4096-Frobenius 類 4, 点・直線 (公式)"
- type: related
  target: K2962
  note: "F16 ⊂ F4096 (4|12) → F16 同型 (22 類) は F4096 でも同型 → closure に含まれる"
- type: related
  target: K2965
  note: "F64 ⊂ F4096 (6|12) → F64 同型 (21 類) は F4096 でも同型 → closure に含まれる"
- type: related
  target: K2970
  note: "F1024 は F4096 に含まれない (10∤12) → 独立; F1024 は 9〜24、F4096 は 4〜19"
- type: related
  target: K2972
  note: "F2048 は F4096 に含まれない (11∤12) → 独立"
- type: depends_on
  target: K2948
  note: "F4096-Frobenius = g^12 = (g^6)^2; class = power[2][power[6][class]]; t12 = trace of that class"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f4096_base_change_geometry.py
  role: solver
  note: "公式による F4096 census: cls12=power[2]∘power[6]; t12; 点 16777217+4096t12; 直線 c1+2c2+3c3+4c4+6c6+12c12; F16∪F64 同型 closure 19 成分; bounds 4..19"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f4096_base_change_geometry.json
  role: data
  note: "rows 36 (class_f2, class_f4096, t12, n_points_f4096, n_lines_f4096), f4096_frobenius_classes (4), hists, isomorphism_closure (19 成分), bounds 4..19, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F4096BASE/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f4096_geometry.json
  role: verifier
  note: "subagent verifyf4096 の独立検証: 51 チェック全通過, agreement true (W(E6) 51840 元で g¹² を直接検証, closure 19 再計算)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f4096_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (W(E6) 全数, 直線固定点, closure 再計算, small-q 整合)"
---

## 設定

F4096 = F_{2^12}。**F4, F8, F16, F64 を含む** (2,3,4,6 | 12); F32 (5∤12), F128, F256,
F512, F1024, F2048 は含まない。
F4096-Frobenius は **g¹² = (g⁶)²** なので `cls12[c] = power[2][power[6][c]]`。

- **#X(F4096) = 4096²+1+4096·t12 = 16777217 + 4096·t12** (t12 = trace(g¹²); 公式のみ)。
- **#F4096 有理直線** = g¹² の固定点 = `c1+2c2+3c3+4c4+6c6+12c12` (公式のみ)。
- **上界**: F16 ⊂ F4096, F64 ⊂ F4096 → F16-同型 (22 類) と F64-同型 (21 成分) が
  ともに持続。推移閉包 = **19 成分** (各成分は 1 つの F4096-Frobenius 類の中)。
- **下界**: F4096-Frobenius 類の数 = 4。

## 結果

- **F4096-Frobenius 類: 4 類** — C1:24, C3:6, C11:2, C15:4。
- **#X(F4096)**: 16769025(2), 16773121(6), 16785409(4), 16805889(24);
  t12 ∈ {−2,−1,2,7}。
- **#F4096 直線**: 0(2), 2(4), 3(6), **27(24)**。
  27 直線の 24 軌道:
  [66880,66881,66882,66891,66912,66913,66920,66921,67144,67145,67176,67194,67195,
  67920,68121,68125,68169,68173,68185,68189,69968,69969,70178,70179]。
- **closure (F16∪F64 同型) = 19 成分** (内訳: 8 (1), 7 (1), 2 (4), 1 (13) → 19)。
- → **4 ≤ N_F4096 ≤ 19**。

## 検証

- ゲート `F4096BASE/*` 2 個、テスト `F4096BaseChangeTests` 2 個。
- class power 合成、t12、ヒスト、27 直線軌道、closure 19 成分、bounds 4..19 を assert。
- 独立検証 (subagent verifyf4096; verify_f4096_geometry.json): **agreement**, 51 チェック全通過。
  W(E6) 51840 元で g¹²・trace・固定直線を直接検証 (cls12 全 25 類で一致)、
  F16∪F64 closure 19 成分を再計算、bounds 4..19・subfields・small-q 直接カウント整合も確認。

## 限界

- 点カウントは**公式のみ** (PG(3,4096) ~ 6.9×10¹⁰ 点で直接評価は未実施)。
- F4096-同型類の数は **4〜19** の幅のみ (F4096 固有の同型・profile は未計算)。
- F4096 の Aut、F8192 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F4096 底変換のみ。
