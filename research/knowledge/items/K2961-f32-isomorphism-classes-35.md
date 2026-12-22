---
id: K2961
title: "F32 同型類: 唯一の候補対 {66880,70162} が F32-同型であることを 15 直線・15 Eckardt (doily GQ(2,2)) の配置を使った structured search で発見 (λ=19, 候補 137)。F32 接平面プロファイル (35 値) はこの 36 類で完全不変量であり、**#F32-同型類 = 35 ちょうど** (1 合流対 {66880,70162} + 34 単独)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_32-isomorphism classes among the 36 cubic-surface base changes: exactly 35"
- "the last F32 collision {66880,70162} is F32-isomorphic via an explicit M (lambda=19)"
- "F32 tangent profile is a complete invariant on these 36 classes"
relations:
- type: extends
  target: K2959
  note: "K2959 の 35≤N_F32≤36 を決着: 唯一の衝突 {66880,70162} が F32-同型 → N_F32 = 35 ちょうど; F32 接平面プロファイルは完全不変量"
- type: extends
  target: K2958
  note: "F32 の点 (1185)・直線 (15)・Eckardt (15) の配置 (doily GQ(2,2)) を使った structured search で {66880,70162} の F32-同型を発見"
- type: extends
  target: K2950
  note: "36 の F2-同型類の F32-同型類分割: 35 類 (1 合流対 + 34 単独)"
- type: related
  target: K2957
  note: "F16 は 23 類 (22≤N≤23, 候補 A 未決)。F32 は F16 を含まないので独立: F32-同型の {66880,70162} は F16 では別類 (66880 は {66880,66881} 類、70162 は単独)"
- type: related
  target: K2955
  note: "F8 は 30 類。F8-同型 5 群は F32 では分離 (F8⊄F32); F4-同型も F32 では分離"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f32_pair_isom_search.py
  role: solver
  note: "structured F32 search: 2 Eckardt on line + 2 Eckardt on skew line; c1/c0・c3/c2 は第 3 Eckardt 点で確定; c2∈F32* を 31 通り; 90×48×31=133,920 候補中 137 番目で発見 (2.0 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f32_isom_summary.py
  role: solver
  note: "同型の再検証 (homogeneous 33825 点, 全単射, 可逆) + union-find で 35 類; profile 完全性の確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f32_isom_search_66880_70162.json
  role: data
  note: "found true, λ=19, c2=13, Q=[4111,11381,29195,10119], r1=19, r2=30, M, 候補 137 / 4320×31, 2.0 s, full_check_ok"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f32_pair_isom_search.log
  role: log
  note: "実行ログ (found candidate after 137 tests)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f32_isomorphism_classes.json
  role: data
  note: "35 F32-同型類 (merged [[66880,70162]] + 34 単独), isomorphism {M, λ, verified}, profile_complete true, per-Frobenius-class counts, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F32ISO/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f32_iso.json
  role: verifier
  note: "subagent verifyf32iso の独立検証: 57 チェック全通過 (M の独立検証・search logic・35 類・profile 完全性)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f32_iso.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前 GF(32)・検算 det(M)=4・M^{-1} 両方向・全 36 行 profile 再計算)"
---

## 設定

K2959 は F32 接平面プロファイルが 35 値で、唯一の衝突が {66880, 70162} であることを
示し 35 ≤ N_F32 ≤ 36 を残した。本項はこの最後の 1 対を決着させる。

{66880, 70162} の F32 幾何 (両方同じ):
- 1185 点、**15 F32 直線**、**15 F32-Eckardt 点** (profile (3,97))。
- **各直線は 3 Eckardt 点を含み、各直線は 6 本の他の直線と交わる**
  (45 交差対 / 105 対)。15 Eckardt 点・15 直線・点が 3 直線・直線が 3 Eckardt と
  いう incidence は **doily GQ(2,2)**。
- F32-Frobenius 類 C16 に属する (C16 = [66880, 73250, 70162])。

## 検索 (structured F32 frame search)

