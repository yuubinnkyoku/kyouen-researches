---
id: K3473
title: "QQ-FIRST: {q,q'} 危険形の初出現 — 帯メンバー42 (h ≈ 2.1×10⁶³) の全 102,878 候補で 21 インスタンス (q₀,q₁ とも PRP)・shared-split R ≥ 16 予想の PRP 条件付き反例候補 (R = 12 = 4R(Q) ちょうど)・p は Pocklington 証明済・素数過剰は QR 局所構造で定量的に説明"
kind: computation
status: computed
topics:
  - family-equation
  - divisor-theory
  - prime-heuristics
  - ladder
aliases:
  - QQ-FIRST
  - MEMBER-42
relations:
  - depends_on K3472
  - answers K3472 unres 1 (1820Z, PRP条件付き・否定的: {q,q'} は実在する)
  - refutes K3469 unres 1 (PRP条件付き: shared-split R = 12 < 16)
  - related_to K3470 (R = 4R(Q) ちょうどの境界実例・R ≥ 4R(Q) 側は不破)
artifacts:
  - research/experiments/pellband-1650z-20261226/scripts/bandgcd4-census.js
  - research/experiments/pellband-1650z-20261226/scripts/verify-qq-m42.py
  - research/experiments/pellband-1650z-20261226/scripts/pellband-members.js
  - research/experiments/pellband-1650z-20261226/scripts/delta-measure.js
  - research/experiments/pellband-1650z-20261226/scripts/pocklington-m42.py
  - research/experiments/pellband-1650z-20261226/outputs/bandgcd4-m42.json
  - research/experiments/pellband-1650z-20261226/outputs/verify-qq-m42.json
  - research/experiments/pellband-1650z-20261226/outputs/pellband-members-46.json
  - research/experiments/pellband-1650z-20261226/outputs/delta-m42.json
  - research/experiments/pellband-1650z-20261226/outputs/pocklington-m42.json
scope:
  members: j = 1..46 p-primality scan; j = 42 full candidate census (102,878 candidates); j = 1, 3, 15 full re-census (59 candidates)
  primality: p proven (Pocklington); q0, q1 PRP (BPSW + MR40) — 反例としての確定は素数証明待ち
evidence:
  - type: full-enumeration
    tool: bandgcd4-census.js (1820Z: member 42 (h≈2.1e63, p 64-digit PROVEN prime, k fully factored, 442,368 divisors) full window census of 102,878 candidates: q0>p 102,878/102,878, gcd(q0,q1)>1 in 0 (consistent with BAND-GCD-COMPOSITE), {q,q^2}/{q,q^3} 0 (BAND-KILL), {q,q'} both-PRP 21 instances; q0-prime 1,979 / q1-prime 1,233; naive expectations 457.3 / 289.8 / 1.28 recorded; fast path = sieve<1000 + 12-base MR, composite verdicts always certain so no-danger conclusions are sound; regression vs bandgcd-check.js v1 on members 1/3/15 exact match (59 candidates, near-misses 2/3))
    claims: [first {q,q'} instances, member-42 danger census]
  - type: independent-verification
    tool: verify-qq-m42.py (Python, lib-extra 非依存: 21 インスタンスすべてを (h,p,c) から再導入し window 全条件・BAND-FORCE 恒等式・M = p²q₀q₁・pairwise gcd・q₀<q₁・q₀>p を再検証 + 素数性を MR 40 素数基底 + 強 Lucas (BPSW) で独立再判定: 21/21 ALL OK、p も PRP-BPSW。強 Lucas 実装は 200000 未満で既知の強 Lucas 擬素数のみを通すようセルフテスト済)
    claims: [independent verification of the 21 instances]
  - type: primality-proof
    tool: pocklington-m42.py (p の素数性を Pocklington-Lehmer で証明: p−1 の既分解部分 F = 2³·3²·5·7²·11·13²·83·113·167·239·251·337·4663·45697·75937 (35 桁) > √p (32 桁)、基底 23 で a^(p−1) ≡ 1 かつ全 q | F で gcd 条件成立。証明書は outputs/pocklington-m42.json に保存・再検証済み)
    claims: [member-42 p is PROVEN prime]
  - type: full-enumeration
    tool: pellband-members.js (帯メンバー 1..46 の p 素数性スキャン (Pell 再帰・12-base MR): p-prime は j ∈ {1, 3, 15, 42} のみ。1740Z の h ≤ 10⁴⁵ (30 メンバー) を超える領域 (10⁴⁵ < h < 10⁶⁴) で j = 42 が唯一の p-素数メンバー)
    claims: [4th p-prime member located]
  - type: measurement
    tool: delta-measure.js (102,878 候補の q₀, q₁ の小素数割り切り率 δ_ℓ (ℓ ≤ 97) と恒等式 q₀ = p(c²+1)−2ck, q₁ = p(m²+1)−2mk (違反 0)・gcd(q₀,h) = gcd(q₁,h) = 0 を測定: ℓ ≡ 3 (mod 4), ℓ ∤ h で δ = 0 (K3469 NO-INERT / 判別式 −4h²/p² と整合)、ℓ ≡ 1 (mod 4) で δ ≈ 2/ℓ。局所補正 C₀ = 4.24 (ℓ ≤ 97) が単側素数過剰 1979/457.3 = 4.33 をほぼ完全に説明)
    claims: [QR local structure explains the prime excess]
---

# QQ-FIRST: {q,q'} 危険形の初出現（帯メンバー 42・PRP 条件付き反例候補）

K3472 未解決 (1)「{q,q'}（q₀, q₁ がともに素数）の全称排除」に対する
**否定的な有限回答**。K3472 のエピステミック注記（Bunyakovsky 型・
巨大メンバーで真に発生する可能性）が的中した。

記号は K3472 と共通（BAND-FORCE: F = cp, G = mp, k = cm, 2 ≤ c < m、
q₀ = c²(p−2m)+p, q₁ = m²(p−2c)+p、R(M) = 3X）。

## 主張（有限計算・明示範囲）

**帯メンバー 42**（Pell 再帰 (7,5) → (17x+24y, 12x+17y) の 42 番目）:

- h = 2096425627751569850983773176133729634382949991742476812634833239
  （64 桁 ≈ 2.10×10⁶³）
- p = 2964793555272799671946653940160950323792169332712780937764687561
  （64 桁 ≈ 2.96×10⁶³、**Pocklington 証明付き素数**、p ≡ 1 (mod 4)）
- k = h+1 = 2³·3²·5·7²·11·13²·83·113·239·251·337·1993·4663·45697·75937·
  10455133697821667700137617517（16 素因数・約数 442,368）
- famBand window 候補 **102,878 件**。

**census（bandgcd4-census.js・全候補）**:

- q₀ > p: **102,878/102,878**（BAND-KILL の構造的事実）。
- gcd(q₀, q₁) > 1: **0 件**（系 15 BAND-GCD-COMPOSITE と整合）。
- {q,q²}, {q,q³}: **0 件**（BAND-KILL 機械確認）。
- **{q,q'}（q₀, q₁ とも PRP）: 21 件** — 危険形の初出現。
  最小 c = 13895196（q₀ 78 桁・q₁ 176 桁）、
  最大 c = 6802491713284640365132140（q₀ 114 桁・q₁ 141 桁）。
  21 件すべて gcd(q₀, q₁) = 1・q₀ < q₁・q₀ > p。
- 単側の素数（PRP）は q₀ 1,979 件・q₁ 1,233 件
  （素朴期待値 457.3 / 289.8 — 下記ヒューリスティック）。

**各インスタンスの帰結（q₀, q₁ の素数性の下で）**:
M = uv = p²·q₀·q₁（恒等式・機械検証済み）、3 因子は互いに素・
すべて ≡ 1 (mod 4) より **R(M) = 3·2·2 = 12 = 4R(Q) ちょうど**。
BAND-SHARED より p | g（shared-split）。
したがって:

1. **K3469 未解決 (1)「shared-split での R ≥ 16」の反例候補**
   （R = 12 < 16、h ≤ 99999 での観測最小値 20 を下回る）。
2. **R ≥ 4R(Q) 法則（K3470 未解決 (1)）は破れない**
   （R = 4R(Q) ちょうど。閾値としての 4R(Q) を支持する境界実例）。
3. K3470 未解決 (2)「Q = p² 帯での R ≥ 16」は PRP 条件付きで
   **否定的に解決**（R = 12 が実在する）。

## 検証連鎖

1. **JS census**（bandgcd4-census.js）: sieve < 1000 + 12-base MR。
   合成数判定は常に確実なので「危険形なし」結論は健全。
   偽 PRP は偽陽性（危険フラグ）のみを作りうる。
2. **Python 独立検証**（verify-qq-m42.py・lib-extra 非依存）:
   21 件すべてを (h, p, c) から再導入し、window 全条件
   （c | k, c < m, v₂ window, gcd(cp−1,h) = 1, F ≥ 2k, F² < N,
   FG = N）・BAND-FORCE 恒等式（t, b, u = p·q₀, v = p·q₁）・
   M = p²q₀q₁・pairwise gcd・q₀ < q₁・q₀ > p を再検証し、
   素数性を **MR 40 素数基底 + 強 Lucas（BPSW）**で独立再判定:
   **21/21 ALL OK**（q₀, q₁ とも PRP-BPSW、p も PRP-BPSW）。
   強 Lucas 実装は 3..200000 の全奇数を試除と照合し
   既知の強 Lucas 擬素数（5459, 5777, 10877, 16109, …）のみが
   誤通過することを確認済み。
3. **p の決定的証明**（pocklington-m42.py）: p−1 の既分解部分
   F = 2³·3²·5·7²·11·13²·83·113·167·239·251·337·4663·45697·75937
   （35 桁）> √p（32 桁）、基底 23 で Pocklington 条件すべて成立。
   **p は証明済み素数**（証明書は JSON に保存・再検証済み）。
4. **回帰**: メンバー 1, 3, 15（59 候補）の再 census は
   bandgcd-check.js (1755Z)・bandgcd2-check.js (1740Z) と完全一致
   （危険形 0・ニアミス q₀ 素数 2 / q₁ 素数 3）。
5. **メンバースキャン**（pellband-members.js）: j = 1..46 で
   p が素数/PRP なのは **{1, 3, 15, 42} のみ**。1740Z の
   h ≤ 10⁴⁵（30 メンバー・p-素数 3 個）を超える領域で
   j = 42 が唯一の p-素数メンバー。

## ヒューリスティック（なぜ 10⁶³ スケールで発生するか）

素朴な独立 Bateman–Horn 期待値は
Σ 1/(ln q₀·ln q₁) = **1.28** 件に対し観測は **21** 件。
この過剰は QR 局所構造で定量的に説明できる
（delta-measure.js・102,878 候補の実測）:

- K3469 補題 0（NO-INERT）により u, v の素因数はすべて
  ≡ 1 (mod 4)。q₀ = p(c²+1) − 2ck（恒等式・全候補で違反 0）の
  判別式は 4((k/p)²−1) = −4h²/p²（p² − k² = h² を使用）で、
  ℓ ≡ 3 (mod 4), ℓ ∤ hp なる素数は **q₀, q₁ を割り切らない**
  （実測: ℓ ≤ 97 の ℓ ≡ 3 (4) すべてで δ_ℓ = 0）。
- ℓ ≡ 1 (mod 4) では δ_ℓ ≈ 2/ℓ（2 次方程式の 2 根）。
- 局所補正 C₀ = ∏(1−δ_ℓ)/(1−1/ℓ)（ℓ ≤ 97）= **4.24** は
  単側の素数過剰 1979/457.3 = **4.33** をほぼ完全に説明。
- QR 補正ペア予測 1.28 × 4.24² ≈ **23** 件 vs 観測 **21** 件
  （良好な一致）。共同素数の δ（joint）は ℓ ≤ 97 すべて 0
  （定理 13 (ii) q | m−c 構造と整合）。

すなわち {q,q'} の発生は異常ではなく、QR 構造を持つ族の
**期待された Bunyakovsky 型事象**である（K3472 の
エピステミック注記の定量的裏付け）。q₀/q₁ が 78〜176 桁に
達する巨大メンバーでは毎メンバー O(1)〜O(10) 件の発生が
期待され、p-素数メンバーの希少性（46 メンバー中 4 個）と
相殺して帯全体では {q,q'} は希少だが実在する。

## エピステミック状態

- **q₀, q₁ の素数性は PRP（BPSW + MR40）**: 既知の BPSW 反例は
  存在しない（< 2⁶⁴ で完全検証済み）。偽 PRP であれば当該候補は
  単に危険形でなくなる（X ≥ 6 ⟹ R ≥ 18 ≥ 16）だけで、
  他の「危険形なし」結論は影響を受けない。**反例としての確定には
  q₀, q₁ の素数証明（ECPP 等）が必要。**
- p の素数性は決定的（Pocklington 証明書つき）。
- 本項は有限計算（メンバー 42 の全候補 + メンバー 1..46 の
  p スキャン）であり、全称定理を主張しない。
  {q,q'} の発生頻度・p-素数メンバーの密度は未解析のまま。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
