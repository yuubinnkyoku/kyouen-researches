---
id: K3059
title: "**全 F_q 形の Frobenius trace モーメント**: M_k(q)=Σ_C|C|P_C(q)t(C)^k/(51840q⁴) は **M_k(q)=μ_k+Σ_{j=1}^4 c_{k,j}q^{-j}** (μ_k は W(E6) の Haar モーメント) で、μ_k = [1,1,2,4,10,27,83,281,1059,4400,20114] (k=0..10)。**M₁(q)=1 (全 q)**、M₂(q)=2−q⁻³、M₃(q)=4−3q⁻³+q⁻⁴、M₄(q)=10−q⁻¹+3q⁻²−15q⁻³+7q⁻⁴。係数表 k≤10 は全整数; q=2 は 36 orbit の重み付き直接計算と一致、q=2..128 の 24 q 値で恒等式検証。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "mean Frobenius trace over all smooth cubic surfaces over F_q is exactly 1 for every q"
- "second trace moment M2(q)=2-q^-3; exact moment polynomials M_k(q)=mu_k + c1/q+...+c4/q^4"
- "Haar moments of t=1+chi6 over W(E6): 1,1,2,4,10,27,83,281,1059,4400,20114"
- "correction coefficients c_k,j integral for k<=10; q=2 checked against 36 orbit sizes"
relations:
- type: extends
  target: K3022
  note: "t=1+χ6; Haar モーメント ⟨t⟩=1, ⟨t²⟩=2 (K3022) を高次まで拡張"
- type: related
  target: K3060
  note: "形数 #forms(C)=|PGL4(q)|·|C|P_C(q)/51840 を用いた重み付き平均 (P_C は Das 公式)"
- type: related
  target: K3021
  note: "mass 公式/形数 (q=2 は K3021) の全 q 版を重みとして使用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/zeta_trace_moments.py
  role: solver
  note: "mu_k (k=0..10), c_{k,j} を整数で計算; q=2..128 の 24 q 値で direct 評価と照合; q=2 は 36 orbit の重み付き平均と照合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_trace_moments.json
  role: data
  note: "haar_moments_mu, correction_coefficients, closed_forms, q_values_checked 24, mismatches [], q2_direct_by_orbit_sizes, checks 7 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_trace_moments.log
  role: log
  note: "実行ログ: k=0..10 の mu と c1..c4; mismatches 0, q2 ok True, closed ok True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ZETAMOM/* ゲート"
---

## 設定

Das の数え上げ (field_spectrum.json; `Pr[C](q)=|C|P_C(q)/(51840q⁴)`, P_C(q)=q⁴+a_Cq³+b_Cq²+c_Cq+d_C)
から、F_q 上の全滑らか立方曲面にわたる Frobenius trace t=t(C)=1+χ6(C) の
形重み付き (mass 重み付きと同じ) k 次モーメントは

    M_k(q) = Σ_C #forms(C) t(C)^k / Σ_C #forms(C)
           = Σ_C |C| P_C(q) t(C)^k / (51840 q⁴).

P_C は q の 4 次多項式なので、M_k(q) は q⁻¹..q⁻⁴ の補正を持つ:
M_k(q)=μ_k + c_{k,1}q⁻¹ + c_{k,2}q⁻² + c_{k,3}q⁻³ + c_{k,4}q⁻⁴、
μ_k = (1/51840)Σ_C|C|t(C)^k (W(E6) の class-size 重み Haar モーメント)。

## 結果 (zeta_trace_moments.py)

| k | μ_k | c₁ | c₂ | c₃ | c₄ |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 2 | 0 | 0 | −1 | 0 |
| 3 | 4 | 0 | 0 | −3 | 1 |
| 4 | 10 | −1 | 3 | −15 | 7 |
| 5 | 27 | −10 | 30 | −80 | 50 |
| 6 | 83 | −70 | 231 | −496 | 345 |
| 7 | 281 | −455 | 1617 | −3248 | 2401 |
| 8 | 1059 | −2856 | 10962 | −21960 | 16737 |
| 9 | 4400 | −17955 | 73773 | −150545 | 116950 |
| 10 | 20114 | −114115 | 497892 | −1039991 | 817915 |

- 閉じた形 (k≤4):
  - **M₁(q)=1** (全 q: 平均 trace は q によらず 1)
  - **M₂(q)=2−q⁻³** (分散 = 1−q⁻³)
  - **M₃(q)=4−3q⁻³+q⁻⁴**
  - **M₄(q)=10−q⁻¹+3q⁻²−15q⁻³+7q⁻⁴**
- μ_k は k=0..10 で [1,1,2,4,10,27,83,281,1059,4400,20114]。μ₁=1, μ₂=2 は K3022 の
  直交関係 ⟨t,1⟩=1, ⟨t,t⟩=2 と一致。
- **q=2 の直接確認**: 36 F2 orbit の size を重みに Σ size·t(C)^k / 322560 を計算し、
  P_C 公式の M_k(2) と k=0..10 全一致 (不一致 0)。
- **恒等式検証**: q ∈ {2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,49,64,128}
  の 24 q 値で、M_k(q) の直接評価と係数公式が k=0..10 で全一致 (mismatches 0)。
- q=2 の例: M₁=1, M₂=15/8, M₃=59/16; （M₂(2)=2−1/8=15/8）。
- 0 次の μ₀=1、q=2 の total forms 322560 = |PGL4(F2)|·2⁴。

## 検証

- ゲート `ZETAMOM/*` 2 個、テスト `ZetaTraceMomentTests`。
- lead 計算 (P_C 式は field_spectrum の Das 公式; q=2 は orbit size 実データで重み付け)。
- 独立 subagent は未実施 (数値は zeta_weil_polynomials / DS の form counts と整合)。

## 限界

- P_C(q) (Das の数え上げ公式) を前提とする。この公式の全 q での証明は本項目ではなく、
  q=2 の形数は f2 census (322560 forms) と一致することを確認。
- 高次モーメント μ_k・補正係数の先行研究 (Das/Bergvall–Gounelas 等) との照合は未実施;
  本項目は「既存の P_C 公式から導かれる厳密な有理関数」の計算。
- q は素数冪一般について式は成立するが、直接確認は 24 q 値。
- 形重み付き平均であり、「F_q-同型類の一様平均」ではない (mass 重みと同じ)。
