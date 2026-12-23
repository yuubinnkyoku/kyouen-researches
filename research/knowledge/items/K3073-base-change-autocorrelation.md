---
id: K3073
title: "**base-change autocorrelation**: 10 自然 W(E6)-集合と d=2..12 で M_d(S)=E[π_S(C^d)], A_d(S)=E[π_S(C)π_S(C^d)] を厳密計算。W(E6) は全既約指標が整数 (classes rational), exponent 360; **gcd(d,30)=1 (d=7,11) では power map が全 25 類を固定** → A_d=E[X_S²], M_d=M_1, corr=1。**d=5,9,10 で負相関**: d=5 tri45 −0.211, int135/flags −0.102, pairs −0.032; d=9 lines27 −0.082, int −0.026, pairs −0.007, flags −0.026; d=10 tri45 −0.121。d=5 の非固定類は order5/10 の C15,C25 のみ; tri45/int135/flags はそこで π=0 のため A_5=E[X²] だが Cov<0 (M_5>1)。q=2 でも負符号を確認。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "base-change autocorrelation E[X_S(C) X_S(C^d)] of configuration point counts for 10 natural W(E6)-sets, d=2..12"
- "W(E6) has integer character values and exponent 360; power maps with gcd(d,30)=1 fix all 25 classes"
- "negative base-change covariance at d=5 for tritangents/intersecting pairs/flags/pairs, at d=9 for lines/int/pairs/flags, at d=10 for tritangents"
- "d=5: only C15,C25 (order 5,10) are non-fixed by the power map"
relations:
- type: extends
  target: K3070
  note: "d=1 の E[X_S²]/E[X_S] を d≥2 の base-change 版 M_d,A_d に拡張; 同じ P_C(q) 重み"
- type: extends
  target: K3069
  note: "π_S(C^d)=Σ_{m|d} m c_m を 10 集合の cycle type から計算"
- type: related
  target: K3062
  note: "π_S(C^d) は cycle type の d 乗 (m|d の寄与)"
- type: related
  target: K3066
  note: "signed rootct / E6 分離能の枠組み; ここでは π_S(C^d) の base-change 相関"
