# 三次曲面の Frobenius 類: 完全実現から exact formula まで（2026-12-22 引き継ぎ）

前のログ `research/log/2026-12-18-cubic-surface-classes-handover.md` の続き。
対象コードは `research/experiments/w3q-sixer-stabilizer-20261218/`。

## いまどこにいるか

- **25 類すべてが実現**（存在）。明示的な三次方程式があるのは 22 類（F_2 18、F_3 3、F_9 底変換 1; `K2920`・`K2921`）。残る 3 類（S₆ 型 `1^6`, `2^2 1^2`, `4·2`）は一般位置 6 点配置の存在のみで、明示式は未構成。
- **Frobenius 類の分布を q=2,3,4,5 で測定**（(t1,t2) 接頭辞, 19 バケット）:
  N = 654, 1348(674+680), 831(406+425), 674(223+451)。trace レベルは q=7 まで (N=506)。
- **exact な有限 q 公式**（`K2910`）を導入し、**すべての測定量がこれと整合**することを確認:
  - 19 接頭辞: q=2 TV .0473 (p .377)、q=4 .0596 (p .069)、q=5 .0392 (p .79)。q=3 は第2標本で再現せず (K2911)。
  - trace レベル（q=2..5,7; q=7 は out-of-sample）: 整合（K2911）。
  - 滑らかな形式の割合 |GL4(F_q)|q⁴/q²⁰: q=2..5 で |z|≤0.83（K2912）。
  - 有理直線の本数の分布: q=2..5 で整合（q=2 では size 比例を p=.0003 で棄却）（K2914）。
  - クラス解像度 (25 類) の q=2 検定: exact TV .0539 p .375、size 比例 .272 (p≈0)（K2915）。
  - 結合分布 (t1, #lines): q=2,3 で整合（K2916）。
- **size 比例 |C|/|W(E6)| は q→∞ の leading term にすぎない**。有限 q の正しい基準は
  `Pr_C(q) = |C|·P_C(q)/(51840 q⁴)`、`P_C(q)=q⁴+a_Cq³+b_Cq²+c_Cq+d_C`（Das 2020, Table 1）。
  muse-ember 1.1 の転記を採用（和則・ゼロ類・census で整合; deepseek の転記は 3 類で誤り, `K2913`）。

## exact formula（K2910）

- Bergvall–Gounelas 2019（marked cubic surfaces の W(E6) 等変コホモロジー）+ Das 2020
  (arXiv:2002.11183) Thm 1.1 / Table 1:
  `#{S: Frob∈C} = |PGL4(F_q)|·(|C|/|W|)·P_C(q)`、`Σ_C |C|P_C(q)=51840q⁴`。
- 表は `output/das_table1_muse.txt`（25 類の (a,b,c,d)）。
- こちらで確認した整合性: 25 類が (cycle type, trace, size) で一致、和則、`P_C(2)=0` の 7 類が
  F_2 不在の 7 類と完全一致、`|GL4(F_q)|q⁴/q²⁰`、ゼロ類、census への当てはまり。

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

## ファイル（主要）

- 判定: `exact_smooth.py`（prime field, 2 エンジン）, `smooth_on_surface.py`（char 3 で F を追加）,
  `gf4_smooth.py`（GF(4) 版）, `lines_on_surface.py`（直線の直接数え上げ）。
- census: `census_f2..f5.py`（+ `census_f3b, f4b, f5b` 第2標本）, `census_trace.py`, `census_compare.py`,
  `census_null.py`, `line_count_census.py`, `class_level_f2_test.py`, `joint_lines_trace_census.py`。
- exact formula: `das_exact_prediction.py`, `table_crosscheck.py`, `das_consistency_checks.py`,
  `das_trace_test.py`, `f3_batch2_test.py`。
- 出力: `output/*.json`（census_*, das_*, line_count_census, class_level_f2_test, joint_lines_trace, ...）。
- モデル提供表: `output/das_table1_muse.txt`, `output/das_table1_deepseek.txt`。

## 走らせ方

```
uv run --locked python run.py                  # ゲート (~4 分)
uv run --locked python -m unittest test_sixer   # テスト (~1 分)
```
`run.py` が全ゲートを回し `output/model.json` を書く（現在 246 前後のゲート）。`make_readme.py` は
モデルから README を生成。モデルは `e6.py`（`w3q-e6-trace-set-20261217/`）と `census.py`/`cubic.py`
（`w3q-arithmetic-defect-20261217/`）に依存。

## 残っている問い

1. **S₆ の外の類の構成法**（未着手のまま）。すべて探索/底変換で得た witness。
2. **Das の論文本文の直接確認**（表はモデル提供）。ただし整合性チェックは非常に多い。
3. **q≥3 のクラス解像度**のデータ（q=2 のみ class-level 分類を保存）。
4. 大きな q での挙動（q=11, 13 など trace のみ）。