- 基底: 直線 ℓ1 上の 2 つの Eckardt 点 P0, P1 と、ℓ1 に skew な直線 ℓ2 上の
  2 つの Eckardt 点 P2, P3 (2 本の skew 直線上の 4 点 → 射影基底)。
- 同型は ℓ1→ℓ1', ℓ2→ℓ2' (skew) を保つ。M は対角 (c0..c3) を除いて一意:
  `M = [c0 Q0, c1 Q1, c2 Q2, c3 Q3] [P0,P1,P2,P3]^{-1}`。
- **比 c1/c0 は第 3 の Eckardt 点の行き先で決まる**: ℓ1 の第 3 Eckardt 点を
  t 座標で書くと (P0 + t P1)、M はその座標を t → (c1/c0)·t と写す; 行き先は
  ℓ1' の第 3 Eckardt 点なので `c1/c0 = t'/t`。同様に `c3/c2 = t''/t'''`。
  残る自由度は c0=1 での c2 ∈ F32* (31 通り)。
- 列挙: 90 順序付き共線 Eckardt 対 (ℓ1') × 48 (skew な ℓ2' 上の順序付き対) × 31
  = **133,920 候補**。137 番目で発見 (2.0 s)。
- **結果**: λ=19, c2=13,
  M = [[31,16,12,17],[19,29,28,31],[29,15,30,16],[13,28,19,18]],
  Q=[4111,11381,29195,10119], r1=19, r2=30。
- 検証: `Fval(70162, M p) = 19·Fval(66880, p)` が **全 33825 点**で成立 (bad 0);
  M は可逆; X(F32) の 1185 点を 1185 点に全単射で写す。

## 帰結: #F32-同型類 = 35 ちょうど

- 35 個の異なる F32 接平面プロファイル値 (K2959) は ≥35 類を与える。
- 唯一の衝突 {66880,70162} が同型なので、この 2 つは 1 類に合流。
- → **F32-同型類 = 35 類** (1 合流対 {66880,70162} + 34 単独)。
- すなわち **F32 接平面プロファイル (35 値) はこの 36 類で完全不変量**
  (F32 2 点不変量も 35 値で同様に完全)。
- F32-Frobenius 類 (17) ごとの F32-同型類数: C1:2, C6:1, C7:3, C8:2, C11:1,
  C12:1, C13:4, C14:2, **C16:2** (3 軌道 → {66880,70162} と {73250}),
  C17:1, C18:2, C19:1, C20:6, C21:1, C22:2, C23:2, C24:2 (計 35)。
- F32 は F16 を含まないので独立: F32-同型の {66880,70162} は F16 では別類
  (66880 は {66880,66881} 類、70162 は単独)。F4-同型 (25 類) も F8-同型 (30 類) も
  F32 では分離する (profile が異なる; F4, F8 ⊄ F32)。

## 検証

- ゲート `F32ISO/*` 2 個、テスト `F32IsomorphismClassesTests` 2 個。
- 同型: homogeneous 33825 点 (bad 0)・可逆・X(F32) 上の全単射。
- 35 類 = 35 プロファイル値 (profile 完全) を assert。
- 独立検証 (subagent verifyf32iso; verify_f32_iso.json): **57 チェック全通過** (0 discrepancy)。
  det(M)=4, M^{-1} 両方向 (F(S,M^{-1}q)=29 F(T,q), 19^{-1}=29)、係数恒等式、
  X(F32) の全単射、15 直線・15 Eckardt の保存、search logic (比の法則 t'=(β/α)t を
  全 90 対で確認、4320 Q タプル全てが射影基底)、36 行 profile の独立再計算、
  35 類 (1 対 + 34 単独) と profile 完全性を再確認。

## 限界

- F32 の同型類は **36 F2 軌道の F32 底変換**についてのみ (F32 上の全同型類ではない)。
- profile 完全性はこの 36 類についての計算 (一般定理ではない)。
- F16 の候補 A (22≤N≤23) は未決のまま; F64 は 6〜21; F128 以降・Aut・twist は未計算。
