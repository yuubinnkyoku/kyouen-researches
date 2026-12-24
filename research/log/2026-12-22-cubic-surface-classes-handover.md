# 三次曲面の Frobenius 類: 完全実現から exact formula まで（2026-12-22 引き継ぎ）

前のログ `research/log/2026-12-18-cubic-surface-classes-handover.md` の続き。
対象コードは `research/experiments/w3q-sixer-stabilizer-20261218/`。

## いまどこにいるか

- **25 類すべてに明示的な三次方程式**（F_2 18、F_3 4、F_4 1 = Fermat、F_5 1、F_9 底変換 1;
  `K2920`–`K2922`）。existence-only は 0。`output/realisation_status.json`。
- **分布の測定**:
  - (t1,t2) 接頭辞 19 バケット: q=2,3,4,5（N = 654, 1348(674+680), 831(406+425), 674(223+451)）。
  - trace レベル: q=2..5,7（N=506）、さらに q=11 (**8 標本 N=2694**), q=13, 17, 19, 23。
  - **クラス解像度**: q=2 は 25 類 (`K2915`)、q=3 は全 19 バケット (`K2923`–`K2925`)、
    **q=4 は全 5 多類バケット** (`K2929`–`K2935`)、**q=5 は全 5 多類バケット**（`K2934`・`K2937`・`K2941`）。
- **exact な有限 q 公式**（`K2910`）は **arXiv 本文 (ar5iv HTML) の Table 1 を直接照合**して確認
  （`K2917`: muse の転記 25/25 一致、deepseek は 3 類で不一致; 和則・ゼロ列も一致）。
