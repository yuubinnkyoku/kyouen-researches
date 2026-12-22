---
id: K2962
title: "F16 同型類 22 ちょうど: 最後の候補対 (F4 類 {66880,66881} ~ {66882,66891}) が F16-同型であることを 27 直線・45 Eckardt (GQ(4,2)) の配置を使った structured search で発見 (66880→66882, λ=10, 候補 9)。F16 2 点接平面不変量 (22 値) はこの 36 類で完全不変量; F16 接平面プロファイルは 21 値で不完全 (唯一の衝突類 [73248], [73250])。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_16-isomorphism classes among the 36 cubic-surface base changes: exactly 22"
- "the last F16 candidate {66880,66881}~{66882,66891} is F16-isomorphic (lambda=10)"
- "F16 two-point tangent invariant is complete on these 36 classes; F16 tangent profile (21 values) is not"
relations:
- type: extends
  target: K2957
  note: "K2957 の 23 類・残る候補 1 対を決着: 候補対が F16-同型 (明示 M) → F16-同型類 22 ちょうど"
- type: extends
  target: K2956
  note: "K2956 の F16 プロファイル 21 値・2 点 22 値 → 22 類確定で 2 点不変量が完全、プロファイルは不完全 (衝突 [73248],[73250]) と判明"
- type: related
  target: K2953
  note: "F4-同型 25 類 ⊃ F16-同型 22 類 (F4⊂F16 なので F4-同型は F16-同型; F16 で 3 合流追加: 候補 A の F4 2 類の合流)"
- type: related
  target: K2955
  note: "F8-同型類 30 (F8 は F16 の部分体でない); F16-同型 22 とは独立"
- type: related
  target: K2961
  note: "F32 は 35 類 (完全不変量は F32 プロファイル)。F16 は 22 類で、完全不変量は 2 点不変量 (profile は 21 値で不完全)。F32 は F16 を含まない"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f16_pair_isom_search.py
  role: solver
  note: "structured F16 search: 2 Eckardt on line + 2 Eckardt on skew line; c1/c0・c3/c2 は 5 Eckardt の残り 3 点座標集合から; c2 は T_{P0} 内の Eckardt 点 R の像が T_{Q0} に入る線形条件 (発見タプルでは退化 ga=gb=0 → c2 15 通り列挙); 候補 9 で発見 (1.2 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f16_isom_resolution.py
  role: solver
  note: "同型の再検証 (homogeneous 4369 点, 可逆, 全単射) + K2957 の 23 類から 22 類へ合流; 2 点完全性・profile 衝突の確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f16_isom_search_66880_66882.json
  role: data
  note: "found true, λ=10, c2=9, r1=3, r2=3, Q=[30,417,2721,273], M=[[12,4,10,3],[0,0,3,14],[13,13,5,8],[0,0,8,8]], candidate 9"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f16_pair_isom_search.log
  role: log
  note: "実行ログ (FOUND at tested 9 lambda 10 c2 9)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f16_isomorphism_classes_final.json
  role: data
  note: "22 F16-同型類 (9 合流群 + 13 単独), isomorphism, n_f16_tangent_profiles 21, n_f16_two_point_values 22, complete flags, profile_collision_classes [[73248],[73250]], checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F16FINAL/* 3 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f16_final.json
  role: verifier
  note: "subagent verifyf16final: 62 チェック中 61 合格 (1 件は c2 一意性の記述への指摘 → K2962 修正済み; 同型・22 類・21/22 partition は再現)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f16_final.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前 GF(16), 独自幾何, 同型検証, 時間制限つき)"
---

## 設定

K2957 は F16-同型類 23 類を残し、候補 1 対 = F4 類 {66880,66881} ~ {66882,66891}
(4 軌道 66880,66881,66882,66891) が未決だった。本項は 66880 → 66882 の
F16-同型を明示して決着する (66881, 66891 はそれぞれ 66880, 66882 と F4-同型)。

F16 幾何 (66880, 66882 とも同じ): 369 点、**27 F16 直線**、**45 F16-Eckardt 点**。
各直線に 5 Eckardt、各 Eckardt は 3 直線; 各直線は 10 直線と交わる
(135 交差対 / 351)。incidence は **GQ(4,2)** (45 点, 27 直線, 5 点/直線, 3 直線/点)。

## 検索 (structured F16 frame search)

