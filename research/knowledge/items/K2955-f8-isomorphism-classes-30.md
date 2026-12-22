---
id: K2955
title: "F2 → F8 底変換の完了: 36 の F2-同型類は F8 でちょうど 30 の同型類。K2954 の F8 接平面プロファイルの 5 衝突群 (10 軌道) はすべて F8-同型 (F8 有理幾何で制限した structured frame search で明示写像を発見)。F8 接平面プロファイルはこの 30 類を完全分離する (30 値 = 30 類)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_8 base change of the 36 cubic-surface classes: exactly 30 F_8-isomorphism classes"
- "all five F8 tangent-profile collision groups are F8-isomorphic"
- "structured F8 frame search using Eckardt points / lines / tangent types"
- "F2→F8 底変換の同型類はちょうど 30"
relations:
- type: extends
  target: K2954
  note: "K2954 の F8 接平面プロファイル 30 値・5 衝突群を解決: 5 群すべてが F8-同型で、F8-同型類はちょうど 30 類 (K2954 の『少なくとも 30』が等号になる)"
- type: extends
  target: K2950
  note: "36 の F2-同型類の代表に対する F8 同型類分割: 30 類 (5 合流群: 1 つの 3 重 + 4 つの 2 重, 25 単独)"
- type: related
  target: K2953
  note: "F4 では 25 類。F8 の 30 類とは同型関係が共通の非自明ペアを持たない (K2954)。F4⊄F8 のため比較不能"
- type: depends_on
  target: K2954
  note: "F8 有理幾何 (Eckardt 点・F8 直線・接平面型) と 30 プロファイル値・5 衝突群のリストを使用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f8_isom_search.py
  role: solver
  note: "F8 の structured frame search: モード eck4 / H_out / line_type / G1_plane。F8 有理幾何で候補基底と候補像を制限し、全数で同型を探索"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f8_isom_summary.py
  role: solver
  note: "6 個の同型の再検証 (homogeneous 585 点) + union-find → f8_isomorphism_classes.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_isomorphism_classes.json
  role: data
  note: "30 F8-同型類, 5 merged groups (3 重 1 + 2 重 4), 25 単独, profile_complete_for_these_classes true, isomorphisms 6 件, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_isom_G1_plane_66912_67195.json
  role: data
  note: "split 対 {66912,67195} の同型: 13 Eckardt 点が載る平面 H と H∩X の 3 直線の中心を使った探索。Q 102 個目で発見 (1.4 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_isom_H_out_66913_67194.json
  role: data
  note: "H_out モード (Eckardt 点 E の接平面 H の 3 直線と H 外の点): {66913,67194}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_isom_eck4_66880_67144.json
  role: data
  note: "eck4 モード (4 個の独立 Eckardt 点): {66880,67144}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_isom_eck4_66880_69968.json
  role: data
  note: "eck4 モード: {66880,69968} (λ=6)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_isom_H_out_66881_67145.json
  role: data
  note: "H_out モード: {66881,67145}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_isom_line_type_66891_69969.json
  role: data
  note: "line_type モード (一意な F8 直線上の型 (1,9) の 3 点 + 直線外の点): {66891,69969} (λ=6)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F8ISO/* ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f8_iso.json
  role: verifier
  note: "subagent verifyf8iso の独立検証: 31 チェック全通過 (6 同型・30 類 union-find・構造監査・別基底テスト・3 重の合成写像)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f8_iso.py
  role: verifier
  note: "subagent の独立検証スクリプト (自前 F8 算術, PG(3,8), 独立 union-find)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_f8_answers_20261222.md
  role: log
  note: "opencode (deepseek) の F8 コメント (5 群全合流→30 クラスと予想していた; 本項で確認)"
---

## 設定

K2954 の F8 接平面プロファイルは 36 代表を 30 値に分け、5 衝突群 (計 10 軌道) が
残っていた:
{66912, 67195}, {66913, 67194}, {66880, 67144, 69968}, {66881, 67145}, {66891, 69969}。
本項はこの 5 群が F8-同型かどうかを、F8 有理幾何で制限した **structured frame search**
で決着させる。

frame search の原理は F4 と同じ: S の基底 P0..P3∈X_S(F8) を選び、任意の F8-同型 M は
X_T(F8) の独立 4 組 Q と対角スケール c∈(F8*)⁴ (c0=1 に正規化) で
`M = [c_i Q_i] [P_i]^{-1}` と書ける。3 点フィルタ → 係数比例 `T(Mx) ∝ S(x)` →
**homogeneous な全 585 点チェック** `Fval(T, M p) = λ Fval(S, p)` で検証。

F8 は F4 と違い、正規化 (スカラー s∈F8*) すると 3 次式が s³ 倍される (s³=1 は s=1 のみ)
ので、検証では M p を正規化してはいけない (F4 では s³=1 が常に成立したため
差が出なかった)。このバグを最初の検証で踏み、修正した。

### 探索モード (F8 有理幾何による候補制限; 完全性は各モードの議論どおり)

- **eck4**: 4 個の独立な F8-Eckardt 点を基底に。Q は T の Eckardt 点から。
  対象: {66880, 67144, 69968} (15 Eckardt 点)。
- **H_out**: 一意な Eckardt 点 E の接平面 H (3 本の直線の和; 25 点)。
  基底は E, 線1 上の点, 線2 上の点, H 外の点。同型は E→E'、3 直線を置換、
  H 外→H' 外。対象: {66913, 67194}, {66881, 67145} (3 直線・Eckardt 1 点)。