- **整合性の一覧**（すべて exact formula と整合）:
  - 19 接頭辞: q=2 TV .0473 (p .377)、q=4 .0596 (p .069)、q=5 .0392 (p .79)。q=3 第2標本で
    第1標本の残差は再現せず (`K2911`)。
  - trace レベル: q=2..5,7,13,17,19,23 は整合。q=11 は 8 標本 N=2694 で TV .0232,
    p_tv .0897, p_χ² .361（均質性 68.57/49; `K2939`、第8標本で解消）。
    p_tv の推移: .0007(N=815)→.002→.010→.005→.036→.090。3 エンジン一致 (`K2926`)。
  - 滑らかな形式の割合 |GL4(F_q)|q⁴/q²⁰: q=2..5 で |z|≤0.83 (`K2912`)。
  - 有理直線の本数の分布: q=2..5 で整合（q=2 では size 比例を p=.0003 で棄却）(`K2914`)。
  - クラス解像度 q=2: exact TV .0539 p .375、size 比例 .272 (p≈0) (`K2915`)。
  - クラス解像度 q=3: 全 19 bucket 中 多類 5 を検定 (`K2923`–`K2925`)、すべて exact と整合、
    size 比例は弁別可能な所で棄却。
  - クラス解像度 q=4: 全 5 多類 bucket — (1,1) N=509 (`K2929`–`K2933`; 一時 p .020 は揺れで解消)、
    (0,2) N=530, (-1,1) N=143, (2,4) N=135, (1,3) N=85 (via #F16 直線) (`K2935`)。
    すべて exact 支持、size 比例はすべて棄却。 (1,1) の C9 異常はスワップ仮説を検定 (`K2932`) し
    第4標本で解消 (`K2933`)。
  - クラス解像度 q=5: 第1標本 (`K2934`) + 第2標本 (`K2941`)。統合: (1,1) N=156 exact p .925 (prop .20)、
    (0,2) 185 p .109 (prop .0018 棄却)、 (-1,1) 46 p 1.0、 (2,4) 55 p 1.0 (prop .0065 棄却)；
    (1,3) N=96 via #F25 直線 exact p .276 (`K2937`)。q=5 も exact 支持。
  - 結合分布 (t1, #lines): q=2 (N=619), q=3 (N=570) (`K2916`), q=4 (N=566) (`K2938`), q=5 (N=94, `K2944`)。
- 25 類の明示的 witness の統合表 (`K2943`): `output/witness_table.json` (25 行、全件 #X=q²+1+q·trace を再確認)。
- **S6 類の特徴づけ** (`K2945`): 72 sixers を固定する類 ⟺ S6 の 11 類 (全 51840 元の全数計算で一致)。
  非 S6 14 類は固定 sixer 0。45 tritangent 平面の固定数 (`K2946`) は S6 を特徴づけない。
- **size 比例 |C|/|W(E6)| は q→∞ の leading term にすぎない**。有限 q の正しい基準は
  `Pr_C(q) = |C|·P_C(q)/(51840 q⁴)`、`P_C(q)=q⁴+a_Cq³+b_Cq²+c_Cq+d_C`（Das 2020, Table 1）。

## exact formula（K2910, K2917）

- Bergvall–Gounelas 2019（marked cubic surfaces の W(E6) 等変コホモロジー）+ Das 2020
  (arXiv:2002.11183) Thm 1.1 / Table 1:
  `#{S: Frob∈C} = |PGL4(F_q)|·(|C|/|W|)·P_C(q)`、`Σ_C |C|P_C(q)=51840q⁴`。
- 表は `output/das_table1_muse.txt`（25 類の (a,b,c,d)）。arXiv の ar5iv HTML を直接取得して
  Table 1 を展開・照合 (`arxiv_table_compare.py`, `output/arxiv_table1_raw.txt`)。
  ゼロ列も 25/25 一致。
- こちらで確認した整合性: 25 類が (cycle type, trace, size) で一致、和則、`P_C(2)=0` の 7 類が
  F_2 不在の 7 類と完全一致、`|GL4(F_q)|q⁴/q²⁰`、ゼロ類、census への当てはまり。
- deepseek の転記は C9, C24, C25 の 3 類で誤り (`K2913`) → 論文の表で muse が正しいと確定。

## 速い道具（この期間に追加）

- **`fast_count.py`**: 射影点 (先頭非零=1) を chart 分割、加算/乗算テーブル + w の Horner。
  `cubic.count_points` と q=4,9,16,25,27,64 で完全一致。q=64: 69.6 s → 0.16 s (435×);
  q=125: 0.7 s (`K2929`, `K2934`)。
- **`fast_lines.py`**: 直線への制限は t の 3 次以下 → t=0,1,2,3 の 4 点プローブ + 表引き。
  q=9,16 で `count_lines` と一致 (q=16: 4.8→0.54 s; q=4 でも 10/10 一致)。q=25: 3.6 s (`K2937`)。
- これで q=4 / q=5 の class-level 検定、q=4 の結合分布が安価に回る (800 標本 33 秒など)。

## 重要な落とし穴（この期間に踏んだもの）

1. **q=2 の直線は 3 点しかない**（`K2914`）。「q+1 点で 0 なら直線全体で 0」は 3 次式には
   q≥3 でしか成立しない。q=2 は F_4 点上（5 点）で判定するよう `lines_on_surface.count_lines` を
   修正。Fermat over F_2 は 7 → 3 本（witness の q≥3 の値は不変）。
2. **linear エンジンの切り詰めバグ**（`K2905`）: 三次の F を生成元に加えると multipliers の
   次数上限が切り詰めを起こし偽の単位イデアル証明を出した → 生成元ごとの上限に修正。
3. **F_16 の F_4 部分体は {0,1,6,7}**（`K2904`）: 整数 0..3 のまま埋め込むと点数が誤る。
   F_64 では w=58。**q=4 の class-level / #F16 直線で 2 度踏んだ** (`K2935`)。
4. **接頭辞 (3,3) のクラス取り違え**（`K2909`）: (3,3) は `(4,4^5 2 1^5) t=3` サイズ 1620。
   witness の類 `(4,4^6 1^3) t=3` (540) は接頭辞 (3,-1)。
5. **deepseek の Das 表は 3 類で誤り**（`K2913`）: C9, C24, C25。和則を破る。
6. **サンプルの揺れ**: q=3 の第1標本の残差 (p .0097) は第2標本で再現せず（`K2911`）。
   q=4 (1,1) の p .020 (N=320) も第4標本で解消 (`K2933`)。
7. **停止標本バイアス**（`K2921` → `K2923`）: 「最初のヒットで break」する探索のヒストグラムは
   iid でない。無作為の固定本数標本で取り直すこと。
8. **「25 類すべてに明示的」の数え間違い**（`K2920`）: 明示式は 21 類、残り 4 類は存在のみだった
   （後に `K2921`–`K2922` で 22, 25 へ）。
9. **YAML の alias にコロンを入れると壊れる** / artifact role は `analyzer` 等不可。
10. **fast_count 実装のバグ**: アフィン点 (q⁴) を列挙していた / Horner の係数順を逆に unpack。

## ファイル（主要）

- 判定: `exact_smooth.py`（prime field, 3 エンジン buchberger/grevlex/linear）,
  `smooth_on_surface.py`（char 3 で F を追加）, `gf4_smooth.py`（GF(4) 版）,
  `lines_on_surface.py`（直線の直接数え上げ）。
- 高速化: `fast_count.py`, `fast_lines.py`, `fast_count_check.py`, `fast_lines_check.py`。
- census: `census_f2..f5.py`（+ `census_f3b, f4b, f5b` 第2標本）, `census_trace.py`,
  `census_compare.py`, `census_null.py`, `line_count_census.py`, `class_level_f2_test.py`,
  `joint_lines_trace_census.py`, `joint_lines_trace_q4.py`,
  `class_level_q3_bucket11.py`, `class_level_q3_bucket13.py`, `class_level_q3_remaining.py`,
  `class_level_q4_buckets{,2,3,4}.py`, `class_level_q4_bucket13.py`,
  `class_level_q5_buckets.py`, `class_level_q5_bucket13.py`（各 `*_summary.py`）。
- exact formula: `das_exact_prediction.py`, `table_crosscheck.py`, `das_consistency_checks.py`,
  `das_trace_test.py`, `f3_batch2_test.py`, `arxiv_table_compare.py`, `c9_swap_check.py`。
- 大 q: `census_trace_big.py`, `census_trace_big2.py`, `q11_engine_agreement.py`,
  `q11_combined_all.py`, `q11_sixth_sample.py`, `q11_seventh_sample.py`。
- 明示化: `realisation_status.py`, `fermat_identity.py`, `search_class_33.py`,
  `search_class_42.py`, `search_class_2211.py`。
- 出力: `output/*.json`（census_*, das_*, line_count_census, class_level_*, joint_lines_trace*,
  realisation_status, fermat_identity, f3_witness_*, f5_witness_*, q11_*, arxiv_table1_*,
  fast_count_validation, fast_lines_validation, c9_swap_check）。
- 表: `output/das_table1_muse.txt`, `output/das_table1_deepseek.txt`, `output/arxiv_table1_raw.txt`。

## 走らせ方

```
uv run --locked python run.py                  # ゲート (793 個, ~2 分)
uv run --locked python -m unittest test_sixer   # テスト (472 個, ~35 秒)
```
`run.py` が全ゲートを回し `output/model.json` を書く。モデルは `e6.py`
（`w3q-e6-trace-set-20261217/`）と `census.py`/`cubic.py`（`w3q-arithmetic-defect-20261217/`）に依存。

## 残っている問い

1. **S₆ の外の類の一般的構成法**（witness はすべて探索/底変換で得た。統一的な構成法は未着手）。
   非 S6 類 = sixer を固定しない元 (`K2945`) という特徴づけは得た。
2. **q=11 の trace の軽い緊張**（7 標本 N=2155 で p_tv .036, χ² p .153）。弱まってはいるが
   まだ .05 を切る水準。追加サンプルがあれば。
3. q=5 の class-level は第2標本で改善 (N=46–185, (1,1) p .925)。さらに詰める余地はある。
4. q≥6 の class-level（点数カウンタのコスト次第）、結合分布の q=5、その他の観測量。
   総括は `K2940`。

---

## 追記 (2026-12-22, 新ゴール round 1): 定義体スペクトルと最小体 witness (K2948, K2949)

分布ではなく「どの q でどの類が存在するか」の層を確定した。ラウンドの記録は
`research/log/2026-12-22-cubic-field-of-definition.md`。

- **判定定理**: 任意の素数べき q で `C が F_q 上実現 ⟺ P_C(q)>0` (q=3 も含む)。
  `P_C` は全 25 個が 1・2・3 次因子に分解する (3 次既約残差は C9, C12 のみ)。
- **零点**: q=2: C1,C2,C3,C4,C5,C9,C10 (7 類); q=3: C1,C2,C3; q=5: C1 のみ;
  q=4 と q≥7: なし。存在類数は q=2: 18, q=3: 22, q=4: 25, q=5: 24, q≥7: 25。
  最小体: 18 類が q=2、C4,C5,C9,C10 が q=3、C1,C2,C3 が q=4。
- **C1**: `P_C1=(q−2)(q−3)(q−5)^2` → 分割類は q=4 または q≥7 のときだけ
  (K2586 の 6-arc 閾値と一致)。
- **最小体 witness 25 個** (K2949): F2 18, F3 4, F4 3 = C1 Fermat・C2 (C18 witness の
  底変換; C18²=C2)・C3 (F4 探索 12,409 形式)。C3 係数
  `[3,2,3,3,0,0,3,3,0,1,2,0,1,0,0,2,0,0,3,3]`、点数 13/369/4033/67329、
  t=(−1,7,−1,7)、直線数 F4 3 本・F16 27 本。sha256 375615ea…。
- **底変換**: A_2 の平方の像は 10 類 {C1,C2,C4,C6,C8,C9,C11,C12,C14,C15}。
  C3 は F2 からの 2 次底変換では来ない (平方根は C4 のみ, C4∉A_2)。F8 へは
  C7/C12 の 3 乗として来る。べき乗写像はモノイド作用。
- **census 照合**: F2 census は 16/18 類 (C16, C17 未標本, 期待 .057/.852; 零点類 0 観測)。
  F3 census の未観測 4 バケット = 零点 3 バケット (7,7),(3,7),(−1,7) + (5,7)=C16 (期待 .069)。
- 新規: `field_spectrum.py`, `minimal_field_witnesses.py`, `search_c3_f4.py`,
  `class_power_map.py`, `verify_minimal_witnesses.py`, `opencode_brief_20261222.md`;
  新ゲート 25 個 (FIELDSPEC/* 10, MINWIT/* 7, POWERMAP/* 8) → **400 ゲート / 235 テスト**。
  新出力: `output/field_spectrum.json`, `output/minimal_field_witnesses.json`,
  `output/c3_f4_witness.json`, `output/c3_f4_search.log`, `output/class_power_map.json`,
  `output/verify_minimal_witnesses.json`, `output/opencode_field_answers_20261222.md`。
- 残る問い: 非 S6 14 類の一般的構成法 (C3 は探索 witness のまま); mass 公式
  `Σ_{[X]:C} 1/|Aut| = |C|P_C(q)/51840` と同型類の数; q=5 / q≥6 の class-level;
  P_C の因子の幾何的意味。

---

## 追記 (2026-12-22, 新ゴール round 2): q=2 の同型類 census (K2950, K2951)

ラウンドの記録: `research/log/2026-12-22-cubic-f2-isomorphism-classes.md`。

- **q=2 の三次形式 2^20−1 を全数走査** (`f2_iso_scan.cpp`, C++, 30 s):
  滑らかな形式は **322,560 = |GL4(F2)|·2^4** 個で、類別が `(7/18)|C|P_C(2)` に
  25 類すべてで厳密一致。`output/f2_smooth_forms.txt` (322,560 形式, 3.8MB)。
- **注意: (t1..t4) キー一致は滑らかさを意味しない**。候補 515,895 のうち 193,335 が
  特異 (F2: 192,375, F8: 960; F4/F16: 0)。模倣は C15・C23・C25 にだけ現れる。
  滑らか ⟺ キー一致 かつ F2,F4,F8,F16 で 4 偏微分が共通零点を持たない
  (完全性: 滑らか ⊆ S_our, |S_smooth|=322,560=|S_our|)。
- **GL4(F2)=PGL4(F2) の軌道 = 同型類は 36 個** (`iso_classes_f2.py`, 10 s)。
  Aut 位数分布: 1^9, 2^10, 4^4, 5, 6^2, 12^2, 16, 18^2, 24^2, 48^2, 720
  (720 は C16 の唯一軌道・28 形式)。類別: C20:6, C13:4, C7:3, C6/C11/C12/C16/C17/C19/C21:1 など。
  **mass 公式** `Σ_{orbits∈C} 1/|Aut| = |C|P_C(2)/51840` が全 25 類で厳密成立 (総和 16=2^4)。
  独立検証: stabilizer 直接数え上げ (36/36)、Burnside=36 (固定延べ 725,760)、
  全形式軌道 142 (滑らか 36 + 特異 106)、固定部分空間次元分布。
- 新規: `f2_iso_scan.cpp`, `iso_classes_f2.py`, `verify_f2_iso.py`, `f2_iso_aut_structures.py`,
  `opencode_brief_iso_20261222.md`; 出力 `output/f2_smooth_forms.txt`,
  `output/f2_class_keys.txt`, `output/f2_iso_scan_stats.txt`,
  `output/f2_isomorphism_classes.json`, `output/verify_f2_iso.json`,
  `output/f2_iso_aut_structures.json`, `output/opencode_iso_answers_20261222.md`;
  `exact_smooth_f2_all.py` + `output/exact_smooth_f2_all.json` (全 322,560 形式を
  Buchberger で厳密検証 → 全部 smooth; 168 s)。
  新ゲート `ISO2/*` 10 + `EXSMOOTH2F/*` 3 + `VERIFYISO2/*` 4 + `AUT2/*` 5 = 22 個 →
  **422 ゲート / 245 テスト**。
- **Aut 群の構造** (invariant match, tentative): 720 = S6 (位数分布一致, 導来 A6, 11 類, 中心 1;
  rep 66880 = x0²x3+x0x3²+x1²x2+x1x2² が Vikulova の式 (1.1)); 48 は C2×S4 (C17=Fermat) と
  A4:C4 (C19); 24 = SL(2,3) ×2; 18 = C3×S3; 16 = (C4×C2):C2; 12 = D12; 6 = C6; 5 = C5;
  4 = C4×2・V4×2; 2 = C2×10; 1 ×9。PG(3,2) 全 15 点を通る三次形式は 6 次元 (63 個) で、
  その滑らかな 28 個がちょうど Aut=720 の軌道。
- 独立検証 `verify_f2_iso.py` は 107/107 チェック通過 (別生成元・全 GL4 軌道一致・mass・
  Burnside・exact smooth 標本 25+36+500)。文献: Vikulova arXiv:2312.17032 の式・命題を確認;
  Dickson (1914/15)・Karaoğlu (2021) の「36」は muse の指摘で原典未確認。

---

## 追記 (2026-12-22, 新ゴール round 3): 36 同型類の有理幾何と接平面プロファイル (K2952)

ラウンドの記録: `research/log/2026-12-22-cubic-geometric-fingerprints.md`。

- 36 軌道代表それぞれの **F2-有理幾何** (`q2_geometric_fingerprints.py`): 有理点,
  F2-有理直線 (F4 の 5 点で判定), 接平面, **接平面プロファイル**
  (P∈X(F2) ごとの (T_P 内の有理直線数, T_P 内の有理点数) の多重集合), F2-Eckardt 点,
  split 三接平面 (star/triangle), 非 split, sixer, Aut 作用プロファイル。
- **接平面プロファイルは 36 軌道で 36 通りに異なる → q=2 の F2-同型類の完全不変量**。
  分離数: クラス 18 → クラス+Aut 30 → 接平面プロファイル 36。
  b 周辺分布だけで 35/36 (唯一 C14/72226 vs C20/68105)、a 周辺分布は 21/36、
  **#(0,3) 点** が残る 5 衝突群すべてを分離。最小セット {class,aut_order,#(0,3)}。
- 接平面型: (3,7)=F2-Eckardt 点 (star), (3,6)=split triangle の頂点 (3/三角形)。
  幾何的 star centre は X(F2) 内 58 = 25+22+11 ((3,7),(1,3),(0,1))。
  三角形頂点の総数 20。三接平面 81 = split 29 (star 25+triangle 4) + 非 split 52。
- **C16 (Aut=720)**: プロファイル `{(3,7):15}` — 全 15 有理点が Eckardt、15 直線、
  15 split 三接平面 (全て star)、30 sixer。**C17 (Fermat)**: `{(3,7):1,(1,3):6}`。
- Eckardt 数と star/triangle 内訳はクラス関数でない (C7: 0 vs 1; C18: 1 vs 2);
  split 総数・直線数・sixer 数はクラス関数。直線入射プロファイルは 18 値だが非クラス関数。
- 独立検証 verifygeom: 432 比較不一致 0、T を平面三次曲線の F4/F8 分解から直接再計算
  (81=29+52)、PG(3,4) 別ルート (有理直線 64)、3 点判定の罠は 187 vs 64。
- 新規: `q2_geometric_fingerprints.py`, `verify_geom_f2.py`, `geom_separation_analysis.py`,
  `opencode_brief_geom_20261222.md`; 出力 `output/q2_geometric_fingerprints.json`,
  `output/verify_geom_f2.json`, `output/geom_separation_analysis.json`,
  `output/opencode_geom_answers_20261222.md`。
  新ゲート `GEOM2/*` 8 + `SEP2/*` 4 → **434 ゲート / 248 テスト**。
- 残る問い: F4/F8 への base change と twist の合流 (両 opencode モデルの一押し;
  C16+C17 → Fermat over F4 等)、36 類の Dickson/Karaoğlu normal form 対応、
  q=3 の同型類、接平面プロファイルの理論的意味。

---

## 追記 (2026-12-22, 新ゴール round 4): F2 → F4 底変換と 25 F4-同型類 (K2953)

ラウンドの記録: `research/log/2026-12-22-cubic-f4-base-change.md`。

- F4 Frobenius = g² (平方)。36 の F2 類は **10 平方クラス** に分かれる
  (C1:2, C2:3, C4:6, C6:7, C8:2, C9:4, C11:2, C12:4, C14:2, C15:4)。
  F4 有理点・直線 (PG(3,4) 85 点・357 直線)・F4 接平面プロファイルを計算。
- **F4 接平面プロファイルは 24 値** (10 衝突群) → q=2 の完全性 (36 値) は失われる。
- **9 衝突群は F4 同型** (8 対 + 4 重 {66912,66913,66920,66921}; 大半は
  transvection x0→x0+2x2 / x0→x0+2x3 (λ=1)、66912→66920 と 66882→66891 は
  frame search)。**未合流は {73248 (C15,1), 73250 (C25,1)} の 1 対のみ**
  (frame search 303,600 組全数・timeout なし)。
- **36 F2 類 → 25 F4-同型類** (9 合流群 + 16 単独)。**2 点接平面不変量**
  (順序対 (P,Q) ごとの |X(F4)∩T_P∩T_Q|) は 25 値・衝突群=合流群で、73248/73250 を
  分離 (73248 {0:78,1:196,2:234,3:52,5:32,8:8} vs 73250 {0:74,1:200,2:238,3:48,5:32,8:8})。
- **C16,C17 → Fermat** (平方 C1, mass 1/25920 = 1/Aut_F4(Fermat)=1/25920;
  Vikulova Thm 1.2/1.4(i), Cor 1.7(ii) を arXiv HTML で確認)。F4 で 45 点・27 直線・
  全 45 点が F4-Eckardt、プロファイル {(3,13):45}。明示: x0→x0+2x3 が 66880→66881。
- 新規: `f4_base_change_geometry.py`, `f4_isom_search.py`, `f4_isom_summary.py`,
  `f4_two_point_invariant.py`, `verify_f4_merge.py` (subagent), `opencode_brief_f4_20261222.md`;
  出力 `output/f4_base_change_geometry.json`, `output/f4_isom_*.json` (3 件),
  `output/f4_isomorphism_classes.json`, `output/f4_two_point_invariant.json`,
  `output/verify_f4_merge.json`, `output/opencode_f4_answers_20261222.md`。
  新ゲート `F4BASE/*` 6 + `F4ISO/*` 5 + `F4PAIR/*` 2 + `VERIFYF4/*` 3 = 16 →
  **450 ゲート / 252 テスト**。
- 残る問い: 73248/73250 の真の違い (F2 27 直線型・F4 Aut・twist)、F8/F16 底変換、
  F4-同型類の Aut_F4、F4 全 census、Dickson/Karaoğlu normal form 対応。

---

## 追記 (2026-12-22, 新ゴール round 5): F2 → F8 底変換と 30 接平面プロファイル (K2954)

ラウンドの記録: `research/log/2026-12-22-cubic-f8-base-change.md`。

- F8-Frobenius = g³ (`power[3]`)。36 類は **12 F8-Frobenius 類** に分かれる
  (2 が 6 類, 3 が 2 類, 4 が 3 類, 6 が 1 類)。
  PG(3,8) 585 点・4745 直線で F8 有理点/直線・F8-Eckardt・F8 接平面プロファイル
  を全 36 行計算 (点・直線数はクラス公式に一致)。
- **F8 接平面プロファイルは 30 値** (5 衝突群: {66912,67195}, {66913,67194},
  {66880,67144,69968}, {66881,67145}, {66891,69969})。
  F8 2 点接平面不変量も同じ 30 値 (細分なし)。→ 少なくとも 30 F8-同型類。
- F8-Eckardt 分布 {0:18,1:11,2:1,3:1,13:2,15:3}; F8 直線数 {0:4,1:9,2:2,3:11,5:2,
  7:2,15:4,27:2}。27 直線は 66912 (C6) と 67195 (C11) のみ、両方 13 Eckardt、
  mass_C1(8)=270/51840=1/192。
- **F4 同型は F8 に引き継がれない** (F4⊄F8): F4 合流 9 群すべてが F8 で分離。
  逆に F8 衝突 5 群は F4 では別類。**F4-同型ペア 14 組と F8-衝突ペア 7 組は交わり 0**。
- 新規: `f8_base_change_geometry.py`, `opencode_brief_f8_20261222.md`,
  `verify_f8_geometry.py` (subagent); 出力 `output/f8_base_change_geometry.json`,
  `output/verify_f8_geometry.json`, `output/opencode_f8_answers_20261222.md`。
  subagent verifyf8: 69 チェック全通過 (36 行再計算・30 値・5 衝突群・F4 比較)。
  新ゲート `F8BASE/*` 6 + `VERIFYF8/*` 2 = 8 → **458 ゲート / 255 テスト**。
- 残る問い: 5 衝突群の F8-同型性 (特に 66912/67195 はどちらも F8-split);
  F16 底変換 (7 類)、F8-Aut、twist 等。

---

## 追記 (2026-12-22, 新ゴール round 6): F8 同型類はちょうど 30 (K2955)

ラウンドの記録: `research/log/2026-12-22-cubic-f8-isomorphism-classes.md`。

- F8 の 5 衝突群を **structured frame search** で解決 (`f8_isom_search.py`;
  eck4 / H_out / line_type / G1_plane の 4 モード: F8-Eckardt 点・F8 直線・
  接平面型・13 Eckardt 点の載る平面 H で候補を制限)。
  6 個の明示同型 (λ∈F8*) を全 585 点で検証 (homogeneous: `Fval(T,Mp)=λFval(S,p)`、
  正規化すると s³ 倍のバグ → 修正)。
- **36 F2 類 → 30 F8-同型類**: 3 重 {66880,67144,69968} + 4 対
  {66913,67194}, {66912,67195}, {66881,67145}, {66891,69969} + 25 単独。
  **F8 接平面プロファイル 30 値 = 30 類** (完全分離)。
- F4-同型と F8-同型は互いに包含しない (両方向の反例: 66912/66913 は F4 同型・F8 非同型;
  66912/67195 は F8 同型・F4 非同型)。
- 新規: `f8_isom_search.py`, `f8_isom_summary.py`, `opencode_brief_f8iso_20261222.md`,
  `verify_f8_iso.py` (subagent); 出力 `output/f8_isom_<mode>_<S>_<T>.json` (6),
  `output/f8_isomorphism_classes.json`, `output/verify_f8_iso.json`,
  `output/opencode_f8iso_answers_20261222.md`。
  subagent verifyf8iso: 31 チェック全通過 (6 同型・30 類・構造監査・合成写像)。
  新ゲート `F8ISO/*` 4 + `VERIFYF8ISO/*` 3 = 7 → **465 ゲート / 257 テスト**。
  K2954 を更新、K2955 を追加。
- 残る問い: F16 底変換 (7 F16-Frobenius 類)、F8-Aut、twist/descent、F8 全 census、
  Karaoğlu の 20 types との対応。

---

## 追記 (2026-12-22, 新ゴール round 7): F2 → F16 底変換 (K2956)

ラウンドの記録: `research/log/2026-12-22-cubic-f16-base-change.md`。

- F16-Frobenius = g⁴。36 類は **7 F16-Frobenius 類** に分かれる
  (C1:5, C3:6, C6:9, C9:4, C11:6, C14:2, C15:4)。
  PG(3,16) 4369 点; F16-有理直線は高々 27 本 (g⁴ の固定点; 0,2,3,9,27) なので
  ペア法 (P,Q,P+Q,P+2Q の 4 点判定; 正規化必須 — 忘れると F4 で 72 vs 9) で列挙。
- **F16 接平面プロファイル 21 値** (10 衝突群)、**F16 2 点不変量 22 値**
  ({73248,73250} を分離)。F16-Eckardt 分布 {0:19,1:6,4:4,5:1,6:2,45:4};
  F16 直線数 {0:12,2:4,3:6,9:9,27:5}; 45 Eckardt の 4 軌道 = 66880,66881,66882,66891。
- **F4 → F16**: F4⊂F16 なので 25 F4 類は F16 同型のまま。F16 プロファイルは 21 値、
  2 点は 22 値 → **候補合流 3 対** (下記)、**22 ≤ #F16-同型類 ≤ 25**。
  - {66880,66881} ~ {66882,66891}
  - {67176} ~ {67194,67195}
  - {69968} ~ {69969}
- F8 合流 5 群は全て F16 で分離 (F8⊄F16)。73248/73250 は F4・F8・F16 すべてで非同型。
- 新規: `f16_base_change_geometry.py`, `opencode_brief_f16_20261222.md`,
  `verify_f16_geometry.py` (subagent); 出力 `output/f16_base_change_geometry.json`,
  `output/verify_f16_geometry.json`。opencode deepseek は free usage limit (429) で実行不可。
  subagent verifyf16: 60 チェック全通過 (36 行再計算・別 GF(16) モデル・未正規化 8x 再現)。
  新ゲート `F16BASE/*` 4 + `VERIFYF16/*` 2 = 6 → **471 ゲート / 260 テスト**。
- 残る問い: 3 候補合流対の F16-同型性 (正確な N)、F32 以降、F16 Aut、twist 等。

---

## 追記 (2026-12-22, 新ゴール round 8): F16 候補対 B・C を合流 → 23 類 (K2957)

ラウンドの記録: `research/log/2026-12-22-cubic-f16-isomorphism-classes.md`。

- **点ごとの local two-point profile** (Q≠P にわたる |X(F16)∩T_P∩T_Q| の多重集合) で
  点を型分けし、F16 frame search を制限:
  - `local8` (型サイズ 1,8,24,96,96): 67176 → 67194 を発見 (Q 6 個目, 0.6 s, λ=1)。
  - `local6` (型サイズ 6,135,180; 6 点型 = Eckardt 6 点): 69968 → 69969 を発見
    (Q 1 個目, 0.3 s, λ=1)。
  両方 homogeneous 4369 点で検証。
- F4-同型 25 類 + この 2 辺 → **23 F16-同型類** (10 合流群 + 13 単独)。
  3 重 {67176,67194,67195}; 2 重 {69968,69969}; 他は F4 からの合流群。
- **残る候補は A = {66880,66881} ~ {66882,66891} の 1 対のみ** (未決)。
  → **22 ≤ N ≤ 23** (N=22 ⟺ A 同型 ⟺ 2 点完全; N=23 ⟺ A 非同型)。
  A の 4 軌道は 3 点交差ヒスト・local/型別 local プロファイル・直線配置まで一致。
- 新規: `f16_isom_search.py`, `f16_isom_summary.py`; 出力
  `output/f16_isom_local8_67176_67194.json`, `output/f16_isom_local6_69968_69969.json`,
  `output/f16_isomorphism_classes.json`, `output/verify_f16_iso.json`。
  subagent verifyf16iso: 45 チェック全通過 (2 同型・local 型・F4 遷移・23 類・open 対)。
  新ゲート `F16ISO/*` 4 + `VERIFYF16ISO/*` 2 = 6 → **477 ゲート / 262 テスト**。
  K2956 更新、K2957 追加。
- 残る問い: A の F16-同型性 (N=22 or 23)、F16 Aut、F32 以降、twist。
- 残る問い: 36 類の幾何的分類 (名前・線配置); q=3 の同型類; 文献値照合;
  特異 106 軌道の分類; Aut=720 の群の同定 (aut_structures 参照)。

---

## 追記 (2026-12-22, 新ゴール round 9): F2 → F32 底変換 (K2958)

ラウンドの記録: `research/log/2026-12-22-cubic-f32-base-change.md`。

- F32-Frobenius = g⁵ (`power[5]`)。36 類は **17 F32-Frobenius 類** に分かれる
  (C1:2, C6:1, C7:3, C8:2, C11:1, C12:1, C13:4, C14:2, C16:3, C17:1, C18:2,
  C19:1, C20:6, C21:1, C22:2, C23:2, C24:2)。→ 17 が F32-同型類の下界。
- #X(F32) を PG(3,32) 33825 点の直接評価で全 36 行計算: 961〜1249 点
  (`1025+32t5` と一致)。#F32 直線 = c1+5c5 (公式): 0(12),1(11),3(5),5(2),9(1),
  15(3),27(2)。27 直線は 69936, 73248 のみ (g⁵=1 split; F32 同型の候補、未検定)。
  66880(C16) と 73250,70162(C25) が同じ F32 類 C16 に入る。
- F32 は F4・F8・F16 を含まない (部分体は F2 のみ) → 独立な関係。
- 候補 A (F16) は 4 点・5 点接平面交差ヒストのランダムサンプル比較でも分離できず
  → **未決のまま** (N=22 or 23)。
- 新規: `f32_base_change_geometry.py`; 出力 `output/f32_base_change_geometry.json`。
  subagent verifyf32: 46 チェック全通過 (36 行・17 類・全 36 行の F32 直線を直接列挙)。
  新ゲート `F32BASE/*` 2 + `VERIFYF32/*` 2 = 4 → **481 ゲート / 264 テスト**。
  出力 `output/verify_f32_geometry.json`。K2958 追加。
- 残る問い: F16 候補 A、F32 同型類の数 (17 以上)・プロファイル、F64 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 10): F32 接平面プロファイル 35 値 (K2959)

ラウンドの記録: `research/log/2026-12-22-cubic-f32-tangent-profiles.md`。

- F32 の接平面プロファイル・2 点不変量を計算 (`f32_tangent_profiles.py`, 48 s):
  **35 値** (34 単独 + 唯一の衝突 {66880,70162})。2 点不変量も同じ 35 値で細分せず。
  F32-Eckardt 分布 {0:27,1:4,2:1,4:1,5:1,15:2}。
  → **35 ≤ #F32-同型類 ≤ 36**; 未決は {66880(C16), 70162(C25)} の 1 対のみ
  (共に F32-Frobenius 類 C16; 73250 は別 profile)。
  {66880,70162} は perm/diag/transvection/perm·diag の simple family では同型なし。
- 分離力: q=2:36, q=4:24, q=8:30, q=16:21, q=32:35。
- 新規: `f32_tangent_profiles.py`; 出力 `output/f32_tangent_profiles.json` (+log),
  `output/verify_f32_profiles.json`。新ゲート `F32PROF/*` 2 → **483 ゲート / 266 テスト**。
  K2959 追加。
- 残る問い: {66880,70162} の F32-同型性、F16 の候補 A (未決)、F64 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 11): F2 → F64 底変換 (K2960)

ラウンドの記録: `research/log/2026-12-22-cubic-f64-base-change.md`。

- F64 = F_{2^6} = F4 と F8 の合成体。F64-Frobenius = g⁶ → **6 F64-Frobenius 類**
  (C1:15, C2:5, C3:4, C4:6, C11:2, C15:4); C1 の 15 軌道が 27 F64 直線 (split)。
- #X(F64)=4097+64t6 を 266305 点の直接評価で全 36 行検証 (3969〜4545;
  hist {3969:2,4033:4,4225:4,4289:11,4545:15})。#F64 直線 = c1+2c2+3c3+6c6
  (hist {0:2,2:4,3:10,7:5,27:15})。
- **F4∪F8 同型の推移閉包 = 21 成分** (各成分は 1 つの F64-Frobenius 類の中)
  → **6 ≤ #F64-同型類 ≤ 21**。
- 新規: `f64_base_change_geometry.py`; 出力 `output/f64_base_change_geometry.json`。
  subagent verifyf64: 67 チェック全通過 (36 行再計算・6 類・closure 21・bounds)。
  新ゲート `F64BASE/*` 3 + `VERIFYF64/*` 2 = 5 → **490 ゲート / 268 テスト**。K2960 追加。
- 残る問い: F64 同型類の正確な数、F16 候補 A、F32 候補 {66880,70162}、F64 プロファイル、
  Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 12): F32 同型類 35 ちょうど (K2961)

ラウンドの記録: `research/log/2026-12-22-cubic-f32-isomorphism-classes.md`。

- K2959 の唯一の F32 衝突 {66880,70162} を **structured search** で合流:
  {66880,70162} の F32 幾何は 1185 点・15 直線・15 Eckardt (doily GQ(2,2);
  各直線 3 Eckardt・6 交差)。基底 = 直線上の 2 Eckardt + skew 直線上の 2 Eckardt;
  c1/c0・c3/c2 は第 3 Eckardt 点の座標 t'/t で確定; c2∈F32* の 31 通り。
  90×48×31=133,920 候補中 **137 番目**で発見 (2.0 s): λ=19, c2=13,
  M=[[31,16,12,17],[19,29,28,31],[29,15,30,16],[13,28,19,18]]。
  検証: F(T,Mp)=19·F(S,p) 全 33825 点 (bad 0)・可逆・X(F32) 上の全単射。
- → **#F32-同型類 = 35 ちょうど** (1 合流対 {66880,70162} + 34 単独)。
  **F32 接平面プロファイル (35 値) はこの 36 類で完全不変量** (2 点不変量も同様)。
- F32-Frobenius 類 C16 [66880,73250,70162] → {66880,70162} と {73250} の 2 類。
- F32 は F16 を含まないので独立: F32-同型の {66880,70162} は F16 では別類。
- 新規: `f32_pair_isom_search.py`, `f32_isom_summary.py`; 出力
  `output/f32_isom_search_66880_70162.json`, `output/f32_isomorphism_classes.json`,
  `output/verify_f32_iso.json`。新ゲート `F32ISO/*` 2 → **492 ゲート / 270 テスト**。
  K2961 追加、K2959 更新。
- 残る問い: F16 候補 A (22≤N≤23)、F64 (6≤N≤21)、F128 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 13): F16 同型類 22 ちょうど (K2962)

ラウンドの記録: `research/log/2026-12-22-cubic-f16-isomorphism-classes-22.md`。

- K2957 の最後の候補 A (F4 類 {66880,66881} ~ {66882,66891}) を structured search で合流:
  F16 幾何 = GQ(4,2) (27 直線, 45 Eckardt, 各直線 5 Eckardt, 10 交差)。
  基底 = 直線上の 2 Eckardt + skew 直線上の 2 Eckardt; c1/c0・c3/c2 は残り 3 Eckardt の
  座標集合から; c2 は T_{P0} 内 Eckardt 点 R の像が T_{Q0} に入る線形条件。
  **候補 9** で発見 (1.2 s): λ=10, c2=9, r1=3, r2=3, Q=[30,417,2721,273],
  M=[[12,4,10,3],[0,0,3,14],[13,13,5,8],[0,0,8,8]]。
  検証: F(T,Mp)=10·F(S,p) 全 4369 点 (bad 0)・可逆・全単射・27 直線・45 Eckardt 保存。
- → **#F16-同型類 = 22 ちょうど** (9 合流群 + 13 単独)。
  **F16 2 点不変量 (22 値) が完全**; **F16 接平面プロファイル (21 値) は不完全**
  (唯一の衝突類 [73248], [73250])。
- 新規: `f16_pair_isom_search.py`, `f16_isom_resolution.py`; 出力
  `output/f16_isom_search_66880_66882.json`, `output/f16_isomorphism_classes_final.json`,
  `output/verify_f16_final.json`。新ゲート `F16FINAL/*` 3 + `VERIFYF16FINAL/*` 2 = 5 → **499 ゲート / 272 テスト**。
  subagent verifyf16final: 62 チェック中 61 合格 (1 件は c2 一意性の記述への指摘 → K2962 修正済み)。
  K2962 追加、K2957 更新。
- 残る問い: F64 は 6〜21、F128 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 14): F64 接平面プロファイル 19 値 → 19≤N_F64≤21 (K2963)

ラウンドの記録: `research/log/2026-12-22-cubic-f64-tangent-profiles.md`。

- F64 接平面プロファイルを **C++ エンジン** (266305 点直接評価・packed 24-bit 4 点ペア法の
  F64 直線列挙・gradient 接平面マスク) で計算: **19 値** (size hist {1:12,2:3,3:1,4:1,5:1,6:1})。
- 衝突群 7。profile は F4/F8 closure 21 成分で定数 → closure の 2 組を合流させる候補:
  **G1** = {68121,68125,68169,68173} (4545 点・27 直線・1 Eckardt),
  **G2** = {73248,73250} (4225 点・2 直線・0 Eckardt)。
  → **19 ≤ #F64-同型類 ≤ 21** (下界 profile 19 値、上界 closure 21 成分)。
- F64-Eckardt (3,193) 分布 {0:10,1:12,3:3,13:6,45:5}。
- simple family (perm/transvection/diag) では G1・G2 の同型なし (固定 8 点サンプルの
  perm 偽陽性に注意; 全 266305 点で bad 4401)。
- 新規: `f64_profile_engine.cpp`, `f64_tangent_profiles.py`; 出力
  `output/f64_tangent_profiles.json` (+log), `output/verify_f64_profiles.json`。
  subagent verifyf64prof: 50 チェック全通過 (独自 GF(64) エンジンで 19 値・衝突群・Eckardt 分布)。
  新ゲート `F64PROF/*` 2 + `VERIFYF64PROF/*` 2 = 4 → **503 ゲート / 274 テスト**。K2963 追加。
- 残る問い: G1・G2 の F64-同型性 (N=19,20,21)、F64 2 点不変量、F128 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 15): F2 → F128 底変換 (K2964)

ラウンドの記録: `research/log/2026-12-22-cubic-f128-base-change.md`。

- F128 = F_{2^7} (部分体は F2 のみ)。F128-Frobenius = g⁷。
  #X(F128)=16385+128·t7 を PG(3,128) 2113665 点の**直接評価** (C++ エンジン) で
  全 36 行計算 (16129〜17025; t7∈{−2..5})。
  g⁷ のクラスは (t7, cycle type) で同定 (7 はどの元の位数も割らない →
  cycle type 保存); order≤6 の 20 行は power map と 20/20 一致。
- **F128-Frobenius 類 18 類**; 全クラスで class_f2→class_f128 は同一ラベル
  (g⁷ は g と同クラス) → F128 類 = F2 類 (18)。
- #F128 直線 = c1+7c7: {0:14,1:11,2:2,3:5,5:2,9:1,15:1}; **27 直線の軌道なし**。
- → **18 ≤ #F128-同型類** (下界のみ)。
- 新規: `f128_point_engine.cpp`, `f128_base_change_geometry.py`; 出力
  `output/f128_base_change_geometry.json` (+log), `output/verify_f128_geometry.json`。
  subagent verifyf128: all_checks_pass true (別 GF(128) モデル・W(E6) 群計算で g⁷ を直接確認)。
  新ゲート `F128BASE/*` 2 + `VERIFYF128/*` 2 = 4 → **507 ゲート / 276 テスト**。K2964 追加。
- 残る問い: F64 の G1・G2 (19≤N≤21)、F128 同型類数・profile、F256 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 16): F64 同型類 21 ちょうど (K2965)

ラウンドの記録: `research/log/2026-12-22-cubic-f64-isomorphism-classes-21.md`。

- K2963 の候補 G1={68121,68125}∪{68169,68173} と G2={73248,73250} を
  **F64 2 点接平面不変量** (と local profile) が分離 (6 候補代表を C++ で計算, 116 s)。
  → 追加合流なし → **#F64-同型類 = 21 ちょうど** (closure 21 成分 = F64-同型関係)。
- F64 接平面プロファイル (19 値) は不完全; 2 点不変量が候補を分離。
- 新規: `f64_two_point_engine.cpp`, `f64_two_point_candidates.py`; 出力
  `output/f64_two_point_candidates.json` (+log), `output/verify_f64_two_point.json`。
  subagent verifyf64two: 96 チェック全通過 (別 GF(64) モデルで 6 候補の 2pt 再現)。
  新ゲート `F64TWOPT/*` 2 + `VERIFYF64TWO/*` 2 = 4 → **511 ゲート / 278 テスト**。
  K2965 追加、K2963 更新。
- 残る問い: F128 同型類数・profile、F256 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 17): F2 → F256 底変換 (K2966)

ラウンドの記録: `research/log/2026-12-22-cubic-f256-base-change.md`。

- F256 = F_{2^8} (F4・F16 を含む; F8・F32・F64 は含まない)。F256-Frobenius = g⁸=(g⁴)²,
  クラスは power[2]∘power[4]。t8=trace → #X(F256)=65537+256·t8 を
  PG(3,256) 16843009 点の直接評価 (C++ エンジン, 22 s) で全 36 行検証
  (65025〜67329; t8∈{−2,1,2,4,7})。
- **F256-Frobenius 類 6 類** (C1:11, C6:9, C9:4, C11:6, C14:2, C15:4)。
  #F256 直線 = c1+2c2+4c4+8c8: {0:12,2:4,9:9,27:11}; 27 直線は C1 の 11 軌道。
- F16⊂F256 → F16-同型 closure (22) が上界 → **6 ≤ N_F256 ≤ 22**。
- 新規: `f256_point_engine.cpp`, `f256_base_change_geometry.py`; 出力
  `output/f256_base_change_geometry.json` (+log), `output/verify_f256_geometry.json`。
  subagent verifyf256: 92 チェック全通過 (別 GF(256) モデル + 独自 C++ で 16843009 点再計算)。
  新ゲート `F256BASE/*` 2 + `VERIFYF256/*` 2 = 4 → **515 ゲート / 280 テスト**。K2966 追加。
- 残る問い: F256 同型類数・profile、F512 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 18): F2 → F512 底変換 (K2967)

ラウンドの記録: `research/log/2026-12-22-cubic-f512-base-change.md`。

- F512 = F_{2^9} (F8 を含む; F4/F16/F32/F64/F128/F256 は含まない)。
  F512-Frobenius = g⁹=(g³)³, cls9=power[3]∘power[3]; t9=trace.
  #X(F512)=262145+512·t9 (261633〜265729); #F512 直線=c1+3c3+9c9
  {0:2,1:9,2:2,3:11,5:2,7:2,15:4,27:4}; 27 直線は C1 の 4 軌道
  [66912,67195,70193,72226]。**公式のみ** (134M 点の直接評価は未実施)。
- **F512-Frobenius 類 11 類**; F8⊂F512 → F8-同型 closure (30) が上界
  → **11 ≤ N_F512 ≤ 30**。
- 新規: `f512_base_change_geometry.py`; 出力 `output/f512_base_change_geometry.json` (+log),
  `output/verify_f512_geometry.json`。新ゲート `F512BASE/*` 2 → **517 ゲート / 282 テスト**。
  K2967 追加。
- 残る問い: F512 同型類数・profile、F1024 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 19): F16 自己同型 |Aut_F16(66880)| = 25920 (K2968)

ラウンドの記録: `research/log/2026-12-22-cubic-f16-aut-25920.md`。

- F16 同型類 [66880,66881,66882,66891] (Fermat 66881 を含む 27 直線・45 Eckardt の
  クラス) の自己同型群を、構造化 frame の**全列挙** (4,665,600 候補) で計算:
  **|Aut_F16(66880)| = 25920** (相異なる 25920, すべて λ=1, 恒等含む)。
  25920 = |PSU4(2)| = Fermat の幾何自己同型群の位数 → 幾何自己同型は全て F16 上。
  |Aut_F2(66880)|=720 → 36 倍。
- 方法: f16_pair_isom_search と同じ基底/比/c2 を全列挙 (早期打ち切りなし)、sample 12 点 →
  多項式恒等式の係数変換で厳密検証。156 s。
- 新規: `f16_aut_count.py`; 出力 `output/f16_aut_count_66880.json` (全 25920 ヒット),
  `output/f16_aut_count_66880.log`, `output/verify_f16_aut_count.json`。
  subagent verifyf16aut: AGREES (候補数 4,665,600 再集計・25920 ヒット全数検証・別基底部分再実行 453=453)。
  新ゲート `F16AUT/*` 2 + `VERIFYF16AUT/*` 2 = 4 → **523 ゲート / 284 テスト**。K2968 追加。
- 残る問い: 他の F16 類 (67920 は Eckardt 5 点で同法不可)・F32/F64 の Aut、twist、
  F128 同型類数、F1024 以降。


---

## 追記 (2026-12-22, 新ゴール round 20): F32 自己同型 |Aut_F32(66880)| = 720 (K2969)

ラウンドの記録: `research/log/2026-12-22-cubic-f32-aut-720.md`。

- F32 同型類 {66880,70162} (15 直線・15 Eckardt の doily) の自己同型を
  構造化全列挙 (4320 Q × 31 c2 = 133,920 候補) で計算: **|Aut_F32(66880)| = 720**
  (相異なる 720, すべて λ=1, 恒等含む)。|Aut_F2(66880)|=720 と同じ →
  **F32 は自己同型を増やさない** (F16 の 25920 と対照; F32 は F4 を含まない)。
- 新規: `f32_aut_count.py`; 出力 `output/f32_aut_count_66880.json` (+log),
  `output/verify_f32_aut_count.json`。新ゲート `F32AUT/*` 2 →
  **525 ゲート / 286 テスト**。K2969 追加。
- 残る問い: Aut_F64 (F4 を含む → 25920 と予想)、twist/descent、F128 同型類数。


---

## 追記 (2026-12-22, 新ゴール round 21): F2 → F1024 底変換 (K2970)

ラウンドの記録: `research/log/2026-12-22-cubic-f1024-base-change.md`。

- F1024 = F_{2^10} (F4・F32 を含む; F8/F16/F64/F128/F256/F512 は含まない)。
  F1024-Frobenius = g¹⁰=(g⁵)², cls10=power[2]∘power[5]; t10=trace.
  #X(F1024)=1048577+1024·t10 (1046529〜1055745); #F1024 直線=c1+2c2+5c5+10c10
  {0:12,1:2,3:6,7:3,9:7,27:6}; 27 直線=[66880,66881,69936,70162,73248,73250]。
- **F1024-Frobenius 類 9 類**; F4∪F32 同型 closure = 24 成分 → **9 ≤ N_F1024 ≤ 24**。
- 新規: `f1024_base_change_geometry.py`; 出力 `output/f1024_base_change_geometry.json` (+log),
  `output/verify_f1024_geometry.json`。新ゲート `F1024BASE/*` 2 → **529 ゲート / 288 テスト**。
  K2970 追加。
- 残る問い: F1024 同型類数・profile、F2048 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 22): F64 自己同型 |Aut_F64(66880)| = 25920 (K2971)

ラウンドの記録: `research/log/2026-12-22-cubic-f64-aut-25920.md`。

- F64 クラス [66880,66881,67144,67145,69968] (4545 点・27 直線・45 Eckardt) の
  自己同型を F64 構造化全列挙 (19,595,520 候補, 548 s) で計算:
  **|Aut_F64(66880)| = 25920** (= |Aut_F16(66880)|, λ=1, 相異なる)。
  F4 ⊂ F16, F64 → 幾何自己同型群 25920 が両方で定義; F32=720 と対照。
- 新規: `f64_geom_dump.cpp`, `f64_aut_count.py`; 出力
  `output/f64_aut_count_66880.json` (+log), `output/verify_f64_aut_count.json`。
  subagent verifyf64aut: AGREES (全ヒット F4 由来; F16 ヒットと F4 同型で完全一致)。
  新ゲート `F64AUT/*` 2 + `VERIFYF64AUT/*` 2 = 4 → **535 ゲート / 290 テスト**。K2971 追加。
- 残る問い: 他の F64 類の Aut、F1024 Aut、twist、F2048 以降。


---

## 追記 (2026-12-22, 新ゴール round 23): F2 → F2048 底変換 (K2972)

ラウンドの記録: `research/log/2026-12-22-cubic-f2048-base-change.md`。

- F2048 = F_{2^11} (部分体は F2 のみ)。F2048-Frobenius = g¹¹; g¹¹ のクラスは
  class_power_map に無いので W(E6) 51840 元の群計算で直接同定。
  11 はどの元の位数も割らない → cycle type 保存・11-サイクルなし → 直線 = c1。
- **18 F2048-Frobenius 類** — **F128 の 18 類と同じ分割** (g¹¹ のクラス = g⁷ のクラス)。
  #X(F2048)=4194305+2048·t11 (4190209〜4204545); 直線ヒスト {0:14,1:11,2:2,3:5,5:2,9:1,15:1};
  27 直線の軌道なし → **18 ≤ N_F2048 ≤ 36** (上界は自明)。
- 新規: `f2048_base_change_geometry.py`; 出力 `output/f2048_base_change_geometry.json` (+log),
  `output/verify_f2048_geometry.json`。新ゲート `F2048BASE/*` 2 → **537 ゲート / 292 テスト**。
  K2972 追加。
- 残る問い: F2048 同型類数、F4096 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 24): F2 → F4096 底変換 (K2973)

ラウンドの記録: `research/log/2026-12-22-cubic-f4096-base-change.md`。

- F4096 = F_{2^12} (F4・F8・F16・F64 を含む; F32/F128/F256/F512/F1024/F2048 は含まない)。
  F4096-Frobenius = g¹²=(g⁶)², cls12=power[2]∘power[6]; t12=trace.
  #X(F4096)=16777217+4096·t12 (16769025〜16805889); #F4096 直線
  = c1+2c2+3c3+4c4+6c6+12c12 {0:2,2:4,3:6,27:24}; 27 直線 24 軌道。
- **F4096-Frobenius 類 4 類** (C1:24, C3:6, C11:2, C15:4);
  F16∪F64 同型 closure 19 成分 → **4 ≤ N_F4096 ≤ 19**。
- 新規: `f4096_base_change_geometry.py`; 出力 `output/f4096_base_change_geometry.json` (+log),
  `output/verify_f4096_geometry.json`。新ゲート `F4096BASE/*` 2 → **541 ゲート / 294 テスト**。
  K2973 追加。
- 残る問い: F4096 同型類数・profile、F8192 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 25): F2 → F8192 と F16384 の底変換 (K2974)

ラウンドの記録: `research/log/2026-12-22-cubic-f8192-f16384-base-change.md`。

- **F8192** = F_{2^13} (部分体 F2 のみ): g¹³ ≡ g (全 25 類) → **18 Frob 類 = F128 と同じ分割**;
  #X=67108865+8192·t13; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F16384** = F_{2^14} (F4・F128 を含む): g¹⁴≡g² (g⁷≡g より) → **10 Frob 類**;
  #X=268435457+16384·t14; 直線 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; 27 直線 [66880,66881];
  F4 closure 25 → **10 ≤ N_F16384 ≤ 25**。
- 新規: `f8192_f16384_census.py`; 出力 `output/f8192_base_change_geometry.json`,
  `output/f16384_base_change_geometry.json` (+log), `output/verify_f8192_f16384_geometry.json`。
  subagent verifyf8192: 69 チェック全通過 (W(E6) g¹³・g¹⁴, partition, closure, small-q)。
  新ゲート 4 個 + VERIFYF8192 2 = 6 → **549 ゲート / 298 テスト**。K2974 追加。
- 残る問い: bounds 改善、F32768 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 26): F2 → F32768 と F65536 の底変換 (K2975)

ラウンドの記録: `research/log/2026-12-22-cubic-f32768-f65536-base-change.md`。

- **F32768** = F_{2^15} (F8・F32 を含む): g¹⁵ (15 mod ord; d=8 は g⁷≡g) → **10 Frob 類**;
  #X=1073741825+32768·t15; 直線 {0:2,1:9,3:11,5:2,7:2,15:6,27:4}; 27 直線
  [66912,67195,69936,73248]; F8∪F32 closure 29 → **10 ≤ N ≤ 29**。
- **F65536** = F_{2^16} (F4・F16・F256 を含む): g¹⁶=(g⁸)² → **6 Frob 類 = F256 と同じ分割**;
  #X=4294967297+65536·t16; 直線 {0:12,2:4,9:9,27:11}; 27 直線 11 軌道; F16 closure 22
  → **6 ≤ N_F65536 ≤ 22**。
- 新規: `f32768_f65536_census.py`; 出力 `output/f32768_base_change_geometry.json`,
  `output/f65536_base_change_geometry.json` (+log), `output/verify_f32768_f65536_geometry.json`。
  subagent verifyf32768: 86 チェック全通過 (W(E6) literal g¹⁵・g¹⁶, closure, F256 一致)。
  新ゲート 4 個 + VERIFYF32768 2 = 6 → **555 ゲート / 302 テスト**。K2975 追加。
- 残る問い: bounds 改善、F131072 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 27): F2 → F131072 と F262144 の底変換 (K2976)

ラウンドの記録: `research/log/2026-12-22-cubic-f131072-f262144-base-change.md`。

- **F131072** = F_{2^17} (部分体 F2 のみ): g¹⁷ (17 mod ord; k=7→g⁷≡g, k=8→class(g⁸))
  → **18 Frob 類 = F128 と同じ分割**; #X=17179869185+131072·t17; 直線 = c1;
  27 直線なし → **18 ≤ N ≤ 36**。
- **F262144** = F_{2^18} (F4・F8・F64・F512 を含む): g¹⁸=(g⁹)² → **5 Frob 類**
  (C1:17, C2:5, C3:4, C4:6, C15:4); #X=68719476737+262144·t18;
  直線 {2:4,3:10,7:5,27:17}; 27 直線 17 軌道; F8∪F64 closure 21
  → **5 ≤ N ≤ 21**。
- 新規: `f131072_f262144_census.py`; 出力 `output/f131072_base_change_geometry.json`,
  `output/f262144_base_change_geometry.json` (+log), `output/verify_f131072_f262144_geometry.json`。
  subagent verifyf131072: 88 チェック全通過 (W(E6) literal g¹⁷・g¹⁸, closure, F128 一致)。
  新ゲート 4 個 + VERIFYF131072 2 = 6 → **561 ゲート / 306 テスト**。K2976 追加。
- 残る問い: bounds 改善、F524288 以降、Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 28): 底変換タワー総覧 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-tower-summary.md`。

- `tower_summary.py` で 18 体 (q=2..262144) の表を `output/tower_summary.json` に集約。
  #Frob 類 (18,10,12,7,17,6,18,6,11,9,18,4,18,10,10,6,18,5; q=2 は 18; 非単調) と
  #同型類 (q≤64 完全: 36,25,30,22,35,21; q≥128 は [下界,上界]) を分けて記載。
- **同一 Frobenius 分割の組**: {F2,F128,F2048,F8192,F131072}, {F4,F16384}, {F256,F65536}。
- 新ゲート `TOWER/*` 3 → **564 ゲート / 308 テスト**。K2977 追加。
- 残る問い: bounds 改善、F524288 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 29): F2 → F524288 と F1048576 (K2978); タワー 20 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f524288-f1048576-base-change.md`。

- **F524288** = F_{2^19} (部分体 F2 のみ): g¹⁹ (19 mod ord; k=7→g⁷≡g, k=9→cls9) →
  **18 Frob 類 = F128 と同じ分割** (g¹⁹≡g 全 25 類); #X=274877906945+524288·t19;
  直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。same_partition_groups に F524288 が加わった。
- **F1048576** = F_{2^20} (F4・F16・F32・F1024 を含む): g²⁰=(g¹⁰)² → **6 Frob 類**
  (C1:9, C3:6, C6:9, C9:4, C11:6, C14:2); #X=1099511627777+1048576·t20;
  直線 {0:12,3:6,9:9,27:9}; 27 直線 9 軌道; F1024∪F16 closure 21 → **6 ≤ N ≤ 21**。
- 新規: `f524288_f1048576_census.py`; 出力 `output/f524288_base_change_geometry.json`,
  `output/f1048576_base_change_geometry.json` (+log), `output/verify_f524288_f1048576_geometry.json`。
  `tower_summary.py` / `output/tower_summary.json` を 20 体に拡張。K2977 表更新, K2978 追加。
  subagent verifyf524288: 108 チェック全通過 (W(E6) g¹⁹・g²⁰, closure, 20 体タワー)。
  新ゲート 4 個 + VERIFYF524288 2 = 6 → **572 ゲート / 312 テスト**。
- 残る問い: bounds 改善、F2097152 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 30): F2 → F2097152 と F4194304 (K2979); タワー 22 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f2097152-f4194304-base-change.md`。

- **F2097152** = F_{2^21} (F8・F128 を含む): g²¹ (21 mod ord; k=9→cls9) → **12 Frob 類 = F8 と同じ分割**;
  #X=4398046511105+2097152·t21; 直線 {0:4,1:9,2:2,3:11,5:2,7:2,15:4,27:2}; 27 直線 [66912,67195];
  F8 closure 30 → **12 ≤ N ≤ 30**。
- **F4194304** = F_{2^22} (F4・F2048 を含む): g²²=(g¹¹)²≡g² → **10 Frob 類 = F4/F16384 と同じ分割**;
  #X=17592186044417+4194304·t22; 直線 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; 27 直線 [66880,66881];
  F4 closure 25 → **10 ≤ N ≤ 25**。
- 新 groups: **{F8,F2097152}**, **{F4,F16384,F4194304}**。
- 新規: `f2097152_f4194304_census.py`; 出力 `output/f2097152_base_change_geometry.json`,
  `output/f4194304_base_change_geometry.json` (+log), `output/verify_f2097152_f4194304_geometry.json`。
  subagent verifyf2097152: 122 チェック全通過 (W(E6) g²¹・g²², closure, 22 体タワー)。
  新ゲート 4 個 + VERIFYF2097152 2 = 6 → **578 ゲート / 316 テスト**。K2979 追加。
- 残る問い: bounds 改善、F8388608 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 31): F2 → F8388608 と F16777216 (K2980); タワー 24 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f8388608-f16777216-base-change.md`。

- **F8388608** = F_{2^23} (部分体 F2 のみ): g²³ (23 mod ord; k=7,11→g) → **18 Frob 類 = F128 と同じ分割**
  (g²³≡g 全 25 類恒等); #X=70368744177665+8388608·t23; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
  F128 グループに追加: {F2,F128,F2048,F8192,F131072,F524288,F8388608}。
- **F16777216** = F_{2^24} (F4・F8・F16・F64・F256・F4096 を含む): g²⁴ → **3 Frob 類**
  (C1:30, C11:2, C15:4); #X=281474976710657+16777216·t24; 直線 {0:2,2:4,27:30};
  27 直線 30 軌道; F4096 closure 19 → **3 ≤ N ≤ 19**。
- 新規: `f8388608_f16777216_census.py`; 出力 `output/f8388608_base_change_geometry.json`,
  `output/f16777216_base_change_geometry.json` (+log), `output/verify_f8388608_f16777216_geometry.json`。
  subagent verifyf8388608: 108 チェック全通過 (W(E6) g²³・g²⁴, closure, 24 体タワー)。
  新ゲート 4 個 + VERIFYF8388608 2 = 6 → **584 ゲート / 320 テスト**。K2980 追加。
- 残る問い: bounds 改善、F33554432 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 32): F2 → F33554432 と F67108864 (K2981); タワー 26 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f33554432-f67108864-base-change.md`。

- **F33554432** = F_{2^25} (F32 を含む): g²⁵ (25 mod ord; k=7→g⁷≡g) → **17 Frob 類 = F32 と同じ分割**
  (新 group {F32,F33554432}); #X=1125899906842625+33554432·t25;
  直線 {0:12,1:11,3:5,5:2,9:1,15:3,27:2}; 27 直線 [69936,73248];
  F32 closure 35 → **17 ≤ N ≤ 35**。
- **F67108864** = F_{2^26} (F4・F8192 を含む): g²⁶=(g¹³)²≡g² → **10 Frob 類 = F4/F16384 と同じ分割**
  (group に F67108864 追加); #X=4503599627370497+67108864·t26;
  直線 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; 27 直線 [66880,66881]; F4 closure 25 → **10 ≤ N ≤ 25**。
- 新規: `f33554432_f67108864_census.py`; 出力 `output/f33554432_base_change_geometry.json`,
  `output/f67108864_base_change_geometry.json` (+log), `output/verify_f33554432_f67108864_geometry.json`。
  subagent verifyf33554432: 103 チェック全通過 (W(E6) g²⁵・g²⁶, closure, 26 体タワー)。
  新ゲート 4 個 + VERIFYF33554432 2 = 6 → **590 ゲート / 324 テスト**。K2981 追加。
- 残る問い: bounds 改善、F134217728 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 33): F2 → F134217728 と F268435456 (K2982); タワー 28 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f134217728-f268435456-base-change.md`。

- **F134217728** = F_{2^27} (F8・F512 を含む): g²⁷ (27 mod ord; k=7→g⁷≡g) →
  **11 Frob 類 = F512 と同じ分割** (新 group {F512,F134217728});
  #X=18014398509481985+134217728·t27; 直線 {0:2,1:9,2:2,3:11,5:2,7:2,15:4,27:4};
  27 直線 [66912,67195,70193,72226]; F8 closure 30 → **11 ≤ N ≤ 30**。
- **F268435456** = F_{2^28} (F4・F16・F128・F16384 を含む): g²⁸=(g¹⁴)²≡g⁴ →
  **7 Frob 類 = F16 と同じ分割** (group {F16,F268435456});
  #X=72057594037927937+268435456·t28; 直線 {0:12,2:4,3:6,9:9,27:5};
  27 直線 [66880,66881,66882,66891,67920]; F16∪F16384 closure 22 → **7 ≤ N ≤ 22**。
- 新規: `f134217728_f268435456_census.py`; 出力 `output/f134217728_base_change_geometry.json`,
  `output/f268435456_base_change_geometry.json` (+log), `output/verify_f134217728_f268435456_geometry.json`。
  subagent verifyf134217728: 101 チェック全通過 (W(E6) g²⁷・g²⁸, closure, 28 体タワー)。
  新ゲート 4 個 + VERIFYF134217728 2 = 6 → **596 ゲート / 328 テスト**。K2982 追加。
- 残る問い: bounds 改善、F536870912 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 34): F2 → F536870912 と F1073741824 (K2983); タワー 30 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f536870912-f1073741824-base-change.md`。

- **F536870912** = F_{2^29} (部分体 F2 のみ): g²⁹ (29 mod ord; k=9→cls9) →
  **18 Frob 類 = F128 と同じ分割** (g²⁹≡g⁷; F128 グループに追加);
  #X=288230376151711745+536870912·t29; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F1073741824** = F_{2^30} (F4・F8・F32・F64・F1024 を含む): g³⁰ → **5 Frob 類**
  (C1:19, C2:5, C3:4, C4:6, C11:2); #X=1152921504606846977+1073741824·t30;
  直線 {0:2,3:10,7:5,27:19}; 27 直線 19 軌道; F8/F32/F1024/F64 closure 20
  → **5 ≤ N ≤ 20**。
- 新規: `f536870912_f1073741824_census.py`; 出力 `output/f536870912_base_change_geometry.json`,
  `output/f1073741824_base_change_geometry.json` (+log), `output/verify_f536870912_f1073741824_geometry.json`。
  subagent verifyf536870912: 78 チェック全通過 (W(E6) g²⁹・g³⁰, closure, 30 体タワー)。
  新ゲート 4 個 + VERIFYF536870912 2 = 6 → **602 ゲート / 332 テスト**。K2983 追加。
- 残る問い: bounds 改善、F2147483648 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 35): F2 → F2147483648 と F4294967296 (K2984); タワー 32 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f2147483648-f4294967296-base-change.md`。

- **F2147483648** = F_{2^31} (部分体 F2 のみ): g³¹ (31 mod ord; k=7→g⁷≡g) →
  **18 Frob 類 = F128 と同じ分割** (F128 グループに追加);
  #X=4611686018427387905+2147483648·t31; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F4294967296** = F_{2^32} (F4・F16・F256・F65536 を含む): g³²=(g¹⁶)² →
  **6 Frob 類 = F256/F65536 と同じ分割** (group {F256,F65536,4294967296});
  #X=18446744073709551617+4294967296·t32; 直線 {0:12,2:4,9:9,27:11};
  27 直線 11 軌道; F16 closure 22 → **6 ≤ N ≤ 22**。
- 新規: `f2147483648_f4294967296_census.py`; 出力 `output/f2147483648_base_change_geometry.json`,
  `output/f4294967296_base_change_geometry.json` (+log), `output/verify_f2147483648_f4294967296_geometry.json`。
  subagent verifyf2147483648: 101 チェック全通過 (W(E6) g³¹・g³², closure, 32 体タワー)。
  新ゲート 4 個 + VERIFYF2147483648 2 = 6 → **608 ゲート / 336 テスト**。K2984 追加。
- 残る問い: bounds 改善、F8589934592 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 36): F2 → F8589934592 と F17179869184 (K2985); タワー 34 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f8589934592-f17179869184-base-change.md`。

- **F8589934592** = F_{2^33} (F8・F2048 を含む): g³³ (33 mod ord; k=9→cls9) →
  **12 Frob 類 = F2097152 と同じ分割** (group {F8,F2097152,F8589934592});
  #X=73786976294838206465+8589934592·t33; 直線 {0:4,1:9,2:2,3:11,5:2,7:2,15:4,27:2};
  27 直線 [66912,67195]; F8 closure 30 → **12 ≤ N ≤ 30**。
- **F17179869184** = F_{2^34} (F4・F131072 を含む): g³⁴=(g¹⁷)²≡g² → **10 Frob 類 = F4/F16384 と同じ分割**
  (F4 group に追加); #X=295147905179352825857+17179869184·t34;
  直線 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; 27 直線 [66880,66881]; F4 closure 25 → **10 ≤ N ≤ 25**。
- 新規: `f8589934592_f17179869184_census.py`; 出力 `output/f8589934592_base_change_geometry.json`,
  `output/f17179869184_base_change_geometry.json` (+log), `output/verify_f8589934592_f17179869184_geometry.json`。
  subagent verifyf8589934592: 105 チェック全通過 (W(E6) g³³・g³⁴, closure, 34 体タワー)。
  新ゲート 4 個 + VERIFYF8589934592 2 = 6 → **614 ゲート / 340 テスト**。K2985 追加。
- 残る問い: bounds 改善、F34359738368 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 37): F2 → F34359738368 と F68719476736 (K2986); タワー 36 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f34359738368-f68719476736-base-change.md`。

- **F34359738368** = F_{2^35} (F32・F128 を含む): g³⁵ (35 mod ord; k=11→g, k=8→cls8) →
  **17 Frob 類 = F33554432 と同じ分割** (group {F32,F33554432,F34359738368});
  #X=1180591620717411303425+34359738368·t35; 直線 {0:12,1:11,3:5,5:2,9:1,15:3,27:2};
  27 直線 [69936,73248]; F32 closure 35 → **17 ≤ N ≤ 35**。
- **F68719476736** = F_{2^36} (F4・F8・F16・F64・F512・F4096・F262144 を含む): g³⁶=(g¹⁸)² →
  **3 Frob 類** (C1:26, C3:6, C15:4); #X=4722366482869645213697+68719476736·t36;
  直線 {2:4,3:6,27:26}; 27 直線 26 軌道; F4096 closure 19 → **3 ≤ N ≤ 19**。
- 新規: `f34359738368_f68719476736_census.py`; 出力 `output/f34359738368_base_change_geometry.json`,
  `output/f68719476736_base_change_geometry.json` (+log), `output/verify_f34359738368_f68719476736_geometry.json`。
  subagent verifyf34359738368: 103 チェック全通過 (W(E6) g³⁵・g³⁶, closure, 36 体タワー)。
  新ゲート 4 個 + VERIFYF34359738368 2 = 6 → **620 ゲート / 344 テスト**。K2986 追加。
- 残る問い: bounds 改善、F137438953472 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 38): F2 → F137438953472 と F274877906944 (K2987); タワー 38 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f137438953472-f274877906944-base-change.md`。

- **F137438953472** = F_{2^37} (部分体 F2 のみ): g³⁷ (37 mod ord; k=7→g⁷≡g) →
  **18 Frob 類 = F128 と同じ分割** (F128 group に追加);
  #X=18889465931478580854785+137438953472·t37; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F274877906944** = F_{2^38} (F4・F524288 を含む): g³⁸=(g¹⁹)²≡g² → **10 Frob 類 = F4/F16384 と同じ分割**
  (F4 group に追加); #X=75557863725914323419137+274877906944·t38;
  直線 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; 27 直線 [66880,66881]; F4 closure 25 → **10 ≤ N ≤ 25**。
- 新規: `f137438953472_f274877906944_census.py`; 出力 `output/f137438953472_base_change_geometry.json`,
  `output/f274877906944_base_change_geometry.json` (+log), `output/verify_f137438953472_f274877906944_geometry.json`。
  subagent verifyf137438953472: 121 チェック全通過 (W(E6) g³⁷・g³⁸, closure, 38 体タワー)。
  新ゲート 4 個 + VERIFYF137438953472 2 = 6 → **626 ゲート / 348 テスト**。K2987 追加。
- 残る問い: bounds 改善、F549755813888 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 39): F8 自己同型 |Aut_F8(66880)| = 720 (K2988)

ラウンドの記録: `research/log/2026-12-22-cubic-f8-aut-720.md`。

- F8 クラス 66880 の F8 幾何 (105 点・15 直線・15 Eckardt・3/直線 の doily GQ(2,2)) で
  doily 基底の全列挙 (4320 Q × 7 c2 = 30,240 候補) → **|Aut_F8(66880)| = 720**。
- 全ヒットが GL4(F2) の元で **F32 ヒット集合と完全一致**, |Aut_F2|=720 と同じ。
  → Aut_F8 = Aut_F32 = Aut_F2 (S6)。F4 を含む F16/F64 の 25920 と対照。
- 新規: `f8_aut_count.py`; 出力 `output/f8_aut_count_66880.json` (+log),
  `output/verify_f8_aut_count.json`。新ゲート `F8AUT/*` 2 → **628 ゲート / 350 テスト**。
  K2988 追加。
- 残る問い: 他の F8 類・F128 等の Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 40): F2 → F549755813888 と F1099511627776 (K2989); タワー 40 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f549755813888-f1099511627776-base-change.md`。

- **F549755813888** = F_{2^39} (F8・F8192 を含む): g³⁹ (39 mod ord; k=9→cls9, k=7→g) →
  **12 Frob 類 = F2097152 と同じ分割** (group {F8,F2097152,F8589934592,F549755813888});
  #X=302231454903657293676545+549755813888·t39; 直線 {0:4,1:9,2:2,3:11,5:2,7:2,15:4,27:2};
  27 直線 [66912,67195]; F8 closure 30 → **12 ≤ N ≤ 30**。
- **F1099511627776** = F_{2^40} (F4・F16・F32・F256・F1024・F1048576 を含む):
  g⁴⁰=(g²⁰)² → **5 Frob 類** (C1:15, C6:9, C9:4, C11:6, C14:2);
  #X=1208925819614629174706177+1099511627776·t40; 直線 {0:12,9:9,27:15};
  27 直線 15 軌道; closure 21 → **5 ≤ N ≤ 21**。
- 新規: `f549755813888_f1099511627776_census.py`; 出力 `output/f549755813888_base_change_geometry.json`,
  `output/f1099511627776_base_change_geometry.json` (+log), `output/verify_f549755813888_f1099511627776_geometry.json`。
  subagent verifyf549755813888: 140 チェック全通過 (W(E6) g³⁹・g⁴⁰, closure, 40 体タワー)。
  (F65536 を部分体と書いた docstring の誤りを指摘 → 修正, 16∤40)
  新ゲート 4 個 + VERIFYF549755813888 2 = 6 → **636 ゲート / 354 テスト**。K2989 追加。
- 残る問い: bounds 改善、F2199023255552 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 41): F2 → F2199023255552 と F4398046511104 (K2990); タワー 42 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f2199023255552-f4398046511104-base-change.md`。

- **F2199023255552** = F_{2^41} (部分体 F2 のみ): g⁴¹ (41 mod ord) → **18 Frob 類 = F128 と同じ分割**
  (F128 group に追加); #X=q²+1+q·t41; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F4398046511104** = F_{2^42} (F4・F8・F64・F128・F16384・F2097152 を含む): g⁴² →
  **6 Frob 類 = F64 と同じ分割** (新 group {F64,F4398046511104});
  直線 {0:2,2:4,3:10,7:5,27:15}; 27 直線 15 軌道; closure 21 → **6 ≤ N ≤ 21**。
- 新規: `f2199023255552_f4398046511104_census.py`; 出力 `output/f2199023255552_base_change_geometry.json`,
  `output/f4398046511104_base_change_geometry.json` (+log), `output/verify_f2199023255552_f4398046511104_geometry.json`。
  subagent verifyf2199023255552: 128 チェック全通過 (W(E6) g⁴¹・g⁴², closure, 42 体タワー)。
  新ゲート 4 個 + VERIFYF2199023255552 2 = 6 → **642 ゲート / 358 テスト**。K2990 追加。
- 残る問い: bounds 改善、F8796093022208 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 42): F2 → F8796093022208 と F17592186044416 (K2991); タワー 44 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f8796093022208-f17592186044416-base-change.md`。

- **F8796093022208** = F_{2^43} (部分体 F2 のみ): g⁴³ (43 mod ord) → **18 Frob 類 = F128 と同じ分割**
  (F128 group に追加); #X=q²+1+q·t43; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F17592186044416** = F_{2^44} (F4・F16・F2048・F4194304 を含む): g⁴⁴ → **7 Frob 類 = F16 と同じ分割**
  (F16 group に追加); 直線 {0:12,2:4,3:6,9:9,27:5}; 27 直線 [66880,66881,66882,66891,67920];
  F4 closure 25 → **7 ≤ N ≤ 25**。
- 新規: `f8796093022208_f17592186044416_census.py`; 出力 `output/f8796093022208_base_change_geometry.json`,
  `output/f17592186044416_base_change_geometry.json` (+log), `output/verify_f8796093022208_f17592186044416_geometry.json`。
  subagent verifyf8796093022208: 88 チェック全通過 (W(E6) g⁴³・g⁴⁴, closure, 44 体タワー)。
  「F4 (4|44)」表記の誤りを指摘 → 修正 (4|44 は F16, F4 は 2|44)。
  新ゲート 4 個 + VERIFYF8796093022208 2 = 6 → **648 ゲート / 362 テスト**。K2991 追加。
- 残る問い: bounds 改善、F35184372088832 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 43): F2 → F35184372088832 と F70368744177664 (K2992); タワー 46 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f35184372088832-f70368744177664-base-change.md`。

- **F35184372088832** = F_{2^45} (F8・F32・F512・F32768 を含む): g⁴⁵ (45 mod ord) →
  **9 Frob 類** (C1:6, C2:2, C3:4, C4:4, C16:6, C17:3, C18:2, C19:3, C20:6; 新しい分割);
  直線 {1:9,3:11,5:2,7:2,15:6,27:6}; 27 直線 6 軌道; closure 29 → **9 ≤ N ≤ 29**。
- **F70368744177664** = F_{2^46} (F4・F8388608 を含む): g⁴⁶ ≡ g² →
  **10 Frob 類 = F4/F16384 と同じ分割** (F4 group に追加); 27 直線 [66880,66881];
  F4 closure 25 → **10 ≤ N ≤ 25**。
- 新規: `f35184372088832_f70368744177664_census.py`; 出力 `output/f35184372088832_base_change_geometry.json`,
  `output/f70368744177664_base_change_geometry.json` (+log), `output/verify_f35184372088832_f70368744177664_geometry.json`。
  subagent verifyf35184372088832: 64 チェック全通過 (W(E6) g⁴⁵・g⁴⁶, closure, 46 体タワー)。
  F16384 は F2^46 の部分体でない (14∤46) / F45 上界 29 は F512 未計算で非タイトの可能性。
  新ゲート 4 個 + VERIFYF35184372088832 2 = 6 → **654 ゲート / 366 テスト**。K2992 追加。
- 残る問い: F512 closure 未計算で F45 上界 29 は非タイトの可能性; F140737488355328 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 44): F2 → F140737488355328 と F281474976710656 (K2993); タワー 48 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f140737488355328-f281474976710656-base-change.md`。

- **F140737488355328** = F_{2^47} (部分体 F2 のみ): g⁴⁷ (47 mod ord) → **18 Frob 類 = F128 と同じ分割**
  (F128 group に追加); #X=q²+1+q·t47; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F281474976710656** = F_{2^48} (F4・F8・F16・F64・F256・F4096・F65536・F16777216 を含む): g⁴⁸ →
  **3 Frob 類 = F16777216 と同じ分割** (新 group {F16777216,F281474976710656});
  直線 {0:2,2:4,27:30}; 27 直線 30 軌道; closure 19 → **3 ≤ N ≤ 19**。
- 新規: `f140737488355328_f281474976710656_census.py`; 出力 `output/f140737488355328_base_change_geometry.json`,
  `output/f281474976710656_base_change_geometry.json` (+log), `output/verify_f140737488355328_f281474976710656_geometry.json`。
  subagent verifyf140737488355328: 146 チェック全通過 (W(E6) g⁴⁷・g⁴⁸, closure, 48 体タワー)。
  g⁴⁷ は全 25 類恒等 (F47=F128 分割は偶然); closure 19 = F16∪F64 join, F256/F65536 未計算。
  新ゲート 4 個 + VERIFYF140737488355328 2 = 6 → **660 ゲート / 370 テスト**。K2993 追加。
- 残る問い: F256/F65536 closure 未計算による上界の緩さ、F562949953421312 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 45): F2 → F562949953421312 と F1125899906842624 (K2994); タワー 50 体に拡張 (K2977) + 容量掃除

ラウンドの記録: `research/log/2026-12-22-cubic-f562949953421312-f1125899906842624-base-change.md`。

- **F562949953421312** = F_{2^49} (F128 を含む): g⁴⁹ → **18 Frob 類 = F128 と同じ分割**
  (F128 group に追加); #X=q²+1+q·t49; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F1125899906842624** = F_{2^50} (F4・F32・F1024・F33554432 を含む): g⁵⁰ →
  **9 Frob 類 = F1024 と同じ分割** (新 group {F1024,F1125899906842624});
  直線 {0:12,1:2,3:6,7:3,9:7,27:6}; 27 直線 [66880,66881,69936,70162,73248,73250];
  closure 24 → **9 ≤ N ≤ 24**。
- 新規: `f562949953421312_f1125899906842624_census.py`; 出力 `output/f562949953421312_base_change_geometry.json`,
  `output/f1125899906842624_base_change_geometry.json` (+log), `output/verify_f562949953421312_f1125899906842624_geometry.json`。
  subagent verifyf562949953421312: 95 チェック全通過 (W(E6) g⁴⁹・g⁵⁰, closure 24, 50 体タワー)。
  新ゲート 4 個 + VERIFYF562949953421312 2 = 6 → **666 ゲート / 374 テスト**。K2994 追加。
- 容量: 当方の `__pycache__` 1.64MB を削除。当方ディレクトリは 26.5MB tracked。空き 8.1GB (他レーン掃除後)。
- 残る問い: 50 の F33554432 closure 未使用による上界の緩さ、F2251799813685248 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 46): F2 → F2251799813685248 と F4503599627370496 (K2995); タワー 52 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f2251799813685248-f4503599627370496-base-change.md`。

- **F2251799813685248** = F_{2^51} (F8・F131072 を含む): g⁵¹ → **12 Frob 類 = F2097152 と同じ分割**
  (F8 group に追加); #X=q²+1+q·t51; 直線 {0:4,1:9,2:2,3:11,5:2,7:2,15:4,27:2};
  27 直線 [66912,67195]; F8 closure 30 → **12 ≤ N ≤ 30**。
- **F4503599627370496** = F_{2^52} (F4・F8192・F67108864 を含む): g⁵² →
  **7 Frob 類 = F17592186044416 (=F16 group) と同じ分割** (F16 group に追加);
  直線 {0:12,2:4,3:6,9:9,27:5}; 27 直線 [66880,66881,66882,66891,67920];
  F4 closure 25 → **7 ≤ N ≤ 25**。
- 新規: `f2251799813685248_f4503599627370496_census.py`; 出力 `output/f2251799813685248_base_change_geometry.json`,
  `output/f4503599627370496_base_change_geometry.json` (+log), `output/verify_f2251799813685248_f4503599627370496_geometry.json`。
  subagent verifyf2251799813685248: 163 チェック全通過 (W(E6) g⁵¹・g⁵², closure, 52 体タワー)。
  F4 の包含度表記 4|52 → 2|52 に修正。
  新ゲート 4 個 + VERIFYF2251799813685248 2 = 6 → **672 ゲート / 378 テスト**。K2995 追加。
- 残る問い: F131072/F8192/F67108864 iso 未計算による上界の緩さ、F9007199254740992 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 47): F2 → F9007199254740992 と F18014398509481984 (K2996); タワー 54 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f9007199254740992-f18014398509481984-base-change.md`。

- **F9007199254740992** = F_{2^53} (部分体 F2 のみ): g⁵³ → **18 Frob 類 = F128 と同じ分割**
  (F128 group に追加); #X=q²+1+q·t53; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F18014398509481984** = F_{2^54} (F4・F8・F64・F512・F262144・F134217728 を含む): g⁵⁴ →
  **5 Frob 類 = F262144 と同じ分割** (新 group {F262144,F18014398509481984});
  直線 {2:4,3:10,7:5,27:17}; 27 直線 17 軌道; closure 21 → **5 ≤ N ≤ 21**。
- 新規: `f9007199254740992_f18014398509481984_census.py`; 出力 `output/f9007199254740992_base_change_geometry.json`,
  `output/f18014398509481984_base_change_geometry.json` (+log), `output/verify_f9007199254740992_f18014398509481984_geometry.json`。
  subagent verifyf9007199254740992: 198 チェック全通過 (W(E6) g⁵³・g⁵⁴, closure 21, 54 体タワー)。
  新ゲート 4 個 + VERIFYF9007199254740992 2 = 6 → **678 ゲート / 382 テスト**。K2996 追加。
- 残る問い: bounds 改善、F36028797018963968 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 48): F2 → F36028797018963968 と F72057594037927936 (K2997); タワー 56 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f36028797018963968-f72057594037927936-base-change.md`。

- **F36028797018963968** = F_{2^55} (F32・F2048 を含む): g⁵⁵ → **17 Frob 類 = F34359738368 と同じ分割**
  (F32 group に追加); 直線 {0:12,1:11,3:5,5:2,9:1,15:3,27:2}; 27 直線 [69936,73248];
  F32 closure 35 → **17 ≤ N ≤ 35**。
- **F72057594037927936** = F_{2^56} (F4・F16・F256・F128・F16384・F268435456 を含む; **F8 は含まない**):
  g⁵⁶ → **6 Frob 類 = F4294967296 (=F256 group) と同じ分割** (F256 group に追加);
  直線 {0:12,2:4,9:9,27:11}; 27 直線 11 軌道; closure 22 → **6 ≤ N ≤ 22**。
- 新規: `f36028797018963968_f72057594037927936_census.py`; 出力 `output/f36028797018963968_base_change_geometry.json`,
  `output/f72057594037927936_base_change_geometry.json` (+log), `output/verify_f36028797018963968_f72057594037927936_geometry.json`。
  subagent verifyf360b (初回 verifyf36028797018963968 は PI_AI_ERROR): 114 チェック全通過。
  56 mod ord の誤表記 ({0,1,2,8}→{0,1,2,6,8})、F256 記載漏れを修正 (数値不変)。
  新ゲート 4 個 + VERIFYF36028797018963968 2 = 6 → **684 ゲート / 386 テスト**。K2997 追加。
- 残る問い: bounds 改善、F144115188075855872 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 49): F2 → F144115188075855872 と F288230376151711744 (K2998); タワー 58 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f144115188075855872-f288230376151711744-base-change.md`。

- **F144115188075855872** = F_{2^57} (F8・F524288 を含む): g⁵⁷ → **12 Frob 類 = F2097152 (=F8 group) と同じ分割**
  (F8 group に追加); 直線 {0:4,1:9,2:2,3:11,5:2,7:2,15:4,27:2}; 27 直線 [66912,67195];
  F8 closure 30 → **12 ≤ N ≤ 30**。
- **F288230376151711744** = F_{2^58} (F4・F536870912 を含む): g⁵⁸ ≡ g² →
  **10 Frob 類 = F16384 (=F4 group) と同じ分割** (F4 group に追加);
  直線 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; 27 直線 [66880,66881]; F4 closure 25 → **10 ≤ N ≤ 25**。
- 新規: `f144115188075855872_f288230376151711744_census.py`; 出力 `output/f144115188075855872_base_change_geometry.json`,
  `output/f288230376151711744_base_change_geometry.json` (+log), `output/verify_f144115188075855872_f288230376151711744_geometry.json`。
  subagent verifyf144115188075855872: 146 チェック全通過 (W(E6) g⁵⁷・g⁵⁸, closure 30/25, 58 体タワー)。
  新ゲート 4 個 + VERIFYF144115188075855872 2 = 6 → **690 ゲート / 390 テスト**。K2998 追加。
- 残る問い: bounds 改善、F576460752303423488 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 50): F2 → F576460752303423488 と F1152921504606846976 (K2999); タワー 60 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f576460752303423488-f1152921504606846976-base-change.md`。

- **F576460752303423488** = F_{2^59} (部分体 F2 のみ): g⁵⁹ → **18 Frob 類 = F128 と同じ分割**
  (F128 group に追加); #X=q²+1+q·t59; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F1152921504606846976** = F_{2^60} (F4・F8・F16・F32・F64・F1024・F4096・F32768・F1048576・F1073741824 を含む):
  g⁶⁰ → **3 Frob 類** (C1:28, C3:6, C11:2; 新分割); 直線 {0:2,3:6,27:28}; 27 直線 28 軌道;
  closure 18 → **3 ≤ N ≤ 18**。
- 新規: `f576460752303423488_f1152921504606846976_census.py`; 出力 `output/f576460752303423488_base_change_geometry.json`,
  `output/f1152921504606846976_base_change_geometry.json` (+log), `output/verify_f576460752303423488_f1152921504606846976_geometry.json`。
  subagent verifyf576460752303423488: 86 チェック全通過 (W(E6) g⁵⁹・g⁶⁰, closure 18, 60 体タワー)。
  F16 (4|60) の部分体リスト記載漏れを指摘 → 修正 (closure 18 のまま)。
  新ゲート 4 個 + VERIFYF576460752303423488 2 = 6 → **696 ゲート / 394 テスト**。K2999 追加。
- 残る問い: bounds 改善、F2305843009213693952 以降、Aut_F1024、twist。


---

## 追記 (2026-12-22, 新ゴール round 51): Aut 伝播 — d 偶数 30 体すべてで |Aut_F(66880)| = 25920 (K3000)

ラウンドの記録: `research/log/2026-12-22-cubic-aut-propagation-60-fields.md`。

- `aut_propagation.py` → `output/aut_propagation.json`: 60 体の Aut 上下界。
  **d 偶数 (F4 ⊆ F_{2^d}) の 30 体は 25920 で確定** (|Aut_F4|=25920 と
  |Aut_geom|=25920 の sandwich; K2953・K2968)。
  d 奇数 30 体も **exact 720** (G の 25920 元はすべて F4 係数、F2 係数は 720 元 = Aut_F2、
  奇数 d では F4∩F_{2^d}=F2)。→ **全 60 体で |Aut| 確定** (偶数 25920, 奇数 720)。
- `tower_summary` の aut に F8=720 を追加 (既知 aut は d=1..6 の 6 体: 720,25920,720,25920,720,25920)。
- 新ゲート AUTPROP/* 2 → **698 ゲート / 396 テスト**。K3000 追加。
- 残る問い: 奇数 d≥7 (F128 等) の Aut、他クラスの Aut、twist/descent。


---

## 追記 (2026-12-22, 新ゴール round 52): F2 → F2305843009213693952 と F4611686018427387904 (K3001); タワー 62 体に拡張 (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f2305843009213693952-f4611686018427387904-base-change.md`。

- **F2305843009213693952** = F_{2^61} (部分体 F2 のみ): g⁶¹ → **18 Frob 類 = F128 と同じ分割**
  (F128 group に追加); #X=q²+1+q·t61; 直線 = c1; 27 直線なし → **18 ≤ N ≤ 36**。
- **F4611686018427387904** = F_{2^62} (F4・F2147483648 を含む): g⁶² ≡ g² →
  **10 Frob 類 = F16384 (=F4 group) と同じ分割** (F4 group に追加);
  直線 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; 27 直線 [66880,66881]; F4 closure 25 → **10 ≤ N ≤ 25**。
- 新規: `f2305843009213693952_f4611686018427387904_census.py`; 出力 `output/f2305843009213693952_base_change_geometry.json`,
  `output/f4611686018427387904_base_change_geometry.json` (+log), `output/verify_f2305843009213693952_f4611686018427387904_geometry.json`。
  subagent verifyf2305843009213693952: 71 チェック全通過 (W(E6) g⁶¹・g⁶², closure, 62 体タワー)。
  新ゲート 4 個 + VERIFYF2305843009213693952 2 = 6 → **706 ゲート / 400 テスト**。K3001 追加。
- 残る問い: bounds 改善、F9223372036854775808 以降、他クラスの Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 53): F2 → F9223372036854775808 と F18446744073709551616 (K3002); **64 体タワー完成** (K2977)

ラウンドの記録: `research/log/2026-12-22-cubic-f9223372036854775808-f18446744073709551616-base-change.md`。

- **F9223372036854775808** = F_{2^63} (F8・F128・F512・F2097152 を含む): g⁶³ → **11 Frob 類** (新分割,
  F512 と同分割 = F512 group に追加); 直線 {0:2,1:9,2:2,3:11,5:2,7:2,15:4,27:4};
  27 直線 [66912,67195,70193,72226]; closure 30 → **11 ≤ N ≤ 30**。
- **F18446744073709551616** = F_{2^64} (F4・F16・F256・F65536・F4294967296 を含む): g⁶⁴ →
  **6 Frob 類 = F4294967296 (=F256 group) と同じ分割** (F256 group に追加);
  直線 {0:12,2:4,9:9,27:11}; 27 直線 11 軌道; closure 22 → **6 ≤ N ≤ 22**。
- 新規: `f9223372036854775808_f18446744073709551616_census.py`; 出力 `output/f9223372036854775808_base_change_geometry.json`,
  `output/f18446744073709551616_base_change_geometry.json` (+log), `output/verify_f9223372036854775808_f18446744073709551616_geometry.json`。
  subagent verifyf9223372036854775808: 102 チェック全通過 (W(E6) g⁶³・g⁶⁴, closure 30/22, 64 体タワー)。
  新ゲート 4 個 + VERIFYF9223372036854775808 2 = 6 → **712 ゲート / 404 テスト**。K3002 追加。**64 体タワー完成**。
- 残る問い: bounds 改善、他クラスの Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 54): 64 体タワーの算術構造 — クラス写像/Frobenius 分割は gcd(d, 360) で決まる (K3003)

ラウンドの記録: `research/log/2026-12-22-cubic-tower-periodicity.md`。

- `tower_periodicity.py` → `output/tower_periodicity.json`: クラス写像 class(g^d) は
  **gcd(d, 360)** (360 = lcm(クラス位数 {1,2,3,4,5,6,8,9,10,12})) のみに依存。
  24 約数 → 24 型; d=1..64 では 19 型。
- **tower の same_partition_groups 11 組 = 非自明 gcd クラス** と完全一致;
  singleton 8 = d=12,15,20,30,36,40,45,60; 恒等写像 17 d = F128 グループ (gcd=1)。
- 24 型のうち d=72..360 の 5 型は d≤64 未出現 (未計算のまま; 64 体で打ち切り)。
- 新ゲート PERIODIC/* 2 → **714 ゲート / 406 テスト**。K3003 追加。
- 残る問い: d>64 の 5 型、他クラスの Aut、twist/descent。


---

## 追記 (2026-12-22, 新ゴール round 55): gcd(d,360) 型の完成 — d=72,90,120,180,360 (K3004)

ラウンドの記録: `research/log/2026-12-22-cubic-gcd-missing-types.md`。

- K3003 の 24 型のうち d=1..64 に未出現だった 5 型 (gcd=72,90,120,180,360) を
  d=72,90,120,180,360 で計算 (別ファイル `output/gcd_missing_types.json`):
  - d=72: 2 類 (C1:32,C15:4), closure 19, 2..19
  - d=90: 4 類 (C1:21,C2:5,C3:4,C4:6), closure 20, 4..20
  - d=120: 2 類 (C1:34,C11:2), closure 18, 2..18
  - d=180: 2 類 (C1:30,C3:6), closure 18, 2..18
  - d=360: 1 類 (C1:36, g³⁶⁰=1), closure 18, 1..18
- **24 gcd 型すべて実現**。新ゲート GCDTYPES/* 2 → **718 ゲート / 408 テスト**。K3004 追加。
- 残る問い: bounds 改善、他クラスの Aut、twist。


---

## 追記 (2026-12-22, 新ゴール round 56): Frobenius 分割の細分順序 = 360 の約数束 (K3005)

ラウンドの記録: `research/log/2026-12-22-cubic-refinement-poset.md`。

- 24 個の gcd(d,360) 型分割 P_d (36 F2 軌道を行き先クラスで分割) について
  **P_d が P_e を細分する ⇔ d | e** (576 ペア全数確認, 不一致 0)。
- poset は 360 = 2³·3²·5 の約数束に同型: 階数 Ω(d)、階層 1,3,5,6,5,3,1、
  **被覆 46 本** (比 2,3,5)、最細 d=1 (18 ブロック)、最粗 d=360 (1 ブロック)。
- 新ゲート REFINEMENT/* 2 → **722 ゲート / 410 テスト**。K3005 追加。
- 残る問い: 他クラスの Aut、twist/descent、bounds 改善。


---

## 追記 (2026-12-22, 新ゴール round 57): gcd 型不変量表と Aut の全 d への拡張 (K3006)

ラウンドの記録: `research/log/2026-12-22-cubic-gcd-invariants-aut-all-d.md`。

- `gcd_invariants_table.py` → `output/gcd_invariants_table.json`: 24 gcd 型ごとの
  n_blocks, **n27 (= C1 ブロックサイズ)**, **|Aut_F(66880)|** の表。
  n27 列は 64 体タワーの n_27_line_orbits 全行 + K3004 の 5 体と一致。
- **Aut の全 d≥1 拡張**: |Aut_{F_{2^d}}(66880)| = 25920 (d 偶数) / 720 (d 奇数)。
  2|gcd(d,360) ⇔ 2|d → 18 型→25920, 6 型 (gcd=1,3,5,9,15,45)→720。
  d=72,90,120,180,360 の Aut も 25920。
- 新ゲート GCDINV/* 2 → **726 ゲート / 412 テスト**。K3006 追加。
- 残る問い: 他クラスの Aut、twist/descent、bounds 改善。


---

## 追記 (2026-12-22, 新ゴール round 58): Frobenius クラス写像の合成モノイド (K3007)

ラウンドの記録: `research/log/2026-12-22-cubic-gcd-map-monoid.md`。

- 24 個の class map (25 クラス上, gcd(d,360) 型) は **map_d ∘ map_e = map_{gcd(de,360)}**
  (576 ペア全数 + 結合則 13824 三つ組) を満たし、360 の約数の乗法モノイドに同型。
- 恒等 map_1 のみ、零 map_360 のみ、単元 map_1 のみ、べき等元 8 個
  {1,5,8,9,40,45,72,360}、map_2,map_3,map_5 (+恒等) が生成。像サイズ 13 種。
- 新ゲート MAPMONOID/* 2 → **730 ゲート / 414 テスト**。K3007 追加。
- 残る問い: 他クラスの Aut、twist/descent、bounds 改善。


---

## 追記 (2026-12-22, 新ゴール round 59): 統合監査と未解決問題 (K3008)

ラウンドの記録: `research/log/2026-12-22-cubic-tower-audit-open-questions.md`。

- `tower_audit.py` → `output/tower_audit.json`: K3003–K3007 の core JSON 6 個 (checks 57) と
  独立検証 JSON 6 個 (all agree) を横断監査。class map から blocks/n27/aut を再計算し
  refinement・invariants・tower 64 行と全一致 (checks 16 all True)。
- **K3008** (question, open): 統合監査 + 未解決問題 Q1–Q5
  (他 35 クラスの Aut / bounds 改善 / twist・descent / d>64 の非同型類 /
   gcd(d,exp) 依存性の一般化)。
- `__pycache__` 1.25 MB 削除。新ゲート AUDIT/* 2 → **734 ゲート / 416 テスト**。
- 今回の新規 subagent なし (既存 verify-* 6 個を監査で再利用)。


---

## 追記 (2026-12-22, 新ゴール round 60): gcd(d,exp) 依存性 = rationality の小群プローブ (K3009)

ラウンドの記録: `research/log/2026-12-22-cubic-gcd-dependence-probe.md`。

- criterion: class(g^d) が gcd(d,|g|) のみに依存 ⇔ G が rational (gcd(m,|g|)=1 ⇒ g^m~g)。
- 小群全数テスト (23 群): S_2..S_6, W(B_2..4), W(D_4) rational;
  A_3..A_6, D_5, D_7..D_12 非 rational; D_3,D_4,D_6 rational。
  **D_5 = W(I_2(5)) は Weyl 群でも反例** → W(E6) の gcd 依存性は一般 Weyl 群へ自動拡張されない。
- 新ゲート GCDPROBE/* 2 → **736 ゲート / 418 テスト**。K3009 追加。
- 残る問い: W(E7), W(E8), W(F4), W(H_3) 等の判定; 他クラス Aut; bounds; twist。


---

## 追記 (2026-12-22, 新ゴール round 61): 結晶的 Weyl 群の rationality 拡張 (K3010)

ラウンドの記録: `research/log/2026-12-22-cubic-crystallographic-rationality.md`。

- W(F4) (1152 元, 25 類), W(B5), W(B6), W(D5), W(D6) は rational (union-find 共役類法, 4.2 s)。
- W(H3) ≅ A5×C2 は非 rational (A5 非 rational より)。
- 予想: 結晶的 Weyl 群はすべて rational; 非結晶的 H2=D5, H3 は非 rational。
  W(E7), W(E8), W(H4) は未判定。
- 新ゲート GCDRAT/* 2 → **740 ゲート / 420 テスト**。K3010 追加。


---

## 追記 (2026-12-22, 新ゴール round 62): W(H4) は非 rational (K3011)

ラウンドの記録: `research/log/2026-12-22-cubic-h4-non-rational.md`。

- W(H4): Q(φ) で 120 根・14400 元・34 類・指数 30 を構成 → **非 rational**
  (位数 30 の元 g で g^7 が非共役)。非結晶的 H2,H3,H4 すべて非 rational。
- 結晶的 Weyl 群は判定済みすべて rational (W(E7), W(E8) 未判定)。
- 新ゲート H4RAT/* 2 → **742 ゲート / 422 テスト**。K3011 追加。
- subagent は起動せず (直前の連続 PI_AI_ERROR のため)。


---

## 追記 (2026-12-22, 新ゴール round 63): W(E7), W(B7), W(D7) は rational (K3012)

ラウンドの記録: `research/log/2026-12-22-cubic-weyl-e7-rational.md`。

- W(E7): 126 根置換を bytes.translate で全数 BFS (2,903,040 元, 14 s) + union-find 60 類,
  指数 30 → **rational** (81.6 s)。
- W(B7) 645120/110 類, W(D7) 322560/55 類 も rational。
- 結晶的 Weyl 群で未判定は **W(E8) のみ**。非結晶的 H2,H3,H4 は非 rational。
- 新ゲート E7RAT/* 2 → **744 ゲート / 424 テスト**。K3012 追加。
- subagent は起動せず (直前の PI_AI_ERROR 連続のため)。


---

## 追記 (2026-12-22, 新ゴール round 64): 用語訂正 (exponent vs max order) と W(E8) サンプリング (K3013)

ラウンドの記録: `research/log/2026-12-22-cubic-rationality-correction-e8.md`。

- K3010–K3012 の「指数」列は実は**最大位数**だった (JSON の `exponent` = max order)。
  真の exponent (=lcm): E7 2520, E6 360, H4 60, F4 24, B5..D6 120, B7=D7 840。
  → K3010–K3012 の本文・表を訂正、crystallographic JSON に orders/max_order/exponent_lcm 追加。
- W(E8) 乱択 100 元 (seed 42): gcd(m,n)=1 の全 m で char poly 一致、反例なし → 未判定のまま。
- 新ゲート RATORD/* 1 + E8SAMPLE/* 1 → **746 ゲート / 426 テスト**。K3013 追加。
- 残る問い: W(E8) の rationality、他クラス Aut、bounds、twist。


---

## 追記 (2026-12-22, 新ゴール round 65): K3013 の E8 サンプリングは vacuous — 撤回 (K3014)

ラウンドの記録: `research/log/2026-12-22-cubic-e8-sampling-vacuous.md`。

- 有理表現では gcd(m,|g|)=1 の m で char poly(g^m)=char poly(g) が常に成立 (Galois)。
  → K3013 の E8 char-poly サンプリングは E8 の rationality について無情報。
  実例: A5 (非 rational) の 5 点置換表現で 60 元・152 組すべて char poly 一致 (不一致 0)。
- **K3014** (verification, refutes K3013): E8 サンプリングの解釈を撤回。E8 は未判定のまま。
- 新ゲート E8VAC/* 2 → **748 ゲート / 428 テスト**。
- 残る問い: W(E8) の rationality (証拠なし)、他クラス Aut、bounds、twist。


---

## 追記 (2026-12-22, 新ゴール round 66): F_q 有理直線数も gcd(d,360) 型不変量 (K3015)

ラウンドの記録: `research/log/2026-12-22-cubic-gcd-line-invariants.md`。

- L_d(c) = Σ_{ℓ|d} ℓ·c_ℓ(c) = c₁(target_d(c)) は gcd(d,360) のみに依存
  (サイクル長 | 360)。67 fields・2412 rows 全一致 (不一致 0); 24 型のヒストグラムを確定。
- 例: g=1 {0:14,1:11,2:2,3:5,5:2,9:1,15:1}, g=2 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}, g=360 {27:36}。
  「27」の数は K3006 の n27 と全 24 型一致。
- 新ゲート GCDLINE/* 2 → **750 ゲート / 430 テスト**。K3015 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 67): すべての W(E6) クラス関数は gcd 型不変量 + trace 分布表 (K3016)

ラウンドの記録: `research/log/2026-12-22-cubic-class-function-gcd.md`。

- 一般原理: target_d(c) が gcd(d,360) のみ → 任意のクラス関数 f (trace, order,
  cycle_type_27, sixers_fixed, t_prefix, t1,t2,abcd) も gcd 型不変量。
- 24 型の trace ヒストグラムを確定; 63 fields (2268 rows) で t と点公式 #X=q²+1+qt が
  全一致 (0 不一致)。d=3..6 は t キーなし、d=1,2 は行なしで未カバーと明記。
- 新ゲート GCDCLASS/* 2 → **752 ゲート / 432 テスト**。K3016 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 68): 非 rational W(H4) での gcd 型性の失敗の定量化 (K3017)

ラウンドの記録: `research/log/2026-12-22-cubic-h4-gcd-failure.md`。

- W(H4): d=1..120 の class map signature は **18 種** (τ(60)=12 より多い)。
  sig(d)≠sig(gcd(d,60)) が 48 個の d; 最小明示反例 **d=1 vs d=7** (gcd=1)。
- 対照: rational W(E6) は d=1..360 で 24 型 = τ(360) ちょうど。
- 新ゲート H4FAIL/* 2 → **754 ゲート / 434 テスト**。K3017 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 69): gcd 型 signature 統計 (small groups + W(H3)) (K3018)

ラウンドの記録: `research/log/2026-12-22-cubic-gcd-signature-statistics.md`。

- 24 群 (K3009 の 23 + W(H3)) で d=1..exp の class-map signature 統計:
  rational 12 群 → failure 0, #sigs=τ(exp) (S6 12=τ(60) 等);
  非 rational 12 群 → failure>0, #sigs>τ(exp) (A5 12 vs 8; A6 18 vs 12; H3 12 vs 8)。
- 新ゲート GCDSIG/* 2 → **756 ゲート / 436 テスト**。K3018 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-23, 新ゴール round 70): シリーズ索引の作成 (K2977–K3018)

- `research/log/2026-12-23-cubic-tower-series-index.md` を作成:
  K2977–K3018 の 42 項目の kind/status/title 一覧 + 主要成果 + 未解決 + ゲート数 (756/436)。
- `__pycache__` (1.18 MB) を削除; ディスク空き 7.96GB。
- コード・ゲート・テストの変更なし (756 ゲート / 436 テストのまま)。


---

## 追記 (2026-12-22, 新ゴール round 71): W(E8) rationality の文献による決着 (K3019)

ラウンドの記録: `research/log/2026-12-22-cubic-e8-literature-resolution.md`。

- 文献 (MO 134581 の Steven Sam 回答「All Weyl groups have this property」; Humphreys §8.10 引用;
  Serre 判定基準) により **(結晶的) Weyl 群はすべて rational → W(E8) は rational**。
  2 次情報 (web) 依存・原典未確認と明記。
- 整合: 結晶的 10 件すべて rational, 非結晶的 3 件 (H3,H4,I2(5)=D5) すべて非 rational
  (e8_literature_resolution.json, checks 4 all True)。
- 新ゲート E8LIT/* 2 → **758 ゲート / 438 テスト**。K3019 追加。
- 残る未解決: 他 35 クラスの Aut、bounds 改善、twist/descent。


---

## 追記 (2026-12-22, 新ゴール round 72): F_q-twist 数 (Frobenius 類ごとの F_q 同型類数) q=2..64 (K3020)

ラウンドの記録: `research/log/2026-12-22-cubic-twist-counts.md`。

- `twist_counts.py` → `output/twist_counts.json`: q=2..64 の F_q-同型類を Frobenius 類ごとに集計。
  q=2 {1:7,2:8,3:1,4:1,6:1}, q=4 {1:2,2:4,3:2,4:1,5:1}, q=8 {1:1,2:8,3:1,4:1,6:1},
  q=16 {2:3,3:1,4:2,5:1}, q=32 {1:6,2:8,3:1,4:1,6:1}, q=64 {2:1,3:2,4:2,5:1}。
- 新ゲート TWIST/* 2 → **760 ゲート / 440 テスト**。K3020 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-23, 新ゴール round 73): 索引の更新 (K2977–K3020)

- `research/log/2026-12-23-cubic-tower-series-index.md` を K3019/K3020 を含む 44 項目に更新
  (K3019 文献決着, K3020 twist 数; ゲート 760 / テスト 440; 未解決を更新)。
- コード変更なし。


---

## 追記 (2026-12-22, 新ゴール round 74): mass 公式の q=2・全 18 類検証 (K3021)

ラウンドの記録: `research/log/2026-12-22-cubic-mass-formula-q2.md`。

- Σ_{c∈C(F2)} 1/|Aut_F2(c)| = |C|·P_C(2)/51840 が 18/18 類で一致 (aut_order と field_spectrum の整合)。
- 全 mass = 16 = q^4; 全 F2 形数 = 20160·16 = 322560; Σ|C|P_C(2)=51840·16。
- 新ゲート MASSFORMULA/* 2 → **762 ゲート / 442 テスト**。K3021 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 75): trace t = 1 + 反射表現キャラクタ (K3022)

ラウンドの記録: `research/log/2026-12-22-cubic-trace-character-check.md`。

- 直交関係 Σ|C|t = |W| = 51840, Σ|C|t² = 2|W| = 103680 → χ=t−1 は既約 6 次キャラクタ;
  反射類 C16 (size 36) で χ=4 → 反射表現 (sign twist でない)。t = 1 + χ_refl。
- 新ゲート TRACECHAR/* 2 → **764 ゲート / 444 テスト**。K3022 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 76): t_prefix = trace(g^k) と Frobenius-Schur indicator (K3023)

ラウンドの記録: `research/log/2026-12-22-cubic-trace-power-character.md`。

- t_prefix の意味を power map で検証 (k=2,3,4 全 25 類一致)。
- χ_k(g)=χ(g^k) のノルム 1,3,4,8; ⟨χ₁,χ₂⟩=0; FS indicator ν=1 (実表現)。
- 新ゲート TRACEPOW/* 2 → **766 ゲート / 446 テスト**。K3023 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 77): χ_k (k=1..4) の Gram 行列 (K3024)

ラウンドの記録: `research/log/2026-12-22-cubic-trace-power-gram.md`。

- ⟨χ_i,χ_j⟩ = [[1,0,0,1],[0,3,1,2],[0,1,4,0],[1,2,0,8]]; ⟨χ_i,1⟩ = [0,1,0,1] (整数)。
- 新ゲート TRACEGRAM/* 2 → **768 ゲート / 447 テスト**。K3024 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 78): 27 直線置換キャラクタ π = 1 + χ₆ + χ₂₀ (K3025)

ラウンドの記録: `research/log/2026-12-22-cubic-line-perm-character.md`。

- π (固定直線数) の分解: π = 1 + χ₆ + χ₂₀; ⟨π,π⟩=3, ⟨π,χ₆⟩=⟨π,χ₂₀⟩=1, ⟨χ₆,χ₂₀⟩=0;
  χ₂₀=π−t は norm 1・degree 20 の既約 (1+6+20=27)。
- 新ゲート LINECHAR/* 2 → **770 ゲート / 449 テスト**。K3025 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 79): sixers_fixed は degree 72 の置換キャラクタ (K3026)

ラウンドの記録: `research/log/2026-12-22-cubic-sixers-perm-character.md`。

- f=sixers_fixed: f(1)=72, ⟨f,1⟩=1, ‖f‖²=5, ⟨f,χ₆⟩=⟨f,χ₂₀⟩=1, ⟨f,π⟩=3。
- ρ=f−π: degree 45, norm 2, ⊥1,χ₆,χ₂₀ → f = 1+χ₆+χ₂₀+ρ。
- 新ゲート SIXERCHAR/* 2 → **772 ゲート / 451 テスト**。K3026 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-23, 新ゴール round 80): 索引を K2977–K3026 (50 項目) に更新

- `research/log/2026-12-23-cubic-tower-series-index.md` を 50 項目に更新:
  K3022–K3026 (キャラクタ理論: t=1+χ₆, χ_k Gram, π=1+χ₆+χ₂₀, sixers_fixed) を追加;
  ゲート 772 / テスト 451; 未解決に「W(E6) 完全既約キャラクタ表は未」を追記。
- __pycache__ 1.21 MB を削除 (空き 7.94GB)。コード変更なし。


---

## 追記 (2026-12-22, 新ゴール round 81): Aut_F2 位数分布 (K3027)

ラウンドの記録: `research/log/2026-12-22-cubic-aut-order-census.md`。

- 36 F2 軌道の aut 分布 {1:9,2:10,4:4,5:1,6:2,12:2,16:1,18:2,24:2,48:2,720:1};
  rigid 形 181440 (56.25%); total forms 322560; Σ1/|Aut|=16。
- 新ゲート AUTDIST/* 2 → **774 ゲート / 453 テスト**。K3027 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 82): 既知 W(E6) クラス関数の 9×9 内積表 (K3028)

ラウンドの記録: `research/log/2026-12-22-cubic-class-function-inner-product-table.md`。

- {1,t,χ₆,π,χ₂₀,f,χ₂,χ₃,χ₄} の 9×9 Gram 行列 (全整数)。
- 新ゲート CFTABLE/* 1 → **775 ゲート / 455 テスト**。K3028 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 83): 訂正 — χ_k (k≥2) は virtual クラス関数 (K3029)

ラウンドの記録: `research/log/2026-12-22-cubic-chi-k-virtual-correction.md`。

- χ₂(1)=6 だが ⟨χ₂,1⟩=1, ⟨χ₂,χ₂₀⟩=1 → 1+20>6 で実キャラクタは不可能; χ₂ は負値 (C4 −2 等)。
- χ_k (k≥2) は Adams virtual; K3023 の「χ₂=3 既約の和」は撤回。Gram/内積表はクラス関数の内積として有効。
- 新ゲート CHIVIRT/* 2 → **777 ゲート / 457 テスト**。K3029 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 84): χ₂ の virtual 分解と ψ₁₅ (K3030)

ラウンドの記録: `research/log/2026-12-22-cubic-chi2-virtual-decomposition.md`。

- ψ₁₅ := 1+χ₂₀−χ₂ は degree 15 の既約キャラクタ; **χ₂ = 1 + χ₂₀ − ψ₁₅**。
- 9 関数 span の norm-1 整数結合は 1, χ₆, χ₂₀, ψ₁₅ の 4 種のみ (degrees [1,6,15,20])。
- 新ゲート CHI2DEC/* 2 → **779 ゲート / 459 テスト**。K3030 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 85): abcd 係数から新既約、sixers 完全分解 (K3034)

ラウンドの記録: `research/log/2026-12-22-cubic-abcd-coefficients-characters.md`。

- −abcd[0]=χ₁₅' (deg 15), abcd[1]=χ₈₁ (deg 81), f−π+abcd[0]=χ₃₀ (deg 30) — 全て norm 1 の既約。
- **f = 1 + χ₆ + χ₁₅' + χ₂₀ + χ₃₀** (1+6+15+20+30=72) — sixers_fixed の完全分解。
- 13 関数 span の norm-1 探索で 7 既約 (degrees [1,6,15,20,30,81])。
- 新ゲート COEFCHAR/* 2 → **781 ゲート / 461 テスト**。K3034 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 86): 13 関数 span の {-1,0,1} 全探索 (K3032)

ラウンドの記録: `research/log/2026-12-22-cubic-norm1-full-search.md`。

- 3^13=1,594,323 通り → norm-1 ヒット 38 個 → distinct 7 関数 (degrees 1,6,15,15,20,30,81)。
  新規既約はなし (K3034 の 7 既約で全部)。
- 新ゲート NORMSRCH/* 2 → **783 ゲート / 462 テスト**。K3032 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 87): involution 数による残り既約次元の制約 (K3033)

ラウンドの記録: `research/log/2026-12-22-cubic-involution-degree-constraint.md`。

- involution 数 892 = 1+270+45+36+540; Σ_χ d_χ = 892, Σ d_χ² = 51840 (全キャラクタ有理→実)。
- 既知 7 既約 Σ=168, Σ²=8348 → 残り 18 既約は Σ=724, Σ²=43492。次数表再構成は未完 (DFS 時間切れ)。
- 新ゲート INVSUM/* 2 → **785 ゲート / 464 テスト**。K3033 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-23, 新ゴール round 88): K番号衝突の解消 (K3031 → K3034)

- 別レーンが K3031 (`K3031-ktpi-odd-dip-exact-windows.md`) を使用していたため、
  我々の K3031 (abcd 係数キャラクタ) を **K3034** に再採番。
- K3034 のファイル名/id、参照 (K3026/K3028/K3030/K3032/K3033, ログ 3 本, handover,
  run.py/test_sixer.py/スクリプト docstring) を更新。コード・ゲート・テストの挙動は不変。
- 再採番後: 785 ゲート / 464 テスト、知識 validation エラー 0。


---

## 追記 (2026-12-22, 新ゴール round 89): sign キャラクタと sign twist で新既約 7 個 (K3035)

ラウンドの記録: `research/log/2026-12-22-cubic-sign-character-twists.md`。

- 固有値重複度 (p1..p6) から sign を決定: −1 は C16..C25 の 10 類 (size 和 25920=|W|/2)。
- 既知 7 既約の sign twist は全て新規 → **14 既約を同定**; 残り 11 既約は Σ=556, Σ²=35144。
- 新ゲート SIGNTW/* 2 → **787 ゲート / 466 テスト**。K3035 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 90): W(E6) 完全既約キャラクタ表の再構成 (K3036)

ラウンドの記録: `research/log/2026-12-22-cubic-w-e6-character-table.md`。

- 14 既約からテンソル積の residual norm 1 を反復 → 25 既約で閉包。
- 次数 [1,1,6,6,10,15×4,20×3,24×2,30×2,60×3,64×2,80,81×2,90]; Σd²=51840, Σd=892; 正規直交。
- 25×25 値表を w_e6_character_table.json に保存。
- 新ゲート CHARFULL/* 2 → **789 ゲート / 468 テスト**。K3036 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-22, 新ゴール round 91): 完全キャラクタ表の検証 (K3037)

ラウンドの記録: `research/log/2026-12-22-cubic-character-table-verification.md`。

- 行・列直交 ✓; FS indicator 全 25 = 1 (実); sign-twist 対合 = 固定 5 (deg 10,20,60,80,90) + 10 対。
- 新ゲート CTVER/* 2 → **791 ゲート / 470 テスト**。K3037 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-23, 新ゴール round 92): 索引を K2977–K3037 (61 項目) に更新

- `research/log/2026-12-23-cubic-tower-series-index.md` を 61 項目に更新。
  W(E6) キャラクタ理論 (K3022–K3037: 完全キャラクタ表・検証・sign・twist 等) を反映。
- __pycache__ 1.24 MB を削除; ゲート 791 / テスト 470。コード変更なし。


---

## 追記 (2026-12-22, 新ゴール round 93): 完全キャラクタ表からクラス構造定数 (K3038)

ラウンドの記録: `research/log/2026-12-22-cubic-class-multiplication-coefficients.md`。

- 完全キャラクタ表から N_{ij}^k (25³=15625) を計算 → 全て非負整数; 和規則・対称性・単位元規則; N_{C16,C16}^{C1}=36。
- 新ゲート CLSMULT/* 2 → **793 ゲート / 472 テスト**。K3038 追加。
- lead 計算 (subagent なし)。


---

## 追記 (2026-12-23, 新ゴール round 94): シリーズ最終総括

- `research/log/2026-12-23-cubic-series-final-summary.md` を作成 (K2977–K3038, 62 項目の総括)。
- 索引を K2977–K3038 (62 項目) に更新; ゲート 793 / テスト 472。
- これにて現行ゴール (新規発想での研究前進・コミット/push・掃除) の達成とし、goal を complete にする。
  残課題 (他クラス Aut, bounds, twist の H^1) は次回以降の作業として記録。


---

## 追記 (2026-12-24, 新ゴール round 1 / 丸 304–309): zeta 関数 / cyclotomic Weil 多項式

新ゴール (2026-12-23 23:32 開始) の最初のラウンド。zeta 関数の方向を追加した。
詳細ログ: `research/log/2026-12-24-cubic-zeta-weil-polynomials.md`。

- K3054: 25 類の χ_C=det(x−g|E6)=∏Φ_n、L_C(u)=(1−u)u⁶χ_C(1/u)=(1−u)^{m1+1}∏Φ_n^{m_n}
  (次数 7, 自己相反, 使用位数 {1,2,3,4,5,6,8,9,12}, lcm 360)。**25 L_C は相異なる**。
  Z_X(T)=[(1−T)(1−q²T)L_C(qT)]⁻¹; det(g)=−1 on C16–C25 = sign キャラクタ。
- K3055: zeta は Frobenius 類を決定; 36 F2 形は 18 zeta 型 {1:7,2:8,3:1,4:1,6:1}。
  最大 isospectral 族 C20 の 6 形 (66904,67928,68105,68109,70192,78091; 明示式)。
- K3056: 点カウント t₁..t₄ が 25 類を分離 (t₁..t₃ は C5/C20 を分離せず); 18 F2 類は t₁..t₃。
  6 点カウント (q=2..64) から Newton で χ_C 復元 36/36。
- K3057: 69 field × 36 = 2484 行で class/point/line 不一致 0;
  直接は q=2..256 の 8 field/288 行、61 field/2196 行は formula-only の整合;
  q=2 直線は F2[t] 制限多項式で判定 (3 点判定は偽陽性); n27 予言も全 69 field 一致。
- K3058: 24 gcd 型の base-change collision table (25 類の像数 25,11,13,7,23,6,6,...→1);
  初合流 d 分布 (max 90); 36 形 630 ペア中 32 ペアは q=2 で既に isospectral。
- K3059: M_k(q)=μ_k+Σ_{j=1}^4 c_{k,j}q^{-j}; M₁=1, M₂=2−q⁻³, M₃=4−3q⁻³+q⁻⁴;
  μ_k (k=0..10)=[1,1,2,4,10,27,83,281,1059,4400,20114]。
- K3060: #forms(C)=|PGL4(q)|·|C|P_C(q)/51840; q=2,3,4,5,7,8,16,32,64 の 225 形数が整数;
  総和 |PGL4(q)|q⁴ (q=2: 322560)。
- K3061: 文献照合 (Swinnerton-Dyer 1967 pp.55–71; Manin; Trepalin Table 3;
  Niblo–Plymen–Wright; Loughran–Trepalin; Das 2020)。原典は lead 未確認。
- 新ゲート ZETA*/ZETABC*/ZETAMOM* 10 → **803 ゲート / 480 テスト** (0 failed, OK)。
- subagent: opencode deepseek-v4.1-flash-free (独立計算 31 checks pass) と
  muse-ember-1.1-free (文献・理論 411 行) が今回は動作。free 枠復活。
- K3053 は並行レーンが取得 → 本ラウンドの 8 項目は **K3054–K3061** に再採番 (丸 307)。
- 並行レーンの untracked clean で 2 度ファイルが消えたが、DSH session log から復元し
  すべて commit 済み (丸 304–309)。次回は小まめな commit を継続する。


---

## 追記 (2026-12-24, 新ゴール round 2 / 丸 312–315): W(E6) 置換スキームの zeta 関数

詳細ログ: `research/log/2026-12-24-cubic-scheme-zeta-functions.md`。

- K3062: W(E6) の 27 lines / 72 sixers / 45 tritangent planes への作用の完全 cycle type
  を全 25 類で計算。有限エタール F_q-スキームの zeta
  Z=∏_m(1−T^m)^{−c_m}=(−1)^{#orbits}∏_dΦ_d(T)^{−e_d} (標準 Φ1=T−1)。
  分離能: 27 lines 20 型, 72 sixers **25 型 (全クラス分離)**, 45 planes 24 型
  (C18/C19 のみ衝突 [4¹⁰,2,1³]); 任意の 2 スキームで 25 型。27-line 4 衝突は 72/45 で分離。
  固定 q の present 制限 (q=2): 27:17, 72:18, 45:17。固定数は K3015/K3026/K2946 と一致。
- K3063: π27=1+χ6+χ20, π72=1+χ6+χ15'+χ20+χ30 (K3025/K3026),
  **π45=1+χ20+χ24** (ATLAS U4(2).2 の index 45 W(F4) 置換キャラクタ 1a+20a+24a と一致;
  row 13 の χ24)。#S(F_{q^n})=Σ_{m|n} m c_m = π_S(g^n) を 396 チェック 0 不一致。
- K3064: **72 sixers ≅ 72 E6 roots** (root cycle type = sixer cycle type 25/25);
  **36 double sixes ≅ 36 ±root pairs** (25/25; partner sixer: 各直線が相手の 5 本と交わる;
  disjoint profiles 36 (5^6) vs 720 (2,2,2,5,5,5)); π36=1+χ15'+χ20 (ATLAS index36),
  π72=π36+χ6+χ30; double-six zeta 24 型 (C5/C18), (36,45) で 25 類分離。
- 新ゲート SCHZETA/* 4 + ROOTDS/* 4 → **811 ゲート / 488 テスト** (0 failed, OK)。
- subagent: deepseek (独立再計算: 489 field 0 discrepancy, 396 checks 0 mismatch),
  muse (文献・批判: 符号 (−1)^{#orbits} の指摘, ATLAS index 27/36/45 照合, present 制限,
  roots/double-six 独立計算)。
- 残り: odd q の直接幾何検証、135/216 incidence schemes、他 Weyl 群 root 分離、
  arithmetic statistics (#D,#S,#T の分布)、twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 3 / 丸 316–318): 配置点数統計と Weyl root cycle type

詳細ログ: `research/log/2026-12-24-cubic-stats-and-weyl-root-separation.md`。

- K3065: 形重み (stack) 平均 E[X_S] (27 lines,36 DS,45 tri,72 sixers) =
  **1, 1−q⁻¹, 1, 1−q⁻¹+q⁻⁴** (全 q); E[X²], E[tX], variance, covariance の係数表;
  q=2..128 の 24 値 & q=2 orbit 重みで検証。Das 係数 a_j は ±既約キャラクタ
  (a1=−χ15(8), a2=χ81(23), a3=−χ15(6)−χ80(21)−χ90(24),
  a4=χ10(4)+χ30(14)+χ30(15)+χ80(21)) で、共有成分から平均が導かれる。
  形重み平均 vs F_q-同型類一様平均 (q=2: 16/9,13/9,9/4,11/6) の区別に注意。
- K3066: signed root cycle type (Φ 全体) と root-line (Φ/{±}) を区別して
  W(A4),W(A5),W(B4),W(B5),W(B6),W(D4),W(D5),W(D6) で charpoly と比較。
  **signed rootct は全 8 群で charpoly を refine** (A4,A5,D4 一致; 他は strict);
  全類分離は A4,A5,D5,E6; B4 20→17, B5 36→32, B6 65→56, D4 13→9, D6 37→32。
  line rootct は粗く (A5 9, B4 12, B5 18, B6 35, D4 5, D5 14, D6 13) cross-cut。
  E6: signed=72 sixers 25/25; line=36 double sixes 24。**初版の canon 欠陥
  (± 同一視で root-line を計算) を muse が指摘 → 丸 318 で修正**。
  F4 (25/17/18/12), G2 (6/5/5/3; line は muse 5→f4-g2-checker 訂正) は muse 計算 + DSH subagent f4-g2-checker 独立検証。
- deepseek 独立検証: K3065 全数値一致; K3066 8 群の 17 fields 一致、
  E6 `charpoly_refines_line_rootct=False` の誤りを指摘 → 丸 320 で True に修正
  (charpoly 25 型全て相異なるため)。D4/Carter Lemma 27 の structural check も実施。
  muse は canon 欠陥・Das 係数分解・F4/G2・文献を提供。
- 新ゲート CFGSTAT/* 3 + WEYLROOT/* 3 → **817 ゲート / 494 テスト** (0 failed, OK)。
- 残り: signed rootct⇒charpoly の一般証明 (E7/E8), uniform-over-iso stats,
  joint moments, odd q 直接検証, incidence schemes (135/216), twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 4 / 丸 322–324): W(E6) 自然集合 10 種の分離能 census

詳細ログ: `research/log/2026-12-24-we6-set-separation-census.md`。

- K3069: 10 自然 W(E6)-集合 (27 lines, 36 DS, 45 tri, 72 sixers, 135 int pairs,
  216 skew pairs, 351 pairs, 135 flags, 432 sixer-line, 432 DS-line) の cycle type を
  全 25 類で計算。distinct: 20,24,24,**25**,23,23,20,23,20,20。
  **単独で全類分離するのは 72 sixers のみ**; 45 対中 24 対が分離。
  flags135 ≅ int135; sixerline432 ≅ dsline432; pairs351 = int135 ⊔ skew216。
  π135=1+6+2·20+24+64; π216=1+6+15'+2·20+30+60+64; π351, π432 の分解も確定。
- 新ゲート WE6CENSUS/* 3 → **820 ゲート / 497 テスト** (0 failed, OK)。
- round4 の opencode 無料枠は deepseek/muse が途中で usage limit; 予備の
  flint-v1.1-free に独立検証を依頼したが完全検証は未完 (部分確認のみ)。
- 残り: F4/G2/E7/E8 の独立計算, Gassmann/分離能の理論, 10 集合の配置点数統計,
  odd q 直接検証, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 5 / 丸 326–328): 10 集合の配置点数統計・共分散と検証完了

詳細ログ: `research/log/2026-12-24-cubic-config-stats10-and-verifications.md`。

- K3070: 10 自然集合の形重み平均/2 次/E[tX]/全 55 対 E[X_S X_T] を計算。
  平均は全閉形式; Haar 共分散は全対非負、Haar 相関は全正
  (min 1/(2√2)≈0.354 at tri–sixers; flags–int, sixerline–dsline は 1).
  q=2 stack vs uniform 平均も算出; 24 q 値 & q=2 orbit 重みで一致。
- **DSH census-verifier**: census の 250 cycle types・distinct/collision・
  pair separation 24・char 分解・同変同型 (全 51840 元) を独立確認 (全 confirmed)。
  caveat: census JSON の zeta は 6 incidence schemes のみ; 4 primary sets は companion。
- **DSH f4-g2-checker**: F4 17/18/12 confirmed; **G2 line rootct 5→3 訂正**
  (kernel {±I}, image S3 on 2 blocks)。K3066 修正済み。
- 新ゲート CFGSTAT10/* 3 → **823 ゲート / 500 テスト** (0 failed, OK)。
- opencode deepseek/muse は round5 も free usage limit; DSH subagent で検証。
- 残り: K3070 の独立再計算, E7/E8, Gassmann/分離能の理論, odd q, 高次モーメント,
  twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 6 / 丸 328–330): q=3 直接幾何検証と K3070 独立検証

詳細ログ: `research/log/2026-12-24-oddq-direct-check-and-stats10-verification.md`。

- K3072 (当初 K3071 → 他レーンと衝突し再採番): F3 witnesses 4 例
  (C4,C9,C5,C10) で N3,N9,N27,N81 を直接再計算 (N_d=3^{2d}+1+3^d t_d; trace_word 一致);
  F3 有理直線数 3,0,1,0 = π27(C)=1+χ6+χ20; F9 有理直線数 3,0,7,0 = π27(C²)。
  odd characteristic での zeta/L 予言の直接確認。
- **DSH stats10-verifier**: K3070 を 65/65 checks で独立確認; 有限 q でも全 55
  共分散・相関が正 (min cov 5/16 q=2 ds–tri; min corr ≈0.218404 q=3 tri–sixers)。
- 新ゲート ODDQ/* 3 → **826 ゲート / 503 テスト** (0 failed, OK)。
- 残り: K3072 独立検証・他 18 F3 クラス・45 接平面/72 sixers 直接カウント,
  E7/E8, Gassmann/分離能, 高次モーメント/base-change 相関, zeta pullback。


---

## 追記 (2026-12-24, 新ゴール round 7 / 丸 330–332): base-change autocorrelation と rational classes

詳細ログ: `research/log/2026-12-24-base-change-autocorrelation.md`。

- K3073: 10 自然集合 × d=2..12 の M_d=E[π_S(C^d)], A_d=E[π_S(C)π_S(C^d)] を計算。
  W(E6) の 25 類は rational (character table 全整数), exponent 360;
  **gcd(d,30)=1 (d=7,11) では power map が全 25 類を固定** → corr=1, A_d=E[X²]。
  **負相関 9 ケース** (d=5: tri45/int135/flags/pairs; d=9: lines27/int/pairs/flags;
  d=10: tri45)。d=9 ds36・tri45 は corr=0。符号 census: 99 pos / 2 zero / 9 neg。
  d=5 の非固定類は C15,C25; tri45/int135/flags はそこで π=0 ⇒ A_5=E[X²] だが
  M_5>1 のため Cov<0。q=2 でも負符号確認。
- DSH bc-verifier: all_ok True, 47/47 checks, 220 arrays 一致; 2 zero を指摘 → 修正。
- 新ゲート BCORR/* 3 → **829 ゲート / 506 テスト** (0 failed, OK)。
- 残り: base-change cross-scheme moments, 負相関パターン, 有限 q 符号, E7/E8,
  Gassmann/分離能, F3 拡張, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 8 / 丸 332–334): base-change cross-scheme correlations

詳細ログ: `research/log/2026-12-24-base-change-cross-correlations.md`。

- K3074: 100 順序対 (S,T) × d=2..12 の A_d(S,T)=E[π_S(C)π_T(C^d)] (1100 cells)。
  **993 positive / 14 zero / 93 negative**; 負は d=5 (38), d=9 (45), d=10 (10) のみ。
  d=5: tri45/int135/flags135 全列負, pairs351 8 列; d=9: lines27 全列, ds36 8 列 等;
  d=10: tri45 全列。最負 d=5 tri45→sixers72 −0.2869。d=7,11 は K3070 Haar 相関一致。
- DSH bc-cross-verifier: verdict PASS (all seven facts), failed_checks []。
- 新ゲート BCROSS/* 3 → **832 ゲート / 509 テスト** (0 failed, OK)。
- 残り: 負相関の構造的解釈・有限 q 符号・d 一般パターン, F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 9 / 丸 334–336): Adams power-map operators と負相関の起源

詳細ログ: `research/log/2026-12-24-adams-power-map-and-negative-covariance.md`。

- K3075: T_d f(C)=f(C^d) (d=2..12) の像サイズ/rank, A_d 整数行列
  (A_eA_d=A_{de}, rank=image), T_d π_S の既約分解 n_d(S) が負係数を持つこと
  (d=5: 全 10 集合で 4 個; χ24×2, χ64×2; min −31,−55,−55,−29) を計算。
  **Cov_d(S,T)=Σ_{j≠triv} m_1(S)_j n_d(T)_j** 全 1100 対で厳密; 最負相関
  d=5 tri45→sixers72 は χ20(+1)+χ24(−10)=−9。d=2 は負係数 74 でも全正相関。
- DSH adams-verifier: CONFIRMED (all seven claims, 0 mismatch; 12 pairs; 1100 cov)。
- 新ゲート ADAMS/* 3 → **835 ゲート / 512 テスト** (0 failed, OK)。
- 残り: 負相関の一般特徴づけ (Adams 像の負担い手の理由), F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 10 / 丸 336–338): base-change 相関の gcd-divisor 分類

詳細ログ: `research/log/2026-12-24-gcd-divisor-base-change-classification.md`。

- K3076: C^d=C^{gcd(d,360)} (rational classes, exponent 360) ⇒ 相関は 24 divisors
  g のみに依存。負 same g={5,9,10,15,18,45,90}; 負 cross g={5,9,10,15,18,20,40,45,90};
  g=20,40 は cross-only 負; g=45 最負 (same −0.250, cross −0.2949);
  g=360 all zero; g=1,2,3,4,6,8,12,24,30,60,120 は全て正。
- K3007 gcd-type monoid と整合; K3073/K3074 d=2..12 と完全一致。
- 新ゲート GCDBC/* 3 → **838 ゲート / 515 テスト** (0 failed, OK)。
- 残り: g ごと full matrix・g45 の担い手, g20/40 cross-only の解釈, F3 拡張,
  E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 11 / 丸 338–340): 配置点数の完全分布

詳細ログ: `research/log/2026-12-24-configuration-point-distributions.md`。

- K3085: 10 自然集合の X_S の全分布 P(X_S=k;q) を u=1/q の 4 次多項式で厳密計算。
  (当初 K3077 → 他レーン K3077/K3078 と衝突し K3079 → さらに他レーン K3079 と
  衝突し K3085 に再採番。)
  support 9,10,12,7,12,9,11,12,8,8; P(X=0) q=2 vs Haar; TV to Haar 24 q
  (q=2 .030〜.174; q=128 全 < .003); Haar moments 1..4 (例 sixers [1,5,55,1345],
  int [1,8,173,10043], sixerline [1,26,3066,825516])。
- DSH dist-verifier: PASS — all eight items; 2352 probs nonnegative; 240/240 sums;
  240 TV, 40 Haar + 40 q2 moments; 1212/1212 leaf values; symmetry exact。
- 新ゲート CFGDIST/* 3 → **841 ゲート / 518 テスト** (0 failed, OK)。
- 残り: 分布漸近 (TV rate), g45 担い手・g20/40, F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 12 / 丸 342–344): incidence operators の rank と整数 spectrum

詳細ログ: `research/log/2026-12-24-incidence-operators-spectra.md`。

- K3086: 11 W-同変 incidence/overlap maps の rank と A=M^TM スペクトル。
  rank21 maps: L→P 15¹,6²⁰; L→DS 192¹,12²⁰; S→P 1440¹,36²⁰; P→DS 2880¹,72²⁰;
  F135→P 75¹,30²⁰; SF432→P 240¹,96²⁰ — すべて image=1⊕χ20; kernel は補空間。
  S→L 96¹,36⁶,6²⁰ (full27); I135→P 3⁴⁵; F135→L 5²⁷; SF432→L 16²⁷; SF432→S 6⁷²。
- 新ゲート INCID/* 3 → **844 ゲート / 521 テスト** (0 failed, OK)。
- DSH incidence-verifier: PASS (no discrepancies; 17/17 objects, exact Bareiss/traces,
  equivariance all 11 maps, 14/14 structural cross-checks)。
- 残り: Hecke 代数全体・image 1+χ20 条件, 分布漸近, g45/g20/40, F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 13 / 丸 344–346): incidence operators の SNF と torsion

詳細ログ: `research/log/2026-12-24-incidence-snf-cokernel-torsion.md`。

- K3087: 11 incidence maps の整数 SNF。torsion は 4 maps のみ:
  L→DS `(Z/2)^14⊕Z/4`; S→L `(Z/3)^5⊕Z/18`; S→P 同 (+free Z^24);
  P→DS `(Z/2)^15⊕(Z/6)^5⊕Z/36` (order 9172942848)。他 7 maps は torsion-free。
  coker free rank / kernel rank は K3086 と整合。
- 新ゲート SNF/* 3 → **847 ゲート / 524 テスト** (0 failed, OK)。
- DSH snf-verifier: PASS (206/206 checks; sympy independent; SMT unimodular check)。
- 残り: torsion の解釈 (E6 lattice?), torsion-free との差, Hecke 代数, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 14 / 丸 348–350): TV 漸近展開と modular ranks

詳細ログ: `research/log/2026-12-24-tv-asymptotics-and-modular-ranks.md`。

- K3088: 分布 (K3085) から TV_S(q)=D1/q+D2/q²+D3/q³+D4/q⁴ を厳密計算;
  全 24 q で stored TV と一致。D1 表 (lines 1/16, ds 229/864, sixers 895/3456 等);
  q に依らない確率値 skew X=1, pairs X=6。
- K3087 addendum: modular ranks p=2,3,5,7,11,13; P→DS overlap 全エントリ偶数で
  mod2 rank0; rank drop = p-divisible invariants 数 (全 11 maps 一致)。
- 新ゲート TVASYM/* 3 + SNF modular 1 → **851 ゲート / 528 テスト** (0 failed, OK)。
- 残り: K3088 独立検証, torsion 解釈, modular geometry, Hecke 代数, g45/g20/40,
  F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 15 / 丸 350–352): 25×10 fingerprint matrix の rank/SNF

詳細ログ: `research/log/2026-12-24-character-fingerprint-matrix.md`。

- K3089: π_S(C) を並べた 25×10 matrix は rank7, SNF [1⁵,2²], cokernel torsion (Z/2)²。
  独立な整数関係はちょうど 3 本: pairs=int+skew, flags=int, dsline=sixerline。
  7-column basis も SNF 1⁵2²; 重複度行列は rank7, SNF 1⁷。
  rank mod2=5, mod3,5,7,11,13=7。
- 新ゲート FINGERPRINT/* 3 → **854 ゲート / 531 テスト** (0 failed, OK)。
- DSH fingerprint-verifier: CONFIRM (all 5 claims; sympy independent)。
- 残り: torsion (Z/2)² の由来, K3088 独立検証, torsion 解釈, g45/g20/40,
  F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 16 / 丸 352–354): fingerprint lattice の parity と saturation

詳細ログ: `research/log/2026-12-24-fingerprint-lattice-parity-saturation.md`。

- K3090: rank_F2(M)=5; all-even columns = sixers72, sixerline432, dsline432;
  mod2-only 関係 sixers72≡0, sixerline432≡0 が (Z/2)² torsion の源。
  w1=π_sixers/2, w2=π_sixerline/2 が明示的 torsion generators
  (B 座標 (1/2) のみ); saturated basis (lines,ds,tri,int,skew,sixers/2,
  sixerline/2) は SNF 1⁷、index [Sat:L]=4。
- 新ゲート SATUR/* 3 → **857 ゲート / 534 テスト** (0 failed, OK)。
- 残り: 偶数性の幾何的理由, torsion の W-加群解釈, Hecke 代数, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 17 / 丸 354–356): W(E6) 指標表の mod p rank

詳細ログ: `research/log/2026-12-24-char-table-modular-ranks.md`。

- K3091: 25×25 character table の rank_Fp: 2→6, 3→12, 5→23, p≥7→25
  = p-regular classes 数 (Brauer 理論の直接確認); nullity 19,13,2,0,0,0。
  all-divisible schemes: p=2 のみ sixers72/sixerline432/dsline432; p=3,5 は無し。
  multiplicity vector mod p ∈ left nullspace ⟺ all fixed counts div p。
- 新ゲート MODRANK/* 3 → **860 ゲート / 537 テスト** (0 failed, OK)。
- 残り: mod2 nullspace 明示形/decomposition matrix, torsion W-加群解釈,
  Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 18 / 丸 356–358): mod-p fixed-point congruence と p-regular part

詳細ログ: `research/log/2026-12-24-modp-fixed-point-congruence.md`。

- K3092: any permutation character で π_S(g)≡π_S(g_{p'}) mod p (p-group orbit lemma)、
  10 集合×25 類×p=2,3,5,7,11,13 で例外0。mod-p rows は p-regular part のみに依存:
  fibers 6,12,23,25,25,25; distinct rows 6,11,22,24,24,24;
  p3 {C3,C4}, p5/7/11/13 {C12,C13} collisions。
  **Z 上 fixed-count rows 24 (C12=C13 のみ衝突)** だが cycle type は 25 類分離
  (sixers ct が C12=[6^12], C13=[12^6] を区別)。fingerprint 分離能と cycle-type
  分離能の区別を明記。
- 新ゲート MODCONG/* 3 → **863 ゲート / 540 テスト** (0 failed, OK)。
- 残り: C12=C13 の表現論的解釈, decomposition matrix, torsion W-加群解釈,
  Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 19 / 丸 358–360): C12/C13 separation gap

詳細ログ: `research/log/2026-12-24-c12-c13-separation-gap.md`。

- K3093: π_S(C12)=π_S(C13) 全 10 schemes (tri45=1, 他0) だが全 10 schemes の
  cycle type は C12≠C13 → cycle-type 分離 25/25 は fixed-count 24/25 より強い。
  δ=χ(C12)−χ(C13) は gcd2・18/25 非零・全 m_S と直交 (dim18 orth complement)。
  対照 C3/C4 mod3 collision は π差12 (5 schemes)・column gcd4 (not3)。
- 新ゲート C12C13/* 3 → **866 ゲート / 543 テスト** (0 failed, OK)。
- 残り: C12/C13 の理由, decomposition matrix, torsion W-加群解釈, Hecke 代数,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 20 / 丸 360–362): k-subset schemes

詳細ログ: `research/log/2026-12-24-subset-scheme-separation.md`。

- K3094: k-subset fixed count F_{S,k}(C)=[t^k]∏(1+t^L); k=1=basic π_S (24 distinct)。
  basic+F_{S,k} は F_k(C12)≠F_k(C13) のとき全25分離; min k = lines6, ds3, tri2,
  sixers6, int3, skew6, pairs3, flags3, sixerline6, dsline6。
  全 k union = cycle-type distinct (20,24,24,25,23,23,20,23,20,20)。
  power set 2^{#cycles} も C12/C13 分離。
- 新ゲート SUBSET/* 3 → **869 ゲート / 546 テスト** (0 failed, OK)。
- 残り: C12/C13 表現論的理由, multi-subset schemes, torsion W-加群解釈,
  Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 21 / 丸 362–364): W(E6) 指標表の SNF

詳細ログ: `research/log/2026-12-24-character-table-snf.md`。

- K3095: 25×25 character table の整数 SNF [1⁶,2⁶,6⁴,12²,24³,72,144,720,51840];
  |det|=2⁴¹3¹⁹5²=63895999874124585369600; 最大 invariant=|W|=51840;
  p-divisible 数 = nullity (19,13,2,0); transpose も同じ SNF。
- 新ゲート CHTSNF/* 3 → **872 ゲート / 549 テスト** (0 failed, OK)。
- 残り: SNF の表現論的意味, C12/C13 の理由, torsion W-加群解釈, Hecke 代数,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 22 / 丸 364–366): permutation-character lattice の discriminant 37

詳細ログ: `research/log/2026-12-24-permutation-character-lattice-discriminant-37.md`。

- K3096: 10 π_S の character inner product Gram H=mᵀm は rank7, SNF [1⁶,37],
  discriminant 37 (37∤|W(E6)|); basis Gram det37; 7-column subsets 120中
  10 bases・110 dependent; m の 7×7 minors 370個 ±1, 二乗和370=10·37;
  trace124。
- 新ゲート PCGRAM/* 3 → **875 ゲート / 552 テスト** (0 failed, OK)。
- 残り: 37 の起源, C12/C13 の理由, torsion W-加群解釈, Hecke 代数, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 23 / 丸 366–368): W(E6) representation ring

詳細ログ: `research/log/2026-12-24-representation-ring-tensor-sym-alt.md`。

- K3097: FS all +1; 325 tensor pairs, 3352 nonzero entries; 51 irreducible tensor
  products = 49 tautological + 2 non-trivial (χ6⊗χ10=χ60); χ6²=1+15+20,
  Sym²6=1+20, Λ²6=15; Sym²/Λ² all 25.
- 新ゲート REPRING/* 3 → **878 ゲート / 555 テスト** (0 failed, OK)。
- 残り: 37 の起源, C12/C13 の理由, torsion W-加群解釈, Hecke 代数, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 24 / 丸 368–370): explicit 37-torsion generator

詳細ログ: `research/log/2026-12-24-explicit-37-torsion-generator.md`。

- K3098: g=[10,10,10,10,15,14,29,15,18,18] primitive; w=[94,79,55,−42,−16,1,0,0,1,0]
  with H w=37g; rank_F37(H)=6, rank_F37([H|g])=7 ⇒ g∉im(H);
  SNF [1⁶,37] ⇒ [g] generates Z/37 torsion; g satisfies scheme relations。
- 新ゲート TORS37/* 3 → **881 ゲート / 558 テスト** (0 failed, OK)。
- 残り: g の意味/37 の起源, C12/C13, torsion W-加群解釈, Hecke 代数, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 25 / 丸 370–372): 120 k-subset scheme characters の格子

詳細ログ: `research/log/2026-12-24-subset-scheme-lattice.md`。

- K3100: 120 F_{S,k} を 25 既約に分解 → rank25, SNF [1²⁴,2] で Z^25 の
  index2 部分格子; rank mod2=24, mod3,5,7=25; 唯一の mod2 relation は 17 irreps;
  basic 7-dim span に入る F は 120 中 11 個のみ (10 k=1 + lines27 k=2 = pairs351)。
- 新ゲート SSUBLAT/* 3 → **884 ゲート / 561 テスト** (0 failed, OK)。
- 残り: mod2 relation R の意味, index2 torsion generator, multi-subset schemes,
  g の意味/37 の起源, C12/C13, torsion W-加群解釈, Hecke 代数, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 26 / 丸 372–374): multiset schemes と index-2 格子

詳細ログ: `research/log/2026-12-24-multiset-scheme-lattice.md`。

- K3101: 120 multiset characters も rank25, SNF [1²⁴,2]; 唯一の mod2 relation は
  subset と同じ R (17 irreps); basic span 11 個も同一; 両者同じ格子
  L={v∈Z²⁵: Σ_{i∈R} v_i≡0 mod2}; e_2 (6次元既約) が 2-torsion generator (e_2∉L,
  2e_2∈L)。
- 新ゲート MSUBLAT/* 3 → **887 ゲート / 564 テスト** (0 failed, OK)。
- 残り: R の意味, e_2 の幾何的意味, exterior power schemes, g の意味/37 の起源,
  C12/C13, torsion W-加群解釈, Hecke 代数, 分布漸近, g45/g20/40, F3 拡張,
  E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 27 / 丸 374–376): R は character table の mod2 relation

詳細ログ: `research/log/2026-12-24-r-mod2-character-relation.md`。

- K3102: R (17 irreps) は **Σ_{i∈R} χ_i(C)≡0 mod2 が全 25 類で成立**する
  character table の mod2 left nullspace (dim19) の元。complement 8 irreps
  {0,1,9,18,19,20,22,23}。よって index2 lattice の parity 条件は既約指標の
  mod2 関係に由来。
- 新ゲート RMOD2/* 3 → **890 ゲート / 567 テスト** (0 failed, OK)。
- 残り: R の 17 項選択の理由, e_2 の幾何的意味, exterior power schemes,
  g の意味/37 の起源, C12/C13, torsion W-加群解釈, Hecke 代数, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 28 / 丸 376–378): ordered-tuple schemes の格子

詳細ログ: `research/log/2026-12-24-ordered-tuple-scheme-lattice.md`。

- K3103: all ordered tuples π^k と distinct ordered tuples (π)_k (k=1..12) は
  同じ rank23・SNF [1²¹,3,30]・index90 の格子 (support all25, mod p ranks
  22,21,22,23,23)。subset/multiset の rank25/index2 と対照。
- 新ゲート OTUPLAT/* 3 → **893 ゲート / 570 テスト** (0 failed, OK)。
- 残り: ordered lattice の直交補空間 dim2, R の 17 項選択の理由, e_2 幾何,
  exterior power schemes, g の意味/37 の起源, C12/C13, torsion W-加群解釈,
  Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 29 / 丸 378–380): 全 exterior/symmetric power schemes

詳細ログ: `research/log/2026-12-24-full-exterior-symmetric-lattice.md`。

- K3104: 全 k=1..|S| の exterior powers (subset counts) と symmetric powers
  (multiset counts) は各1881 chars; どちらも rank25, SNF [1²⁴,2] の同じ index2
  R-parity 格子のまま (高次でも 2-torsion は消えない)。ordered tensor powers
  (K3103) の rank23/index90 と対照。
- 新ゲート FULLEXT/* 3 → **896 ゲート / 573 テスト** (0 failed, OK)。
- 残り: exterior/symmetric lattice 不変性の理由, Schur functors, ordered lattice の
  直交補空間 dim2, R の 17 項選択の理由, e_2 幾何, g の意味/37 の起源, C12/C13,
  torsion W-加群解釈, Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 30 / 丸 380–382): ordered-tuple lattice の直交補空間

詳細ログ: `research/log/2026-12-24-ordered-tuple-orthogonal-complement.md`。

- K3105: rank23 ordered-tuple lattice の直交補空間 dim2; integer basis v1 (support9),
  v2 (support21) primitive (2×2 minors gcd1); Gram [[9,9],[9,30]], det=189=3³·7;
  全 120 π^k, 全 120 (π)_k, basic 10 π_S に直交。
- 新ゲート OTORTH/* 3 → **899 ゲート / 576 テスト** (0 failed, OK)。
- 残り: v1,v2 の意味/Gram 189 の起源, exterior/symmetric lattice 不変性の理由,
  R の 17 項選択の理由, e_2 幾何, g の意味/37 の起源, C12/C13, torsion W-加群解釈,
  Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 31 / 丸 382–384): Hecke algebra 次元 848

詳細ログ: `research/log/2026-12-24-hecke-algebra-dimension.md`。

- K3106: V=⊕_{10 sets} C[S] dim1881; 既約重複度 M_i=[11,11,2,6,20,4,7,4,9,2]
  (10 irreps; Σ=76); dim End_W(V)=ΣM_i²=848 = Gram H の全 entries の和;
  center dim10; 11 incidence maps はこの Hecke algebra の元。
- 新ゲート HECKE/* 3 → **902 ゲート / 579 テスト** (0 failed, OK)。
- 残り: 11 incidence maps が生成する部分代数の次元/積構造, v1,v2 の意味,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 32 / 丸 384–386): V の isotypic decomposition と center

詳細ログ: `research/log/2026-12-24-isotypic-decomposition-center.md`。

- K3107: isotypic 次元 [11,66,30,90,400,96,210,240,576,162] (sum1881); center dim10;
  中心 idempotent の rank=trace=isotypic 次元; M_1=11 = V 上の W-orbit 数
  (pairs351 のみ2 orbits=int135+skew216, 他9 sets transitive)。
- 新ゲート ISOCTR/* 3 → **905 ゲート / 582 テスト** (0 failed, OK)。
- 残り: 中心 idempotents 明示行列/class sums, 11 incidence maps が生成する部分代数,
  v1,v2 の意味, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  C12/C13, torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 33 / 丸 386–388): trace が説明する分散 (η²)

詳細ログ: `research/log/2026-12-24-trace-conditional-variance.md`。

- K3110: 条件付き平均 E[X_S|t] の相関比 η² を Haar / q=2 で計算:
  Haar .313–.885, q=2 .412–.967; sixerline/dsline 最大, ds36 最小;
  線形 R² はずっと小さい (ds/tri Haar R²=0) ⇒ trace との関係は強く非線形。
  conditional means を全 trace 値で保存; flags=int, sixerline=dsline。
- 新ゲート ETATRACE/* 3 → **908 ゲート / 585 テスト** (0 failed, OK)。
- 残り: 他の class 不変量での分散分解, conditional distribution 完全形,
  中心 idempotents 明示行列, 11 incidence maps 部分代数, v1/v2 の意味,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 34 / 丸 388–390): reflection representation の λ-ring

詳細ログ: `research/log/2026-12-24-reflection-lambda-ring.md`。

- K3112: **true reflection V=χ6(row3)** の Λ^k V (k=1..6) は全て既約
  (rows [3,6,9,5,2,0] = χ6, χ15, χ20, χ15', χ6', sign); Sym^k V (k≤6) の分解
  (Sym²=1+χ20 等); 27 lines = V+Sym²V = 1+χ6(row3)+χ20(row11)。
  (初版 row2 は sign⊗row3; hecke-verifier 指摘で row3 修正。)
- 新ゲート REFLAM/* 3 → **911 ゲート / 588 テスト** (0 failed, OK)。
- 残り: 他の既約の λ-ring/Schur functors, 中心 idempotents 明示行列,
  11 incidence maps 部分代数, v1/v2 の意味, exterior/symmetric lattice 不変性の
  理由, g の意味/37 の起源, C12/C13, torsion W-加群解釈, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 35 / 390–392): End_W(V) の中心 idempotents

詳細ログ: `research/log/2026-12-24-central-idempotents-hecke.md`。

- K3113: 全25類 real (g^{-1}~g); 10 既約の primitive central idempotents
  e_i=(d_i/|W|)Σ_C|C|χ_i(C)C の 25 類 class-sum 係数 (10×25 exact rational) を保存;
  Σ e_i = V-support projector; character orthogonality; rank=M_i d_i を検証。
- 新ゲート CENTIDEM/* 3 → **914 ゲート / 591 テスト** (0 failed, OK)。
- 残り: group algebra center dim25 と V-center dim10 の kernel, e_i の V 上行列,
  11 incidence maps 部分代数, v1/v2 の意味, exterior/symmetric lattice 不変性の
  理由, g の意味/37 の起源, C12/C13, torsion W-加群解釈, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 36 / 392–394): order vs trace 条件付き分散

詳細ログ: `research/log/2026-12-24-order-vs-trace-conditional-variance.md`。

- K3115: Haar で order>trace は ds36/tri45 のみ; q=2 は ds/tri/int/flags;
  joint (trace,order) は21 buckets (衝突 C4/C18, C7/C12/C21, C10/C22);
  η²_joint≥max(all) 全 regime。
- 新ゲート ETAORD/* 3 → **917 ゲート / 594 テスト** (0 failed, OK)。
- 残り: 他の class 不変量での分散分解, group algebra center kernel, e_i の V 上行列,
  11 incidence maps 部分代数, v1/v2 の意味, exterior/symmetric lattice 不変性の
  理由, g の意味/37 の起源, C12/C13, torsion W-加群解釈, 分布漸近,
  g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 37 / 394–396): Z(C[W]) → End_W(V) の kernel/image

詳細ログ: `research/log/2026-12-24-center-map-kernel-image.md`。

- K3116: center dim25 = image10 + kernel15; absent 15 irreps rows
  [0,2,4,5,7,9,10,12,14,16,18,19,21,22,24] (degrees [1,6,10,15,15,20,20,24,
  30,60,60,64,80,81,90]); kernel projector e_ker=1−e_support の class-sum 係数
  (C1=587/864); e_i の V 上 rank present M_i d_i/absent0。
- 新ゲート CTRKER/* 3 → **920 ゲート / 597 テスト** (0 failed, OK)。
- 残り: absent 個別 e_j 係数, e_i の V 上行列, 11 incidence maps 部分代数,
  v1/v2 の意味, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  C12/C13, torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 38 / 396–398): reflection V の Schur functors

詳細ログ: `research/log/2026-12-24-reflection-schur-functors.md`。

- K3117: true row3 の S_λ(V) for λ⊢2,3,4; S_(2,1)=χ6(row3)+χ64(row20) (dim70),
  S_(2,2)=1+χ20+χ24+χ60
  (dim105), S_(3,1)=χ15+χ20+χ30+χ64+χ81 (dim210), S_(2,1,1)=χ15+χ90 (dim105),
  S_(1^4)=χ15(row5); dims hook-content 一致。
- 新ゲート REFSCHUR/* 3 → **923 ゲート / 600 テスト** (0 failed, OK)。
- 残り: n≥5 Schur functors, v1/v2 の意味, exterior/symmetric lattice 不変性の理由,
  g の意味/37 の起源, C12/C13, torsion W-加群解釈, 分布漸近, g45/g20/40,
  F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 39 / 398–400): v1,v2 の Fourier 像

詳細ログ: `research/log/2026-12-24-orthogonal-complement-class-functions.md`。

- K3118: v1 ↦ −9δ_C14, v2 ↦ −36δ_C12+6δ_C13−9δ_C14; W は {C14} と {C12,C13}
  の2方向; C14 は全 π=0, C12/C13 は同一 fixed-count 行; |C12|=720, |C13|=4320,
  720·36=4320·6=25920 (size-balanced)。
- 新ゲート OTDUAL/* 3 → **926 ゲート / 603 テスト** (0 failed, OK)。
- 残り: v1,v2 の幾何的意味, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 40 / 400–402): ordered-tuple span の特徴付け

詳細ログ: `research/log/2026-12-24-ordered-tuple-span-characterization.md`。

- K3119: ordered-tuple chars の real span は `{f∈R²⁵ : f(C14)=0, f(C12)=f(C13)}`
  (rank23, codim2); saturation basis 22 e_C + e_C12+e_C13; index90。
- 新ゲート OTSPAN/* 3 → **929 ゲート / 606 テスト** (0 failed, OK)。
- 残り: v1,v2 の幾何的意味, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 41 / 402–404): C12,C13,C14 が不可視な理由

詳細ログ: `research/log/2026-12-24-invisible-classes-signature.md`。

- K3120: C14 は唯一の all-zero row; C12,C13 は唯一の重複 row ペア;
  ordered-tuple chars は row のみの関数 ⇒ C14 無視・C12/C13 不区別。
  subset は tri45 k=2 (4 vs0)・k=3 (C14=3) で分離 (最小 k)。
- 新ゲート INVCLASS/* 3 → **932 ゲート / 609 テスト** (0 failed, OK)。
- 残り: C14/C12/C13 の幾何的意味, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 42 / 404–406): 高次 cumulants の正値性

詳細ログ: `research/log/2026-12-24-higher-cumulants-positivity.md`。

- K3121: single κ3,κ4 (Haar/q2) 全て正; 全220 mixed third cumulants が
  Haar・q2 両方で厳密に正 (zeros/negatives 0)。
- 新ゲート CUMUL/* 3 → **935 ゲート / 612 テスト** (0 failed, OK)。
- 残り: 高次 cumulants の一般証明, mixed fourth, C14/C12/C13 の幾何的意味,
  11 incidence maps 部分代数, e_i の V 上行列, exterior/symmetric lattice
  不変性の理由, g の意味/37 の起源, torsion W-加群解釈, 分布漸近, g45/g20/40,
  F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 43 / 406–408): C12,C13,C14 の幾何的意味

詳細ログ: `research/log/2026-12-24-c12-c13-c14-coxeter-regular.md`。

- K3122: true reflection V=χ6(row3) の charpoly: C13=Φ3Φ12 (Coxeter; order12,
  trace0), C12=Φ3Φ6² (C13²=C12; Coxeter²; order6), C14=Φ9=t⁶+t³+1
  (全固有値 primitive9; regular order9; C14³=C11, C14⁹=1)。
- 新ゲート COXREG/* 3 → **938 ゲート / 615 テスト** (0 failed, OK)。
- 残り: C14/C12/C13 の幾何への含意, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 44 / 408–410): mixed fourth cumulants の全正値性

詳細ログ: `research/log/2026-12-24-mixed-fourth-cumulants.md`。

- K3123: 全715 mixed fourth cumulants が Haar/q2 両方で厳密に正
  (Haar min57/max811530; q2 min1561/256≈6.0977, max3248251/128≈25377);
  K3121 と合わせ 1–4次 joint cumulants 全正。
- 新ゲート CUMUL4/* 3 → **941 ゲート / 618 テスト** (0 failed, OK)。
- 残り: 高次 cumulants 全正の一般証明, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 45 / 410–412): Coxeter / regular9 の作用プロファイル

詳細ログ: `research/log/2026-12-24-coxeter-action-profiles.md`。

- K3124: C13=Coxeter orbit数 [3,4,7,6,13,18,31,13,36,36]; C12=Coxeter²
  [5,8,13,12,25,36,61,25,72,72]; C14=regular9 は tri45 以外 free (all 9),
  tri45 のみ 9⁴3³; C13/C14 same orbit counts on lines/ds/tri。
- 新ゲート COXPROF/* 3 → **944 ゲート / 621 テスト** (0 failed, OK)。
- 残り: Coxeter/regular orbit の幾何応用, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 46 / 412–414): Coxeter/regular9 の Burnside 検算

詳細ログ: `research/log/2026-12-24-coxeter-burnside-checks.md`。

- K3125: C13/C12/C14 の全 power の固定点数表を計算し、Burnside 平均が
  K3124 orbit 数と全 30 cases で一致; C13 lines powers [27,0,0,3,0,0,3,0,0,3,0,0].
- 新ゲート COXBURN/* 3 → **947 ゲート / 624 テスト** (0 failed, OK)。
- row3-verifier partial: K3112/K3117 CONFIRM; K3118–K3124 未完了 (subagent failed, PI_AI_ERROR)。
- 残り: Coxeter/regular の幾何応用, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 47 / 414–416): Coxeter 固定平面と regular9 の 3-cycles

詳細ログ: `research/log/2026-12-24-coxeter-fixed-plane-geometry.md`。

- K3128: C13 は唯一の tritangent plane を固定・line 0; lines [12,12,3] の唯一の
  3-cycle がその平面の3線。C12 も同じ平面を固定 (lines [6⁴,3])。
  C14 は平面/line 固定せず; tri45 [9⁴,3³] の9点は C14³=C11 の固定点 (C11 は
  tri45=9, lines0); lines [9³]。
- 新ゲート COXGEO/* 3 → **950 ゲート / 627 テスト** (0 failed, OK)。
- 残り: 固定平面の明示同定, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 48 / 416–418): explicit Coxeter element と固定 plane

詳細ログ: `research/log/2026-12-24-explicit-coxeter-element-fixed-plane.md`。

- K3129: e6 generators random product p (order12, lines [12,12,3]) は唯一の
  固定 plane index41 (lines [9,14,15]) を持ち、その3線=唯一の3-cycle;
  p² (C12) も同じ plane; q (order9 regular) fixed plane0, planes [9⁴,3³],
  q³ が固定する9 planes=3-cycle planes。
- 新ゲート EXCOX/* 3 → **953 ゲート / 630 テスト** (0 failed, OK)。
- 残り: plane41 の幾何的特徴, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 49 / 418–420): tritangent plane 固定点の二重数え上げ

詳細ログ: `research/log/2026-12-24-tritangent-plane-incidence.md`。

- K3130: W は45 planes に推移的; pairs |C|f_C は45で割れ、C13=96/plane, C12=16,
  C11=16, C14=0; Burnside Σ=51840; 固定 plane を持つ類20。
- 新ゲート TRIPLANE/* 3 → **956 ゲート / 633 テスト** (0 failed, OK)。
- 残り: 固定 plane incidence の個別対応, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 49 追加 / 420–422): tritangent plane graph は SRG(45,12,3,3)

詳細ログ: `research/log/2026-12-24-tritangent-plane-graph.md`。

- K3131: 45 planes の line 共有 graph は **SRG(45,12,3,3)**: 各 line は5 planes,
  degree12, λ=μ=3, A²=9I+3J, edges/triangles=270, trace 0,540,1620,
  spectrum 12¹3²⁰(−3)²⁴; GQ(4,2) point graph。
- 新ゲート TRIGRAPH/* 3 → **959 ゲート / 636 テスト** (0 failed, OK)。
- 残り: GQ(4,2) subconstituents/code, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 50 / 422–424): plane41 の局所・距離2部分グラフ

詳細ログ: `research/log/2026-12-24-gq-local-subconstituent.md`。

- K3132: local graph at plane41 = 3 個の K4 (line9/14/15 の groups);
  distance2 = 32 vertices, 9-regular, 144 edges, 288 triangles,
  common-neighbor dist {0:16,2:288,3:192}。K3131 の GQ 表記を GQ(4,2) に訂正。
- 新ゲート GQLOCAL/* 3 → **962 ゲート / 639 テスト** (0 failed, OK)。
- 残り: plane41 stabilizer の distance2 orbit 分解, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 51 / 424–426): tritangent graph は distance-transitive (rank 3)

詳細ログ: `research/log/2026-12-24-tritangent-distance-transitive.md`。

- K3137: W(E6) 51840 を列挙、plane41 stabilizer 1152; orbits {1,12,32};
  N=12, distance2=32 に推移的; rank3; intersection array {12,8;1,3}。
- 新ゲート TRIDIST/* 3 → **965 ゲート / 642 テスト** (0 failed, OK)。
- 残り: stabilizer の内部構造, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 52 / 426–428): plane41 stabilizer H≅W(F4), K≅W(D4)

詳細ログ: `research/log/2026-12-24-plane-stabilizer-wf4.md`。

- K3140: H order1152 ≅ W(F4) (order distribution/classes25/center2 一致),
  K order192 ≅ W(D4) (distribution/classes13 一致); H orbits [24,3],
  K orbits [8,8,8,1,1,1]; H→S3 全射, kernel K。
- 新ゲート WF4STAB/* 3 → **968 ゲート / 645 テスト** (0 failed, OK)。
- 残り: explicit isomorphism, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 53 / 428–430): H の24-line orbit = F4 short roots

詳細ログ: `research/log/2026-12-24-wf4-short-root-identification.md`。

- K3141: H24 の cycle-type 19 types が W(F4) short roots と完全一致;
  K24 の 8 types が long-root W(D4) short roots と一致; orbits 8+8+8。
- 新ゲート WF4SHORT/* 3 → **971 ゲート / 648 テスト** (0 failed, OK)。
- 残り: 24 lines ↔24 short roots の explicit bijection, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 54 / 430–432): line–tritangent incidence rank21 SNF [1²¹]

詳細ログ: `research/log/2026-12-24-line-tritangent-incidence.md`。

- K3142: B 27×45; rank21, SNF[1²¹]; right kernel24=χ24(row13), left/coker6=χ6(row3),
  image=1+χ20; BBᵀ=5I+Schläfli, spectrum15¹6²⁰0⁶, traces135,945。
- 新ゲート LINPLANE/* 3 → **974 ゲート / 651 テスト** (0 failed, OK)。
- 残り: B の W-equivariant structure, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 55 / 432–434): 10自然集合の line-incidence matrix atlas

詳細ログ: `research/log/2026-12-25-incidence-atlas.md`。

- K3143: ds36 rank21 SNF[1⁶,2¹⁴,4] index2¹⁶ (mod2 rank6); sixers72 rank27
  SNF[1²¹,3⁵,18] coker order4374 (mod2 26, mod3 21); int/skew/pairs [1²⁶,2];
  flags/sixerline/dsline 1²⁷; tri45 1²¹。
- 新ゲート INCATLAS/* 3 → **977 ゲート / 654 テスト** (0 failed, OK)。
- 残り: ds36/sixers torsion の W-加群意味, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 56 / 434–436): incidence kernel/cokernel の W(E6)-加群構造

詳細ログ: `research/log/2026-12-25-incidence-kernel-modules.md`。

- K3144: ds36 ker=row8 coker=row3; tri45 ker=row13 coker=row3;
  sixers72 ker=row8+row15; int135/flags ker=row11+row13+row20;
  skew216 ker=row8+11+15+17+20; pairs351/sixerline kernels。
- 新ゲート KERMOD/* 3 → **980 ゲート / 657 テスト** (0 failed, OK)。
- 残り: integral torsion の W-加群構造, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 57 / 436–438): line-incidence の Gram 行列は I,J,A_Schläfli の多项式

詳細ログ: `research/log/2026-12-25-incidence-gram-polynomials.md`。

- K3145: ds36 10I+6J+2A; tri45 5I+A; sixers72 11I+5J−5A; int135 10I+A;
  skew216 15I+J−A; pairs351 25I+J; flags 5I; sixerline/dsline 16I;
  spectra 192/12/0, 15/6/0, 96/36/6, 20/11/5, 32/14/20, 52/25 等。
- 新ゲート GRAMPOLY/* 3 → **983 ゲート / 660 テスト** (0 failed, OK)。
- 残り: integral torsion の W-加群構造, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 58 / 438–440): tritangent graph の clique 構造

詳細ログ: `research/log/2026-12-25-tritangent-cliques.md`。

- K3146: K3=270, K4=135, K5=27; 27 K5 = line の5 planes; maximal cliques は
  27個の K5 のみ; 全 edge が unique K5 に属す。
- 新ゲート TRICLIQUE/* 3 → **986 ゲート / 663 テスト** (0 failed, OK)。
- 残り: GQ(4,2) ovoid/spread, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 59 / 440–442): GQ(4,2) の ovoid 200個 と spread 不在

詳細ログ: `research/log/2026-12-25-gq-ovoids-spreads.md`。

- K3148: ovoid 200個; W-orbits 40+160 (stabilizer 1296/324); 各 plane に
  8+32=40 ovoid; spread 0 (exact cover 全探索)。
- 新ゲート GQOVOID/* 3 → **989 ゲート / 666 テスト** (0 failed, OK)。
- 残り: 40-orbit ovoid の特徴付け, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 60 / 442–444): GQ(4,2) ovoid 2 orbit の stabilizer 構造

詳細ログ: `research/log/2026-12-25-ovoid-stabilizers.md`。

- K3149: 40-orbit stabilizer order1296 (plane orbits9+36), 160-orbit order324
  (9+9+27); 両方9 points/27 lines に推移的; order distributions も記録。
- 新ゲート GQOVSTAB/* 3 → **992 ゲート / 669 テスト** (0 failed, OK)。
- 残り: stabilizer 1296/324 の同定, 40-orbit ovoid の特徴付け, 11 incidence maps
  部分代数, e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の
  起源, torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 61 / 444–446): GQ(4,2) ovoid stabilizer 2群の group invariants

詳細ログ: `research/log/2026-12-25-ovoid-stabilizer-invariants.md`。

- K3150: S_40 (1296): center1, derived648, C2, 18 classes, exp12;
  S_160 (324): center1, derived81, C2×C2, 17 classes, exp9; class sizes も記録。
- 新ゲート GQOVINV/* 3 → **995 ゲート / 672 テスト** (0 failed, OK)。
- 残り: stabilizer 1296/324 の同型 type, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 62 / 446–448): GQ(4,2) ovoid 200個の intersection numbers

詳細ログ: `research/log/2026-12-25-ovoid-intersections.md`。

- K3152: 40-orbit same {1×27,3×12}, other {0×40,2×108,6×12};
  160-orbit same {0×21,1×81,3×30,4×27}, other {0×10,2×27,6×3};
  global 0:3280,1:7020,2:4320,3:2640,4:2160,6:480。
- 新ゲート GQOVINT/* 3 → **998 ゲート / 675 テスト** (0 failed, OK)。
- 残り: triple intersections/ovoid graph, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 63 / 448–450): 40-orbit ovoids は SRG(40,12,2,4) = GQ(3,3) point graph

詳細ログ: `research/log/2026-12-25-ovoid40-srg.md`。

- K3153: 40-orbit 内 intersection=3 adjacency で degree12, λ=2, μ=4,
  A²=−2A+8I+4J, traces0,480,960, spectrum12¹2²⁴(−4)¹⁵; GQ(3,3) point graph。
- 新ゲート GQOVSRG40/* 3 → **1001 ゲート / 678 テスト** (0 failed, OK)。
- 残り: SRG(40,12,2,4) の subconstituents/aut, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 64 / 450–452): SRG(40,12,2,4) の subconstituents

詳細ログ: `research/log/2026-12-25-srg40-subconstituents.md`。

- K3155: local graph=4K3; distance2=27 vertices 8-regular, 108 edges,
  36 triangles, common dist {0:27,1:108,3:216}; not SRG。
- 新ゲート GQ40SUB/* 3 → **1004 ゲート / 681 テスト** (0 failed, OK)。
- 残り: distance2 graph の spectrum/27 lines との関係, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 65 / 452–454): SRG(40) の distance2 graph = Schläfli − 9 line-triangles

詳細ログ: `research/log/2026-12-25-srg40-distance2-schlafli.md`。

- K3157: 27 distance2 ovoids は plane p ごと3個の9 groups; B ≅ Schläfli−9K3
  (explicit bijection witness); degree8, edges108, triangles36, traces0,216,216;
  groups は plane triangles に置換 (witness 8-cycle+fixed)。
- 新ゲート GQ40D2SCHLAFLI/* 3 → **1007 ゲート / 684 テスト** (0 failed, OK)。
- 残り: canonical bijection, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 66 / 454–456): group-preserving distance2 isomorphism はちょうど3個

詳細ログ: `research/log/2026-12-25-srg40-canonical-isomorphism.md`。

- K3158: 各 group p→同じ plane p の3 lines に写す distance2≅Schläfli−9K3 の
  graph isomorphism がちょうど3個 (backtracking); 3個とも bijection/edge iso/group。
- 新ゲート GQ40CANON/* 3 → **1010 ゲート / 687 テスト** (0 failed, OK)。
- 残り: 3 iso の関係/全 iso 数, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 67 / 456–458): 3 iso は order3 W(E6) 要素 (C11) の torsor

詳細ログ: `research/log/2026-12-25-srg40-torsor-order3-c11.md`。

- K3159: pair 合成 s=iso_j∘iso_i^{-1} は order3; {s,s²}; s line 3⁹=O planes,
  9 planes 固定, 45 planes 9fixed+12×3; s∈W(E6), class C11。
- 新ゲート GQ40TORSOR/* 3 → **1013 ゲート / 690 テスト** (0 failed, OK)。
- 残り: s の共役位置/幾何的意味, 全 iso 数, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 68 / 458–460): Aut(distance2)=Aut(S)=S_40 order1296; 全 isos1296

詳細ログ: `research/log/2026-12-25-srg40-automorphisms.md`。

- K3160: |Aut(B)|=|Aut(S)|=1296=S40; S40 transitive/faitful on 27; total isos
  1296, group-preserving3。
- 新ゲート GQ40AUT/* 3 → **1016 ゲート / 693 テスト** (0 failed, OK)。
- 残り: Aut=S40 の純粋証明, s (C11) の共役位置, 11 incidence maps 部分代数,
  e_i の V 上行列, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源,
  torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
  zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 69 / 460–462): S_40 の200 ovoids への orbits

詳細ログ: `research/log/2026-12-25-s40-orbits-200-ovoids.md`。

- K3161: 7 orbits; (intersection,size)=(9,1),(3,12),(1,27),(2,108),
  (6,12),(0,4),(0,36); intersection0 のみ4+36 split; stabilizer orders も記録。
- 新ゲート GQ40S40ORB/* 3 → **1019 ゲート / 696 テスト** (0 failed, OK)。
- 残り: 4/36-orbit の特徴付け, Aut=S40 の純粋証明, s (C11) の共役位置,
  11 incidence maps 部分代数, e_i の V 上行列, exterior/symmetric lattice 不変性の理由,
  g の意味/37 の起源, torsion W-加群解釈, 分布漸近, g45/g20/40, F3 拡張, E7/E8,
  Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 70 / 462–464): 200 ovoids は40個の parallel classes に分解

詳細ログ: `research/log/2026-12-25-ovoid-parallel-classes.md`。

- K3165: 40-orbit O + S40 disjoint 4-orbit = 5 disjoint ovoids (45 planes分割);
  W-orbit で40 classes; 各 class 1×40-orbit+4×160-orbit; 各 ovoid が1 class。
- 新ゲート GQ40PAR/* 3 → **1022 ゲート / 699 テスト** (0 failed, OK)。
- 残り: parallel classes の幾何的解釈, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 71 / 464–466): 40 parallel classes は SRG(40,12,2,4) で元の SRG40 と自然同型

詳細ログ: `research/log/2026-12-25-parallel-class-graph-srg40.md`。

- K3166: class間 5×5 pattern typeA 540/typeB 240; typeB graph degree12 λ2 μ4;
  class→40-orbit ovoid の自然 bijection で typeB⇔intersection3。
- 新ゲート GQ40PARGRAPH/* 3 → **1025 ゲート / 702 テスト** (0 failed, OK)。
- 残り: parallel classes のさらなる幾何, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 72 / 466–468): parallel class SRG40 の GQ(3,3) line system

詳細ログ: `research/log/2026-12-25-parallel-class-lines.md`。

- K3167: K3=160,K4=40,K5=0; maximal cliques 40 K4 only; each vertex4 lines,
  each edge unique K4, 240 edges covered。
- 新ゲート GQ40PARLINES/* 3 → **1028 ゲート / 705 テスト** (0 failed, OK)。
- 残り: line system の個別同定, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 73 / 468–470): GQ(3,3) の alpha7, spread36, W transitive

詳細ログ: `research/log/2026-12-25-gq33-spreads-ovoids.md`。

- K3168: alpha=7 (no ovoid size10); 36 spreads; W orbit [36], stabilizer1440;
  36=double sixes 数と一致。
- 新ゲート GQ33SPREAD/* 3 → **1031 ゲート / 708 テスト** (0 failed, OK)。
- 残り: 36 spreads↔36 double sixes, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 74 / 470–472): 36 GQ(3,3) spreads と36 double sixes は W(E6)-同型

詳細ログ: `research/log/2026-12-25-gq33-spreads-double-sixes.md`。

- K3169: permutation characters (25類固定点数) 完全一致; 両者 single orbit36,
  stabilizer1440; W(E6)-同変 bijection が存在 (explicit 未構成)。
- 新ゲート GQ33DSISO/* 3 → **1034 ゲート / 711 テスト** (0 failed, OK)。
- 残り: explicit equivariant bijection, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 75 / 472–474): 36 spreads ↔ 36 double sixes の explicit equivariant bijection

詳細ログ: `research/log/2026-12-25-gq33-spreads-double-sixes-bijection.md`。

- K3170: |H_S|=|H_D|=1440; g0 H_D g0^-1=H_S を探索; φ(xS0)=x g0 D0;
  bijection36, 6 generators equivariance 検証; g0/φ 保存。
- 新ゲート GQ33DSBIJ/* 3 → **1037 ゲート / 714 テスト** (0 failed, OK)。
- 残り: g0 の幾何的意味, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。


---

## 追記 (2026-12-24, 新ゴール round 76 / 474–476): explicit bijection の g0 は reflection (C16)

詳細ログ: `research/log/2026-12-25-g0-reflection.md`。

- K3171: g0 order2; lines 2⁶1¹⁵, tri45 2¹⁵1¹⁵ → class C16; V=row3 charpoly
  (t−1)⁵(t+1), rank(g0−I)=1。explicit bijection は reflection で実装。
- 新ゲート G0REFL/* 2 → **1039 ゲート / 716 テスト** (0 failed, OK)。
- 残り: この reflection の幾何的意味, 11 incidence maps 部分代数, e_i の V 上行列,
  exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, torsion W-加群解釈,
  分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。
