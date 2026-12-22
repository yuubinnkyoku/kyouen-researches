# 三次曲面の Frobenius 類: 完全実現から exact formula まで（2026-12-22 引き継ぎ）

前のログ `research/log/2026-12-18-cubic-surface-classes-handover.md` の続き。
対象コードは `research/experiments/w3q-sixer-stabilizer-20261218/`。

## いまどこにいるか

- **25 類すべてに明示的な三次方程式**（F_2 18、F_3 4、F_4 1 = Fermat、F_5 1、F_9 底変換 1;
  `K2920`–`K2922`）。existence-only は 0。`output/realisation_status.json`。
- **分布の測定**:
  - (t1,t2) 接頭辞 19 バケット: q=2,3,4,5（N = 654, 1348(674+680), 831(406+425), 674(223+451)）。
  - trace レベル: q=2..5,7（N=506）、さらに q=11 (6 標本 N=1610), q=13, 17, 19。
  - **クラス解像度**: q=2 (25 類, `K2915`)、q=3 は全 19 バケット (`K2923`–`K2925`)。
- **exact な有限 q 公式**（`K2910`）は **arXiv 本文 (ar5iv HTML) の Table 1 を直接照合**して確認
  （`K2917`: muse の転記 25/25 一致、deepseek は 3 類で不一致; 和則・ゼロ列も一致）。
