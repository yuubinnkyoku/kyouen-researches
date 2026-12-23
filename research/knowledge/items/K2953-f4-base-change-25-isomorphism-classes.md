---
id: K2953
title: "F2 → F4 底変換: 36 の F2-同型類は F4 で 25 の同型類に合流する — F2 類は 10 個の平方クラス (C1:2, C2:3, C4:6, C6:7, C8:2, C9:4, C11:2, C12:4, C14:2, C15:4) に分かれ、F4 接平面プロファイルは 24 値しかなく完全でない (唯一の未合流な衝突 {73248 (C15, aut1), 73250 (C25, aut1)})。9 群は具体的 F4 同型写像で合流 (8 対 + 4 重 {66912,66913,66920,66921}; 大半は transvection x0→x0+2xj、2 件は frame search)。C16,C17 は Fermat に合流 (F4 で 45 点・27 直線・全 45 点が Eckardt、プロファイル {(3,13):45}; mass 1/25920 = 1/Aut_F4(Fermat))"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "base change F_2 to F_4 of the 36 cubic-surface classes: 25 F_4-isomorphism classes"
- "the F_4 tangent profile is not a complete invariant (pair 73248/73250)"
- "C16 and C17 merge into the Fermat cubic surface over F_4"
- "F2→F4 底変換と F4 同型類への合流"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類 (GL4(F2) 軌道) を F4 に底変換し、F4-同型類への合流を決定した: 36 → 25 類 (9 合流群 + 16 単独)"
- type: extends
  target: K2952
  note: "q=2 の接平面プロファイル (36 類を完全分離) を F4 で計算し直すと 24 値しかなく、F4 では完全でない (反例 {73248,73250})"
- type: depends_on
  target: K2948
  note: "F4-Frobenius 類は F2 類の平方 (べき乗写像 power[2])。底変換の平方クラス分割 36→10 に使う"
- type: related
  target: K2910
  note: "F4 の mass 公式 mass_C(4)=|C|P_C(4)/51840 を C1 の一意性 (1/25920) に使用"
- type: related
  target: K2593
  note: "F4 で 27 直線が全て有理な唯一の類が Fermat であること (K2593 の 6 点配置の話の q=4 側)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f4_base_change_geometry.py
  role: solver
  note: "36 代表の F4 有理幾何 (PG(3,4) の 85 点・357 直線, F4 接平面プロファイル, F4-Eckardt) と平方クラス分割 → f4_base_change_geometry.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f4_base_change_geometry.json
  role: data
  note: "rows 36, partition_by_square_class 10, f4_tangent_profile (24 distinct, 10 collision groups), identity_class_mass_argument, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f4_isom_search.py
  role: solver
  note: "frame search: F4-同型 M を全数探索 (基底 P0..P3 の像 = X_T(F4) の独立 4 組 と 81 通りの対角スケール; 3 点フィルタ; 係数+全 85 点で検証)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f4_isom_66912_66920.json
  role: data
  note: "found true: M=[[2,2,0,0],[0,3,2,1],[0,2,0,0],[0,0,0,2]], lambda 1, 232 s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f4_isom_66882_66891.json
  role: data
  note: "found true: M=[[2,2,0,0],[2,0,3,1],[0,0,2,2],[0,0,2,0]], lambda 1, 85 s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f4_isom_73248_73250.json
  role: data
  note: "found false, timeout false, n_q_tuples=303600=25·24·23·22 (全数), 490 s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f4_isom_summary.py
  role: solver
  note: "11 個の同型 (9 transvection + 2 frame search) の再検証・union-find → f4_isomorphism_classes.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f4_isomorphism_classes.json
  role: data
  note: "25 F4-同型類, 9 merged groups, 16 singletons, 24 F4 profiles, unmerged_profile_collisions [[73248,73250]], isomorphisms 11 件, frame_search_results, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f4_two_point_invariant.py
  role: solver
  note: "F4 2 点接平面不変量: 順序対 (P,Q) ごとの |X(F4)∩T_P X∩T_Q X| の多重集合。25 値 (25 F4-同型類と一致)、衝突群=合流群、73248/73250 を分離 → f4_two_point_invariant.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f4_two_point_invariant.json
  role: data
  note: "36 行のヒストグラム, n_distinct 25, collisions, certificate_73248_vs_73250, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F4BASE/* 6 ゲート, F4ISO/* 5 ゲート, F4PAIR/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f4_merge.json
  role: verifier
  note: "subagent による独立検証: 102 チェック全通過 (11 同型・25 類・F4 幾何 36 行・frame search 全数性の監査と独立 C++17 再実行・mass と Aut_F4(Fermat)=25920 の再導出)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f4_merge.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前の F4 算術, PG(3,4), 11 同型の検証, union-find, C++ 再実行)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_f4_answers_20261222.md
  role: log
  note: "opencode CLI (muse / deepseek) のコメント"
