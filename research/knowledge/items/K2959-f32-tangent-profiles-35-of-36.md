---
id: K2959
title: "F32 接平面プロファイル: 36 の F2 類の F32 底変換は 35 種の接平面プロファイル (唯一の衝突 {66880,70162}) を持ち、F32 2 点不変量も同じ 35 値で細分しない → 35 ≤ #F32-同型類 ≤ 36 (未決は {66880(C16), 70162(C25)} の 1 対のみ)。F32-Eckardt 分布 {0:27,1:4,2:1,4:1,5:1,15:2}。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_32 tangent profile gives 35 distinct values among the 36 F2 base changes; unique collision {66880,70162}"
- "F32-Eckardt (3,97) histogram; F32 two-point invariant does not refine"
- "35 <= number of F32-isomorphism classes among the 36 <= 36"
relations:
- type: extends
  target: K2958
  note: "F32 の点・直線 (K2958, verifyf32 が全 36 行の直線を列挙済み) を使って F32 接平面プロファイル・2 点不変量を計算: 35 値・唯一の衝突 {66880,70162} → 35≤N≤36"
- type: extends
  target: K2950
  note: "36 の F2-同型類の F32 接平面プロファイル (35 値) と 2 点不変量 (35 値)"
- type: related
  target: K2952
  note: "接平面プロファイルの分離力: q=2:36 (完全), q=4:24, q=8:30, q=16:21, q=32:35 値 (36 類の上で)"
- type: related
  target: K2957
  note: "F16 では 23 類 (22≤N≤23; 残る候補 A); F32 は F16 を含まないので独立 (F16 の A とは別問題)"
- type: related
  target: K2961
  note: "K2959 の 35≤N≤36 を決着: 唯一の衝突 {66880,70162} が F32-同型 (structured search, 明示 M) → #F32-同型類 = 35 ちょうど; F32 接平面プロファイルは完全不変量"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f32_tangent_profiles.py
  role: solver
  note: "PG(3,32) 33825 点での直接点評価; packed 20-bit による 4 点ペア法の直線列挙 (528×lines 検査); F32 接平面プロファイル・2 点不変量・F32-Eckardt"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f32_tangent_profiles.json
  role: data
  note: "rows 36 (tangent_profile_f32, two_point_profile_f32, n_eckardt_f32, ...), f32_tangent_profile (35 distinct, collision {66880,70162}), f32_two_point_profile (35, same collision), summary, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f32_tangent_profiles.log
  role: log
  note: "実行ログ (36 行の profile; 47.9 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F32PROF/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f32_profiles.json
  role: verifier
  note: "subagent verifyf32prof の独立検証: 48 チェック全通過 (36 行・35 値・唯一衝突・2 点同一分割)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f32_profiles.py
  role: verifier
  note: "subagent の独立検証スクリプト (別既約多項式の GF(32), 独立 F32 直線列挙・profile・2 点)"
---

## 設定

K2958 の F32 点・直線データ (verifyf32 が全 36 行の F32 直線を packed 4 点ペア法で
列挙済み) を使って、F32 の接平面プロファイルと 2 点不変量を計算した:

- **点**: PG(3,32) 33825 点を直接評価 (各代表 961〜1249 点)。
- **F32 直線**: packed 20-bit 点エンコーディングによる 4 点ペア法
  (P,Q,P+Q,P+2Q が P¹(F32) の 4 点; 正規化して重複除去)。528×#lines 検査つき。
- **F32 接平面プロファイル**: P∈X(F32) 上の
  (T_P に含まれる F32 直線数, T_P に含まれる F32 点数) の多重集合。
  (3,97) エントリ = F32-Eckardt 点 (star 三接平面は 1+3·32=97 点)。
- **F32 2 点接平面不変量**: 相異なる 2 点の unordered pair {P,Q} ごとの
  `|X(F32)∩T_P∩T_Q|` の多重集合。

## 結果

- **F32 接平面プロファイルは 35 値** (36 代表中 34 単独 + 1 衝突群):
  **唯一の衝突は {66880, 70162}**。
  その profile は両方 `{(0,33):720, (1,65):450, (3,97):15}`。
- **F32 2 点不変量も 35 値**で、同じ衝突 {66880,70162} のまま (**細分しない**)。
- **F32-Eckardt 分布**: {0:27, 1:4, 2:1, 4:1, 5:1, **15:2**}。
  15 Eckardt を持つのは 66880 と 70162。
- → **35 ≤ #F32-同型類 ≤ 36**。未決は {66880(C16), 70162(C25)} の 1 対のみ。
  この 2 つは共に F32-Frobenius 類 C16 に属する (C16 の 3 軌道 [66880,73250,70162]
  のうち、73250 はプロファイルが異なり分離)。
  perm / diag / 単 transvection / perm·diag の simple family (30,187 + 714,984 個) では
  F32-同型は見つからず (未決)。
- 接平面プロファイルの分離力: q=2 は 36 値 (完全)、q=4 は 24、q=8 は 30、q=16 は 21、
  **q=32 は 35 値**。F32 ではほぼ完全 (36 中 35)。
- F32 は F4・F8・F16 を含まない (部分体は F2 のみ) ので、この 35 値・35≤N≤36 は
  F16 の 22≤N≤23 や F4/F8 の結果とは独立。

## 検証

- ゲート `F32PROF/*` 2 個、テスト `F32TangentProfileTests` 2 個。
- 36 行で profile の和 = #X(F32)、Eckardt = (3,97) カウント、直線数 = K2958 値、
  passes = 528×lines を assert。
- 独立検証 (subagent verifyf32prof; verify_f32_profiles.json): **48 チェック全通過**,
  0 mismatch。別既約多項式 GF(32)=F2[t]/(t^5+t^3+1) で 36 行を再計算し、35 値・
  衝突 {66880,70162}・2 点同一分割・Eckardt 分布を再現。profile 和 = #X(F32)、
  Eckardt = (3,97) 数、2 点ヒスト和 = C(n,2) も再確認。
- 注意: 「simple family で同型なし」は lead のテスト (artifact は無し; verify は未再実行)。
- 参考: 10 軌道では T_P に含まれる直線が P を通らない場合がある (定義は
  「T_P に含まれる F32 直線数」なので整合)。

## 限界

- **K2961 で決着**: 唯一の候補 {66880,70162} は F32-同型 (明示 M, λ=19, 候補 137)
  → #F32-同型類 = **35 ちょうど**; F32 接平面プロファイルはこの 36 類で完全不変量。
- F32 の Aut、F64 以降、twist/descent は未計算。
- F32 プロファイルは 36 代表についての計算。F32 一般の定理ではない。
