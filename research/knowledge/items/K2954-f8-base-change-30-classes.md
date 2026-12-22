---
id: K2954
title: "F2 → F8 底変換: 36 の F2-同型類は F8 で 12 の F8-Frobenius 類に分かれ、F8 接平面プロファイルは 30 値 (5 衝突群; K2955 で全合流・ちょうど 30 F8-同型類)。F4 同型は F8 に引き継がれない (F4 ⊄ F8): F4 合流 9 群すべてが F8 で分離し、F4 同型と F8 同型は 36 類の上で共通の非自明ペアを持たない。F8 で 27 直線を持つのは 66912 (C6) と 67195 (C11) の 2 軌道で、ともに 13 F8-Eckardt 点; mass_C1(8)=1/192。F8 2 点接平面不変量も 30 値で細分せず。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_8 base change of the 36 cubic-surface classes: 12 Frobenius classes, 30 F8 tangent profiles"
- "F4-isomorphism does not imply F8-isomorphism; F4 and F8 merges are disjoint"
- "F8 split cubic surface over F_8: 27 lines, 13 Eckardt points"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類を F8 に底変換し、F8 Frobenius 類 (12)・F8 有理幾何・F8 接平面プロファイル (30 値) を計算"
- type: related
  target: K2955
  note: "5 衝突群すべてが F8-同型であることを structured frame search で示し、F8-同型類はちょうど 30 類であることを確定 (K2954 の『少なくとも 30』が等号に)"
- type: extends
  target: K2952
  note: "接平面プロファイルを F8 で再計算: 30 値 (5 衝突群)。F4 (24 値) と合わせ、接平面プロファイルは F2 以外では完全でない"
- type: related
  target: K2953
  note: "F4 底変換の 25 類の結果と比較: F4 同型な 9 群はすべて F8 では非同型 (F4 ⊄ F8 なので含意はない)。F4 と F8 の同型関係は共通の非自明ペアを持たない"
- type: depends_on
  target: K2948
  note: "F8-Frobenius 類は F2 類の 3 乗 (べき乗写像 power[3])。36 → 12 類"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f8_base_change_geometry.py
  role: solver
  note: "PG(3,8) 585 点・4745 直線; 36 代表の F8 有理点/直線/F8-Eckardt/F8 接平面プロファイル/F8 2点接平面不変量 → f8_base_change_geometry.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_base_change_geometry.json
  role: data
  note: "rows 36, f8_frobenius_classes (12), f8_tangent_profile (30 distinct, 5 collisions), f8_two_point_profile (30), f4_isomorphism_comparison, summary, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F8BASE/* ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f8_geometry.json
  role: verifier
  note: "subagent による独立検証 (F8 幾何・分割・衝突群)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f8_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前 F8 算術, PG(3,8), 36 行再計算, F4 比較)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_f8_answers_20261222.md
  role: log
  note: "opencode CLI (deepseek) のコメント; muse は explore lane で停止し完答なし"
---

## 設定

K2950 の 36 の F2-同型類 (代表 `rep`, 20-bit 三次形式) を F8 上で読む。
F2-Frobenius を `g` とすると F8-Frobenius は `g^3` なので、F8 の Frobenius 類は
べき乗写像 `power[3]` (K2948) で与えられる。

PG(3,8) は 585 点・4745 直線。各代表について:
- `#X(F8) = 65 + 8·t3` (t3 = クラス鍵の第3成分)。全 36 行で一致。
- **F8-有理直線** `= g³ の固定点数 = #1-サイクル + 3·#3-サイクル` (27 直線型)。
  全 36 行で一致。F8 では直線の 9 点で判定 (次数 3 なので 4 点で十分)。
- **F8 接平面プロファイル** = P∈X(F8) 上の (T_P に含まれる F8-有理直線数,
  T_P に含まれる F8-有理点数) の多重集合。
  `(3,25)` エントリ = F8-Eckardt 点 (star 三接平面は 1+3·8=25 点)。
- **F8 2点接平面不変量** = 順序対 (P,Q) ごとの `|X(F8)∩T_P∩T_Q|` の多重集合
  (ビットマスクで計算)。

## 結果

### 1. F8 Frobenius 類: 36 → 12

