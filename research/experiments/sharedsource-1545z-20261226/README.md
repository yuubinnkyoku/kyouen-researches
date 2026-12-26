# sharedsource: SHARED-SOURCE — Q|M 付値三分法・R ≥ 2R(Q)・shared 素数の Q/W 起源分類・R ≥ 4R(Q) 有限法則・h≤99999 census

- 日時: 2026-12-26 1545Z（fastlane セッション・K3470）
- 前段: K3469（RICHNESS-FLOOR）。本 kit は K3469 未解決 (1)
  shared-split での R ≥ 16 に直接攻撃する。
- 入力: 出版済み richfloor-1500z-20261226/scripts/ の
  conic-class.js・lib-extra.js・ksmall-lib.js
  （3 ファイルとも git blob sha1 を出版版と byte 照合・無変更。
  famBand 候補生成・classPointsConic は同 kit の転用）+ 新規
  sharedsource-check.js。

## 主結果（証明は K3470 本文）

1. **BAND-EQ（全称・証明済み）**: tb + k(t+b) = kh(2h+1)
   （FG = N から自動）。
2. **Q-DIV-M（全称・証明済み）**: Q = 2h²+2h+1 = k²+h² は
   M = (t²+h²)(b²+h²) を割る。u = F²−2kF+Q, v = G²−2kG+Q,
   FG = kQ, gcd(k,Q) = 1。各 p | Q（e = v_p(Q), φ = v_p(F) ∈ [0,e]）で
   精密三分法: 0 < φ < e ⟹ v_p(u) = φ, v_p(v) = e−φ, v_p(M) = e
   （精確な generic split）; φ = 0 ⟹ v_p(v) ≥ e; φ = e ⟹ v_p(u) ≥ e。
   また p | u ⟺ p | F ∨ F ≡ 2k (mod p)、p | v ⟺ p | G ∨ G ≡ 2k (mod p)。
   系: Q の素因数はすべて ≡ 1 (mod 4)。
3. **R-GE-2RQ（全称・証明済み）**: R(M) ≥ 2·R(Q)。t > k（F = 2k は
   2 | Q で不可能）⟹ u > Q、M/Q > u > Q。Q 外素数があれば
   X ≥ 2。なければ M/Q = ∏ p^{δ_p} > Q = ∏ p^{e_p} より
   ∃p₀: δ_{p₀} ≥ e_{p₀}+1 ⟹ boost 比 ≥ 2。
   系: **R(Q) ≥ 8 ⟹ R ≥ 16**（h ≤ 99999 で 280848/312176 候補 = 90.0%
   がこの条件だけで R ≥ 16）。
4. **RQ-GE-3（全称・証明済み）**: Q が素数なら帯に候補は存在
   しない（window 条件のみから導出）。よって R(Q) ≥ 3。
5. **SHARED-SOURCE（全称・証明済み）**: p | g = gcd(u,v) ⟹
   p ∤ k, p ∤ h、p | (t−b)(t+b)、p | t+b ⟹ p | Q、p | t−b ⟹
   p | Q ∨ p | W（W = 2h²+6h+5 = (h+1)²+(h+2)² = Q+4k、
   恒等式 Q(k+1)²−4k³ = h²W）。すなわち shared 素数の起源は
   Q か W のいずれか。
   - **EXACT-ONE-OF（全称）**: p | g は t±b のちょうど一方を割る
     （両方 ⟹ p | t, b, h ⟹ gcd(t,h) > 1 で K3469 補題 0 に矛盾）。
   - **W-source ⟹ t−b（全称）**。
6. **W-COROLLARY（全称・証明済み）**: shared 素数が Q 外なら
   v_p(M) ≥ 2 ⟹ R(M) ≥ 3·R(Q)。
7. **有限法則（h ≤ 99999・312176 候補）**:
   - **R ≥ 4R(Q) everywhere**（違反 0・sharp: h=15 非 shared
     R=16=4·RQ(4)、h=119 shared R=20=4·RQ(5)）。R = 2R(Q) は 0 件。
   - **v = b²+h² は常に Q 外素因数を持つ**（0 例外）。
     u = t²+h² は 8 件のみ Q-smooth（boost 型、記録済み）。
   - boost は φ = 0/e 端のみ（中間 φ 0 件 — generic split の
     精確性を機械確認）。110615 インスタンス。
   - shared-split 93089 件（K3469 census と完全一致 — 相互検証）。
     素数起源 Q 83221 / W 17829、候補起源 Q 75568 / W 14894 / QW 2627、
     dichotomy Q-t+b 54765 / Q-t-b 28456 / Q-both 0 / W-t-b 17829。
   - shared-split min R = 20（h=119, g=169=13², Q=13⁴, u=13²·4813,
     v=13²·62969, generic φ=2 で v₁₃(M)=4=e、R=5·2·2=20）。
     min R(Q) = 3（h=4059, Q=p², R=192）。W-source min R = 48（h=67）。
   - R(Q) = 2 は 0 件（定理 4 の機械確認）、R(Q) = 3 は 1 件のみ。