---

## 設定

K2950 の 36 個の F2-同型類 (GL4(F2) 軌道の代表 `rep`, 20-bit 三次形式) を
**同じ整数係数のまま F4 上で読む** (底変換)。F2-Frobenius を `g` とすると
F4-Frobenius は `g^2` なので、F4 での Frobenius クラスは F2 クラスの**平方**
(K2948 のべき乗写像 `power[2]`) で与えられる。
(これは F4-同型の必要条件であって、同型類そのものではない。同じ平方クラスでも
別の F4 同型類があり得る。)

各代表について F4 有理幾何を計算 (PG(3,4) は 85 点・357 直線):

- `#X(F4) = 17 + 4·t2` (t2 = クラス鍵の第2成分)。全 36 行で一致。
- **F4-有理直線**: 357 直線を全て調べた。`#F4-有理直線 = g^2 の固定点数
  = (27 直線型の 1-サイクル数) + 2·(2-サイクル数)` に全 36 行で一致。
- **F4 接平面プロファイル** = P∈X(F4) 上の (T_P に含まれる F4-有理直線数,
  T_P に含まれる F4-有理点数) の多重集合。F4-Eckardt (3 F4-直線が通る F4 点) は
  (3,13) エントリの数に一致。
- **F4 同型**: 2 つの代表 S,T が F4 で同型 ⟺ ∃M∈PGL4(F4), λ∈F4*: T(Mx)=λS(x)。
  `f4_isom_search.py` の **frame search** で全数探索: S の F4 点から基底
  P0..P3 (F4 上独立) を選び、任意の同型は X_T(F4) の順序付き独立 4 組 Q と
  対角スケール c∈(F4*)⁴ で `M=[c_i Q_i][P_i]^{-1}` と書ける。3 点フィルタ →
  係数比例 & 全 85 点で検証。見つからなければ F4 同型は存在しない。

## 結果

### 1. 平方クラス分割 (36 → 10)

| F4 平方クラス | F2 類の数 | F2 類 | F4 点 | F4 直線 |
|---|---|---|---|---|
| C1 | 2 | C16, C17 | 45 | 27 |
| C2 | 3 | C18×2, C19 | 29 | 7 |
| C4 | 6 | C20×6 | 29 | 3 |
| C6 | 7 | C21, C6, C7×3, C8×2 | 33 | 9 |
| C8 | 2 | C24×2 | 17 | 1 |
| C9 | 4 | C22×2, C23×2 | 21 | 0 |
| C11 | 2 | C11, C12 | 9 | 0 |
| C12 | 4 | C13×4 | 25 | 0 |
| C14 | 2 | C14×2 | 21 | 0 |
| C15 | 4 | C15×2, C25×2 | 25 | 2 |

### 2. F4 接平面プロファイルは 24 値 — q=2 と違い完全でない

36 個の F4 接平面プロファイルは **24 通り**しかなく、10 個の衝突群
(14 個の単独値, 9 個の 2 群, 1 個の 4 群) に分かれる。衝突群のうち:

**F4-同型と判明した 9 群** (合計 20 軌道 → 9 類):

