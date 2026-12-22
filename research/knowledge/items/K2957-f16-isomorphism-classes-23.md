---
id: K2957
title: "F16 同型類: K2956 の 3 候補合流対のうち 2 対 (67176 ~ {67194,67195}, 69968 ~ 69969) を『点ごとの local two-point profile』の型で制限した structured F16 frame search で合流させた。F4-同型 25 類 → F16-同型類 23 類、残る候補対は {66880,66881} ~ {66882,66891} の 1 対のみで未決 → 22 ≤ N ≤ 23 (N=22 なら 2 点不変量が完全、N=23 なら残る対が唯一の 2 点衝突)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_16-isomorphism classes among the 36 base changes: 23 after resolving 2 of 3 candidate pairs"
- "local two-point profile types and structured F16 frame searches (local8, local6)"
- "22 <= N_F16 <= 23, one open pair {66880,66881} ~ {66882,66891}"
relations:
- type: extends
  target: K2956
  note: "K2956 の 3 候補合流対のうち 2 対を明示 F16-同型で合流させ、22≤N≤25 を 22≤N≤23 に狭めた。残る 1 対は未決"
- type: extends
  target: K2950
  note: "36 の F2-同型類の代表的 F16-同型類分割: 23 類 (10 合流群 + 13 単独) と残る候補 1 対"
- type: related
  target: K2953
  note: "F4-同型 25 類は F16 でも同型 (F4⊂F16)。F16 でさらに 2 合流 → 23 類"
- type: related
  target: K2955
  note: "F8-同型類 30。F8-同型と F16-同型は互いに包含しない (F8 合流 5 群は F16 で分離; F16 合流の 2 対は F8 で別類)"
- type: related
  target: K2962
  note: "残る候補 A ({66880,66881}~{66882,66891}) が F16-同型であることを structured search で発見 (66880→66882, λ=10) → F16-同型類 22 ちょうど; 2 点不変量が完全、profile は 21 値で不完全"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f16_isom_search.py
  role: solver
  note: "F16 structured frame search: local two-point profile 型 (local8: 型サイズ 1,8,24,96,96; local6: 型サイズ 6,135,180) で基底と候補を制限。local8 は 67176→67194, local6 は 69968→69969 を発見"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f16_isom_summary.py
  role: solver
  note: "2 同型の再検証 (homogeneous 4369 点) + F4 合流辺と合わせた union-find → f16_isomorphism_classes.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f16_isomorphism_classes.json
  role: data
  note: "23 F16-同型類 (10 合流群 + 13 単独), 2 点値 22, プロファイル値 21, 残る候補 1 対 open, bounds 22..23, isomorphisms 2 件"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f16_isom_local8_67176_67194.json
  role: data
  note: "found true, λ=1, Q 6 個目, 0.6 s, homogeneous 4369 点検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f16_isom_local6_69968_69969.json
  role: data
  note: "found true, λ=1, Q 1 個目, 0.3 s, homogeneous 4369 点検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F16ISO/* 4 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f16_iso.json
  role: verifier
  note: "subagent verifyf16iso の独立検証: 45 チェック全通過 (2 同型・local 型・F4 遷移・union-find 23 類・open 対の不変量)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f16_iso.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前 GF(16), PG(3,16), 独立 union-find)"
---

## 設定

K2956 は F16 で 22 ≤ N ≤ 25、候補合流 3 対を残した:
- A: {66880,66881} ~ {66882,66891}  (369 点, 27 F16 直線, 45 Eckardt)
- B: {67176} ~ {67194,67195}       (225 点, 0 F16 直線)
- C: {69968} ~ {69969}             (321 点, 9 F16 直線, 6 Eckardt)

本項は **点ごとの local two-point profile** を導入して B・C を決着させる:
`P` の local profile = `Q ≠ P` にわたる `|X(F16)∩T_P∩T_Q|` の多重集合。
F16-同型は local profile を保つので、点は local 型に分かれる (両メンバーで一致を確認)。
- B (67176 等): local 型のサイズは 1, 8, 24, 96, 96。
  1 点だけの型 (1 点) と 8 点の型から基底を選び、その像も同じ型から。
  `local8`: Q 候補 = その 8 点から 3 点順序付き (336)。
