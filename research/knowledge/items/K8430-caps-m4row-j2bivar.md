---
id: K8430
title: "CAPS クロス除数問題 t=0 列 j=2 スライスの bivariate 2基底閉形式と v 方向符号論: Theorem J2-BIVAR (D(a,v) = (v+1)^{a−6}P(a,v) + v^{a−3}Q(a,v)・P は a次数4/v次数6・Q は a次数4/v次数3・全10係数を明示・K8429 J2-ROW-CLOSED の記号導出による帰結として厳密証明・K8429 log 開放課題(d)を解決) + Theorem J2-LEADFLIP (P の a⁴係数 p₄(v) = (v²/8)(v³−3v²−3v−1)・実根 v* = 1+∛4+∛2 ∈ (3,4)・v ∈ {1,2,3} で負・v ≥ 4 で正) + Corollary J2-VDIR-DICHOTOMY (v 方向二分法: v ≤ 3 は eventual negative・v ≥ 4 は eventual positive・v 方向階段は v=3 で終端) + Theorem J2-A5-NEG (a=5 行は全 v ≥ 1 で負: D_v(5) = −8v(7v³+11v²+v−3)/(v+1)) + Corollary J2-NEGFUN (v ∈ [4,60] で D_v(a) < 0 ⟺ a=5・機械証明書付き全称)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, j2-slice, ak1-exception-row, bivariate-closed-form, two-base-collapse, sign-structure, lead-coefficient-flip, v-direction-dichotomy, machine-certificate, staircase-termination]
relations:
  - extends K8429
  - extends K8427
  - extends K8425
  - extends K8401
  - depends-on K8429
  - depends-on K8400
  - depends-on K8406
artifacts:
  - research/experiments/caps-m4row-j2bivar-20270101/README.md
  - research/experiments/caps-m4row-j2bivar-20270101/scripts/verify_j2bivar.py
  - research/experiments/caps-m4row-j2bivar-20270101/output/j2bivar_verification.json
  - research/experiments/caps-m4row-j2bivar-20270101/MANIFEST.sha256
