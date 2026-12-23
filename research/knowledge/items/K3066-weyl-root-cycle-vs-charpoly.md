---
id: K3066
title: "**E6 の root/sixer 分離性は他 Weyl 群では破綻**: W(A4),W(A5),W(B4),W(B5),W(B6),W(D4),W(D5),W(D6) で reflection charpoly と root cycle type を比較。classes/charpoly/rootct: A4 7/7/7; A5 11/11/9; B4 20/14/12; B5 36/24/18; B6 65/40/35; D4 13/9/5; D5 18/16/14; D6 37/28/13; E6 25/25/25。root cycle type は一般に charpoly より**粗く**、B4/B5/B6/D5/D6 では交差 (cross-cut); D4 は charpoly が rootct を細分; A4 と E6 のみ両方分離。E6 の 25/25 分離 (sixer/root zeta) は特別な有限事実。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "root cycle type is not generally finer than the reflection characteristic polynomial: table for A4,A5,B4,B5,B6,D4,D5,D6"
- "D4: 13 classes, 9 distinct reflection charpolys, 5 distinct root cycle types; charpoly refines root cycle type"
- "only A4 and E6 among tested groups have both the reflection charpoly and the root cycle type separating all classes"
- "root fixed-point data does not determine the full reflection eigenvalues; it can be coarser or cross-cut"
relations:
- type: extends
  target: K3064
  note: "E6 の sixers≅roots と root cycle type 分離 (25/25) の一般 Weyl 群での位置づけ"
- type: extends
  target: K3062
  note: "E6 の 72-sixer zeta が 25 類を分離するのは root cycle type の分離に依る; 他群では破綻"
- type: related
  target: K3054
  note: "E6 reflection charpoly (25 類相異) も 25/25 分離; 他群の charpoly 衝突との比較"
- type: related
  target: K3061
  note: "Carter Lemma 27 の charpoly 衝突 (D4 の A3 型など) と整合; 文献照合 (muse) 参照"