8. **shared-split R ≥ 16 の構造的還元**: 有限法則 R ≥ 4R(Q) と
   R(Q) ≥ 4（312175/312176）から R ≥ 16。残るは
   (i) R ≥ 4R(Q) の全称化、(ii) Q = p² 帯（R ≥ 12、観測 R = 192）。
   最小危険ケース M = Q·q²（q | W, q ∤ Q, q | t−b, u = dq,
   v = (Q/d)q, d | Q, d² < Q < dq）の合同系は
   (2h²+4h+1)² + 4(h+1)² = W·Q という恒等式より q | W·Q に帰着し
   自動充足 — W-source 代数そのものであり初等合同式では排除不可。
   排除には指数構造（v_q(u) = v_q(v) = 1・他に新素数なし・boost なし）
   が必要。

## 検証チャンク（sharedsource-check.js HMIN HMAX OUT）

| HMIN–HMAX | 候補 | 失敗 | shared | minR(shared) | viol | 出力 |
|---|---|---|---|---|---|---|
| 3–9999 | 19011 | 226 | 5825 | 20 | {} | ss-9999.json |
| 10003–29999 | 54065 | 223 | 16249 | 24 | {} | ss-10003-29999.json |
| 30003–49999 | 62727 | 159 | 18864 | 24 | {} | ss-30003-49999.json |
| 50003–69999 | 66608 | 129 | 19784 | 24 | {} | ss-50003-69999.json |
| 70003–89999 | 70969 | 96 | 20339 | 24 | {} | ss-70003-89999.json |
| 90003–99999 | 38796 | 64 | 12028 | 24 | {} | ss-90003-99999.json |
| 計 | 312176 | 897 | 93089 | 20 | {} | （全チャンク viol 空） |

（候補数・失敗数・shared 数は K3469 richfloor census と完全一致。）

## 再現手順

```sh
node scripts/sharedsource-check.js 3 9999 outputs/ss-9999.json
node scripts/sharedsource-check.js 10003 29999 outputs/ss-10003-29999.json
node scripts/sharedsource-check.js 30003 49999 outputs/ss-30003-49999.json
node scripts/sharedsource-check.js 50003 69999 outputs/ss-50003-69999.json
node scripts/sharedsource-check.js 70003 89999 outputs/ss-70003-89999.json
node scripts/sharedsource-check.js 90003 99999 outputs/ss-90003-99999.json
```

## ファイル

- `scripts/sharedsource-check.js` — 本体（Q-DIV-M・三分法・
  biconditional・帯方程式・R ≥ R(Q)/2R(Q)・SHARED-SOURCE・dichotomy・
  W-coro・NO-INERT recheck・R ≥ 4R(Q)・u/v-new・boost 分類・
  shared-split 素剖検（R ≤ 28 全記録））
- `scripts/conic-class.js` / `scripts/lib-extra.js` /
  `scripts/ksmall-lib.js` — richfloor-1500z kit から無変更転用
  （blob sha1 照合済）
- `outputs/ss-9999.json` … `outputs/ss-90003-99999.json` — 6 チャンク
  （各: viol・R(Q) 分布・R/RQ 比分布・boost 分類・shared 素剖検・
  min 記録・smallR 全件）
- `MANIFEST-sha256` — 全ファイルの sha256（MANIFEST 自身を除く）

## スコープと注意

- BAND-EQ / Q-DIV-M / R-GE-2RQ / RQ-GE-3 / SHARED-SOURCE /
  EXACT-ONE-OF / W-COROLLARY は**全称・初等証明付き**（K3470 本文）。
  機械検証は証明の転写ミスに対する独立検証であり、有限計算を
  全称の根拠にはしていない。
- R ≥ 4R(Q)・v-new・boost 端のみ・R(Q) 分布は h ≤ 99999 全数による
  **有限法則**（全称ではない）。Q-both 0 と W-source ⟹ t−b は
  系として全称証明済み。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