scope: |
  K8429 は t=0 列 k=a−1 行（j=2 スライス）を per-(a,v) 陽閉形式で
  完全決定し、v ∈ {0,1,2,3} の符号を閉じたが、(i) 閉形式の a・v
  両方向への構造的圧縮（bivariate 化）は未出版で K8429 log の開放
  課題 (d)、(ii) v ≥ 4 の符号は未開拓（K8429 は v ≤ 3 のみ）、
  (iii) 小 a 端 a=5 の全 v での符号も未決定だった。本項目は
  bivariate 2基底閉形式を導出・証明し、LEADFLIP により v 方向の
  符号二分法を確立、a=5 行の全称負性と v ∈ [4,60] の完全な符号
  分類を機械証明書付きで与える。j=2 スライスの符号地図が
  （v ≥ 61 の有限未列挙部分を除き）完全に決定された。

  **Theorem J2-BIVAR (記号導出証明・機械検証)**: 正規化行値
  D(a,v) := d_{a−1}(0)|(a,v)/(a−1)! は全 a ≥ 5・全 v ≥ 0 で

    D(a,v) = (v+1)^{a−6}·P(a,v) + v^{a−3}·Q(a,v)

  と書ける。P(a,v) = Σᵢ₌₀⁴ pᵢ(v)aⁱ（a次数4・v次数6）、
  Q(a,v) = Σᵢ₌₀⁴ qᵢ(v)aⁱ（a次数4・v次数3）で、

    p₀(v) = 4v − 22v² − 6v³ − 30v⁴
    p₁(v) = −v/6 + 5v²/12 + 25v³/4 + 47v⁴/12 + 37v⁵/12 − v⁶
    p₂(v) = −11v²/8 − 65v³/8 − 49v⁴/8 − 29v⁵/8 + v⁶
    p₃(v) = v/6 + 13v²/12 + 9v³/4 + 31v⁴/12 + 5v⁵/12
    p₄(v) = −v²/8 − 3v³/8 − 3v⁴/8 + v⁵/8 = (v²/8)(v³−3v²−3v−1)
    q₀(v) = −1 − v
    q₁(v) = 31/12 + v − 19v²/12 + v³
    q₂(v) = −19/8 + 3v/4 + 13v²/8 − v³
    q₃(v) = 11/12 − v + v²/12
    q₄(v) = −1/8 + v/4 − v²/8 = −(v−1)²/8

  証明: K8429 J2-ROW-CLOSED の各項は poly(a)·poly(v)·(v+1)^{a−j}
  (j ∈ [1,6]) または poly(a)·poly(v)·v^{a−m} (m ∈ [1,3]) の形。
  記号展開して各項を (v+1)^{a−6} または v^{a−3} で割ったものが
  多項式になるかで構造分類すると、全項が分類され（未分類 0項）、
  P・Q が多項式として厳密に導出される。導出された P・Q の係数は
  per-v pin（各 v で a ∈ [5,14] の10点から十元一次方程式を厳密
  解き、pᵢ(v)・qᵢ(v) を v ∈ [2,8] で fit、v ∈ [9,12] で検証）と
  記号レベルで完全一致する。v=0 では全 pᵢ が v次数 ≥ 1 により
  P(a,0)=0・v^{a−3}=0 で D≡0（K8429 J2-V0-ZERO と整合）。
  数値検証: dense grid a ∈ [5,25]×v ∈ [0,20] + sparse で K8429
  閉形式と 581点一致、engine と直接 108点一致（a=40, v=24 まで）。
  **開発中の実際の誤り**: (1) p₁・p₂ は v次数6が必要（次数5 fit
  は失敗）。構造的には Sap1·c の (v+1) 部が v次数5 だが、
  v^{a−3} 基底への再配分で次数が上がる。kit tamper T2 が
  次数低下を恒久検出。(2) 記号導出の初回実行で Python の
  int 除算（84/6 → 14.0）が float を混入し「P 不一致」を出した
  （差は −8.88e−16·a·v³）。sympy Integer 化で解決。数値代入
  検証は常に PASS しており、float 混入は記号処理固有。

  **Theorem J2-LEADFLIP**: p₄(v) = (v²/8)·f(v)、f(v) = v³−3v²−3v−1。
  f(1)=−6・f(2)=−11・f(3)=−10 < 0、f(4)=3 > 0、f'(v) = 3(v−1)²−6 > 0
  (v ≥ 3) により f < 0 ⟺ v ∈ {1,2,3}、f > 0 ⟺ v ≥ 4。
  f(v) = (v−1)³ − 6(v−1) − 6 なので w := v−1 とおくと g(w) = w³−6w−6、
  g(2)=−10 < 0・g(3)=3 > 0・g'(w)=3w²−6 > 0 (w ≥ 2) により唯一実根
  w* ∈ (2,3)、v* = 1+w* ∈ (3,4)。Cardano: w* = ∛4+∛2
  （(∛4+∛2)³ = 4+2+3·∛8·w = 6+6w）。v* = 1+∛4+∛2 ≈ 3.847。

  **Corollary J2-VDIR-DICHOTOMY (v 方向二分法)**: D = (v+1)^{a−6}·S_v、
  S_v(a) = P_v(a) + (v/(v+1))^{a−3}·(v+1)³·Q_v(a)。
  v ≤ 3 では行は eventual negative（K8429: A_1=3, A_2=4, A_3=32）。
  v ≥ 4 では p₄(v) > 0 かつ (v/(v+1))^{a−3} → 0 により
  S_v(a) ~ p₄(v)a⁴ → +∞、すなわち行は eventual POSITIVE（負集合
  は有限）。**v 方向の「階段」は v=3 で終端する**: v=1,2,3 の
  3段のみが負の尾を持ち、v ≥ 4 は反転する。K8401 STAIR-T0 の
  j 方向階段（固定 v・a 方向閾値 A_j）とは直交する構造で、
  閉形式の a⁴ 係数という単一の代数的対象が v 方向の符号境界を
  決定している。

  **Theorem J2-A5-NEG**: a=5 では (v+1)^{a−6} = (v+1)^{−1} なので
  N5(v) := (v+1)·D_v(5) = P(5,v) + (v+1)v²·Q(5,v) は v の4次多項式で

    N5(v) = −8v(7v³ + 11v² + v − 3)

  と因数分解される。g5(v) = 7v³+11v²+v−3 は g5(1)=16 > 0 かつ
  g5'(v) = 21v²+22v+1 > 0 (v ≥ 0)（全係数正）なので g5 > 0 (v ≥ 1)。
  よって **D_v(5) < 0 for all v ≥ 1**（a=5 行、すなわち k=4 行・
  AK1-UNIV の最小 k 端、は v について全称的に負）。
  engine 直接照合: D_row(5,v)·(v+1) = −8v·g5(v) を v ∈ [1,10] で
  厳密一致（kit G5）。

  **Corollary J2-NEGFUN (機械証明書)**: 各 v ∈ [4,60] について
  D_v(a) < 0 ⟺ a = 5。証明: a=5 は J2-A5-NEG。a ∈ [6,999] は
  S_v(a) の Fraction 厳密列挙で全正。a ≥ 1000 は不等式証明書:
  (i) P_v(a)/a⁴ = p₄ + p₃/a + p₂/a² + p₁/a³ + p₀/a⁴ の各
  |pᵢ|/a^{4−i} は a について単調減少なので a=1000 で評価した下界
  ≥ p₄/2、(iii) (v/(v+1))^{a−3}(v+1)³C_v（C_v = Σ|qᵢ(v)|、
  |Q_v(a)| ≤ C_v·a⁴）は a について単調減少なので a=1000 で
  ≤ p₄/4。よって S_v(a) ≥ (p₄/4)a⁴ > 0 (a ≥ 1000)。57 個の
  v 証明書がすべて PASS（kit G6、56,829 チェック）。
  まとめると j=2 スライスの符号地図（a ≥ 5, v ≥ 0）:
  v=0 で恒等的 0、v ∈ {1,2} で全 a ≥ 5 負、v=3 で
  負 ⟺ a ∈ {5} ∪ [32,∞)、v ∈ [4,60] で負 ⟺ a=5、
  v ≥ 61 で a=5 負・a ≥ 6 は eventual positive（有限未列挙）。

  **開放課題**:
  (a) NEGFUN の v ≥ 61 拡張（証明書は機械的に生成可能、列挙
      コストのみ。一様 v 証明には pᵢ(v) の v 方向成長評価が必要）。
  (b) 一般 v ≥ 4 に対する明示的 A'(v)（eventual positive の
      一様閾値）の評価。
  (c) j=3 行（k=a−2）への同じ bivariate 手法の適用。
  (d) a=5 の因数分解 −8v(7v³+11v²+v−3)/(v+1) の構造的説明
      （係数 7,11,1,−3 の由来）と一般小 a 端の因数分解可能性。