- 基底: 直線 ℓ1 上の 2 Eckardt 点 P0,P1 + ℓ1 に skew な ℓ2 上の 2 Eckardt 点 P2,P3。
- 同型は ℓ1→ℓ1'、ℓ2→ℓ2' (skew) を保つ。M は対角を除き一意:
  `M = [c0Q0, c1Q1, c2Q2, c3Q3][P0..P3]^{-1}`。
- **c1/c0**: 直線 ℓ1 の 5 Eckardt 点の座標は {0,∞} ∪ A (|A|=3); M は t→(c1/c0)t と
  作用するので、c1/c0 は A を ℓ1' の A' に写す (r·A=A') もの。同様に c3/c2。
- **c2**: T_{P0} 内の Eckardt 点 R (ℓ1 上にない) をとる。M(T_{P0})=T_{Q0} なので
  M(c2)R ∈ T_{Q0}。これは c2 について**線形**条件 ga + c2·gb = 0 (必要条件)。
  **発見したタプルでは ga=gb=0 で条件が恒等 (退化) になり**、c2∈F16* の 15 通りを
  列挙して c2=9 を発見した (candidate 9)。(条件が非退化なら c2 は一意に決まる。)
- 列挙: 540 順序付き共線 Eckardt 対 × (16 skew 直線 × 20 順序対)= 最大 172,800 Q タプル。
  検索は**候補 9** で発見 (1.2 s)。
- **結果**: λ=10, c2=9, r1=3, r2=3, Q=[30,417,2721,273],
  M = [[12,4,10,3],[0,0,3,14],[13,13,5,8],[0,0,8,8]]。
- 検証: `Fval(66882, M p) = 10·Fval(66880,p)` が **全 4369 点**で成立 (bad 0);
  M 可逆; X(F16) 369 点 → 369 点の全単射; **27 直線すべて**が直線へ・
  **45 Eckardt すべて**が Eckardt へ写る。

## 帰結: #F16-同型類 = 22 ちょうど

- K2957 の 23 類から、[66880,66881] と [66882,66891] が 1 類
  [66880,66881,66882,66891] に合流 → **22 類** (9 合流群 + 13 単独)。
  合流群: [66880,66881,66882,66891], [66912,66913,66920,66921], [67144,67145],
  [67176,67194,67195], [68105,68109], [68121,68125], [68169,68173],
  [68185,68189], [69968,69969]。
- **F16 2 点接平面不変量 (22 値) はこの 36 類で完全不変量** (22 値 = 22 類)。
- **F16 接平面プロファイル (21 値) は不完全**: 唯一の profile 衝突は
  単独類 {73248} と {73250} (2 点不変量が分離)。→ profile は 21 値だが、
  22 類を分けるには 2 点が必要。
- F4-同型 25 類 → F16 22 類 (F4⊂F16 で F4-同型は F16-同型; F16 で追加合流は
  候補 A の F4 2 類の合流のみ)。F8 は 30 類、F32 は 35 類 (F16 を含まない)。

## 検証

- ゲート `F16FINAL/*` 3 個、テスト `F16FinalIsomorphismTests` 2 個。
- 同型: homogeneous 4369 点 (bad 0)・可逆・全単射・直線 27/27・Eckardt 45/45。
- 22 類・2 点完全・profile 衝突 [73248],[73250] を assert。
- 独立検証 (subagent verifyf16final; verify_f16_final.json): 62 チェック中 **61 合格**。
  同型 (homogeneous 4369 点 bad 0, 逆方向 inverse_bad 0, 可逆, 全単射, 直線 27/27,
  Eckardt 45/45), search logic (比の法則・基底), GQ(4,2) 幾何, 22 類 (9+13), 21/22
  partition は再現。
  1 件の「不合格」は **c2 一意性の記述**への指摘: 発見タプルは ga=gb=0 で線形条件が
  恒等になり「通常一意」の記述が当てはまらない → 上記の通り修正 (数学的結論は不変)。
  時間制限のため他 34 代表の profile は保存行から再集計 (立方体からは未再計算)。

## 限界

- F16 の同型類は **36 F2 軌道の F16 底変換**についてのみ。
- 完全性はこの 36 類についての計算 (一般定理ではない)。
- F64 は 6〜21 (未決); F128 以降、Aut、twist/descent は未計算。
- F16 の Aut などは未計算。
