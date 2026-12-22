---
id: K2958
title: "F2 → F32 底変換: 36 の F2 類は 17 の F32-Frobenius 類に分かれる (C1:2, C6:1, C7:3, C8:2, C11:1, C12:1, C13:4, C14:2, C16:3, C17:1, C18:2, C19:1, C20:6, C21:1, C22:2, C23:2, C24:2)。#X(F32)=1025+32·t5 を 33825 点の直接評価で全 36 行検証 (961〜1249 点)、#F32 有理直線 = c1+5c5 (0〜27 本)。27 直線を持つのは 69936, 73248 の 2 軌道のみ (g⁵=1, split)。F32 は F4・F8・F16 のいずれも含まない (部分体は F2 のみ) ので独立な関係; 17 が F32-同型類の下界。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_32 base change of the 36 cubic-surface classes: 17 F32-Frobenius classes"
- "F32 point counts 961..1249 and F32-rational line counts 0..27"
- "the F2 class tower at F32: 36 orbits -> 17 Frobenius classes; only 69936,73248 split"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の代表を F32 に底変換し、F32-Frobenius 類 (17)・F32 有理点 (直接全数評価)・F32 有理直線数 (公式) を計算"
- type: depends_on
  target: K2948
  note: "F32-Frobenius 類は F2 類の 5 乗 (power[5])"
- type: related
  target: K2956
  note: "F16 は F32 の部分体でない (2∤5) ので F16 の 22≤N≤23 とは独立; F32 の F2 由来の 17 類が下界"
- type: related
  target: K2952
  note: "接平面プロファイルの分離力の系列: q=2:36, q=4:24, q=8:30, q=16:21 値; F32 のプロファイルは未計算 (17 Frobenius 類が下界)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f32_base_change_geometry.py
  role: solver
  note: "PG(3,32) 33825 点; 36 代表の #X(F32) を直接全数評価 (1025+32t5 と一致); #F32直線=c1+5c5; 17 Frobenius 類"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f32_base_change_geometry.json
  role: data
  note: "rows 36 (rep, class_f2, class_f32, n_points_f32, n_lines_f32); f32_frobenius_classes (17), point/line histograms, summary, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F32BASE/* 2 ゲート + VERIFYF32/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f32_geometry.json
  role: verifier
  note: "subagent verifyf32 の独立検証: 46 チェック全通過 (36 行再計算・全 36 行の F32 直線を直接列挙) "
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f32_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前 GF(32), PG(3,32), 独立 F32 直線列挙)"
---

## 設定

K2950 の 36 の F2-同型類を F32 上で読む。F32-Frobenius は `g^5` なので、
F32 の Frobenius 類は `power[5]` (K2948) で与えられる。
PG(3,32) は 33825 点 (32³+32²+32+1)。

- **#X(F32)** を 33825 点すべてで F を直接評価して数え、
  `1025 + 32·t5` (t5 = trace(g⁵) = F32 クラスの trace) と全 36 行で一致を確認。
- **#F32-有理直線** = g⁵ の固定点数 = `c1 + 5·c5` (27 直線型の 1-サイクル・5-サイクル数)。
  q=32 では点が ~1000、ペア ~10⁶ で全直線列挙は重いので公式で計算 (q=2,4,8,16 では
  列挙で検証済み)。**subagent verifyf32 が F32 でも全 36 行を直接列挙 (4 点ペア法) で
  検証し、全一致** (20,956,592 ペア; 15.3 s)。
- F32 は F4・F8・F16 のいずれも部分体に持たない (F_{2^m}⊂F_{2^n} ⟺ m|n;
  2∤5, 3∤5, 4∤5)。F32 が含むのは F2 だけ。

## 結果

### 1. F32-Frobenius 類: 36 → 17

サイズ: C1:2, C6:1, C7:3, C8:2, C11:1, C12:1, C13:4, C14:2, C16:3, C17:1,
C18:2, C19:1, C20:6, C21:1, C22:2, C23:2, C24:2。
内訳:
- C1 [69936, 73248] — 27 F32 直線 (split; 両方とも C15 クラス order 5 で g⁵=1)
- C16 [66880, 73250, 70162] — 注意: 66880(C16) と 73250,70162(C25) が同じ F32 類
- C18 [67920, 66882], C20 [70192,78091,67928,68105,68109,66904],
  C7 [68121,66920,66913], C13 [70178,68185,68189,67176],
  C22 [68173,67144], C23 [68169,67145], C24 [70179,69969],
  C14 [70193,72226], C8 [68125,66921], C6 [66912], C11 [67195], C12 [67194],
  C17 [66881], C19 [66891], C21 [69968]。
- → **17 が F32-同型類の下界** (F32-同型なら F32-Frobenius 類が一致する)。

### 2. 点・直線の分布

- **#X(F32)**: 961 が 1、993 が 3、1025 が 6、1057 が 11、1089 が 7、1121 が 2、
  1153 が 1、1185 が 3、1249 が 2 (最小 961, 最大 1249)。直接評価で確認。
- **#F32 有理直線**: 0 が 12、1 が 11、3 が 5、5 が 2、9 が 1、15 が 3、**27 が 2**。
  27 直線を持つのは **69936, 73248** の 2 軌道のみ (g⁵=1 → split)。
  24 軌道が F32 直線を持つ。
- これら 2 軌道は F4・F8・F16 では別類だった (F16: 69936, 73248 は共に
  F16-Frobenius 類 C15 だが F16-同型類としては別)。F32 では両方 split に
  なるので **F32-同型の候補** (未検定)。

### 3. 他の体との関係

F32 は F4・F8・F16 を含まないので、F32-同型関係はそれらと独立 (F2 同型だけが
含まれる)。例: F4-同型の 66912/66913 は F32 では Frobenius 類が C6/C7 で異なり
F32-非同型; F8-同型の 66912/67195 は C6/C11 で異なり F32-非同型。

## 検証

- ゲート `F32BASE/*` (2 個)、テスト `F32BaseChangeTests` (2 個)。
- #X(F32) は全 36 行で 33825 点の直接評価と `1025+32t5` の一致を assert。
- #X(F32) は直接評価 (`1025+32t5`) で確認。F32 直線数 `c1+5c5` は subagent が
  全 36 行で直接列挙 (4 点ペア法) して一致を確認 (20,956,592 ペア)。
- 分割・ヒストグラム・27 直線軌道を assert。
- 独立検証 (subagent verifyf32; verify_f32_geometry.json): **46 チェック全通過**
  (0 mismatch)。36 行再計算 (点・直線)、17 類、ヒストグラム、27 直線軌道
  [69936,73248] を再現。ボーナス: 全 36 行の F32 直線を直接列挙 (20,956,592 ペア、
  15.3 s) し `c1+5c5` と一致。

## 限界

- F32-同型類の数は **17 以上** のみ (上界なし)。F32 接平面プロファイルは未計算
  (直線は verifyf32 が列挙済み)。
- F32 の Aut、F64 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F32 底変換のみ。