| 軌道 (rep) | F2 類 / aut | 同型写像 |
|---|---|---|
| {66880, 66881} | C16(720), C17(48) | x0→x0+2x3 (transvection, λ=1) |
| {66882, 66891} | C18(16), C19(48) | frame search: M=[[2,2,0,0],[2,0,3,1],[0,0,2,2],[0,0,2,0]] |
| {66912, 66913, 66920, 66921} | C6(12), C7(12), C7(4), C8(4) | 66912~66913, 66920~66921 は x0→x0+2x3; 66912~66920 は frame search M=[[2,2,0,0],[0,3,2,1],[0,2,0,0],[0,0,0,2]] |
| {67144, 67145} | C22(18), C23(6) | x0→x0+2x3 |
| {67194, 67195} | C12(24), C11(24) | x0→x0+2x3 |
| {68105, 68109} | C20(2), C20(2) | x0→x0+2x2 |
| {68121, 68125} | C7(2), C8(2) | x0→x0+2x2 |
| {68169, 68173} | C23(2), C22(2) | x0→x0+2x2 |
| {68185, 68189} | C13(2), C13(2) | x0→x0+2x2 |

**未合流の衝突 (唯一)**: **{73248 (C15, aut1), 73250 (C25, aut1)}** は F4 接平面
プロファイルが同一だが **F4 同型ではない**。frame search を全数実行して
(zero 件 timeout, n_q_tuples = 25·24·23·22 = 303,600、81 対角スケール込み)
見つからなかった (490 s)。→ **F4 接平面プロファイルは q=4 では完全不変量でない**。
(9 個の同型写像は全 85 点で T(Mx)=λS(x) を検証済み。)

### 3. F4-同型類: 36 → 25

合流を union-find でまとめると、36 の F2-同型類は F4 で **25 の同型類**になる:
- 9 個の合流群 (4 重が 1、2 重が 8) = 20 軌道 → 9 類
- 16 個の単独軌道 (その中に未合流の 73248 と 73250 を別々に含む)

F4 接平面プロファイルの値は 24 個なので、**24 プロファイル < 25 F4-同型類**
(唯一の余分な衝突が 73248/73250)。「q=2 では 36 類を完全分離した接平面プロファイル」
(K2952) は F4 では完全性を失う。

### 4. F4 2点接平面不変量: 25 値を取り 25 F4-同型類を完全分離する

「点 P ごとの接平面型」を 2 点に強化する: 相異なる F4-点の順序対 (P,Q) に対して
`c(P,Q) = |X(F4) ∩ T_P X ∩ T_Q X|` (T_P と T_Q の交わり = 直線または平面) を数え、
その多重集合を取る。これは F4-同型不変量である。36 代表について計算すると:

- **25 個の異なる値**をとり、衝突群は F4 同型類の合流群 (9 群) と**完全に一致**する
  (`f4_two_point_invariant.py` → `f4_two_point_invariant.json`)。
  すなわち 25 F4-同型類を (必要条件として) 完全分離する。
- とくに **73248 と 73250 を分離**する (frame search に依らない非同理の証拠):
  - 73248: `{0:78, 1:196, 2:234, 3:52, 5:32, 8:8}`
  - 73250: `{0:74, 1:200, 2:238, 3:48, 5:32, 8:8}`
  (25·24 = 600 対の順序対; 合計は両方 600。)
- この 2 点不変量は muse (opencode) が提案したもので、数値も一致した。
  1 点プロファイル (24 値) の衝突 73248/73250 は、2 点相関で分離される。

### 5. Fermat への合流 (C16, C17) と mass の議論

C1 (F4 で 27 直線が全て有理な split 類) の総 mass は
`mass_C1(4) = |C1| P_C1(4)/51840 = 1·2/51840 = 1/25920`。
F4 上の Fermat 曲面の Aut は PSU4(F2) (位数 25920)。
Vikulova arXiv:2312.17032 の **Thm 1.2** (F4 上の Fermat の Aut ≅ PSU4(F2)) と
**Thm 1.4(i)** (F_{4^k} 上 |Aut|≤25920、等号は PSU4(F2) かつ Fermat) を
arXiv HTML で確認した。**Cor 1.7(ii)** は「F_{4^k} 上で式 (1.1) の曲面と Fermat は
同型」と明記している (式 (1.1) は本項 rep 66880 = C16; Fermat は C17)。
よって C1 の F4-同型類はちょうど 1 個 (Fermat) しかない。
C16 と C17 はどちらも平方が C1 (g²=1) なので、C16 と C17 の底変換は
**どちらも Fermat に同型** → 合流する。
- 独立な明示写像: x0→x0+2x3 が 66880 (C16) を 66881 (C17) に写す (λ=1)。
- F4 幾何: どちらも **45 点・27 直線・全 45 点が F4-Eckardt**、F4 接平面プロファイル
  `{(3,13):45}` (T_P が 3 F4 直線と 13 F4 点からなる star 三接平面)。
  これは「45 Eckardt 点をもつ Dickson–Hirschfeld 曲面」(muse の呼称) と一致。

