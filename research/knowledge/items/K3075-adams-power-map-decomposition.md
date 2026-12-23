---
id: K3075
title: "**Adams / power-map operators on W(E6) class functions**: T_d f(C)=f(C^d) (d=2..12) の像サイズ/rank = {2:11,3:13,4:7,5:23,6:6,7:25,8:6,9:12,10:10,11:25,12:4}; 既約指標基底の整数行列 A_d は A_eA_d=A_{de} (de≤12), rank A_d=像サイズ。**T_d π_S の既約分解 n_d(S) は負係数を持つ** (d=5 は全 10 集合で 4 個、担い手は row12,13,19,20 の 2 個の χ24 と 2 個の χ64; 最小 −31,−55,−55,−29)。**Cov_d(S,T)=Σ_{j≠triv} m_1(S)_j n_d(T)_j** が全 1100 対で厳密成立; 最負相関の d=5 tri45→sixers72 は非自明項 χ20(+1)+χ24(−10)=−9 (最負共分散は −52 at tri45→sixerline432/dsline432)。d=2 は負係数 74 個でも相関は全正 (dot product の符号が本質)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Adams operations T_d on W(E6) class functions: power-map matrices A_d on irreducibles, image sizes/ranks, A_e A_d=A_{de}"
- "decomposition of lag-d permutation characters pi_S(C^d) has negative irreducible multiplicities; d=5 carriers are two 24-dim and two 64-dim irreducibles"
- "Cov_d(S,T) = sum_{j != trivial} m_1(S)[j] n_d(T)[j] exactly for all 1100 pairs"
- "worst base-change correlation d=5 tri45->sixers72 = -9/... from chi20(+1)+chi24(-10)"
relations:
- type: extends
  target: K3074
  note: "1100 cross covariance の負符号を既約指標の dot product で説明"
- type: extends
  target: K3073
  note: "same-scheme autocorrelation の Adams 分解; trivial multiplicity n_d(S)[1]=haar_mean_d"
- type: related
  target: K3069
  note: "m_1(S) は K3069 の char 分解; π_S(C^d) は cycle type の d 乗"
- type: related
  target: K3070
  note: "d=1 では n_1(S)=m_1(S), Cov_1=K3070 の Haar 共分散 (非負)"
- type: related
  target: K3054
  note: "W(E6) は rational classes; power map は P_C の trace_word と整合"
- type: related
  target: K3007
  note: "gcd-type class-map monoid map_d∘map_e=map_gcd(de,360); T_d T_e=T_{de} と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/adams_power_map.py
  role: solver
  note: "class power map, A_d 25x25 整数行列, T_d π_S 分解 n_d, rank/image, composition, Cov dot formula 1100 対, 負担い手・contributions を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/adams_power_map.json
  role: data
  note: "A_d 2..12, n_d_decompositions, m1_decompositions, image/rank/fixed, negative_counts, negative_carriers, top_case_contributions, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/adams_power_map.log
  role: log
  note: "実行ログ: image/rank/fixed, negative counts, cases, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ADAMS/* 3 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_adams_power_map.py
  role: verifier
  note: "DSH subagent adams-verifier の独立再計算 script (stdlib only)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_adams_verify_results.json
  role: verifier
  note: "adams-verifier 独立再計算: all seven claims & stored fields 0 mismatch"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_adams_verify_report.md
  role: verifier
  note: "adams-verifier 最終レポート: CONFIRMED; 12 A_eA_d pairs both orders, 1100 cov, 110 means, cases exact"
---

## 設定

W(E6) の類関数 f (25 類上の関数) に対し power-map 作用素を
`(T_d f)(C)=f(C^d)` で定義 (d≥1)。T_d T_e=T_{de}; representation ring の
Adams operation ψ^d の類関数版。d=1 は恒等。

- class power map C→C^d: (order, trace_word[d−1], 27-line cycle type の d 乗) で同定
  (K3054/K2964 の power map と整合; W(E6) は rational classes)。
- 既約指標 χ_i に対する T_d の行列:
  `A_d[i][j] = multiplicity of χ_j in T_d χ_i` (`T_d χ_i = Σ_j A_d[i][j] χ_j`)。
- 10 自然集合 S の lag-d permutation character `π_S(C^d)` の分解:
  `T_d π_S = Σ_j n_d(S)[j] χ_j` (n_d は負係数を持ちうる)。
- m_1(S) は K3069 の π_S 分解 (m_1(S)[1]=1, pairs351 は 2)。
- 指標の直交性より、K3074 の base-change covariance は
  **Cov_d(S,T) = A_d(S,T) − m_1(S)[1]·n_d(T)[1] = Σ_{j≠1} m_1(S)[j]·n_d(T)[j]**
  (row1 = trivial; row0 = sign も和に含む)。

## 結果 (adams_power_map.py)

