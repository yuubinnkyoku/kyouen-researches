---
id: K2618
title: "不活性・分岐スケーリング定理 — q = 2 または q ≡ 3 (mod 4) 素数に対し X_{q·m} = q·X_m（完全集合等式・全称・初等手証明）。帰結: rest = 2^a·∏(q≡3)^f のとき failure(rest·p²) ⟺ failure(p²) ⟺ b² ≥ 15a² が K2617 の全称拡張となる（W・D・failure は不活性倍で不変）"
kind: proposition
status: proved
topics:
- circle-lattice-points
- class-invariant
- number-theory
- rational-center
aliases:
- inert/ramified scaling theorem (universal, elementary hand proof): for q = 2 or any prime q = 3 mod 4 and any m >= 1, the full circle class satisfies the exact set identity X_{q*m} = {(qx, qy) : (x,y) in X_m}, where X_m = {(x,y) in Z^2 : x^2+y^2 = m^2}. Proof: for q = 3 mod 4, X^2+Y^2 = 0 mod q forces X = Y = 0 mod q since -1 is a non-QR mod q; for q = 2, X^2+Y^2 = 0 mod 4 forces 2|X and 2|Y since squares are 0 or 1 mod 4
- corollary (universal): W(q*Y) = q*W(Y) and D(q*Y) = q*D(Y) for every finite point set Y (uniform scaling identity), hence failure(q*X_m) iff failure(X_m); therefore for m = rest*p^2 with rest = 2^a * prod(q_i = 3 mod 4)^{f_i} and p = 1 mod 4 prime, failure(m) iff failure(p^2) iff b^2 >= 15a^2 (K2617 criterion) — the inert-rest side of the 0900z census scaling observation is now a theorem, not an observation
- machine verification (independent paths, all zero mismatches): direct-scan set equality on 12,000 (m,q) pairs (m <= 2000 x q in {2,3,7,11,19,23}); fam20 family rest in {2,3,6,7,11,14,19,21,22,33,42} x 211 published primes = 2,321 classes with W = rest*W(p^2), D = rest*D(p^2), failure invariant, K2617 criterion agreement (891 small classes additionally scan-verified as sets); W/D scaling on 981 (m,q) pairs with m <= 600
relations:
- type: depends_on
  target: K2572
  note: W・D・failure の定義は同項に依存
- type: extends
  target: K2617
  note: 同項の failure 条件（b² ≥ 15a²）を m = rest·p²（rest は 2 の冪と q ≡ 3 mod 4 素数冪のみ）へ全称拡張。スケーリング観測の不活性側を観測から定理へ昇格
- type: related
  target: K2616
  note: 同項が観測として記録した rest·p² スケーリングのうち不活性 rest 側を解決（スプリット rest 側は K2619 で反証）
artifacts:
- path: research/experiments/fam20-scaling-density-1110z-20261218/proof.md
  role: proof
  note: Lemma S の手証明（mod 4 平方数・−1 非QR）と系・機械検証の設計
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/inert_scaling_check.js
  role: verifier
  note: 集合等式 12,000 組の直接 scan 検証 + fam20 族 2,321 クラス + m ≤ 600 の W/D スケーリング（すべて不一致 0）
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-inert-scaling.json
  role: data
  note: 検証結果（identityFailures 0・familyFailures 0・wdFailures 0・ALL ZERO）
scope: 定理と系は全称（全 q ∈ {2} ∪ {q ≡ 3 mod 4 素数}・全 m ≥ 1・全 p ≡ 1 mod 4 素数）。機械検証は有限の独立確認（m ≤ 2000・fam20 族 2,321 クラス・m ≤ 600）であり証明の代替ではない。rest に ℓ ≡ 1 mod 4 素因数が入る場合（スプリット側）は本項の対象外で K2619 で反証済み
evidence: universal_elementary_hand_proof_mod4_squares_and_minus1_nonQR_scan_set_identity_12000_pairs_zero_mismatch_fam20_family_2321_classes_W_rest_scaling_D_rest_scaling_failure_invariant_criterion_agreement_zero_mismatch_891_small_classes_scan_verified_WD_scaling_981_pairs_m_le_600_zero_mismatch
---

# 不活性・分岐スケーリング定理 (K2618)

## 定理 (Lemma S)

q = 2 または q ≡ 3 (mod 4) 素数、m ≥ 1 に対し

**X_{q·m} = q·X_m**（集合としての完全等式）。

証明は初等: q ≡ 3 mod 4 では −1 が非平方剰余なので
X²+Y² ≡ 0 (mod q) ⟹ q|X かつ q|Y。q = 2 では平方数は mod 4 で
0/1 なので X²+Y² ≡ 0 (mod 4) ⟹ 2|X, 2|Y。逆向きの包含は自明。

## 系

1. W(q·Y) = q·W(Y)、D(q·Y) = q·D(Y)（一様スケーリング恒等式）。
   したがって **failure は不活性・分岐倍で不変**。
2. m = rest·p²（rest = 2^a·∏(q_i ≡ 3 mod 4)^{f_i}）に対し
   failure(m) ⟺ failure(p²) ⟺ b² ≥ 15a²（K2617 を全称拡張）。

0900z センサスで観測されていた rest ∈ {1,2,3} 側のスケーリング不変性
（41²・61² の 2倍・3倍等）はこれにより観測から定理へ昇格した。

## 検証

独立3経路で不一致 0（詳細は kit の proof.md §1 と
inert_scaling_check.js）:

- 直接 scan による集合等式: 12,000 (m,q) 対（m ≤ 2000 × q ∈ {2,3,7,11,19,23}）
- fam20 族: rest ∈ {2,3,6,7,11,14,19,21,22,33,42} × 211 出版素数
  = 2,321 クラス。W = rest·W(p²)、D = rest·D(p²)、failure 不変、
  K2617 基準（b² ≥ 15a²）一致。m ≤ 100,000 の 891 クラスは
  Gaussian assembly と直接 scan の点集合一致も検証済み。
- 一般 m: m ≤ 600 の 981 (m,q) 対で W/D スケーリング。

## 限界

- スプリット素因数（ℓ ≡ 1 mod 4）を含む rest には適用できない。
  その側の予想は K2619 で反証済み（failure は保存されない）。
- 機械検証は有限範囲の独立確認であり、定理自体の根拠は手証明。