---
claim_id: claim-2026-12-26-1545z-sharedsource
session: 2026-12-26 1545z fastlane
status: CLOSED
created: 2026-12-26
items: [K3470]
---

# claim: Q の整除構造と shared 素数の起源分類（K3470）

## 目標

K3469 未解決 (1) shared-split（g > 1）での R ≥ 16 に攻撃する。

## 主張

1. **BAND-EQ（証明済み・全称）**: tb + k(t+b) = kh(2h+1)
   （FG = N = kQ から自動）。
2. **Q-DIV-M（証明済み・全称）**: Q = 2h²+2h+1 = k²+h² は
   M = (t²+h²)(b²+h²) を割る。u = F²−2kF+Q, v = G²−2kG+Q、
   FG = kQ, gcd(k,Q) = 1。各 p | Q で三分法:
   0 < v_p(F) < v_p(Q) ⟹ v_p(u) = v_p(F), v_p(v) = v_p(G),
   v_p(M) = v_p(Q)（精確）; 端では ≥。p | u ⟺ p | F ∨ F ≡ 2k
   (mod p)。系: Q の素因数はすべて ≡ 1 (mod 4)。
3. **R-GE-2RQ（証明済み・全称）**: R(M) ≥ 2·R(Q)
   （t > k ⟹ u > Q ⟹ M/Q > u > Q; Q 外素数か boost 比 ≥ 2 の
   いずれかが強制）。系: R(Q) ≥ 8 ⟹ R ≥ 16（h ≤ 99999 で
   280848/312176 候補 = 90.0% をカバー）。
4. **RQ-GE-3（証明済み・全称）**: Q 素数 ⟹ 候補不存在
   （window の 2^s 分解で導出）⟹ R(Q) ≥ 3。
5. **SHARED-SOURCE（証明済み・全称）**: p | g ⟹ p ∤ k, p ∤ h、
   p | t+b ⟹ p | Q、p | t−b ⟹ p | Q ∨ p | W
   （W = 2h²+6h+5 = (h+1)²+(h+2)²、恒等式 Q(k+1)²−4k³ = h²W）。
   g の素因数はすべて Q か W の素因数。
   - EXACT-ONE-OF: p | g は t±b のちょうど一方を割る（全称）。
   - W-source ⟹ t−b（全称）。
6. **W-COROLLARY（証明済み・全称）**: shared 素数が Q 外なら
   R(M) ≥ 3·R(Q)。
7. **R-GE-4RQ（有限法則・h ≤ 99999）**: R(M) ≥ 4·R(Q) が
   312176/312176 で無違反（sharp: h=15 非 shared R=16=4·RQ(4)、
   h=119 shared R=20=4·RQ(5)）。R = 2R(Q) は 0 件。
   v = b²+h² は常に Q 外素因数（0 例外）。u は 8 件のみ Q-smooth。
   boost は φ 端のみ（中間 φ 0 件）。R(Q) = 2 が 0 件（定理 4 の
   確認）、R(Q) = 3 が 1 件（h=4059, Q=p², R=192）。
8. **構造的還元**: shared-split R ≥ 16 は (i) R ≥ 4R(Q) の全称化
   （+ R(Q) ≥ 4: 312175/312176）と (ii) Q = p² 帯の 2 点に還元。
   最小危険ケース M = Q·q² の合同系は恒等式
   (2h²+4h+1)²+4(h+1)² = W·Q より自動充足で、初等合同式では
   排除不可（指数構造が必要）。

## 検証

- sharedsource-check.js（決定的・stdlib のみ・richfloor kit の
  famBand/classPointsConic/factorBig 転用、blob sha1 照合済）:
  h ≡ 3 mod 4, h ≤ 99999 の 312176 候補を 6 チャンクで全数検証。
  全定理違反 0。候補/失敗/shared = 312176/897/93089 は K3469
  richfloor census と完全一致（独立実装の相互検証）。
- 出力: research/experiments/sharedsource-1545z-20261226/outputs/
  ss-*.json（6 ファイル、MANIFEST-sha256 付き）。

## エピステミック状態

主張 1–6 は全称・初等証明付き（K3470 本文）。主張 7 は h ≤ 99999
全数による有限法則（全称ではない）。主張 8 は還元の記録
（R ≥ 4R(Q) の全称化は未証明）。有限計算を全称の根拠にはしていない。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。