### 1. power map / T_d の像サイズと rank

| d | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| image size | 11 | 13 | 7 | 23 | 6 | 25 | 6 | 12 | 10 | 25 | 4 |
| rank A_d | 11 | 13 | 7 | 23 | 6 | 25 | 6 | 12 | 10 | 25 | 4 |
| fixed classes | 6 | 12 | 6 | 23 | 2 | 25 | 6 | 12 | 5 | 25 | 2 |

- **rank(A_d)=image size** (25 次元類関数空間; 0 でない固有値の数) を確認。
- A_d は 25×25 整数行列; **A_e A_d = A_{de}** (d,e≥2, de≤12) を全て確認。
- d=7,11 は A_d=I (gcd(d,30)=1; K3073)。d=5 は rank 23 (非固定は C15,C25 の 2 類)。

### 2. lag-d permutation character の負係数

- `T_d π_S` の既約分解 n_d(S) は一般に**負の係数**を持つ:
  - negative coefficient 数 (10 集合合計, d ごと):
    d=2:74, 3:43, 4:109, **5:40**, 6:93, 7:0, 8:108, 9:67, 10:90, 11:0, 12:71。
  - d=5 は **全 10 集合でちょうど 4 個ずつ** negative; 担い手は
    **row 12,13 (deg 24, 24) と row 19,20 (deg 64, 64)**;
    min 値 (10 集合中の最小) はそれぞれ −31, −55, −55, −29。
  - d=9 の担い手は row 9,10,11 (deg20×3), 16,17,18 (deg60×3), 21 (deg80)。
  - d=10 の担い手は row 6,9,10,12,13,15,16,19,21,23,24。
  - A_d の負エントリ数: d=2:123, 3:89, 4:209, 5:88, 6:181, 7:0, 8:215,
    9:136, 10:162, 11:0, 12:162。
- **重要**: d=2 は負係数が 74 個もあるのに、K3074 の d=2 相関は全 100 対正。
  負係数の存在だけでは負相関を意味せず、**m_1(S) との dot product の符号**が本質。

### 3. covariance の dot-product 公式 (1100 対で厳密)

- **`Σ_{j≠1} m_1(S)[j] n_d(T)[j] = Cov_d(S,T)`** を d=2..12 × 100 対 = **1100 対**
  すべてで確認 (K3074 の exact Haar covariance と 0 mismatch)。
- `n_d(S)[1] = M_d(S)` (trivial multiplicity) は K3073 の Haar mean と全 110 件一致。
- **最負ケースの内訳**:
  - d=5 tri45→sixers72 (Cov −9): 非自明項は
    `row11 (χ20): m1=1 × n5=+1 = +1` と
    `row13 (χ24): m1=1 × n5=−10 = −10` の和 −9。
    (trivial row1 の積 +11 は A と m1·M5 の相殺項。)
  - d=5 tri45→skew216 (Cov −26): row11 +2, row13 −28。
  - d=5 int135→sixers72 (Cov −7): row3 (deg 6) +5, row11 +2, row13 −10, row20 −4。
  → 負相関は **Adams 像 T_d π_T が既約成分に負の重複度を持つ**ことから生じる。
  （d=5 tri45→sixers72 は **最も負の相関** −0.2869; **最も負の共分散**は −52 で
  tri45→sixerline432/dsline432。cov の絶対値と相関の大小は別。）

## 検証

- ゲート `ADAMS/*` (run.py)、テスト `AdamsPowerMapTests`。
- script 内 checks (7): image_sizes, rank_A=image, composition, cov_dot_1100,
  trivial_mult=K3073 mean, d7/d11 A=I, worst-case contributions = all True。
- **独立 DSH subagent adams-verifier が再計算** (`verify_adams_power_map.py`,
  `output/subagent_adams_verify_results.json`, `output/subagent_adams_verify_report.md`):
  **CONFIRMED — all seven claims & every stored numerical field reproduce with 0
  mismatches**。power maps を (order,trace,cycle type) から独立導出; image/fixed/rank;
  **12 pairs** の A_eA_d=A_{de} 両順序; 負係数 census; d=5 carriers; 1100 cov & 110 mean;
  cases exact; d=2 の 74 negative coeff と 100/100 positive corr (min 0.3288) も確認。
- K3074 の covariance 全 1100 cells と K3069 の m_1 分解を入力に使用。

## 限界

- d=2..12 のみ; A_d の全 25×25 行列は JSON に保存。
- 「負相関の fully general な分類」はまだ; 本項目は dot-product 公式と d=5 の
  担い手 (24,24,64,64) の同定まで。
- 有限 q の符号や K3074 の top negative rows 全体の分解は未整理。
- π_S(C^d) は一般に genuine permutation character ではない (負係数) — そのため
  K3074 の負 cov が可能。