`power[3]` の像は 12 類 (W(E6) の g³ の共役類 = Frobenius type のことで、
F8-同型類そのものではない)。サイズ: 2 が 6 類、3 が 2 類、4 が 3 類、6 が 1 類
(C1:2, C2:2, C3:4, C4:4, C11:2, C15:2, C16:4, C17:3, C18:2, C19:3, C20:6, C25:2)。
内訳 (rep):
C1 [66912, 67195], C2 [66921, 68125], C3 [66913, 66920, 67194, 68121],
C4 [67176, 68185, 68189, 70178], C11 [70193, 72226], C15 [69936, 73248],
C16 [66880, 67144, 68173, 69968], C17 [66881, 67145, 68169],
C18 [66882, 67920], C19 [66891, 69969, 70179],
C20 [66904, 67928, 68105, 68109, 70192, 78091], C25 [70162, 73250]。

### 2. F8 接平面プロファイル: 30 値、5 衝突群

36 代表の F8 接平面プロファイルは **30 通り** (5 衝突群 = 11 軌道 + 25 単独):
- {66912, 67195} (C6, C11; 27 直線, 13 Eckardt, プロファイル
  `{(3,24):96, (3,25):13, (1,17):12}`)
- {66913, 67194} (C7, C12)
- {66880, 67144, 69968} (C16, C22, C21; 15 直線, 15 Eckardt, `{(3,25):15,(1,17):90}`)
- {66881, 67145} (C17, C23)
- {66891, 69969} (C19, C24)

**F8 2点接平面不変量も 30 値**で、同じ 5 衝突群のまま (細分しない)。
→ 36 の F2 類は F8 では**少なくとも 30 の F8-同型類**に分かれる (30 個の異なる
F8-不変量の値)。**K2955 で解決: 5 衝突群はすべて F8-同型で、F8-同型類はちょうど
30 類; F8 接平面プロファイルはこの 30 類を完全分離する。**

### 3. F4 同型は F8 に引き継がれない (F4 ⊄ F8)

F4 は F8 の部分体ではないので、F4-同型 (F4-スキームの同型) から F8-同型は
従わない。実際、K2953 の **F4 合流 9 群すべてが F8 で分離**する: どの F4-合流
ペアも F8 接平面プロファイルが異なる (例: 66912 と 66913 は F4 同型だが
`#X(F8)` は 121 と 57 で、F8-Frobenius 類も C1 と C3 で異なる)。
逆に F8 プロファイル衝突の 5 群はすべて F4 では別の F4-同型類に属する
(例: 66912 は F4 類 {66912,66913,66920,66921}、67195 は {67194,67195} で別)。
**36 類の上で F4-同型関係と F8-同型関係は共通の非自明ペアを持たない。**
(F4 合流の 9 群のうち、F8-Frobenius 類まで一致するのは 66913/66920,
68105/68109, 68185/68189 の 3 ペアだが、それらも F8 プロファイルは異なる。)

### 4. F8 有理幾何の分布

- **F8-Eckardt 点数**: 0 が 18 軌道、1 が 11、2 が 1、3 が 1、**13 が 2**、**15 が 3**。
  (13 = 66912, 67195; 15 = 66880, 67144, 69968)
- **F8-有理直線数**: 0 が 4、1 が 9、2 が 2、3 が 11、5 が 2、7 が 2、15 が 4、**27 が 2**。
- **27 F8-直線**を持つのは 66912 (C6) と 67195 (C11) の 2 軌道のみ。どちらも
  cube が identity 類 C1、F8-Eckardt 13 点、プロファイル `{(3,24):96,(3,25):13,(1,17):12}`。
  `mass_C1(8) = |C1|P_C1(8)/51840 = 270/51840 = 1/192`。
  (C1 の F8-同型類が 1 個なら Aut=192; この 2 軌道がその候補。)
- 参考: F8 で `#X(F8)` は 49 (C14×2) から 121 まで: C6/C11 121, C16/C21/C22 105,
  C8/C18/C13 89, C15 81, C17/C20/C23 73, C25 65, C19/C24/C12/C7 57,
  C14 49。

### 5. 解釈

