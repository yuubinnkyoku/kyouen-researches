---
id: K3136
title: "半ビットの冪剰閉形式 Lemma HB と u_P の根なし Vieta 計算 Lemma VI(奇数 q ノルム模型、全奇素数 q で proved): halfbit(x) = (N_{E/K}(x)/g2^c)^{(q−1)/2} ∈ {±1} ⊂ GF(q)(c = λ(x) mod (q+1))。証明: g2 は K* の生成元(位数 q²−1)なので Klog(N) = λ + 2(q+1)t と書けば N/g2^c = g2^{λ−c}·(g2^{2(q+1)})^t で g2^{2(q+1)} = (g2^{q+1})² ∈ (GF(q)*)²、λ = c なら χ_q = +1、λ = c+(q+1) なら χ_q(g2^{q+1}) = g2^{(q²−1)/2} = −1。u_P は接線固定点二次 Cr²−2Ar−B の Vieta 係数(σ=2A/C, π=−B/C、C=0 は {∞, −B/(2A)})から根を解かず計算可能"
kind: proposition
status: proved
topics: [geometry, algebra]
aliases:
- Lemma HB (halfbit power-residue form, PROVED for every odd prime q): for a point x with N = N_{E/K}(x) != 0, label lambda(x) = Klog(N) mod 2(q+1), class c = lambda mod (q+1): halfbit(x) = +1 if lambda = c else -1 equals (N / g2^c)^{(q-1)/2}. Proof: g2 generates K* (order q^2-1, model definition), Klog(N) = lambda + 2(q+1)t, so N/g2^c = g2^{lambda-c} * (g2^{2(q+1)})^t with g2^{2(q+1)} = (g2^{q+1})^2 in (GF(q)*)^2 (g2^{q+1} in GF(q)* since its (q-1)-th power is g2^{q^2-1} = 1); if lambda = c the quotient is a GF(q)-square (chi = +1), if lambda = c+(q+1) it is g2^{q+1} times a square and chi_q(g2^{q+1}) = g2^{(q^2-1)/2} = -1 (g2 generates K*). Labels index K*/(GF(q)*)^2: same label iff norm ratio in (GF(q)*)^2
- V0: model label lambda(x) = Klog(N_{E/K}(x)) mod 2(q+1) for all points, all q <= 37
- Lemma VI (root-free u_P, universal derivation): u_P = (N(r0)N(r0') / g2^{i1+i2})^{(q-1)/2} where r0, r0' are the iota fixed points (roots of C r^2 - 2A r - B = 0; C = 0 case: {infinity, -B/(2A)} - the finite root is -B/(2A), NOT -B/A) and i1+i2 is the INTEGER sum of the two tangent class indices (never reduced mod q+1); N(r0)N(r0') = Nu^2 pi^2 + Nu n pi sigma + Nu Nv (sigma^2 - 2 pi) + n^2 pi + n Nv sigma + Nv^2
- square-scaling invariance (V3b): the actual tangent point norms differ from N(r0)N(r0') by (lam1 lam2)^2 in GF(q)*^2 (tangent points are lam_k (r_k u0 + v2)), which does not affect u_P since (q-1)/2-th powers kill GF(q)* squares
- debug record: the initial V3 implementation had two latent bugs that only surfaced for q >= 5 (at q = 3, B = 0 and scale = 1 masked them): (a) the C = 0 finite fixed point was taken as -B/A instead of -B/(2A), (b) the check demanded exact equality of the Vieta product with the actual norm product instead of equality up to a GF(q) square
evidence: HB・VI とも全称導出(キット notes/cprime-rank-proof.md §4、模型の定義(g2 = K* の生成元、Klog、λ = Klog(N) mod 2(q+1))のみに依存)。cprime_e4.py による独立実装の全点検証(q ∈ {3,...,37}、V0/V1/V2/V3a/V3b ALL PASS、outputs/e4_small.json + e4_big.json)。χ_q(g2^{q+1}) = −1 も全 q で直接確認(生成元性からの系)。
relations:
- type: supports
  target: K3134
  note: "HB により E の成分は冪剰記号として書け、G = E^T E の成分は行にわたる冪剰特徴和になる(U1 への Jacobi 和路線の入力)"
- type: related
  target: K3108
  note: "前 log の残課題「δ 半ビットの閉形式」への回答: GF(q) 文字公式は否定済み(2015z/2215z)だが、K* 冪剰記号レベルでは閉形式がある"
- type: related
  target: K3126
  note: "固定点二次 Cr²−2Ar−B の取り扱い(B3 検証)を一般化: 有限根の正確な値 −B/(2A) と u_P の根なし計算"
artifacts:
- path: research/experiments/oddq-cprime-rank-0300z-20261224/scripts/cprime_e4.py
  role: verifier
  note: "V0-V3b 検証器(q ∈ {3,...,37} ALL PASS)"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/e4_small.json
  role: output
  note: "q ≤ 19 の検証結果"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/e4_big.json
  role: output
  note: "q = 23..37 の検証結果"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/notes/cprime-rank-proof.md
  role: proof-note
  note: "§4: HB の記述・検証、VI の全称導出、デバッグ記録"
---

# 半ビットの冪剰閉形式と u_P の根なし計算

## 主張

1. **Lemma HB(status: proved、全称)**:
   halfbit(x) = (N_{E/K}(x)/g2^c)^{(q−1)/2}。証明は模型の定義
   のみから(g2 = K* 生成元、N/g2^c = g2^{λ−c}·(GF(q)* 平方)、
   χ_q(g2^{q+1}) = g2^{(q²−1)/2} = −1)。割線点では 2 根の
   どちらでも同じ値(δ は根の選択に依存しない、K3077 Thm S)。
2. **Lemma VI(status: proved、全称)**: u_P は固定点二次の
   Vieta 係数から根なしで計算できる。C = 0 の有限根は
   −B/(2A)。実ノルム積との差は GF(q) 平方で無害。

## 意義

- 前セッション以来の残課題「δ 半ビットの閉形式」: GF(q) レベルの
  単純文字公式は全否定済みだったが、K* 冪剰記号レベルでは
  閉形式がある(全称証明)。E/F の成分を特徴和として扱う次段
  (U1/U2)の入力になる。
- u_P の根なし計算は、E/F を模型の幾何データなしに
  (A, B, C, Nu, n, Nv から)構成できることを意味する。

## 根拠

- 証明: キット notes/cprime-rank-proof.md §4(HB・VI とも全称)。
- 数値検証: cprime_e4.py V0-V3b、q ∈ {3,...,37} ALL PASS
  (独立実装による照合)。

## 限界・今後

- q = 41 の数値検証は 5 分超で未完(打ち切り。証明は全称なので
  検証範囲の拡大は照合の意味のみ)。
