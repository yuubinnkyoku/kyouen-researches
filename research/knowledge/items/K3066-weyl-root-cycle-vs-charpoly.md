---
id: K3066
title: "**signed root cycle type は reflection charpoly を細分するが分離は E6 特権ではない**: W(A4),W(A5),W(B4),W(B5),W(B6),W(D4),W(D5),W(D6) で signed root cycle type (Φ 全体) と root-line cycle type (Φ/{±}) を charpoly と比較。**signed rootct は全 8 群で charpoly を refine** (A4,A5,D4 は一致; B4,B5,B6,D5,D6 は strict)。分離は signed で A4,A5,D5,E6 が全類分離、B4 20→17, B5 36→32, B6 65→56, D4 13→9, D6 37→32 は衝突残留。**root-line ct ははるかに粗く** (A5 9, B4 12, B5 18, B6 35, D4 5, D5 14, D6 13) で charpoly と cross-cut。E6 は signed rootct = 72-sixer ct が 25/25、root-line ct = 36 ±root pair/double-six ct が 24。**訂正**: 初版 (丸 316) は canon で ± を同一視し root-line を計算していた; 丸 318 で signed/line を分離。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "signed root cycle type refines the reflection charpoly in A4,A5,B4,B5,B6,D4,D5,D6; separates all classes in A4,A5,D5 (and E6)"
- "root-line cycle type (Phi/{+-1}) is much coarser than signed root cycle type and cross-cuts charpoly"
- "E6 sixer cycle type = signed root cycle type (72 roots) separates 25 classes; root-line type = double-six type (36 pairs) has 24 types"
- "D4: 13 classes, 9 charpoly types, 9 signed root types, 5 line root types"
relations:
- type: extends
  target: K3064
  note: "E6: sixers ≅ 72 signed roots; ±root pairs ≅ 36 double sixes"
- type: extends
  target: K3062
  note: "72-sixer zeta の分離性 = signed root cycle type の分離性 (E6)"
- type: related
  target: K3054
  note: "E6 reflection charpoly は 25 類分離; 他群では charpoly 衝突 (Carter Lemma 27)"
- type: related
  target: K3061
  note: "Carter Lemma 27 の charpoly 衝突 (D4 の A3 型 3 類など); D4 signed rootct も同じ 9 型"
