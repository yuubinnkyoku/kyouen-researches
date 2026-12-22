---
id: K2960
title: "F2 → F64 底変換 (F4 と F8 の合成体): 36 の F2 類は 6 の F64-Frobenius 類 (C1:15, C2:5, C3:4, C4:6, C11:2, C15:4) に分かれる。#X(F64)=4097+64·t6 を 266305 点の直接評価で全 36 行検証 (3969〜4545 点)、#F64 直線 = c1+2c2+3c3+6c6 (0,2,3,7,27 本; 27 本は 15 軌道 = C1 全体 = split)。F4-同型と F8-同型の推移閉包は 21 成分 (各成分は一つの F64-Frobenius 類の中) → 6 ≤ #F64-同型類 ≤ 21。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_64 base change (compositum of F4 and F8): 6 F64-Frobenius classes, closure of F4/F8 isomorphisms gives 21 components"
- "F64 point counts 3969..4545, line counts 0,2,3,7,27 (15 split orbits)"
- "6 <= number of F64-isomorphism classes among the 36 <= 21"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の代表を F64 に底変換: F64-Frobenius 類 6、#X(F64) (直接全数評価)、#F64 直線 (公式)、F4/F8 同型の closure"
- type: related
  target: K2953
  note: "F4-同型 (25 類) は F4⊂F64 なので F64 でも同型 → closure に含まれる"
- type: related
  target: K2955
  note: "F8-同型 (30 類) は F8⊂F64 なので F64 でも同型 → closure に含まれる。F4-同型と F8-同型の両方を合流させた closure が 21 成分"
- type: related
  target: K2956
  note: "F16 は F64 の部分体でない (4∤6) ので F16 の 22≤N≤23 とは独立; F32 も同様 (5∤6)"
- type: depends_on
  target: K2948
  note: "F64-Frobenius 類は F2 類の 6 乗 (power[6]); F64 は F4 と F8 の合成体"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f64_base_change_geometry.py
  role: solver
  note: "PG(3,64) 266305 点での直接点評価 (63 s); #F64直線=c1+2c2+3c3+6c6; F64 Frobenius 類 6; F4∪F8 同型 closure 21 成分"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f64_base_change_geometry.json
  role: data
  note: "rows 36, f64_frobenius_classes (6), point/line histograms, isomorphism_closure (21 components), bounds 6..21, summary, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F64BASE/* 3 ゲート + VERIFYF64/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f64_geometry.json
  role: verifier
  note: "subagent verifyf64 の独立検証: 67 チェック全通過 (36 行直接再計算・6 類・closure 21・bounds)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f64_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前 GF(64)=F2[a]/(a^6+a+1), PG(3,64), 独立点評価・closure)"
---

## 設定

F64 = F_{2^6} は **F4 と F8 の合成体** (F_{2^lcm(2,3)}); F4, F8 ⊂ F64。F16 (4∤6)・
F32 (5∤6) は含まない。
F64-Frobenius は `g^6` (`power[6]`)、PG(3,64) は 266305 点。

- **#X(F64)** を 266305 点すべてで直接評価 (36 代表, 63 s)、`4097 + 64·t6` と一致確認。
- **#F64 有理直線** = g⁶ の固定点数 = `c1 + 2·c2 + 3·c3 + 6·c6` (27 直線型; 公式)。
- **F4-同型と F8-同型は F64 でも同型** (F4, F8 ⊂ F64)。両関係の**推移閉包**
  (F4-closure と F8-closure の合併) を union-find で計算 → 21 成分。

## 結果

### 1. F64-Frobenius 類: 6

C1:15, C2:5, C3:4, C4:6, C11:2, C15:4。
- C1 [66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145, 67194, 67195,
  68121, 68125, 68169, 68173, 69968] — **15 軌道すべて 27 F64 直線 (split; g⁶=1)**
- C2 [66882, 66891, 67920, 69969, 70179]
- C3 [67176, 68185, 68189, 70178]
- C4 [66904, 67928, 68105, 68109, 70192, 78091]
- C11 [70193, 72226]
- C15 [69936, 70162, 73248, 73250]

### 2. 点・直線の分布

- **#X(F64)**: 3969(2), 4033(4), 4225(4), 4289(11), **4545(15)**。最小 3969・最大 4545。
  全 36 行が `4097 + 64·t6` と一致。
- **#F64 有理直線**: 0(2), 2(4), 3(10), 7(5), **27(15)**。
  27 直線は C1 の 15 軌道 (= g⁶=1 の split 軌道) ちょうど。
  全 36 行で `c1+2c2+3c3+6c6` と一致 (公式)。

### 3. F4∪F8 同型の closure: 21 成分 → 6 ≤ N_F64 ≤ 21

F4-同型 (25 類) と F8-同型 (30 類) はともに F64 でも同型。両者の推移閉包は
**21 成分** (36 軌道):
- 6: [66912, 66913, 66920, 66921, 67194, 67195]
- 5: [66880, 66881, 67144, 67145, 69968]
- 3: [66882, 66891, 69969]
- 2: [68105, 68109], [68121, 68125], [68169, 68173], [68185, 68189]
- 1: [66904], [67176], [67920], [67928], [69936], [70162], [70178], [70179],
  [70192], [70193], [72226], [73248], [73250], [78091] (14 個)
(各成分は一つの F64-Frobenius 類の中; 確認済み。)
- → **6 ≤ #F64-同型類 ≤ 21** (下界 = F64-Frobenius 類 6、上界 = closure 成分 21)。
- 類似: closure 成分数 / F64-Frobenius 類ごと: C1:4, C2:3, C3:3, C4:5, C11:2, C15:4。
- F64 では F4-同型と F8-同型が合流して closure を作る; 例: F4 の [66880,66881]
  と F8 の [66880,67144,69968], [66881,67145] 等が 1 成分
  [66880,66881,67144,67145,69968] に合わさる。

## 検証

- ゲート `F64BASE/*` 3 個、テスト `F64BaseChangeTests` 2 個。
- #X(F64) は 266305 点の直接評価と 4097+64t6 の一致を全 36 行で assert。
- F64 直線数は公式 (F64 直線の直接列挙はしていない)。
- closure 21 成分・各成分の F64-Frobenius 類内包・bounds を assert。
- 独立検証 (subagent verifyf64; verify_f64_geometry.json): **67 チェック全通過**,
  0 failed。別表現 GF(64)=F2[a]/(a^6+a+1) で 266305 点を直接評価して 36 行一致、
  6 類・closure 21 成分・bounds 6..21・F64 が F4/F8 を含み F16/F32 を含まないことを再確認。
  F64 直線数は公式のみ (直接列挙なし); bounds は tight でない (F64 固有同型は未探索)。

## 限界

- F64-同型類の数は **6〜21 の範囲のみ**; 上界は既知の F4/F8 同型の closure による
  (F64 固有の同型は未探索)。下界は F64-Frobenius 類 6。
- F64 直線数は公式値のみ (列挙検証なし)。
- F64 の接平面プロファイル・Aut は未計算。F128 以降、twist/descent も未計算。
- 対象は 36 F2 軌道の F64 底変換のみ。
