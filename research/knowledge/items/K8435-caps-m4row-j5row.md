---
id: K8435
title: "CAPS クロス除数問題 t=0 列 j=5 スライス（k=a−4 行）の bivariate 2基底閉形式・符号完全決定と k=1 行の構造的零点: Lemma STIR-TOP6 (Δ^{a−4}P(0) の6係数 Stirling 帰着・S(n,n−5)=C(n,6)+56C(n,7)+490C(n,8)+1260C(n,9)+945C(n,10) の型数え上げ手証明+triangle pin) + Theorem J5-ROW-CLOSED (D_j5(a,v)=(v+1)^{a−9}P₅(a,v)+v^{a−6}Q₅(a,v)・P₅ a次数10/v次数9・Q₅ a次数10/v次数6・全22係数明示・上位6係数パイプラインによる記号導出+per-v 22元 pin 264係数+engine grid 252点・K8434 開放課題(b)を解決) + Theorem LEADFLIP-J5 (p5_10(v)=(v⁵/3840)(v³−3v²−3v−1)・q5_10(v)=−(v−1)⁵/3840・c_j=2^j·j! の4点目に完全証明書付き確定) + Theorem J5-SIGN (v=1 は a∈{5,6,7} で厳密に 0・[8,22) 正・a≥22 で負・v=2 は a=5 で 0・a≥35=K8401 A_5(v=2)・v=3 は a≥85=A_5(v=3) と完全一致の独立再導出+全称化・v∈[4,25] は a=5 で 0・a≥6 全正・A0=2000 機械証明書 49,925 チェック) + Corollary A5-ZERO (k=1 行の a=5 は全 v で恒等的 0・NumL(5,1,v)=v(v−1)(v−2)(v−3)·[4(v−3)−2v+4−2(v−4)]≡0 の手証明・t=0 列族で初の全行零点の完全特徴づけ)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, j5-slice, bivariate-closed-form, two-base-collapse, stirling-reduction, lead-coefficient-flip, v-direction-dichotomy, sign-structure, machine-certificate, staircase-thresholds, structural-zero, leadflip-general-conjecture]
relations:
  - extends K8434
  - extends K8432
  - extends K8430
  - extends K8401
  - extends K8425
  - extends K8427
  - depends-on K8400
  - depends-on K8406
artifacts:
  - research/experiments/caps-m4row-j5row-20270101/README.md
  - research/experiments/caps-m4row-j5row-20270101/scripts/verify_j5row.py
  - research/experiments/caps-m4row-j5row-20270101/output/j5row_verification.json
  - research/experiments/caps-m4row-j5row-20270101/MANIFEST.sha256
