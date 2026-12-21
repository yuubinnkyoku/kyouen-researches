---
id: K2917
title: "Das 2020 の arXiv 本文 (ar5iv) Table 1 を直接取得して照合 — muse の転記は 25/25 一致、deepseek は予測どおり 3 類 (3^2, (1^-1,2,5), (1,2^-1,3^-1,4,6)) で不一致。ゼロ列も 25/25 一致で、表は原本で確認された"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- the Das Table 1 table was checked against the arXiv HTML version directly
- muse's transcription equals the published Table 1 (25/25)
relations:
- type: supports
  target: K2910
  note: "K2910 の表（muse 提供）が arXiv 本文の Table 1 と 25/25 一致。モデル提供という限界を解消"
- type: supports
  target: K2913
  note: "deepseek の表の不一致 3 類は arXiv Table 1 とも一致しない（muse が正しい）"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/arxiv_table1_raw.txt
  role: data
  note: "ar5iv HTML から抽出した Table 1 の 25 行 (V6 label, factorized polynomial, zeros)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/arxiv_table_compare.py
  role: verifier
  note: "sympy で因数分解形を展開し、muse/deepseek の転記と照合 → output/arxiv_table1_comparison.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/arxiv_table1_comparison.json
  role: data
  note: "照合結果: muse 0 mismatch, deepseek 3 mismatch, zeros 25/25"
---

## 何をしたか

arXiv `2002.11183` (Das, *Arithmetic statistics on cubic surfaces*) の ar5iv HTML 版
`https://ar5iv.labs.arxiv.org/html/2002.11183` を取得し、**Table 1**（「27 直線への Frob_q の
作用が W(E6) の共役類 c であるような F_q 上の三次曲面の数」）の 25 行を抽出した:
(第1列 V6 ラベル, 第2列 因数分解形, 第3列 ゼロになる q)。
→ `output/arxiv_table1_raw.txt`。

sympy で各因数分解形を展開し（`arxiv_table_compare.py`）、`P_C(q) = q⁴ + a q³ + b q² + c q + d`
の (a,b,c,d) を得て、モデル転記（`K2910` の muse、`K2913` の deepseek）と照合した。

## 結果

- **paper vs muse: 25/25 完全一致（0 mismatches）**。`K2910` の表は論文の Table 1 そのものだった。
- **paper vs deepseek: 3 類で不一致** — ラベル `(3^2)`, `(1^-1,2,5)`, `(1,2^-1,3^-1,4,6)`。
  これは `K2913` で「deepseek が誤り」と判定した 3 類 C9, C25, C24 と一致する。
- 第3列 (zeros) も **25/25 行**で、我々が計算した `P_C(q)=0`（q∈{2,3,4,5,7}）と一致。
- 展開した係数タプルの集合: paper = muse (23 種) ≠ deepseek (22 種)。

## 意味

「Das の表はモデル提供」という `K2910`・`K2913` の限界が解消した。
ar5iv の HTML は arXiv の公開ソース（LaTeXML 変換）で、Table 1 は LaTeX の表から生成されている。
`K2910`–`K2916` の整合性チェックは**論文の表**に基づくと確認された。
とくに `K2913` の判定（muse の転記を採用、deepseek は 3 類誤り）は論文の表で裏付けられた。

## 検証

- ゲート `ARXIV/*`、テスト `ArxivTableTests`。
- 表の行数 25、muse 不一致 0、deepseek 不一致 3（ラベル一致）、zeros 25/25。

## 限界

- 見たのは arXiv の ar5iv HTML 版（LaTeXML 変換）であって PDF 原本ではない。ただし表の内容は
  展開して係数まで一致を確認した。
- Table 1 の第2列は因数分解形なので、比較は係数展開に拠る。
