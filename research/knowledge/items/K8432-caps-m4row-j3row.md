---
id: K8432
title: "CAPS クロス除数問題 t=0 列 j=3 スライス（k=a−2 行）の bivariate 2基底閉形式と符号完全決定: Lemma STIR-TOP4 (Δ^{a−2}P(0) の4係数 Stirling 帰着・S(a+1,a−2)=C(a+1,4)+10C(a+1,5)+15C(a+1,6)・K8427 STIR-TOP2/K8429 STIR-TOP3 の拡張) + Theorem J3-ROW-CLOSED (D_j3(a,v) = (v+1)^{a−7}P₃(a,v) + v^{a−4}Q₃(a,v)・P₃ は a次数6/v次数7・Q₃ は a次数6/v次数4・全14係数明示・STIR-TOP4 と上位4係数パイプラインによる記号導出・K8430 開放課題(c)を解決) + Theorem LEADFLIP-J3 (a⁶係数 p3_6(v) = (v³/48)(v³−3v²−3v−1) = (v/6)p₄(v)・j=2 と同一の3次式・q3_6(v) = −(v−1)³/48) + Theorem J3-SIGN (符号完全決定: v=1 は a≥11 で負・v=2 は a≥19・v=3 は a≥50・K8401 STAIR-T0 の A_3(v=2)=19・A_3(v=3)=50 と完全一致の独立再導出+全称化・v∈[4,25] は全 a≥5 で正・機械証明書付き)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, j3-slice, bivariate-closed-form, two-base-collapse, stirling-reduction, lead-coefficient-flip, v-direction-dichotomy, sign-structure, machine-certificate, staircase-thresholds]
relations:
  - extends K8429
  - extends K8430
  - extends K8401
  - extends K8427
  - depends-on K8400
  - depends-on K8406
  - related K8402
artifacts:
  - research/experiments/caps-m4row-j3row-20270101/README.md
  - research/experiments/caps-m4row-j3row-20270101/scripts/verify_j3row.py
  - research/experiments/caps-m4row-j3row-20270101/output/j3row_verification.json
  - research/experiments/caps-m4row-j3row-20270101/MANIFEST.sha256