### 6. 何が言えて何が言えないか

- F2 同型類の base change から得られる F4 同型類の個数は **25** (上記)。
- すべての F4 同型類を列挙したわけではない (F4 の三次形式 4^20 は全数不能;
  ここでは F2 由来の 36 類の行き先だけ)。
- F4 上の Aut の位数は計算していない (F2 の aut は 9 群の表にある)。
- F4 接平面プロファイルの 24 値と F4 同型類 25 の差 (73248/73250) は 2 点接平面
  不変量 (セクション 4) で分離される。すなわち F4 では「1 点の接平面プロファイル」
  は不完全で、2 点相関まで見る必要がある。

## 検証

- ゲート `F4BASE/*` (6 個)・`F4ISO/*` (5 個)・`F4PAIR/*` (2 個)、
  テスト `F4BaseChangeTests` (4 個)。
- 全 36 行で `#X(F4)=17+4t2` と `#F4直線=1-サイクル数+2·2-サイクル数` を確認。
- 11 個の同型写像 (9 transvection + 2 frame search) を **PG(3,4) の全 85 点**で
  検証 (λ=1; 85 = PG(3,4) の点総数であり X(F4) の点数ではない)。
- frame search の全数性: 基底の像は X_T(F4) の独立 4 点の順序付き組、残りは
  対角スケール; 3 点フィルタは同型なら必ず通る。未合流対は 303,600 組を全数走査。
- 2 点接平面不変量が 25 値 (F4-同型類の数と一致) をとり、衝突群が合流群と一致する
  ことを確認。73248/73250 は 2 点不変量で分離 (frame search と独立な非同理証拠)。
- 独立検証 (subagent verifyf4; verify_f4_merge.json): **102 チェック全通過**。
  11 同型を自前の F4 算術で再検証、union-find 25 類、F4 幾何 36 行の再計算 (報告と一致)、
  frame search 全数性の監査 (303,600 組のうち独立 228,672 組が 81 対角を受ける =
  18,522,432 試行、n_candidates 1,023,840 を再現) と **独立 C++17 再実行**
  (別算術・別基底の mode で n_found=0、positive control 66880→66881)。
  `|Aut_F4(Fermat)|=25920` は U4(2) の位数から再導出 (文献に依らず)、mass の
  51840 正規化は q=2 の 36 軌道 aut で検証。穴は見つからず。
- opencode のコメント: `output/opencode_f4_answers_20261222.md`。

## 限界

- F2 由来の 36 類のみ。F4 の全同型類・F4-同型類の完全なリストではない。
- 「F4 接平面プロファイルが 24 値」は 36 代表についての計算。25 F4-同型類の
  完全な不変量ではない (反例 73248/73250)。
- F4 同型の非存在は (i) 73248/73250 については 2 点接平面不変量の相違で
  frame search に依らず示され、(ii) それ以外の 25 類の分離は F4 接平面プロファイル
  (24 値) + 2 点不変量 (25 値) で与えられる。frame search の全数性の議論は
  同型の存在証明 (2 件) と 73248/73250 の負の結果の独立確認。
- F8 以降への底変換、F4 上の Aut、36 以外の F4 類は未計算。
- 「Dickson–Hirschfeld 曲面」は muse による呼称 (原典未確認)。


## 追記 (round 74, K3021): mass 公式の q=2 全 18 類検証

- Σ_{c∈C(F2)} 1/|Aut_F2(c)| = |C|·P_C(2)/51840 が 18/18 類で一致 (Aut_F2 位数と P_C(2) の整合)。
- 全 mass = 16 = q^4; 全 F2 形数 = 20160·16 = 322560。