- type: related
  target: K3059
  note: "π72(C) = #roots fixed by Frobenius = #sixers fixed; そのモーメントは K3065"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/weyl_root_separation.py
  role: solver
  note: "A4,A5,B4,B5,B6,D4,D5,D6 を列挙; 生成元共役 union-find; charpoly (Faddeev–LeVerrier); signed root cycle type と root-line cycle type を別々に計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/weyl_root_separation.json
  role: data
  note: "groups 8 (order, classes, roots, distinct charpoly/signed/line, collision sizes, refinement flags), E6_reference, checks 8 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/weyl_root_separation.log
  role: log
  note: "実行ログ: corrected table (signed/line); checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "WEYLROOT/* ゲート (signed/line 修正版)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_ds_verify_20261224.md
  role: source
  note: "deepseek 独立検証 brief (round 3; 結果追記)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_round3_muse_answer.md
  role: verifier
  note: "muse round 3 review: canon 欠陥 (signed vs line) の指摘, corrected table, F4/G2 追加計算, Carter Lemma 27 の D4 解釈; G2 line rootct は 5 と記載したが 3 が正しい (f4-g2-checker が訂正)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_muse_round3_20261224.md
  role: source
  note: "muse round 3 brief"
- path: research/experiments/w3q-sixer-stabilizer-20261218/round3_independent_ds.py
  role: verifier
  note: "deepseek 独立再計算 script: W(A4),W(A5),W(B4),W(B5),W(B6),W(D4),W(D5),W(D6) の signed/line rootct と charpoly; independent enumeration"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/round3_independent_ds.json
  role: verifier
  note: "独立再計算 JSON; 8 群の 17 summary fields が一致; E6 flag discrepancy を記録"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_round3_ds_answer.md
  role: verifier
  note: "deepseek 独立検証: corrected table 一致; E6 charpoly_refines_line_rootct の誤りを指摘; D4/Carter check"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_f4g2_verify_report.md
  role: verifier
  note: "DSH subagent f4-g2-checker の独立検証: F4 25/17/18/12 confirmed; G2 6/5/5/3 (muse の line 5 を 3 に訂正; kernel Z(W(G2))={±I}, image S3 on 2x3 blocks)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f4.py
  role: verifier
  note: "DSH subagent の F4 独立 script (B4 + half-root reflection, exact arithmetic; centraliser checks)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_g2.py
  role: verifier
  note: "DSH subagent の G2 独立 script (Q(sqrt3) matrices & D12 permutations)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_f4g2_f4.json
  role: data
  note: "F4 独立計算 JSON (output_f4)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_f4g2_g2.json
  role: data
  note: "G2 独立計算 JSON (output_g2)"
---

## 設定

E6 では (i) reflection charpoly χ_C が 25 類を分離 (K3054)、(ii) 72 roots の cycle type
は 72-sixer cycle type に一致し 25 類を分離 (K3062/K3064)。では **root cycle type は
一般に charpoly より細かい不変量か?** を古典的 Weyl 群で test する。

**重要な区別** (muse の批判で判明; 初版の誤り):

- **signed root cycle type**: 全 root 系 Φ 上の cycle type (α と −α を別物として扱う)。
  E6 の 72 sixers は 72 signed roots に対応 (K3064) ので、E6 sixer との比較はこちら。
- **root-line cycle type**: Φ/{±1} (反対称ペア) 上の cycle type。符号の情報を忘れるため
  一般にはるかに粗い。E6 では 36 ±root pairs = 36 double sixes (K3064) に対応。

対象群:
- W(B_n): 符号付き置換 g(e_i)=s_i e_{perm(i)} (2^n n! 元); reflection rep は n 次元
  signed permutation matrix; roots は ±e_i, ±e_i±e_j (2n² 個)。
- W(D_n): 符号の積 +1 の部分群 (2^{n−1}n! 元); roots は ±e_i±e_j (2n(n−1) 個)。
- W(A_{n−1})≅S_n: roots は ±(e_i−e_j) (n(n−1) 個); reflection rep は permutation rep
  から自明を引いたもの。
- 類分割: 生成元共役の union-find (全元列挙; 位数・類数は既知の値と一致)。
- charpoly: Faddeev–LeVerrier で厳密計算。

## 結果 (weyl_root_separation.py; 修正版)

| group | order | classes | roots | charpoly | **signed rootct** | root-line ct | 関係 (signed / line) |
|---|---:|---:|---:|---:|---:|---:|---|
| A4 (=S5) | 120 | 7 | 20 | 7 | **7** | 7 | equal / equal |
| A5 (=S6) | 720 | 11 | 30 | 11 | **11** | 9 | equal / line coarser (coll [2,2]) |
| B4 | 384 | 20 | 32 | 14 | **17** | 12 | signed strict refines cp / line cross-cut |
| B5 | 3840 | 36 | 50 | 24 | **32** | 18 | signed strict refines cp / line cross-cut |
| B6 | 46080 | 65 | 72 | 40 | **56** | 35 | signed strict refines cp / line cross-cut |
| D4 | 192 | 13 | 24 | 9 | **9** | 5 | equal / line coarser |
| D5 | 1920 | 18 | 40 | 16 | **18** | 14 | signed strict refines cp / line coarser |
| D6 | 23040 | 37 | 60 | 28 | **32** | 13 | signed strict refines cp / line cross-cut |
| **E6** | 51840 | 25 | 72 | **25** | **25** | 24 | signed&charpoly separate; line=double sixes (24, C5/C18 collide) |

- **signed rootct は全 8 群で charpoly を refine** (`signed_rootct_refines_charpoly` =
  True 8/8): signed rootct が等しい ⇒ charpoly が等しい。A4,A5,D4 では partition が一致
  (signed rootct=charpoly); B4,B5,B6,D5,D6 では strict refinement (signed の方が細かい)。
- **分離性 (signed rootct)**: A4(7/7), A5(11/11), D5(18/18), E6(25/25) が全類分離。
  残りは衝突残留: B4 20→17 (signed 衝突 [2,2,2]), B5 36→32 ([2,2,2,2]),
  B6 65→56 ([2×9]), D4 13→9 ([3,3]), D6 37→32 ([3,2,2,2])。
  したがって「signed rootct が分離するのは E6 だけ」ではない (A4,A5,D5 も)。
- **root-line ct は一般に粗い**: A5 11→9 ([2,2]), B4 20→12 ([2×8]), B5 36→18 ([2×18]),
  B6 65→35, D4 13→5 ([5,3,2,2]), D5 18→14 ([2×4]), D6 37→13 ([5,4,4,4,4,2×8])。
  B4,B5,B6,D6 では charpoly と cross-cut (どちらも他方を refine しない);
  A5,D4 では charpoly が line rootct を細分 (逆は false)。
- **D4**: charpoly 9 型 (衝突群 [3,3])、signed rootct も 9 型 (同じ [3,3])。2 つの
  charpoly 3 類衝突は signed rootct でも分離されない (Carter Lemma 27 の A3 型
  3 類は signed root の固定点数でも見えない)。root-line ct は 5 型まで潰れる。
- **E6 の位置づけ**: signed rootct (=72-sixer cycle type) と charpoly がともに
  25 類を分離する。signed rootct は charpoly を refine する一般傾向の上で、
  たまたま 25 類すべてを分離する (A5,D5 でも分離するが E6 の sixer 解釈が特別)。
  一方 line rootct は 24 型 (double-six zeta) で、これは ±root pair の作用である。
  E6 の `charpoly_refines_line_rootct` は True (charpoly 25 型は全て異なるので
  定義上 True; line_rootct_refines_charpoly は False: C5/C18 が line で衝突)。

### 文献・追加群 (F4/G2 は DSH subagent f4-g2-checker が独立検証)

- **F4** (W(F4), |W|=1152, 48 roots, 25 classes): charpoly 17 型 (衝突 [2×8]),
  **signed rootct 18 型 ([2×7])**, line rootct 12 型; signed は charpoly を strict refine、
  分離せず (18<25)。
- **G2** (D12, 6 classes, 12 roots): charpoly 5 型, signed rootct 5 型, **line rootct 3 型**;
  2 つの reflection 類が両方で衝突 (charpoly (x−1)(x+1); signed type 2⁵1²)。
  line rootct が 3 型なのは line 作用の核が Z(W(G2))={I,−I}、像が 2 ブロックの
  S3（3 つの cycle type のみ）だから。**muse は当初 line 5 型と記載していたが、
  DSH subagent f4-g2-checker が独立検証で 3 型に訂正** (旧 canon バグの functional
  graph 計数も 3 を返すため、5 は signed/charpoly の値を取り違えたもの)。
- Carter (1972) Lemma 27: 同じ Carter diagram が複数類を許す (D4 の A3 型 3 類、
  E8 の A7 型 2 類) → charpoly 衝突は古典群で generic。E7/E8 は未計算 (位数大)。

## 訂正履歴

- **初版 (丸 316)**: `action_signed` が `canon(gv)` で ± を同一視し、signed root では
  なく **root-line** cycle type を計算していた (さらに写像が非全単射のまま orb_type に
  渡る)。出力の distinct 数・refinement は root-line のもの。そのため「rootct は
  charpoly より粗い/交差」と結論していたが、これは **root-line** についてのみ正しい。
- **修正版 (丸 318)**: signed (Φ 全体) と line (Φ/{±}) を別実装で計算。signed は
  charpoly を常に refine することが判明 (上表)。muse の指摘 (canon 欠陥) と
  独立再計算に基づく。E6 の K3062/K3064 はもともと signed root (canon なし) を
  使っていたので影響なし。
- **E6 flag 修正 (丸 320)**: `E6_reference.charpoly_refines_line_rootct` を
  False → True に修正 (deepseek が指摘; charpoly 25 型全て相異なるため)。
- **G2 line rootct 修正 (丸 327)**: muse の「G2 line 5 型」は誤りで **3 型**が正しい
  (DSH subagent f4-g2-checker が Q(√3) matrix model と D12 の 2 通りで独立確認)。
  F4 の 25/17/18/12 は独立検証で confirmed。

## 検証

- ゲート `WEYLROOT/*` (修正版)、テスト `WeylRootSeparationTests`。
- 位数・類数・root 数・和 = 群位数; 既知の類数 (B4 20, B5 36, D4 13, D5 18, B6 65,
  D6 37, A4 7, A5 11) と一致。
- opencode muse の独立計算 (corrected table; F4/G2 込み) と 8 群すべて一致。
- **DSH subagent f4-g2-checker の独立計算**: W(F4) を 2 通りの生成法 (simple-root
  closure と B4+half-root reflection closure) で 1152 元・25 類と再構成し、
  F4 (25 classes, 17 charpoly, 18 signed, 12 line) を完全確認。G2 は Q(√3) 2×2
  reflection と D12 の 2 モデルで 6 類・12 roots を再確認し、charpoly/signed は
  5/5 で一致するが **line rootct は 3** と訂正。centraliser による類分割の
  独立 cross-check も実施。
- opencode deepseek の独立再計算: 8 群の 17 summary fields 全て一致;
  E6 flag の上記 discrepancy を検出 → 修正; D4/Carter Lemma 27 の structural
  check も実施。`output/opencode_round3_ds_answer.md` / `round3_independent_ds.json`。

## 限界

- 対象は A4,A5,B4,B5,B6,D4,D5,D6 + E6 (F4,G2 は DSH subagent が独立検証済み;
  E7/E8 未計算)。
- 「signed rootct ⇒ charpoly」は全 8 群 + F4/G2 の有限観測; 一般の Weyl 群での定理は
  未証明 (muse は conjecture として提示)。
- 群の類分割は生成元共役 union-find; charpoly/root 作用は有限計算。
- E7/E8 の Carter 類 (60/112 類) は別途 GAP/表が必要。
