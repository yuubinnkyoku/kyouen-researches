---
id: K2913
title: "Das Table 1 の 2 つのモデル転記を照合 — muse と deepseek は 3 類 (C9, C24, C25) で係数が食い違う。和則 Σ|C|P_C=51840q⁴ を満たすのは muse だけ（deepseek は 1440q³+864q²+576q−5760 超過）、q=2 のゼロ類も muse は台帳の 7 類と一致、deepseek は C9 を欠き q=2 で 6.7 個を予測して観測 0 と矛盾"
kind: verification
status: verified
topics: [verification, geometry]
aliases:
- the two model transcriptions of Das Table 1 disagree in three coefficients
- the sum rule and the F_2 zero set select the muse transcription
relations:
- type: depends_on
  target: K2910
  note: "K2910 の表は muse-ember 1.1 提供。deepseek-v4.1-flash の独立な転記と照合した"
- type: supports
  target: K2910
  note: "muse の表が和則とゼロ類で整合的、deepseek の表は破る → muse の表を採る"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/das_table1_deepseek.txt
  role: data
  note: "deepseek-v4.1-flash が返した 25 類の表（生ログ）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/table_crosscheck.py
  role: verifier
  note: "2 表の照合・和則・ゼロ類・C9 の矛盾の定量化 → output/table_crosscheck.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/table_crosscheck.json
  role: data
  note: "differences 3 件、sum_rule、zero_q2、c9_q2"
---

## 背景

`K2910` の Das Table 1 は `muse-ember 1.1` 提供の表だった。同じ質問で
`deepseek-v4.1-flash` にも表を求め、完全な 25 類の転記が返った（`output/das_table1_deepseek.txt`。
muse のものは `output/das_table1_muse.txt`）。両者を (27 直線 cycle type, trace) で照合すると
25/25 が対応（サイズも一致）、係数は 22 類で一致し **3 類だけ食い違う**。

| 類 | cycle type | trace | size | muse (a,b,c,d) | deepseek (a,b,c,d) |
|---|---|---|---|---|---|
| C9 | `3^9` | 1 | 480 | (−3, 0, −2, 12) | (0, 0, 1, 0) |
| C25 | `10,5^3,2` | 0 | 5184 | (0, −1, 0, 0) | (0, 0, −1, 0) |
| C24 | `12,6,4^2,1` | 2 | 4320 | (0, 0, −1, 0) | (0, −1, 0, 0) |

（C24 と C25 は項 `(0,−1,0,0)` と `(0,0,−1,0)` の入れ替え、C9 は別物。）

## 判定材料

1. **和則**: `Σ_C |C| P_C(q) = 51840 q⁴` が恒等的に成立しなければならない
   （`#{smooth [F]} = |PGL4(F_q)| q⁴`）。`Σ|C|P_C` は 51840 q⁴ に等しい。
   - **muse**: q = 2,3,4,5,7 でちょうど一致。
   - **deepseek**: `51840 q⁴ + 1440 q³ + 864 q² + 576 q − 5760` だけ超過
     （q=2 で +10368、q=3 +42624、q=4 +102528、q=5 +198720、q=7 +534528）。
     この超過分は deepseek 自身が「Σ P_c |c| = …」と書いている式と一致する。
     つまり deepseek の表は和則を破り、確率の和が 1 にならない。
2. **q=2 のゼロ確率類**: F2 不在の 7 類（`class_ledger.json` の `missing_over_f2`）と
   `P_C(2)=0` が一致するのは muse だけ。deepseek のゼロは 6 類で **C9 が抜ける**
   （deepseek の C9 は `P_C(2)=18`）。
   → deepseek の表は C9 (`3^9`, t=1) を q=2 で確率 0.0103（N=654 で期待 **6.73 個**、
   Poisson で 0 個の確率 .0012）と予測するが、F2 census は C9 を観測していない（台帳）。
3. **census の当てはまり**はほとんど互角: TV (muse / deepseek) は
   q=2 .0473/.0572、q=3 .0761/.0758、q=4 .0596/.0594、q=5 .0392/.0366。
   当てはまりだけでは決まらない → 和則・ゼロ類の整合性が決め手。

## 結論

**muse の表を採る**（`K2910`–`K2912` の結論はそのまま）。deepseek の表は C9, C24, C25 の 3 か所が
誤り（転記または取り違え）。C24/C25 は `−q²` と `−q` の交換に見えるが、C9 の誤りは和則と
ゼロ類の両方を壊す。

## 検証

- ゲート `CROSS/*`、テスト `TableCrosscheckTests`。
- 和則の差が `1440q³+864q²+576q−5760` に一致することを全 q で確認。

## 限界

- 2 つのモデル転記の比較であって、原論文の確認ではない。
- 「Das の表が正しい」というより「muse の表が内部整合的（和則・ゼロ類・census）で、
  deepseek の表はそうでない」という判定。

## 追記（K2917: arXiv Table 1 との照合）

arXiv 本文（ar5iv HTML）の Table 1 を直接展開して照合すると、muse の表は 25/25 一致、
deepseek の表は 3 類 (3^2), (1^-1,2,5), (1,2^-1,3^-1,4,6) で不一致だった。
「muse の表を採る」というこの項の判定が論文の表で裏付けられた。