- **整合性の一覧**（すべて exact formula と整合）:
  - 19 接頭辞: q=2 TV .0473 (p .377)、q=4 .0596 (p .069)、q=5 .0392 (p .79)。q=3 第2標本で
    第1標本の残差は再現せず (`K2911`)。
  - trace レベル: q=2..5,7,13,17,19 は整合。q=11 は 6 標本 N=1610 で TV .0414, p_tv .005,
    p_χ² .066 (均質性 χ² 35.26/df 30)。各標本は概ね整合、3 エンジン一致 (`K2926`・`K2927`)。
  - 滑らかな形式の割合 |GL4(F_q)|q⁴/q²⁰: q=2..5 で |z|≤0.83 (`K2912`)。
  - 有理直線の本数の分布: q=2..5 で整合（q=2 では size 比例を p=.0003 で棄却）(`K2914`)。
  - クラス解像度 q=2: exact TV .0539 p .375、size 比例 .272 (p≈0) (`K2915`)。
  - クラス解像度 q=3: (1,1) N=110 → exact χ² 1.83 p .33, prop 棄却 (`K2923`)；
    (1,3) N=147 → exact χ² 0.06 p .908, prop 棄却 (`K2924`)；
    残り (-1,1),(2,4),(0,2) → (2,4),(0,2) exact と整合し prop 棄却、(-1,1) 両方と整合 (`K2925`)。
  - 結合分布 (t1, #lines): q=2,3 で整合 (`K2916`)。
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

## 重要な落とし穴（この期間に踏んだもの）

1. **q=2 の直線は 3 点しかない**（`K2914`）。「q+1 点で 0 なら直線全体で 0」は 3 次式には
   q≥3 でしか成立しない。q=2 は F_4 点上（5 点）で判定するよう `lines_on_surface.count_lines` を
   修正。Fermat over F_2 は 7 → 3 本（witness の q≥3 の値は不変）。
2. **linear エンジンの切り詰めバグ**（`K2905`）: 三次の F を生成元に加えると multipliers の
   次数上限が切り詰めを起こし偽の単位イデアル証明を出した → 生成元ごとの上限に修正。
3. **F_16 の F_4 部分体は {0,1,6,7}**（`K2904`）: 整数 0..3 のまま埋め込むと点数が誤る。
4. **接頭辞 (3,3) のクラス取り違え**（`K2909`）: (3,3) は `(4,4^5 2 1^5) t=3` サイズ 1620。
   witness の類 `(4,4^6 1^3) t=3` (540) は接頭辞 (3,-1)。
5. **deepseek の Das 表は 3 類で誤り**（`K2913`）: C9, C24, C25。和則を破る。
6. **サンプルの揺れ**: q=3 の第1標本の残差 (p .0097) は第2標本で再現せず（`K2911`）。
7. **停止標本バイアス**（`K2921` → `K2923`）: 「最初のヒットで break」する探索のヒストグラムは
   iid でない。無作為の固定本数標本で取り直すこと（(1,1) の 44 候補の C9 1 個は偶然）。
8. **「25 類すべてに明示的」の数え間違い**（`K2920`）: 明示式は 21 類、残り 4 類は存在のみだった
   （後に `K2921`–`K2922` で 22, 25 へ）。
9. **alias にコロンを入れると YAML が壊れる** / artifact role は `analyzer` 等不可（`solver`/`verifier` 等）。

## ファイル（主要）

- 判定: `exact_smooth.py`（prime field, 3 エンジン buchberger/grevlex/linear）,
  `smooth_on_surface.py`（char 3 で F を追加）, `gf4_smooth.py`（GF(4) 版）,
  `lines_on_surface.py`（直線の直接数え上げ）。
- census: `census_f2..f5.py`（+ `census_f3b, f4b, f5b` 第2標本）, `census_trace.py`,
  `census_compare.py`, `census_null.py`, `line_count_census.py`, `class_level_f2_test.py`,
  `joint_lines_trace_census.py`, `class_level_q3_bucket11.py`, `class_level_q3_bucket13.py`,
  `class_level_q3_remaining.py`, `class_level_q3_*_summary.py`。
- exact formula: `das_exact_prediction.py`, `table_crosscheck.py`, `das_consistency_checks.py`,
  `das_trace_test.py`, `f3_batch2_test.py`, `arxiv_table_compare.py`。
- 大 q: `census_trace_big.py`, `census_trace_big2.py`, `census_trace_big*_summary.py`,
  `q11_engine_agreement.py`, `q11_combined_all.py`。
- 明示化: `realisation_status.py`, `fermat_identity.py`, `search_class_33.py`,
  `search_class_42.py`, `search_class_2211.py`。
- 出力: `output/*.json`（census_*, das_*, line_count_census, class_level_*, joint_lines_trace,
  realisation_status, fermat_identity, f3_witness_*, f5_witness_*, q11_*, arxiv_table1_*）。
- 表: `output/das_table1_muse.txt`, `output/das_table1_deepseek.txt`, `output/arxiv_table1_raw.txt`。

## 走らせ方

```
uv run --locked python run.py                  # ゲート (297 個, ~3–4 分)
uv run --locked python -m unittest test_sixer   # テスト (187 個, ~1 分)
```
`run.py` が全ゲートを回し `output/model.json` を書く。`make_readme.py` はモデルから README を生成。
モデルは `e6.py`（`w3q-e6-trace-set-20261217/`）と `census.py`/`cubic.py`
（`w3q-arithmetic-defect-20261217/`）に依存。

## 残っている問い

1. **S₆ の外の類の一般的構成法**（witness はすべて探索/底変換で得た。統一的な構成法は未着手）。
2. **q≥4 のクラス解像度データ**（q=2 は 25 類、q=3 は全 19 バケット）。`fast_count` でコスト壁を
   解消 (`K2929`: F64 69.6→0.16 s)。q=4 の多類 4 bucket を class 解像度で検定 (4 標本、N=509 等):
   すべて exact を支持 (`K2929`–`K2933`)。q=4 の全 5 多類 bucket を class 解像度で検定 (K2929–K2935) → すべて exact 支持。
   q=5 は 4 bucket を初検定 (K2934; 検出力低い)、 (1,3) のみ未検定。
3. **q=11 の trace の軽い緊張**（6 標本 N=1610 で p_tv .005、χ² p .066。各標本は概ね整合、
   3 エンジン一致 → 原因不明。追加サンプルで決着させたい）。
4. より大きい q の trace / 他の観測量（#lines の q≥6、条件付き分布など）。
