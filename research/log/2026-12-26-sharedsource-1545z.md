# 2026-12-26 1545Z fastlane: SHARED-SOURCE（K3470）

## 目標

K3469 RICHNESS-FLOOR の未解決 (1)「shared-split（g > 1）での
R ≥ 16」に攻める。前セッション（1500z）までに OCTO-CLASS は
gcd = 1 で崩れることが確認済みで、shared 素数の構造が不明だった。

## 発見経緯

1. h = 15 の最小候補で Q = 481 = 13·37 と u = 37·97, v = 13·613 の
   分配に着目し、u = F²−2kF+Q（k²+h² = Q）という形に書き直した
   ところ、FG = kQ・gcd(k,Q) = 1 から Q-DIV-M（Q | M と付値三分法）
   が直ちに従った。
2. Q-DIV-M から R(M) ≥ R(Q)。さらに t > k（F = 2k は 2 | Q で
   不可能）⟹ u > Q ⟹ M/Q > u > Q を使うと、Q 外素数がなければ
   boost 比 ≥ 2 が強制され、**R(M) ≥ 2R(Q)** が言えた。
3. shared 素数 p の起源を帯方程式（BAND-EQ: tb + k(t+b) = kh(2h+1)、
   FG = N から自動）で追うと、p | t+b ⟹ p | Q、p | t−b ⟹
   恒等式 Q(k+1)²−4k³ = h²W 経由で p | Q ∨ p | W
   （W = 2h²+6h+5 = (h+1)²+(h+2)²）— **SHARED-SOURCE**。
   p ∤ k（帯方程式 mod p と t² ≡ −1）、p ∤ h（gcd(F−1,h) = 1）。
4. p | g が t±b の両方を割る場合が p | t, b, h を強制して
   K3469 補題 0 と矛盾することから EXACT-ONE-OF、W-source ⟹ t−b。
5. Q が素数なら候補が存在しない（RQ-GE-3、window 条件のみの
   2^s 分解による導出）に気づき、R(Q) ≥ 3 が全称で言えた。
6. R ≥ 4R(Q) 有限法則の候補を検証データが強く支持
   （312176/312176、sharp）。

## 検証

sharedsource-check.js（新規、richfloor kit の famBand・
classPointsConic・factorBig を転用）で h ≡ 3 mod 4, h ≤ 99999 の
312176 候補を 6 チャンクで全数検証:

- 全定理違反 0（Q-DIV-M・三分法精確性（中間 φ boost 0）・
  biconditional・帯方程式・R ≥ R(Q)・R ≥ 2R(Q)・SHARED-SOURCE・
  dichotomy・W-coro・NO-INERT recheck）。
- 候補 312176 / 失敗 897 / shared 93089 は K3469 census と
  完全一致（独立実装の相互検証）。
- 有限法則: R ≥ 4R(Q) 無違反（sharp h=15, h=119）、v-new 無違反、
  R = 2R(Q) 0 件、R(Q) = 2 が 0 件（定理確認）、R(Q) = 3 が 1 件。
- shared 素剖検: 起源 Q 83221 / W 17829、dichotomy
  Q-t+b 54765 / Q-t-b 28456 / Q-both 0 / W-t-b 17829、
  min R = 20（h=119, g=169, Q=13⁴, generic φ=2）。

## 判断・失敗メモ

- R ≥ 16 shared-split の完全証明には至らず。危険ケース
  M = Q·q² の合同系を解いたところ (2h²+4h+1)²+4(h+1)² = W·Q に
  因数分解され自動充足（W-source 代数そのもの）。初等合同式で
  は排除不可で、指数構造での排除が必要 — 還元として記録。
- 「u は常に Q 外素因数を持つ」は偽（8 件の Q-smooth u を発見、
  例 h=127: u = 13·41³, Q = 13·41·61）。v 側は無違反で、
  v-new 補題が全称化の本命。
- R ≥ 4R(Q) が正しければ R(Q) ≥ 4（312175/312176）と合わせて
  shared-split R ≥ 16 は R ≥ 4R(Q) の全称化 + Q = p² 帯の 2 点に
  還元される。

## 成果

- K3470 SHARED-SOURCE（BAND-EQ / Q-DIV-M / R-GE-2RQ / RQ-GE-3 /
  SHARED-SOURCE / EXACT-ONE-OF / W-COROLLARY: 全称・手証明 +
  312176 候補の機械検証・違反 0、R ≥ 4R(Q) ほか有限法則、
  shared-split 問題の構造的還元）。
- kit: research/experiments/sharedsource-1545z-20261226/。
- claim: claim-2026-12-26-1545z-sharedsource（CLOSED）。

## 次の候補

1. R ≥ 4R(Q) の全称化（v-new 補題の証明が本命路）。
2. Q = p² 帯の R ≥ 16（R ≥ 12 は有限法則で既得）。
3. K3469 未解決 (2) r₁ ≥ 4（r₁ = 3 ⟺ t²+h² = p²）への
   Q-DIV-M 適用（u = p² のとき φ 構造が強制される）。

11×11 空盤は UNKNOWN 不変・verdicts 不消費。