- **line_type**: 一意な F8 直線 L 上には接平面型 (1,9) の点 3 個と (1,17) の点 6 個、
  L 外 48 点は全て型 (0,9)。基底は (1,9) の 3 点から 2 個 + L 外から 2 個。
  対象: {66891, 69969}。
- **G1_plane**: split 曲面 (27 F8-直線) では **13 Eckardt 点が全て 1 つの平面 H に
  載り**、H∩X は中心 C で交わる 3 直線 (25 点; 13 Eckardt は C + 各直線 4 点)、
  H 外に 96 点。基底は C, 直線1 上の点, 直線2 上の点, H 外の点。対象: {66912, 67195}。

## 結果: 5 衝突群すべて F8-同型 → ちょうど 30 F8-同型類

**論理構造** (deepseek の指摘を反映): 「ちょうど 30」の証明は検索の完全性には
依拠しない:
(i) F8 接平面プロファイルは F8-同型不変量で、36 代表で 30 個の異なる値をとる
    → F8-同型類は**少なくとも 30**;
(ii) 6 個の明示同型 (homogeneous 585 点検証) が 5 衝突群 (11 軌道) を 5 類に
    合流させる → F8-同型類は**高々 30**。
よってちょうど 30。F8 接平面プロファイルはこの 30 類の上で完全分離
(30 値 = 30 類)。探索モードの候補制限 (WLOG の議論) は「同型を見つける手段」で
あって、30 という結論の正当化には不要 (検索が見つけた 6 個の検証だけで上界が出る)。

**Scope**: 「30」は 36 の F2-類の F8 底変換の**像**についての数であり、
F8 上の全同型類の census ではない。また「F8 接平面プロファイルが完全」も
この 30 類の上での話 (30 値 = 30 類の基数一致) で、F8 一般の構造定理ではない。
**用語**: JSON の `class_f8` は F8-Frobenius 類 (g³ の共役類; 12 類) のことで、
F8-同型類 (30 類) ではない。

6 個の明示同型写像 (行列 M は `T(Mx) = λ S(x)`, λ∈F8*; 全 585 点で検証):

| from → to | mode | λ | 発見まで (Q 数 / s) |
|---|---|---|---|
| 66880 → 67144 | eck4 | 1 | 1 / 0.0 |
| 66880 → 69968 | eck4 | 6 | 65 / 2.7 |
| 66913 → 67194 | H_out | 1 | 52 / 0.4 |
| 66881 → 67145 | H_out | 1 | 448 / 3.3 |
| 66891 → 69969 | line_type | 6 | 207 / 0.8 |
| 66912 → 67195 | G1_plane | 1 | 102 / 1.4 |

(例: 66912→67195 の M = [[1,0,6,0],[0,4,2,4],[0,2,6,0],[0,0,0,1]];
66880→69968 の M = [[1,3,0,0],[3,2,0,0],[0,0,2,1],[0,0,1,3]]。)

union-find の結果: **36 F2-同型類 → 30 F8-同型類**:
- 3 重 {66880(C16), 67144(C22), 69968(C21)}
- 2 重 {66913(C7), 67194(C12)}
- 2 重 {66912(C6), 67195(C11)}
- 2 重 {66881(C17), 67145(C23)}
- 2 重 {66891(C19), 69969(C24)}
- 25 個の単独軌道
(合流で減るのは 36 − 30 = 6 = 2+1+1+1+1 ちょうど。)

**F8 接平面プロファイルの 30 値はこの 30 類を完全分離する**:
F8-同型なら同じプロファイル (不変量) であり、30 値 = 30 類なので、
異なるプロファイルの 2 類は非同型; 同じプロファイルの組は上記の通り同型。
したがって F8 では接平面プロファイルは (この 30 類の上で) 完全不変量。
(31 類以上はない: 36 軌道が 30 類に尽きる。)

## 検証

- ゲート `F8ISO/*`、テスト `F8IsomorphismTests`。
- 6 個の同型を係数比例 + homogeneous 全 585 点で検証 (homogeneous_bad = 0)。
- union-find 30 類; 5 合流群 + 25 単独; プロファイルは各 F8 類内で一定;
  30 プロファイル = 30 類 (profile_complete_for_these_classes = true)。
- 独立検証 (subagent verifyf8iso; verify_f8_iso.json): **31 チェック全通過**,
  discrepancies 0。6 同型を独立 F8 算術で再検証 (homogeneous 585 点・係数・M 可逆)、
  union-find 30 類、profile=class の全単射、4 モードの構造監査、別基底 6 種のテスト、
  3 重 {66880,67144,69968} の合成写像の検証、G1_plane の H・中心・3 直線の
  独立再構成。f8_isom_search.py の docstring の古いモード名は修正済み。
- opencode deepseek: `output/opencode_f8iso_answers_20261222.md`。
  「30 値 = 下界、6 同型 = 上界」の論理構造を明示すべきと指摘 (本項に反映);
  scope の限定 (F2 由来の 36 類の像のみ) と `class_f8` が Frobenius 類である
  用語の注意も反映した。

## 限界

- 対象は F2 由来の 36 軌道の F8 底変換のみ。F8 上の全同型類の census ではない。
- 同型の非存在は、F8 接平面プロファイルという不変量 (30 値) に基づく
  (異なる値 ⇒ 非同型)。30 類以外の可能性は 36 軌道の分割として尽きている。
- F8 の Aut の位数は計算していない。
- F16 への底変換 (power[4] では 7 F16-Frobenius 類) は未計算。
- 探索の完全性は各モードの候補制限 (Eckardt 点・直線・接平面型・平面 H の
  内在性) に依拠する。見つかった同型は明示 M の検証で担保される。
