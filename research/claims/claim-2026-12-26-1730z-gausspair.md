---
claim_id: claim-2026-12-26-1730z-gausspair
session: 2026-12-26 1545z fastlane (1730z extension)
status: CLOSED
created: 2026-12-26
items: [K3471, K3470]
---

# claim: AB-DICHOTOMY / GAUSS-PAIR — shared 素数のガウス素ペアリング（K3471）と D3x11 の構造的還元

## 目標

K3470 未解決 (1)(iii)（D3x11 = 単一 shared 新素数・v_q(M) = 2・
B < 4/3 の排除）に内部構造を与える。危険シナリオの探索空間を
構造定理で割る。

## 主張

1. **AB-DICHOTOMY（全称・手証明）**: p | g なら
   p | t−b ⟹ p | A₁ ∧ p ∤ B₁（p | y₁ ∧ p ∤ y₂）、
   p | t+b ⟹ p | B₁ ∧ p ∤ A₁（p | y₂ ∧ p ∤ y₁）。
   A₁ = tb+h², B₁ = tb−h², y₁ = (b−t)/2, y₂ = (t+b)/2、
   M = A₁²+(2hy₁)² = B₁²+(2hy₂)²。W-source は常に A₁ 側。
2. **GAUSS-PAIR（全称・手証明・v_p(u) = v_p(v) = 1）**:
   p = ππ̄、π | t+hi に向きを定めると
   p | t−b なら **π | b+hi が強制**（cross は AB-DICHOTOMY と矛盾して
   全称的に不可能）で π² | B₁+2hy₂i・A₁+2hy₁i = p·w（w は p と
   Z[i] で互い素）。p | t+b なら逆に **π | b−hi が強制**で
   π² | A₁+2hy₁i・B₁+2hy₂i = p·w'。
3. **D3x11-STRUCTURE（全称・手証明）**: D3x11 は
   α = (t+hi)/π, β = (b+hi)/π（Norm(α) = u/q = d·s₀・
   Norm(β) = v/q = (Q/d)·s₁ がともに Q-smooth）・
   α−β = π̄·m（m = (t−b)/q ≠ 0）という same-side 構成に完全還元。
   K3470 未解決 (1)(iii) の排除対象はこの S-unit 型構成の非存在に純化。

## 検証

- gausspair-check.js（新規・BigInt 厳密ガウス整数演算:
  Cornacchia で π = a+ci を構成、π | x+yi ⟺ p | xa+yc ∧ p | ya−xc、
  π² | z ⟺ p² | z·π̄² 両成分、α·π = t+hi・Norm(α) = u/p・
  α−β = π̄m の恒等式検証、shared-coverage（g の素因数が
  primes(Q) ∪ primes(W) で尽きることの候補ごと検証））。
- h ≡ 3 mod 4, h ≤ 299999・**1146855 候補**: shared 候補 339619・
  shared 素数インスタンス 368830（AB-DICHOTOMY 違反 0）・
  v_p(u) = v_p(v) = 1 インスタンス 265694（GAUSS-PAIR 強制
  same-side 121893 / cross 143801、違反 0）。EXACT-ONE-OF・
  p ∤ h・p ∤ k・W-source ⟹ t−b・t+b ⟹ Q・shared-coverage も違反 0。
- **h ≤ 99999 の計数は K3469 census と完全一致**
  （93089 / 83221 / 17829 / 54765+28456+0 / 17829+0）—
  3 実装目の独立一致。
- 出力: outputs/gp-99999.json・gp-199999.json・gp-299999.json
  （MANIFEST-sha256 更新済み）。

## スコープ

- 主張 1–3 は Family A・j = 1・h ≡ 3 mod 4 での全称・初等証明付き。
  機械検証は証明の転写ミスに対する独立検証であり、有限計算を
  全称の根拠にはしていない。
- D3x11 の完全排除には至らず（Q-smooth ノルムの α, β の非存在は
  S-unit 型）。h ≤ 299999 で D3x11 クラス 0 件（K3470 qparam-check
  と整合）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