- C (69968 等): local 型のサイズは 6, 135, 180。6 点の型 (= 6 Eckardt 点) から
  基底 4 点、像も同じ 6 点型から。`local6`: Q 候補 = 6 点から 4 点順序付き (360)。

frame search は F8 と同じ: `M = [c_i Q_i][P_i]^{-1}` (c0=1; c1,c2,c3 ∈ F16* で 15³=3375)、
3 点フィルタ → 係数比例 → **homogeneous 4369 点チェック** `Fval(T,Mp)=λFval(S,p)`。

## 結果: B・C が合流 → 23 類 (残る候補 A のみ)

2 個の明示 F16-同型 (λ=1, 全 4369 点で検証):
- **67176 → 67194** (`local8`; Q 6 個目, 0.6 s; M = [[1,7,0,2],[0,1,0,6],[0,0,1,6],[0,0,0,1]])
- **69968 → 69969** (`local6`; Q 1 個目, 0.3 s; M = [[5,2,1,0],[3,6,0,1],[0,1,0,0],[1,0,0,0]])

F4-同型 (25 類, F4⊂F16 なので F16 でも同型) に上の 2 同型を加えた union-find:
- **F16-同型類 = 23 類** (10 合流群 + 13 単独):
  3 重 {67176(C13),67194(C12),67195(C11)}; 2 重 {69968(C21),69969(C24)};
  および F4 からあり続ける合流: {66880,66881}, {66882,66891},
  {66912,66913,66920,66921}, {67144,67145}, {68105,68109}, {68121,68125},
  {68169,68173}, {68185,68189}。
- **残る候補は 1 対だけ**: A = F4 類 {66880,66881} ~ {66882,66891}。
  この対は F16 接平面プロファイル・2 点不変量が一致 (2 点衝突はこの 4 軌道のみ;
  73248/73250 は 2 点で分離済み)。
- したがって **22 ≤ N ≤ 23**:
  - N = 22 ⟺ A が F16-同型 ⟺ F16 2 点不変量 (22 値) が完全分離;
  - N = 23 ⟺ A が非同型 ⟺ A が唯一の 2 点衝突。
- 2 点値 22、プロファイル値 21 (プロファイル衝突は A と {73248,73250} の 2 つ)。

### 未決の候補 A について (試したが分離できなかった不変量)

A の 4 軌道 (66880,66881,66882,66891) は以下すべて一致:
- F16 プロファイル `{(1,33):324, (3,49):45}`、2 点不変量、3 点接平面交差ヒストグラム;
- 点ごとの local 2 点プロファイル、点の local 型で層別した local プロファイル;
- 27 F16 直線・45 Eckardt (すべて star 三接平面; 三角形三接平面なし)、
  各直線に 5 Eckardt 点、直線の交差グラフ (135 交差対/216 skew、各直線 10 交差)、
  各直線はちょうど 17 個の接平面に含まれる。
(単純行列 perm/diag/single transvection では F16-同型は見つからず。
 構造化 frame search は未実施。)

## 検証

- ゲート `F16ISO/*` (4 個)、テスト `F16IsomorphismTests` (2 個)。
- 2 同型を係数比例 + homogeneous 4369 点で検証 (homogeneous_bad = 0)。
- union-find 23 類; 10 合流群 + 13 単独; 候補 A が唯一の残り。
- 独立検証 (subagent verifyf16iso; verify_f16_iso.json): **45 チェック全通過**, discrepancies 0。
  2 同型を独立 GF(16) で再検証 (homogeneous 4369 点 bad 0, 逆方向も)、local 型サイズ
  ([96,96,24,8,1], [180,135,6])、F4 同型 11 証明を F16 同型として再検証、
  union-find 23 類 (10 合流群 + 13 単独)、open 対の不変量一致を再確認。
  3 点交差ヒストグラムのみ subagent は未再計算 (lead の計算では A の 4 軌道で一致)。
- opencode は free usage limit のため実行できず。

## 限界

- **K2962 で決着**: 残る候補 A は F16-同型 (明示 M, λ=10) → #F16-同型類 = 22 ちょうど;
  F16 2 点不変量 (22 値) が完全不変量、F16 接平面プロファイル (21 値) は不完全。
- F16 の Aut、F32 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F16 底変換のみ。