- type: related
  target: K3009
  note: "W(A_n), W(B_n), W(D_n) の rationality/class 構造 (前シリーズ) と同じ群の別不変量"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/weyl_root_separation.py
  role: solver
  note: "W(A4),W(A5),W(B4),W(B5),W(B6),W(D4),W(D5),W(D6) を列挙; 生成元共役の union-find で類分割; reflection charpoly (Faddeev–LeVerrier) と root cycle type を計算; refinement 判定"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/weyl_root_separation.json
  role: data
  note: "groups 8 (order, n_classes, n_roots, n_distinct_charpoly, n_distinct_root_cycle_type, collision sizes, refinement flags), E6_reference, checks 8 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/weyl_root_separation.log
  role: log
  note: "実行ログ: table of 8 groups + E6; checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "WEYLROOT/* ゲート (追加予定)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_ds_verify_20261224.md
  role: source
  note: "deepseek 独立検証 brief (round 3; 結果追記)"
---

## 設定

E6 では (i) reflection charpoly χ_C が 25 類を分離 (K3054)、(ii) 72 roots の cycle type
(= sixer cycle type) も 25 類を分離 (K3062/K3064)。では **root cycle type は一般に
charpoly より細かい不変量か?** を古典的 Weyl 群で test する。

- W(B_n): 符号付き置換 g(e_i)=s_i e_{perm(i)} (全 2^n n! 元); reflection rep は n 次元
  signed permutation matrix; roots は ±e_i, ±e_i±e_j (2n² 個)。
- W(D_n): 符号の積 +1 の部分群 (2^{n−1} n! 元); roots は ±e_i±e_j (2n(n−1) 個)。
- W(A_{n−1})≅S_n: roots は ±(e_i−e_j) (n(n−1) 個); reflection rep は permutation rep
  から自明を引いたもの。
- 類分割: 生成元による共役の union-find (群の全元を列挙; 位数・類数は既知の値と一致)。
- charpoly: signed permutation matrix / permutation matrix ÷(x−1) を Faddeev–LeVerrier
  で厳密計算。root cycle type: root 集合への作用の cycle 分解 (±v を同一視する正規化)。

## 結果 (weyl_root_separation.py)

| group | order | classes | roots | #distinct charpoly | #distinct root cycle type | 関係 |
|---|---:|---:|---:|---:|---:|---|
| A4 (=S5) | 120 | 7 | 20 | 7 | 7 | 両方分離 |
| A5 (=S6) | 720 | 11 | 30 | 11 | 9 | charpoly が分離; rootct は 2+2 衝突 (coarser) |
| B4 | 384 | 20 | 32 | 14 | 12 | cross-cut |
| B5 | 3840 | 36 | 50 | 24 | 18 | cross-cut |
| B6 | 46080 | 65 | 72 | 40 | 35 | cross-cut |
| D4 | 192 | 13 | 24 | 9 | 5 | charpoly が rootct を細分 (rootct は coarser) |
| D5 | 1920 | 18 | 40 | 16 | 14 | cross-cut |
| D6 | 23040 | 37 | 60 | 28 | 13 | cross-cut |
| **E6** | 51840 | 25 | 72 | **25** | **25** | 両方分離 (K3054/K3062/K3064) |

- **root cycle type は charpoly の細分ではない**: `rootct_refines_charpoly` が True なのは
  A4 のみ (E6 は両方分離)。B4/B5/B6/D5/D6 では 2 つの partition が交差 (cross-cut):
  すなわち charpoly 衝突の一部は rootct で分かれ、rootct 衝突の一部は charpoly で分かれる。
- D4: 13 類 → charpoly 9 型 (衝突群サイズ [3,3])、rootct 5 型 (衝突群サイズ [5,3,2,2])。
  charpoly の 2 つの 3 類衝突は rootct で分離されない (charpoly が rootct を細分)。
  Carter Lemma 27 の「同じ Carter diagram の複数類が同じ charpoly を持つ」と整合
  (D4 の A3 型 3 類など; muse レビュー参照)。
- A5: 11 類すべて charpoly で分離 (S6 の cycle type が permutation rep charpoly に
  反映される); rootct は 9 型 (2+2 衝突) で coarser。
- B4: charpoly 衝突群 [3,3,2,2] (4 群), rootct 衝突群 [2×8] (8 群); 両者は交差。
- B5: charpoly [3,3,3,3,2,2,2,2]; rootct [2×18]。
- B6: charpoly [5,4,3,3,3,3,3,2,2,2,2,2,2,2,2]; rootct [4,3,2×25]。
- **結論**: root 固定点数 (の全 power) は eigenvalue-1 の重複度を読むが全固有値は
  読まないため、一般には charpoly より弱い/独立な情報しか与えない。E6 で
  root/sixer cycle type が 25 類を完全分離するのは **E6 に固有の特別な有限事実**
  (reflection charpoly の分離 K3054 と合わせて)。他群へ「root 分離」を一般化できない。

## 検証

- ゲート `WEYLROOT/*` (run.py)、テスト `WeylRootSeparationTests`。
- 位数・類数・root 数・和 = 群位数 を check (B4 384/20, B5 3840/36, D4 192/13,
  D5 1920/18, B6 46080/65, D6 23040/37, A4 120/7, A5 720/11; 既知の値と一致)。
- opencode deepseek-v4.1-flash-free の独立再計算 (brief:
  `opencode_brief_ds_verify_20261224.md`; 結果追記)。
- opencode muse の文献・理論レビュー (結果追記)。

## 限界

- 対象は A4,A5,B4,B5,B6,D4,D5,D6 + E6 (参照)。**W(F4), W(G2), W(E7), W(E8) は未計算**
  (E7/E8 は class 数 60/112; 別途 Carter 表や GAP が必要)。
- 群の類分割は生成元共役の union-find (全元列挙) による有限計算; charpoly は
  reflection rep のもので、root cycle type は root 集合 (正負込み) のもの。
- 文献的既知性は muse のレビュー待ち; Carter Lemma 27 との exact 対応 (どの衝突群が
  どの diagram か) は本項目では未同定。
- E6 の C ラベルと charpoly は K3036/K3054 の再構成表に依存。