- F4 の 25 類と F8 の 30 値は**両立しない**: 体の拡大の向きが違う (F4 と F8 は
  交わり F2; 合成は F64) ため、同型の成否は比較できない。
- F8 で 27 直線 (split) の 2 軌道は C1 (identity Frobenius) = 完全分裂 cubic。
  その F8-Eckardt 13 点は「split 曲面の F8 版」の値 (muse の記憶では
  Betten–Karaoğlu の q=8 の表は split 1 類・13 Eckardt; 原典未確認)。
- F8 の 30 値と F4 の 24 値 (さらに F2 の 36 値) を並べると、接平面プロファイルの
  分離力は q とともに落ちる: q=2:36, q=4:24, q=8:30。
  q=2 だけ完全だったのは小さい体での偶然と思われる。

## 検証

- ゲート `F8BASE/*` (6 個)、テスト `F8BaseChangeTests` (2 個)。
- 全 36 行で `#X(F8)=65+8t3` と `#F8直線=#1-サイクル+3·#3-サイクル` を確認。
- 30 値・5 衝突群・2 点不変量 30 値・F4 合流 9 群の F8 分離を assert。
- 独立検証 (subagent verifyf8; verify_f8_geometry.json): **69 チェック全通過**。
  自前の F8 算術・PG(3,8) 585 点/4745 直線で 36 行 (点・直線・接平面プロファイル・
  Eckardt・2 点不変量) を再計算し全一致 (mismatch 0)。12 類・30 値・5 衝突群・
  2 点不変量・F4 比較も再現。F4-合流ペア 14 組と F8 衝突ペア 7 組の交わり 0。
  「F4-同型は F8 に引き継がれない」の証人 66912 vs 66913 (121 vs 57 点, C1 vs C3)。
- 注意 (verifyf8): この時点では **F4-同型関係と F8-同型関係の非自明ペアが
  交わらない** ことだけが確立していた。K2955 が F8 衝突 5 群の明示同型を構成した
  ので、いまや両方向の反例がある: F4-同型だが F8-非同型 (66912/66913)、
  F8-同型だが F4-非同型 (66912/67195)。したがって 2 つの同型関係は互いに
  他を包含しない (incomparable)。

## 限界

- F8 の同型判定は K2955 で structured frame search により解決: 5 衝突群はすべて
  F8-同型、F8-同型類はちょうど 30 類 (36 軌道の分割として)。
- F8-Frobenius 類 12 は F8-同型類の下界 12 を与えるだけで、F8-同型類そのものでは
  ない (実際の F8-同型類は 30)。
- F4-同型と F8-同型の非同型の根拠は F8 不変量 (プロファイル) の相違。
- F8 の Aut の位数、F16 への底変換は未計算。
- 「split F8 曲面が 1 類」という文献値は未確認 (mass_C1(8)=1/192 のみ計算)。

## opencode のコメント (deepseek; muse は停止し完答なし)

- F4⊄F8 (合成体 F64) の指摘は正しい。
- 文献 (未確認): Karaoğlu, Turkish J. Math. 45 (2021) Thm 4.4 — F8 で 27 直線の
  Dickson 曲面 2 つは 13 Eckardt 点をもち同じ F8 クラス、Aut の位数 192。
  Betten の split 曲面表: q=8 に 1 類 (13 Eckardt)、q=16 に 5 類
  (Eckardt 数 3,5,9,13,45)。これが正しければ 66912 と 67195 は F8 で合流し、
  mass_C1(8)=1/192 と合わせて split F8 クラスの一意性 (Aut=192) も出る。
- 5 衝突群はすべて同一の F8-Frobenius 類 (C1, C3, C16, C17, C19) に属するので、
  27 直線・45 三接平面・F8 ゼータ関数などでは分離できない。deepseek は
  「5 群すべてが合流して 30 F8-クラス」と予想 (Karaoğlu の type/Aut 表と整合) だが
  未確認。K2955 で 5 群すべての合流を明示同型により確認した (30 類)。
- 安価な改造案: 各 F8 点の接平面型を「平面三次曲線の型 (3 直線, 直線+円錐曲線,
  node, cusp…)」に細分する; 有理 Eckardt 点・3 直線を使った structured frame search。
