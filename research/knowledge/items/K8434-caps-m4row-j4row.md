---
id: K8434
title: "CAPS クロス除数問題 t=0 列 j=4 スライス（k=a−3 行）の bivariate 2基底閉形式・符号完全決定と LEADFLIP 普遍則の4点確定: Lemma STIR-TOP5 (Δ^{a−3}P(0) の5係数 Stirling 帰着・S(n,n−4)=C(n,5)+25C(n,6)+105C(n,7)+105C(n,8) の型数え上げ手証明+triangle pin) + Theorem J4-ROW-CLOSED (D_j4(a,v)=(v+1)^{a−8}P₄(a,v)+v^{a−5}Q₄(a,v)・P₄ a次数8/v次数8・Q₄ a次数8/v次数5・全18係数明示・上位5係数パイプラインによる記号導出+per-v 18元 pin 216係数+engine grid 255点・K8432 開放課題(b)を解決) + Theorem LEADFLIP-J4 (p4_8(v)=(v⁴/384)(v³−3v²−3v−1)・q4_8(v)=−(v−1)⁴/384) + Theorem J4-SIGN (v=1 は a=5 で厳密に 0・[6,17) 正・a≥17 で負・v=2 は a≥27=K8401 A_4(v=2)・v=3 は a≥67=A_4(v=3) と完全一致の独立再導出+全称化・v∈[4,25] 全 a≥5 で正・機械証明書 24,925 チェック) + LEADFLIP-J5 (j=5 リード p5_10(v)=(v⁵/3840)f(v)・q5_10(v)=−(v−1)⁵/3840・S(n,n−5)=C(n,6)+56C(n,7)+490C(n,8)+1260C(n,9)+945C(n,10)・per-v 22元 pin・c_j=2^j·j! が j=2,3,4,5 の4点で確定し Conjecture LEADFLIP-GEN として定式化)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, j4-slice, j5-slice, bivariate-closed-form, two-base-collapse, stirling-reduction, lead-coefficient-flip, v-direction-dichotomy, sign-structure, machine-certificate, staircase-thresholds, leadflip-general-conjecture]
relations:
  - extends K8432
  - extends K8430
  - extends K8401
  - extends K8427
  - depends-on K8400
  - depends-on K8406
  - related K8402
artifacts:
  - research/experiments/caps-m4row-j4row-20270101/README.md
  - research/experiments/caps-m4row-j4row-20270101/scripts/verify_j4row.py
  - research/experiments/caps-m4row-j4row-20270101/output/j4row_verification.json
  - research/experiments/caps-m4row-j4row-20270101/MANIFEST.sha256
