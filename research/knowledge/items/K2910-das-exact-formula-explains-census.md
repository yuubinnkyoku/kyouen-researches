---
id: K2910
title: "Das (2020) の exact な有限 q 公式 (W(E6) 指標) で census の残差がほぼ消える — size 比例は q→∞ の極限。q=2 の TV .144→.047 (p 0.0000→0.377)。P_C(2)=0 の 7 類は F_2 不在の 7 類と完全一致"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the exact finite-q distribution of Frobenius classes comes from the W(E6) character formula
- size-proportionality is only the leading term; the census deviations are its O(1/q) correction
- Das Table 1 applied to the census
relations:
- type: supersedes
  target: K2906
  note: "「サイズ比例を帰無仮説に q=5 で一致」という読みの枠組みを、exact formula に置き換える"
- type: extends
  target: K2904
  note: "q=4 の残差 (TV .0942 → .0596)、q=2 の .1442 → .0473 が exact 補正で説明される"
- type: extends
  target: K2909
  note: "「再現した過剰 (3,3) 1.35」は exact 予測の 1.17 の上に乗っており、残差は z≲1 程度に縮む"
- type: depends_on
  target: K2900
  note: "F_2 census (N=654) と F_2 不在 7 類の台帳 (output/class_ledger.json)。exact 予測の P_C(2)=0 の 7 類と完全一致"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/das_exact_prediction.py
  role: solver
  note: "25 類の P_C(q) を W(E6) クラス表に照合し、census の観測と exact 予測/サイズ比例を MC で比較"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/das_table1_muse.txt
  role: data
  note: "muse-ember 1.1 が Das Table 1 から出した 25 類の (cycle type, #C, trace, a,b,c,d) 表（生ログ）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/das_exact_prediction.json
  role: data
  note: "照合結果・和則・ゼロ類・by_q の exact/proportional 統計・クラス別予測比"
---

## きっかけ

前ラウンドまで「サイズ比例 `|C|/|W(E6)|` からのずれ」を帰無仮説にしていた（`K2906`,`K2909`）。
opencode の muse-ember 1.1 に理論を尋ねたところ、**有限 `q` の厳密な公式が存在する**ことを
教わった（Bergvall–Gounelas 2019 の W(E6) 等変コホモロジー + Das 2020 の指標公式）。
サイズ比例は `q→∞` の leading term にすぎない。

## 公式（文献入力、論文は未閲覧）

- **Bergvall–Gounelas**, arXiv:1904.10249 (Math. Nachr. 2023): marked cubic surfaces の
  cohomology `H^i` の `W(E6)` 加群構造。
- **Das**, *Arithmetic statistics on cubic surfaces*, Res. Math. Sci. 7 (2020),
  arXiv:2002.11183, Thm 1.1 + Table 1: 類 `C` の有限体上の点数は
  ```
  #{S : Frob ∈ C} = |PGL_4(F_q)| · Σ_i (−1)^i q^{4−i} ⟨H^i, χ_C⟩
                  = |PGL_4(F_q)| · (|C|/|W|) · P_C(q),
  ```
  `P_C(q) = q^4 + a_C q^3 + b_C q^2 + c_C q + d_C`（整数の monic 四次式）。
  一様ランダムな滑らかな三次**形式**に対しては
  ```
  Pr[Frob class = C] = |C| · P_C(q) / (51840 q^4) = |C|/|W| · (1 + a_C/q + O(q^{-2})).
  ```
  （`Σ_C |C| P_C(q) = 51840 q^4`。）
- `muse-ember` が Table 1 の全 25 類の `(a,b,c,d)` を返した: `output/das_table1_muse.txt`。

### こちらで確認した整合性（表の誤りリスクに対する検証）

- 25 類すべてが **(27 直線の cycle type, trace)** で我々の `W(E6)` クラス表に一致、**サイズも一致**
  （25/25）。`(order, cycle type, trace)` の 3 つ組で一意。
- `Σ_C |C| P_C(q) = 51840 q^4` が `q = 2,3,4,5,7` で成立。`P_C(q)` は非負整数。
- **`P_C(2)=0` の 7 類が、F_2 で不在の 7 類（`output/class_ledger.json` の
  `missing_over_f2`）と完全一致**: C1 (identity), C2 (2^10 1^7, t=3), C3 (2^12 1^3, t=−1),
  C4 (4^6 1^3, t=3), C5 (4^5 2^3 1, t=1), C9 (3^9, t=1), C10 (6^4 3, t=−1)。
  これは独立な F_2 の結論（census + 構成 + 全数掃査）との強い一致。