scope: |
  K8434 は j=4 スライス（k=a−3 行）を完全決定し、j=5 のリード係数
  （LEADFLIP-J5、c_5 = 3840 = 2⁵·5!）を確定して Conjecture
  LEADFLIP-GEN を4点で基礎づけた。開放課題 (b) は j=5 の完全決定
  （J5-BIVAR 全係数 + J5-SIGN 証明書）だった。本項目はこれを解決し、
  さらに k=1 行の a=5 における全 v 恒等的零点（構造的零点）を手証明
  する。これで j=2..5 の4つの対角近傍スライスすべてが
  2基底閉形式+符号完全決定で揃い、LEADFLIP-GEN は4点すべてに
  完全証明書が付いた形で確立された。

  **Lemma STIR-TOP6 (hand proof・機械 pin)**: 次数 ≤ a+1 の任意の多項式
  P について Δ^{a−4}P(0) = (a−4)!·([t^{a−4}]P + C(a−3,2)·[t^{a−3}]P +
  (C(a−2,3)+3C(a−2,4))·[t^{a−2}]P + (C(a−1,4)+10C(a−1,5)+15C(a−1,6))·[t^{a−1}]P +
  (C(a,5)+25C(a,6)+105C(a,7)+105C(a,8))·[t^a]P +
  (C(a+1,6)+56C(a+1,7)+490C(a+1,8)+1260C(a+1,9)+945C(a+1,10))·[t^{a+1}]P)。
  中核は S(n,n−5) = C(n,6)+56C(n,7)+490C(n,8)+1260C(n,9)+945C(n,10)。
  型数え上げ（合併数5の分割タイプ: 6要素ブロック=C(n,6)、5+1ペア=21C(n,7)、
  4+3=35C(n,7)、4+2ペア=210C(n,8)、2トリプル+1ペア=280C(n,8)、
  トリプル+3ペア=1260C(n,9)、5ペア=945C(n,10)）による手証明 +
  Stirling triangle 直接照合（n∈[6,15]）+ テスト多項式への還元適用。
  K8427/K8429/K8432/K8434 の STIR-TOP 系列の拡張。

  **Theorem J5-ROW-CLOSED (J5-BIVAR)**: 正規化行値
  D_j5(a,v) := d_{a−4}(0)|(a,v)/(a−4)! は（v=0 は a ≥ 6 で読む）
  D_j5(a,v) = (v+1)^{a−9}·P₅(a,v) + v^{a−6}·Q₅(a,v) と書ける。
  P₅(a,v) = Σᵢ₌₀¹⁰ p5ᵢ(v)aⁱ（a次数10・v次数9）、
  Q₅(a,v) = Σᵢ₌₀¹⁰ q5ᵢ(v)aⁱ（a次数10・v次数6）、全22の v 多項式係数表は
  kit に明示。導出は STIR-TOP6 + 上位6係数パイプライン（e₅ は
  Newton 恒等式 5e₅ = p₁e₄−p₂e₃+p₃e₂−p₄e₁+p₅）を sympy で機械導出し、
  per-v 22元連立を a∈[5,26] の22点で厳密解いた pin 264係数
  （v∈[1,12]）と完全一致、engine grid 252点で照合。

  **Theorem LEADFLIP-J5**: P₅ の a^{10} 係数は
  p5_10(v) = (v⁵/3840)·(v³−3v²−3v−1)、Q₅ の a^{10} 係数は
  q5_10(v) = −(v−1)⁵/3840。c_j = 2^j·j! は j=2,3,4,5 の4点すべてで
  完全証明書付きで確定（Conjecture LEADFLIP-GEN、K8434 定式化）。

  **Corollary VDIR-J5**: v ≤ 3 eventual negative、v ≥ 4 eventual
  positive（同一の代数境界 v* = 1+∛4+∛2 ≈ 3.847）。

  **Theorem J5-SIGN (機械証明書・A0=2000)**: j=5 スライスの符号地図:
  - v=0: 恒等的 0
  - v=1: D = 0 ⟺ a ∈ {5,6,7}、D > 0 ⟺ a ∈ [8,22)、D < 0 ⟺ a ≥ 22
  - v=2: D = 0 ⟺ a = 5、D > 0 ⟺ a ∈ [6,35)、D < 0 ⟺ a ≥ 35
  - v=3: D = 0 ⟺ a = 5、D > 0 ⟺ a ∈ [6,85)、D < 0 ⟺ a ≥ 85
  - v ∈ [4,25]: D = 0 ⟺ a = 5、D > 0 ⟺ a ≥ 6（負集合は空）
  証明: 各 v で a ∈ [5,1999] を Fraction 厳密列挙し、a ≥ 2000 は
  単調不等式証明書で閉じる（j=3,4 の A0=1000 に対し j=5 は下位係数が
  大きく A0=2000 が必要。(i') は A0=1000 で v=4 のみ 1.02 倍で失敗）。
  **K8401 STAIR-T0 との照合**: 閾値 35（v=2）と 85（v=3）は彼らの
  A_j 表の A_5 と完全一致（独立再導出+定義域 a ≥ max(6,j) を a ≥ 5
  に全称化+小 a 側正性と a=5 構造的零点も初証明）。v=1 の 22 は
  EXP-POLY の定義域外で新規。

  **Corollary A5-ZERO (hand proof)**: k=1 行の a=5 列は全 v で恒等的 0:
  d_1(0)|(5,v) = NumL(5,1,v) = 0 for all v。手証明: a=5, t=1 では
  t2・t6 は (t−1) 因子で消え、残る項は
  NumL(5,1,v) = v(v−1)(v−2)(v−3)·[4(v−3) − 2v + 4 − 2(v−4)]
  と因数分解され、括弧内は 4v−12−2v+4−2v+8 = 0 と恒等的に消える。
  これが j=5 スライスの a=5 全 v 零点の構造的理由であり、t=0 列族で
  初めて「行内の全 v 零点」が完全に特徴づけられた。j=4 スライスの
  v=1, a=5 零点（K8434）は k=2 での同系の現れ。K8425 AK1-UNIV の
  a=k+1 例外行構造との一般関係は次課題。

  **開発中の実際の誤り（記録）**: (i) S(n,n−5) の最初の型数え上げは
  (6) ブロック型と (5,2) 型を見落とし (3,3,2) の係数を 2 倍に間違え、
  n=10 で 40047 ≠ S(10,5) = 42525 となった（3箇所修正で解決）。
  (ii) tamper q10-sign が最初は q5_10 の v⁰ 係数（元々 +1/3840）を
  同値設定していて検出されなかった（v⁵ リードの符号反転に修正）。
  (iii) j=5 は A0=1000 では (i') が v=4 で 1.02 倍と僅かに超え、
  A0=2000 で解決（列挙範囲も拡大）。

  **開放課題**:
  (a) LEADFLIP-GEN の一般 j 手証明（K8434 から継続。m ≥ 1 補正項の
      総和が f(v) 型に閉じる機構の厳密計算）。
  (b) A5-ZERO の一般化: k=1 行の一般 a（NumL(a,1,v) の零点構造）と、
      j スライスの小 a 側零点（j=4: v=1 の a=5、j=5: v=1 の a∈{5,6,7}）
      の統一説明。
  (c) j=6 スライス（k=a−5 行）への適用: STIR-TOP7 には S(n,n−6) の
      型数え上げ（合併数6、タイプ数11）と e₆ が必要。パイプラインは
      機械的に拡張可能だが係数サイズと A0 の増大に注意。
  (d) J5-SIGN の v ≥ 26 拡張（証明書は機械生成可能）。