scope: |
  K8432 は j=3 スライス（k=a−2 行）を bivariate 2基底形式で完全決定し、
  a⁶ リード係数が j=2 と同一の3次式 f(v)=v³−3v²−3v−1 を持つことを示した。
  開放課題は (a) v≥26 拡張、(b) j=4（k=a−3 行）への適用、(c) LEADFLIP
  の一般 j 普遍性、だった。本項目は (b) を完全解決し、さらに j=5 の
  リード係数を確定することで (c) に4点の実測基盤を与え、一般則を
  Conjecture LEADFLIP-GEN として定式化する。

  **Lemma STIR-TOP5 (hand proof・機械 pin)**: 次数 ≤ a+1 の任意の多項式 P について
  Δ^{a−3}P(0) = (a−3)!·([t^{a−3}]P + C(a−2,2)·[t^{a−2}]P +
  (C(a−1,3)+3C(a−1,4))·[t^{a−1}]P + (C(a,4)+10C(a,5)+15C(a,6))·[t^a]P +
  (C(a+1,5)+25C(a+1,6)+105C(a+1,7)+105C(a+1,8))·[t^{a+1}]P)。
  中核は S(n,n−4) = C(n,5)+25C(n,6)+105C(n,7)+105C(n,8) で、
  型数え上げ（合併数4の分割タイプ: 5要素ブロック=C(n,5)、4要素+1ペア=15C(n,6)、
  2トリプル=10C(n,6)、トリプル+2ペア=105C(n,7)、4ペア=105C(n,8)）による
  手証明 + Stirling triangle 直接照合（n∈[5,19]）+ テスト多項式への
  還元適用で検証。K8427 STIR-TOP2 / K8429 STIR-TOP3 / K8432 STIR-TOP4
  の系列拡張。

  **Theorem J4-ROW-CLOSED (J4-BIVAR)**: 正規化行値
  D_j4(a,v) := d_{a−3}(0)|(a,v)/(a−3)! は全 a ≥ 5・全 v ≥ 0 で

    D_j4(a,v) = (v+1)^{a−8}·P₄(a,v) + v^{a−5}·Q₄(a,v)

  と書ける。P₄(a,v) = Σᵢ₌₀⁸ p4ᵢ(v)aⁱ（a次数8・v次数8）、
  Q₄(a,v) = Σᵢ₌₀⁸ q4ᵢ(v)aⁱ（a次数8・v次数5）、全18の v 多項式係数表は
  kit に明示。導出は STIR-TOP5 + 上位5係数パイプライン（対称関数
  e₀..e₄ の a 多項式公式 × 畳み込み × 次数アライメント）を sympy で
  機械導出し、per-v 18元連立を a∈[5,22] の18点で厳密解いた pin 216係数
  （v∈[1,12]）と完全一致、engine grid 255点で照合。v=0 は恒等的 0
  （K8425 V0-TOP 構造の j=4 インスタンス）。

  **Theorem LEADFLIP-J4**: P₄ の a⁸ 係数は
  p4_8(v) = (v⁴/384)·(v³−3v²−3v−1)、Q₄ の a⁸ 係数は
  q4_8(v) = −(v−1)⁴/384。j=2,3,4 でリードの分母は 8, 48, 384 と
  c_j = 2^j·j! が成立。

  **Corollary VDIR-J4**: v ≤ 3 eventual negative、v ≥ 4 eventual
  positive（同一の代数境界 v* = 1+∛4+∛2 ≈ 3.847）。

  **Theorem J4-SIGN (機械証明書)**: j=4 スライスの符号地図:
  - v=0: 恒等的 0
  - v=1: D(5,1) = 0（厳密な零点・新規観測）、D > 0 ⟺ a ∈ [6,17)、
    D < 0 ⟺ a ≥ 17
  - v=2: D < 0 ⟺ a ≥ 27
  - v=3: D < 0 ⟺ a ≥ 67
  - v ∈ [4,25]: D > 0 for ALL a ≥ 5（負集合は空）
  証明: 各 v で a ∈ [5,999] を Fraction 厳密列挙し、a ≥ 1000 は
  単調不等式証明書で閉じる。**K8401 STAIR-T0 との照合**: 閾値 27（v=2）
  と 67（v=3) は彼らの A_j 表の A_4 と完全一致（独立再導出+定義域
  a ≥ max(6,j) を a ≥ 5 に全称化+小 a 側正性も初証明）。v=1 の 11 は
  K8432 での閾値、j=4 では 17。v=1 の a=5 の零点は j=4 で初めて現れる
  「行内厳密零点」で、K8425 AK1-UNIV の a=k+1 例外行構造との関係が
  次課題。

  **LEADFLIP-J5 (j=5 リード確定)**: j=5 スライス（k=a−4）に同じ手法を
  適用。S(n,n−5) = C(n,6)+56C(n,7)+490C(n,8)+1260C(n,9)+945C(n,10)
  （型数え上げ: 6要素=C(n,6)、5+ペア=21C(n,7)、4+3=35C(n,7)、4+2ペア=210C(n,8)、
  2トリプル+ペア=280C(n,8)、トリプル+3ペア=1260C(n,9)、5ペア=945C(n,10)、
  triangle pin n∈[6,15]）。上位6係数パイプラインで D_j5 を記号導出し
  （engine 50点照合）、2基底形式 (v+1)^{a−9}P₅ + v^{a−6}Q₅（P₅ a次数10/
  v次数9・Q₅ a次数10/v次数6）のリードは
  p5_10(v) = (v⁵/3840)·f(v)、q5_10(v) = −(v−1)⁵/3840。
  kit G6 は独立の per-v 22元 pin（v∈[1,8]、ホールドアウト点 a∈{27,28,29}
  で照合）でこれを確認。c_5 = 3840 = 2⁵·5!。

  **Conjecture LEADFLIP-GEN (4点確定・未証明)**: 全 j ≥ 2 について
  j スライス（k=a−j+1 行）の2基底形式 D_j = (v+1)^{a−j−4}P_j + v^{a−j−1}Q_j
  において
    P_j の a^{2j} 係数 = (v^j/(2^j·j!))·f(v)、f(v) = v³−3v²−3v−1
    Q_j の a^{2j} 係数 = −(v−1)^j/(2^j·j!)
  が成立する（実測: j=2,3,4,5）。帰結として v 方向二分法（v ≤ 3
  eventual negative / v ≥ 4 eventual positive、境界 v*）は j に依らず
  普遍。注意: リードへの寄与は Stirling 側リード × NumL 側リードの
  積だけではなく、NumL 側 a^{2s−m} 成分 × Stirling 側 a^{2(j−s)+m} 成分
  （m ≥ 1）の全補正項の和として初めて f(v) 型に閉じる（単純リード積
  だけだと g(v) = 4v⁴+v³−3v²−3v−1 型になり実測と矛盾する。この
  消滅機構の一般 j 証明が主要な開放課題）。

  **j=5 符号地図（観測・証明書は本 kit 外）**: v=1: a=6,7 で 0、
  [8,22) 正、a ≥ 22 で負; v=2: a ≥ 35（= K8401 A_5(v=2) と一致）;
  v=3: a ≥ 85（= A_5(v=3) と一致）; v ∈ [4,7]: a∈[6,150] で負なし。
  j=5 の完全決定（J5-BIVAR 全係数+証明書）は次課題。

  **開発中の実際の誤り（記録）**: (i) 最初の Stirling triangle 実装が
  S(n,0)=1 で初期化して全行がずれていた（S(n,0)=0 が正しい。
  S(n,n−4) 公式自体は正しく、engine 78/78 PASS が先にそれを示した）。
  (ii) kit の P4C/Q4C 埋め込みで先頭ゼロを省略して v 次数インデックス
  が1つずれ、G1 が 228 件不一致（j4coef_out.py の完全行をそのまま
  使うことで解決）。(iii) STIR-TOP5 還元テストで次数 > a+1 のテスト
  多項式を使い還元の定義域外で失敗（coefs[:a+2] にスライス）。
  (iv) 手解析の「リード積のみ」近似は f(v) を再生しない（上記の
  m ≥ 1 補正の見落とし。数値抽出で実測 p4_8 = v⁴f(v)/384 を確認して
  修正）。

  **開放課題**:
  (a) LEADFLIP-GEN の一般 j 手証明: m ≥ 1 補正項の総和が f(v) 型に
      閉じる機構。Stirling S(n,n−r) の全 binomial 基底係数と NumL
      上位係数の a 多項式構造の畳み込みの厳密計算が必要。
  (b) j=5 の完全決定: J5-BIVAR 全22係数の per-v pin + J5-SIGN 証明書
      （kit G6 の pin パイプラインを拡張するだけ）。
  (c) v=1 の行内厳密零点（j=4 の a=5、j=5 の a=6,7）の構造説明:
      v=1 では D = 2^{a−j−4}P_j(a,1) + Q_j(a,1) で、Q_j(a,1) の
      小 a での零点。AK1-UNIV の例外行構造との関係。
  (d) J4-SIGN の v ≥ 26 拡張（証明書は機械生成可能）。