scope: |
  K8430 は j=2 スライス（k=a−1 行）を bivariate 2基底形式に圧縮し v 方向
  符号論を確立したが、その手法が一般 j に移植できるかは開放課題 (c)
  だった。本項目は j=3 スライス（k=a−2 行、K8401 規約の j=3）に同じ
  手法を適用し、閉形式の記号導出から符号の完全決定までを一気に達成
  する。さらに a 最高次係数が j=2 と同一の3次式 v³−3v²−3v−1 を持つ
  ことが分かり、LEADFLIP の普遍性（予想）が生まれた。

  **Lemma STIR-TOP4 (hand proof・機械 pin)**: 次数 ≤ a+1 の任意の
  多項式 P について Δ^{a−2}P(0) = (a−2)!·([t^{a−2}]P + C(a−1,2)·[t^{a−1}]P
  + (C(a,3)+3C(a,4))·[t^a]P + (C(a+1,4)+10C(a+1,5)+15C(a+1,6))·[t^{a+1}]P)。
  Δ^{a−2}t^i|₀ = (a−2)!·S(i,a−2)（第二種 Stirling）と
  S(a−2,a−2)=1・S(a−1,a−2)=C(a−1,2)・S(a,a−2)=C(a,3)+3C(a,4)
  （K8429 と同じ式）・S(a+1,a−2)=C(a+1,4)+10C(a+1,5)+15C(a+1,6)
  （新規、S(n,n−3) の標準公式）による。kit G3 が a∈[5,12] で
  前進差分の直接計算と照合。

  **Theorem J3-ROW-CLOSED (J3-BIVAR)**: 正規化行値
  D_j3(a,v) := d_{a−2}(0)|(a,v)/(a−2)! は全 a ≥ 5・全 v ≥ 0 で

    D_j3(a,v) = (v+1)^{a−7}·P₃(a,v) + v^{a−4}·Q₃(a,v)

  と書ける。P₃(a,v) = Σᵢ₌₀⁶ p3ᵢ(v)aⁱ（a次数6・v次数7）、
  Q₃(a,v) = Σᵢ₌₀⁶ q3ᵢ(v)aⁱ（a次数6・v次数4）、全14の v 多項式係数は
  kit に明示（K8429 の11項手導出に対し、今回は6項の積構造の上位4係数
  パイプライン（対称関数 e₀..e₃ の a 多項式公式 × 畳み込み × 次数
  アライメント）を sympy で機械導出し、per-v 14元連立を a∈[5,18] の
  14点で厳密解いた pin 168係数と完全一致、engine grid 256点で照合）。
  v=0 では恒等的 0（K8425 V0-TOP 構造の j=3 インスタンス）。

  **Theorem LEADFLIP-J3**: P₃ の a⁶ 係数は

    p3_6(v) = (v³/48)·(v³−3v²−3v−1) = (v/6)·p₄(v)

  であり、**j=2 の LEADFLIP と同一の3次式** f(v) = v³−3v²−3v−1 が
  支配する。よって a→∞ の漸近符号の v 境界は j=2 と同じ
  v* = 1+∛4+∛2 ≈ 3.847。また Q₃ の a⁶ 係数は
  q3_6(v) = −(v−1)³/48（j=2 は q₄(v) = −(v−1)²/8）。
  パターン予想: 一般 j の a^{2(j−1)} 係数は (v^j/c_j)·f(v)、
  Q 側リードは −(v−1)^{j−1}/c'_j（開放課題 (c)）。

  **Corollary VDIR-J3**: v ≤ 3 は eventual negative、v ≥ 4 は
  eventual positive（j=2 と同じ二分法、同じ代数的境界）。

  **Theorem J3-SIGN (機械証明書)**: j=3 スライスの符号地図:
  - v=0: 恒等的 0
  - v=1: D < 0 ⟺ a ≥ 11（[5,10] は正）
  - v=2: D < 0 ⟺ a ≥ 19
  - v=3: D < 0 ⟺ a ≥ 50
  - v ∈ [4,25]: D > 0 for ALL a ≥ 5（負集合は空）
  証明: 各 v で a ∈ [5,999] を Fraction 厳密列挙し、a ≥ 1000 は
  単調不等式証明書（|p3_6|/2·a⁶ の下界と指数項の上界）で閉じる。
  25個の v 証明書すべて PASS（kit G5、25,006 チェック）。
  **K8401 STAIR-T0 との照合**: 閾値 19（v=2）と 50（v=3）は彼らの
  A_j 表の A_3 と完全一致（独立の手法による再導出。彼らの定義域
  a ≥ max(6,j) を a ≥ 5 に拡張し、小 a 側 [5,A_v) の正性も初めて
  証明）。v=1 の閾値 11 は EXP-POLY の定義域外で新規。

  **開放課題**:
  (a) v ≥ 26 の J3-SIGN 拡張（証明書は機械生成可能）。
  (b) j=4（k=a−3 行）への適用: STIR-TOP5 は S(a+1,a−3) =
      C(a+1,5)+15C(a+1,6)...（S(n,n−4) の公式）が必要で、上位5係数
      パイプラインに拡張。a次数は 2(j−1) で成長。
  (c) LEADFLIP の普遍性: 一般 j の a^{2(j−1)} 係数が (v^j/c_j)f(v)
      型であることの証明（j=2,3 で確立、構造は e₃ 以深の対称関数に
      よる高次 Stirling 係数の v 依存）。
  (d) 閾値 A_v^{(j)} の j 方向成長（v=3: A^{(2)}=32, A^{(3)}=50、
      K8401 の A_j 表 j=1..9 との整合の理論化）。
---

## 検証

kit `research/experiments/caps-m4row-j3row-20270101/`:
6 ゲート ALL PASS・25,532 チェック・約 4.6 秒・決定論的
（出力 JSON md5 7117064e688c52644ed34144a0ab29d5）。
tamper 検出 7/7。

## 他レーンとの関係

- K8429/K8430: j=2 スライス（本項目の手法の源）。
- K8401 STAIR-T0: A_j 階段の A_3(v=2)=19・A_3(v=3)=50 を再導出・全称化。
- K8402 DASIGN: t=0 帯の符号構造の理論枠。