- `P_C(3)=0` は C1, C2, C3 の 3 類; `P_C(5)=0` は identity だけ。

## census との比較（19 接頭辞, 同じ観測データ; 3000 回 MC）

| q | N | サイズ比例 TV / χ² / p_tv | **exact** TV / χ² / p_tv / p_χ² |
|---|---|---|---|
| 2 | 654 | 0.1442 / 73.5 / 0.0000 | **0.0473 / 13.2 / 0.377 / 0.452** |
| 3 | 674 | 0.1186 / 54.1 / 0.0000 | **0.0761 / 20.7 / 0.0097 / 0.162** |
| 4 | 831 | 0.0942 / 41.7 / 0.0000 | **0.0596 / 17.6 / 0.069 / 0.344** |
| 5 | 674 | 0.0566 / 22.5 / 0.272 | **0.0392 / 10.0 / 0.789 / 0.860** |

（q=4 は 2 標本統合 N=831、q=5 は 2 標本統合 N=674。観測は 19 接頭辞のヒストグラム。）

- **exact 公式を当てると q=2 の TV は .1442 → .0473（p 0.0000 → 0.377）**。q=4 も .0942 → .0596。
  「q=2–4 のサイズ比例からの有意なずれ」は、ほぼこの有限 q 補正で説明される。
- q=5 も exact のほうが良い（.0392, p=.789/.860）。
- **q=3 だけ p_tv .0097**（χ² では .162）で残差がある。主な残差: `(1,1)` 94 対 115.6 (z=−2.0)、
  `(3,3)` 34 対 25.0 (z=+1.8)、`(2,4)` 27 対 37.4 (z=−1.7)、`(0,2)` 155 対 137.6 (z=+1.5)。
- クラス例: C18 = `(4,4^5 2 1^5)`, t=3, サイズ 1620（接頭辞 `(3,3)`）の予測比
  `P_C/q^4 = 1 + 1/q − 1/q² − 1/q³` = 1.125, 1.185, 1.172, 1.152 (q=2..5)。
  観測は 1.32, 1.61, 1.34, 1.43 で、**exact 補正で大部分が説明され、残差は z≈+0.8,+1.8,+0.8,+0.8**。
- witness の類 C4 (`4^6 1^3`, t=3) は `P_C(2)=0` と予測 — F_2 全数掃査の不在と一致。

## 含意

- 「サイズ比例からの残差」という問いの立て方は `q→∞` の leading term についてのものだった。
  有限 q では **exact な指標公式**が正しい基準で、census のずれは主にその `O(1/q)` 補正。
- 前ラウンドの「一貫した過剰」「再現した (3,3) 過剰 1.35」は exact 予測 1.17 の上に乗るものだった。
  exact 補正を入れると z は ≲2 に収まる（`K2909` の読みを更新）。
- 残る `q=3` の p_tv=.0097 は未解決（偶然・表の係数誤り・別の構造のいずれか）。

## 検証

- ゲート `DAS/*`、テスト `DasExactPredictionTests`。
- 整合性: 25/25 クラス一致, 和則, ゼロ類の F_2 台帳一致。

## 限界

- **表はモデル提供**。Das の論文本文は未確認。ただし上記の整合性チェック（特にゼロ類の 7 類一致）は
  表が正しいことの強い証拠。
- MC の p 値は 19 接頭辞のヒストグラムに対するもの。個別クラスの検定はしていない。
- q=3 の残差の原因は不明。

## 追記（K2911）

q=3 の残差は第2標本 (N=680) では再現しなかった（p_tv .409）。統合 N=1354 で exact TV .0222
(p_tv .924)、size 比例は .0816 (p 0) のまま。trace レベルの out-of-sample の q=7 (N=506) も
exact 予測と整合 (p_tv .126)。詳細は K2911。

## 追記（K2917: arXiv の Table 1 を直接確認）

arXiv 2002.11183 の ar5iv HTML から Table 1 の 25 行を抽出して照合したところ、この項の表
（muse の転記）は **25/25 完全一致**、ゼロ列も 25/25 一致した。モデル提供という限界は解消。