- type: related
  target: K3054
  note: "W(E6) の class rationality / exponent 360 (L_C の cyclotomic lcm 360) と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/base_change_correlation.py
  role: solver
  note: "10 集合 × d=2..12 の M_d, A_d の u^0..u^4 係数, Haar 共分散・相関, power-map 固定類数, q=2 負符号例を Fraction で計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/base_change_correlation.json
  role: data
  note: "per_d 2..12 (mean_d_coeffs, cross_coeffs, haar_*, cov_negative, cross_equals_second), negative_correlations 9 cases, q2_negative_cases, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/base_change_correlation.log
  role: log
  note: "実行ログ: fixed classes by d, negative corr cases, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "BCORR/* 3 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_base_change_correlation.py
  role: verifier
  note: "DSH subagent bc-verifier の独立再計算 script (36KB)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_bc_verify_details.json
  role: verifier
  note: "bc-verifier の独立検証 details: all_ok True, 47/47 checks, failures [], 220 coefficient arrays match; 符号 census 99 pos/2 zero/9 neg"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_bc_verify_report.md
  role: verifier
  note: "bc-verifier 最終レポート: all values confirmed; 2 zero (d=9 ds36, d=9 tri45) を指摘; 5280/5280 direct 24q, 220/220 q=2 orbit checks exact"
---

## 設定

自然集合 S (K3069 の 10 種) と d≥1 に対し、Frobenius 類 C の曲面について

    X_S(C)=π_S(C),   X_S(C^d)=π_S(C^d)=#S(F_{q^d}) = Σ_{m|d} m c_m(C),

    M_d(S;q) = E[X_S(C^d)] = Σ_C |C| P_C(q) π_S(C^d)/(51840 q⁴),
    A_d(S;q) = E[X_S(C) X_S(C^d)] = Σ_C |C| P_C(q) π_S(C) π_S(C^d)/(51840 q⁴).

d=1 では M_1=E[X_S], A_1=E[X_S²] (K3070)。本項目は d=2..12 について
u=1/q の係数 (u⁰..u⁴)・Haar 極限・共分散・相関を計算した。ここで
π_S(C^d)=Σ_{m|d} m c_m(C) は cycle type から一意に決まる。

## 構造的事実 (検証済み)

- **W(E6) は全 25 類が rational**: character table の全値が整数 (最大 90)。
- class order の集合は {1,2,3,4,5,6,8,9,10,12}, **exponent 360** (K3054 の cyclotomic
  lcm 360 と整合)。
- **power map C→C^d が全 25 類を固定 ⟺ gcd(d,30)=1** (d=2..12 で確認):
  d=7,11 は 25/25 固定; 他は 6,12,6,23,2,6,12,5,2 固定。
  理由: 全既約指標が整数 (rational classes) なので gcd(d, |g|)=1 なら g^d∼g;
  class orders の素因子は 2,3,5 のみ。よって gcd(d,30)=1 のとき
  π_S(C^d)=π_S(C) ∀C,S ⇒ A_d=E[X_S²], M_d=M_1, corr=1。

## 結果 (base_change_correlation.py)

### 1. Haar 相関の表 (d=2,3,4,5,6,7,9,10,11,12)

| scheme | d2 | d3 | d4 | d5 | d6 | d7 | d9 | d10 | d11 | d12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lines27 | .649 | .309 | .564 | .248 | .130 | **1** | −.082 | .271 | **1** | .169 |
| ds36 | .680 | .465 | .429 | .128 | .426 | **1** | .000 | .253 | **1** | .304 |
| tri45 | .697 | .413 | .446 | **−.211** | .494 | **1** | .000 | **−.121** | **1** | .467 |
| sixers72 | .500 | .541 | .363 | .180 | .322 | **1** | .084 | .177 | **1** | .241 |
| int135 | .648 | .238 | .495 | **−.102** | .219 | **1** | **−.026** | .028 | **1** | .244 |
| skew216 | .584 | .321 | .347 | .046 | .207 | **1** | .023 | .191 | **1** | .159 |
| pairs351 | .650 | .286 | .439 | **−.032** | .226 | **1** | **−.007** | .120 | **1** | .209 |
| flags135 | .648 | .238 | .495 | **−.102** | .219 | **1** | **−.026** | .028 | **1** | .244 |
| sixerline432 | .346 | .325 | .208 | .086 | .122 | **1** | .067 | .112 | **1** | .095 |
| dsline432 | .346 | .325 | .208 | .086 | .122 | **1** | .067 | .112 | **1** | .095 |

- **負相関は d=5,9,10 の 9 ケース**:
  - d=5: tri45 (−0.2114), int135 (−0.1017), flags135 (−0.1017), pairs351 (−0.0320)
  - d=9: lines27 (−0.0816), int135 (−0.0259), flags135 (−0.0259), pairs351 (−0.0066)
  - d=10: tri45 (−0.1211)
  - **d=9 の ds36 と tri45 は corr=0 exactly** (Cov=0; すなわち A=md=8,9, m1=1)。
    符号 census (110 cases = 11 d × 10 schemes): **99 positive, 2 zero, 9 negative**。
    d=7,11 は全 scheme で 1。
- **q=2 でも同じ負符号** (orbit 重み; `q2_negative_cases`): 例 d=5 tri45 corr
  −0.2847, int135 −0.1531, pairs351 −0.0384; d=9 lines27 −0.1762;
  d=10 tri45 −0.3059。
- d=5 の非固定類は **C15 (order5) と C25 (order10)** のみ (23/25 固定)。
  tri45/int135/flags135 では π_S(C15)=π_S(C25)=**0**。
  よってこれらの scheme では A_5 の積に非固定類が寄与せず
  **A_5=E[X_S²] と一致** (3 scheme)。しかし M_5(S) は M_1(S)=1 より大きい
  (tri45 M_5=7, int135=19, flags135=19; Haar 値) ので **Cov=A−M1·M5<0**。
  (一般に M_1(S)=1 だが pairs351 だけは M_1=2; d=5 の pairs351 も Cov<0。)
- d=2 の M_2 係数例: lines [3,−1,−1,2,−1]; sixers [5,−4,−3,4,−1];
  int135 [6,−5,−5,10,−2]; tri45 [3,−2,−2,2,−1]。
  d=2 の A_2 係数例: lines [7,−5,−2,6,4]; sixers [15,−30,1,9,43];
  int135 [37,−67,18,41,23]。
- 全 d=2..12 × 10 集合の M_d, A_d 係数・Haar 値・共分散・相関は JSON に保存。
- 検証: 24 q 値の直接評価 (mismatches 0); q=2 の 36-orbit 重み (q2_mismatches 0);
  `checks` 10 個全て True。

## 検証

- ゲート `BCORR/*` (run.py)、テスト `BaseChangeCorrelationTests`。
- **独立 DSH subagent bc-verifier が再計算** (`verify_base_change_correlation.py`,
  `output/subagent_bc_verify_details.json`; report 追記): **all_ok=True, 47/47 checks,
  failures []**; 220 coefficient arrays 一致, power-map fixed counts, negative 9 cases,
  d=5 mechanism, q=2 negative 一致。**訂正**: 非負 101 cases のうち d=9 ds36 と
  d=9 tri45 は cov=0 (corr=0) で、strictly positive ではない (99 pos, 2 zero, 9 neg)。
  これを K3073 本文に反映済み。
- d=1 は K3070 の second moment と一致; d=7,11 の corr=1 は power-map 固定から。
- q=2 の負例は orbit 重みで直接計算。

## 限界

- 同一 scheme の autocorrelation のみ; cross-scheme `E[π_S(C)π_T(C^d)]` は未計算。
- d=2..12 の有限範囲; 負相関の一般パターン (d が 3,5 の倍数等) は未証明。
- Haar 相関が主; 有限 q の符号は負 9 ケースと q=2 例のみ確認 (全 q は未確認)。
- P_C(q) は Das 公式前提; q=2 は f2 orbit と一致。