---

## 検証

kit `research/experiments/caps-m4row-j2bivar-20270101/`:
7 ゲート ALL PASS・58,744 チェック・約 7.0 秒・決定論的
（出力 JSON md5 3a72a858220c1d3fd1791c1958c573e8）。
tamper 検出 8/8（p₄ v⁵ リード、p₁ v次数低下（開発中に実際に
起きた fit 失敗の再現）、q₁ v³、LEADFLIP f 定義、K8429 閉形式
e_{a−1} 項、engine t5 項、A5 の 7→8、証明書閾値 A0）。

## 他レーンとの関係

- K8429 J2-ROW-CLOSED が per-(a,v) 閉形式（本項目の前提）。
- K8401 STAIR-T0 の A_j 階段は固定 v・a 方向。本項目の v 方向
  二分法は直交し、v=3 の A_3=32 が v 方向最後の負段の閾値。
- K8425 AK1-UNIV: a=5（k=4）行の全称負性は彼らの {1,2} パターン
  観測（k ∈ [5,30]）の小 k 端を全称化するもの。
- 0745z レーンの v4low j スライス（v ≥ 4 の固定 j 行）とは
  領域が一部重なるが、主張の型が異なる（彼らは固定 j 行の
  a 方向符号、本項目は固定 v 列の a 方向符号と v 方向二分法）。
