---
id: K2963
title: "F64 接平面プロファイル: 36 の F2 類の F64 底変換は 19 種の接平面プロファイル (7 衝突群) を持つ。F4/F8 同型の closure 21 成分より細かく 2 組を合流させる候補 G1={68121,68125,68169,68173} (4545 点・27 直線・1 Eckardt) と G2={73248,73250} (4225 点・2 直線・0 Eckardt) を残し **19 ≤ N_F64 ≤ 21**。F64-Eckardt 分布 {0:10,1:12,3:3,13:6,45:5}。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_64 tangent profile: 19 distinct values among the 36 F2 orbit base changes"
- "F64 profile collisions merge two pairs of F4/F8 closure components; 19 <= N_F64 <= 21"
- "F64-Eckardt (3,193) histogram {0:10,1:12,3:3,13:6,45:5}"
relations:
- type: extends
  target: K2960
  note: "K2960 の 6≤N_F64≤21 を 19≤N_F64≤21 に改善 (F64 接平面プロファイル 19 値)。closure 21 成分のうち 2 組が profile で合流"
- type: extends
  target: K2950
  note: "36 の F2-同型類の F64 接平面プロファイル (19 値)・F64-Eckardt 分布"
- type: extends
  target: K2952
  note: "接平面プロファイルの分離力: q=2:36, q=4:24, q=8:30, q=16:21, q=32:35, q=64:19 値 (36 類の上で)"
- type: related
  target: K2959
  note: "F32 は 35 値 (完全); F64 は 19 値で closure 21 まで (F16 22 類は 2 点で完全)。F64 では 2 点不変量は未計算"
- type: related
  target: K2955
  note: "F8 同型 (30 類) は F64 でも同型 (closure の一部); F64 profile は closure 上で定数 (確認済み)"
- type: related
  target: K2965
  note: "19≤N_F64≤21 を決着: G1・G2 を F64 2 点不変量が分離 → #F64-同型類 = 21 ちょうど"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f64_profile_engine.cpp
  role: solver
  note: "C++ エンジン: 266305 点の直接評価; packed 24-bit (6 bit/座標) の 4 点ペア法で F64 直線を列挙; グラディエントの接平面マスク; 接平面プロファイル・(3,193) Eckardt"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f64_tangent_profiles.py
  role: solver
  note: "ドライバ: バイナリ入力生成 → g++ コンパイル → 実行 → 解析 → output/f64_tangent_profiles.json (36 行, 19 値, closure 定数性, bounds 19..21)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f64_tangent_profiles.json
  role: data
  note: "rows 36 (tangent_profile_f64 等), f64_tangent_profile (19 distinct, 7 collisions), bounds 19..21, n_eckardt_f64_histogram, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f64_tangent_profiles.log
  role: log
  note: "エンジン出力 (REP/P 行) テキスト"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F64PROF/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f64_profiles.json
  role: verifier
  note: "subagent verifyf64prof の独立検証: 50 チェック全通過 (独自 GF(64) エンジンで 19 値・衝突群・Eckardt 分布を再現)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f64_profiles.py
  role: verifier
  note: "subagent の独立検証スクリプト (別既約多項式 GF(64), 独自エンジン, engine audit, simple families)"
---

## 設定

F64 (266305 点) では xpts が最大 4545 点、F64 直線は最大 27 本。純 Python では重いので
**C++ エンジン** (`f64_profile_engine.cpp`) で計算:
- 266305 点の直接評価 (`Fval`) → X(F64)。
- F64 直線 = **packed 24-bit (6 bit/座標) の 4 点ペア法** (P,Q,P+Q,P+2Q が P¹(F64) の
  4 点) — F32 の 20-bit 版と同じ。NORM は 2^24 テーブル。
- 各 P のグラディエント → 接平面 T_P の点マスク (m ビット)。
- **F64 接平面プロファイル** = P∈X(F64) 上の
  (T_P に含まれる F64 直線数 a, T_P に含まれる F64 点数 b) の多重集合。
  (3,193) = F64-Eckardt (star 三接平面: 1+3·64=193 点; triangle は 3·65−3=192 点)。

## 結果

- **F64 接平面プロファイルは 19 値** (36 代表)。サイズ分布
  {1:12, 2:3, 3:1, 4:1, 5:1, 6:1} (12 単独 + 7 衝突群)。
- 衝突群 (7):
  [66880,66881,67144,67145,69968] (5),
  [66882,66891,69969] (3),
  [66912,66913,66920,66921,67194,67195] (6),
  [68105,68109] (2),
  **[68121,68125,68169,68173] (4)**,
  [68185,68189] (2),
  **[73248,73250] (2)**。
- profile は F4/F8 同型 closure の 21 成分上で定数 (F4 25 類・F8 30 類でも定数, 確認済み);
  21 成分 → 19 値 なので、profile が closure の 2 組を合流させる:
  - **G1** = {68121,68125} ∪ {68169,68173} = {68121,68125,68169,68173}
    (F64: 4545 点・27 直線・1 Eckardt; profile
     {(0,64):1269,(0,65):31,(0,66):1624,(1,128):1464,(1,129):24,(3,192):132,(3,193):1})
  - **G2** = {73248,73250} (F64: 4225 点・2 直線・0 Eckardt; profile
     {(0,64):1997,(0,65):54,(0,66):2044,(1,128):128,(1,129):2})
- → **19 ≤ #F64-同型類 ≤ 21** (下界 = profile 19 値; 上界 = closure 21 成分)。
  残る未決は G1・G2 の 2 組のみ。
- **F64-Eckardt (3,193) 分布**: {0:10, 1:12, 3:3, 13:6, **45:5**}。
- profile は F64-Frobenius 類 (6) 上では定数でない (Frobenius 類は同型の必要条件に
  すぎないため; 例: C1 の 15 軌道で 3 つの profile 値に分かれる)。
- simple F64 family (perm 24, 単 transvection 756, diag 250047) では候補 G1・G2 の
  同型は見つからず。**注意**: 固定 8 点サンプルで perm (2,3) swap が偽陽性
  → 全 266305 点で検算すると bad 4401 の非同型; ランダム 20 点サンプルでは検出されず。
  教訓: サンプルはランダムに取り、当たりは必ず全体で検証。

## 検証

- ゲート `F64PROF/*` 2 個、テスト `F64TangentProfileTests` 2 個。
- 36 行で profile 和 = #X(F64)、直線数 = K2960 値、Eckardt = (3,193) 数。
- profile が closure 成分・F4 類・F8 類上で定数であることを assert。
- 独立検証 (subagent verifyf64prof; verify_f64_profiles.json): **50 チェック全通過**。
  別既約多項式 GF(64)=F2[z]/(z^6+z^3+1) の独自エンジンで 19 値・衝突群・Eckardt 分布を
  再現; engine audit (NORM 完全性, 4 点テスト, gradient 等), bounds, simple families も確認。
  (subagent の独自エンジンは初回、有限差分 gradient を正規化点で評価するバグで不一致 →
   修正後に完全一致。a∈{0,1,3} の理論的チェックが手がかりになった。)

## 限界

- **K2965 で確定**: G1・G2 は F64 2 点不変量で分離 → #F64-同型類 = 21 ちょうど。
- F64 2 点不変量は未計算 (O(m²) ビット交差が重い)。
- F64 の Aut、F128 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F64 底変換のみ。
