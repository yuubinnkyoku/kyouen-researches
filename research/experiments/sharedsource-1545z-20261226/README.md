# sharedsource: SHARED-SOURCE — Q|M 付値三分法・R ≥ 2R(Q)・shared 素数の Q/W 起源分類・R ≥ 4R(Q) 有限法則・NO-QQ・r₁r₂ ≥ 4・h≤99999 census

- 日時: 2026-12-26 1545Z（fastlane セッション・K3470）+
  **1630Z 追加**: Q-PARAM / NO-QQ / 系 6.1 (r₁r₂ ≥ 4) / 定理 8
  （R ≥ 4R(Q) 危険ケース完全分類）と qparam-check.js・qparam-eq.js。
  **1730Z 追加**: AB-DICHOTOMY / GAUSS-PAIR / D3x11-STRUCTURE
  （K3471・shared 素数のガウス素ペアリング）と gausspair-check.js。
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
   **1630Z: この危険ケースは NO-QQ（結果 9）で全称排除された。**

## 1630Z 追加結果（証明は K3470 本文・定理 6–8）

9. **Q-PARAM（全称・証明済み）**: F = cd（c | k, d | Q,
   gcd(c,d) = 1）と一意に書け、恒等式
   u = d·q₀（q₀ = c²d−2kc+Q/d ≥ 2）、
   v = (Q/d)·q₁（q₁ = (k²/c²)(Q/d)−2k²/c+d ≥ 2）、
   **M = Q·q₀·q₁** が成り立つ（q₀ ≥ 2 は u > Q ≥ d、
   q₁ ≥ 2 は v > Q ≥ Q/d から）。
10. **NO-QQ（全称・証明済み）**: どの素数 q についても
    M ≠ Q·q²。M = Q·q² なら q₀ = q₁ = q ⟹ q | u ∧ q | v ⟹
    t ≡ ±b (mod q)。M の二平方和表示 A₁² + (2hy₁)²
    （A₁ = tb+h²）と B₁² + (2hy₂)²（B₁ = tb−h²）で
    q | y₁（または y₂）から q² | A₁²（B₁²）⟹ A₁'² + 4h²y₁'² = Q、
    4h² > Q（h ≥ 2）で矛盾。**危険ケース M = Q·q² の完全排除。**
11. **r₁ ≥ 4・r₂ ≥ 4（全称・証明済み、K3469 未解決 (2) の解決）**:
    u = p² ⟺ q₀ = d は判別式 Q − c²h² < 0（c ≥ 2）で実解なし、
    v = p² ⟺ q₁ = Q/d は判別式 c²(Qc² − k²h²) < 0（c ≤ k/2）
    で実解なし。u, v はともに 2 つの ≥2 因子の積なので
    素数でも素数平方でもない ⟹ r₁, r₂ ≥ 4。
12. **R-GE-4RQ-REDUCTION（全称・証明済み）**: R(M) < 4R(Q) なら
    (D1) u, v とも Q-smooth かつ boost 積 B < 4、
    (D2) Q 外素数 q ただ一つ・v_q(M) = 1・B < 2、
    (D3) Q 外素数 q ただ一つ・v_q(M) = 2・B < 4/3、のいずれか。
    v-new 補題で D1・D2v・D3(2,0) が一挙に排除され、残るは
    D2u / D3x02（u-smooth 依存）と D3x11（shared 単一新素数）。

## qparam census（qparam-check.js、h ≤ 99999・312176 候補）

- 恒等式 M = Q·q₀·q₁・q₀, q₁ ≥ 2・F = cd・c | k・d | Q・
  gcd(c,d) = 1・q₀ ≠ d・q₁ ≠ Q/d: **違反 0**。
- q₀ = q₁: **0 件**（NO-QQ 機械確認）。q₀ Q-smooth: **8 件**
  （uNew1 と完全一致、**すべて c = 2**）。q₁ Q-smooth: **0 件**
  （v-new 独立実装で再確認）。
- 危険クラス D1 / D2u / D2v / D3x02 / D3x11: **すべて 0 件**。
  D3x11 の構造的前提（q₀ と q₁ の新素数部分が等しい）自体が 0 件。
- min q₀ = 89、min q₁ = 169。
- qparam-eq.js（window 外を含む全約数で q₀ = q₁ を探索、
  25000 帯）: 解は h = 3, F = 10, c = 2, d = 5, q = 9 の 1 件のみ
  （自明族 c² = k = 4, d² = Q = 25、F² = N で window が排除）。

## 1700Z 範囲拡張（h ≤ 299999・1146855 候補）

定理 12（R-GE-4RQ-REDUCTION、証明済み）により、危険クラス
census が空なら R ≥ 4R(Q) が従う。qparam-check.js を
100003–299999 に拡張（834679 候補、4.1–4.5 秒/10万）:

| HMIN–HMAX | 候補 | viol | q0eq1 | q0smooth | q1smooth | D-class | 出力 |
|---|---|---|---|---|---|---|---|
| 3–99999 | 312176 | {} | 0 | 8 | 0 | 0 | qp-99999.json |
| 100003–199999 | 396007 | {} | 0 | 3 | 0 | 0 | qp-199999.json |
| 200003–299999 | 438672 | {} | 0 | 2 | 0 | 0 | qp-299999.json |
| 計 | 1146855 | {} | 0 | 13 | 0 | 0 | （全範囲 D1/D2u/D2v/D3x02/D3x11 空） |

- **R ≥ 4R(Q) は h ≤ 299999（1146855 候補）に拡大**
  （h ≤ 99999 は直接 R 計算とも一致、拡張分は還元+census 経由）。
- qparam-eq.js も 100003–299999（50000 帯）に拡張:
  q₀ = q₁ の解は引き続き h = 3 の自明族のみ（qe-199999.json・
  qe-299999.json）。
- **u Q-smooth は 13 件**（+148903, 162575, 190511, 227011,
  273383）。**「u-smooth ⟹ c = 2」は h = 162575（c = 8,
  u = 13²·89²·41801, B = 4, R = 512 = 32·RQ）で反例が出て廃棄**。
  13 件すべて r₁ 合成数 ∨ B ≥ 2 で安全（境界例 h = 227011 は
  B = 2 ちょうど、h = 190511 は u = 5¹¹·525001 の巨大 boost 型）。

## 1730Z 追加結果（証明は K3471 本文）

13. **AB-DICHOTOMY（全称・証明済み）**: shared 素数 p | g は
    二つの二平方和表現 M = A₁²+(2hy₁)² = B₁²+(2hy₂)²
    （A₁ = tb+h², B₁ = tb−h², y₁ = (b−t)/2, y₂ = (t+b)/2）の
    実部をちょうど一方のみ割る: **p | t−b ⟹ p | A₁ ∧ p ∤ B₁**、
    **p | t+b ⟹ p | B₁ ∧ p ∤ A₁**（y 側も同期: p | y₁ xor p | y₂）。
    W-source は t−b 側固定なので **p | A₁, p ∤ B₁**。
14. **GAUSS-PAIR（全称・証明済み・v_p(u) = v_p(v) = 1）**:
    p = ππ̄ と分解し π | t+hi に向きを定めると、
    **p | t−b なら π | b+hi が強制**（cross の π | b−hi は
    p | A₁ ∧ p | y₁ と矛盾して全称的に不可能）——same-side
    ペアリング。よって π² | B₁+2hy₂i で A₁+2hy₁i = p·w
    （w は p と Z[i] で互い素）。**p | t+b なら逆に π | b−hi が
    強制**（cross）で π² | A₁+2hy₁i、B₁+2hy₂i = p·w'。
15. **D3x11-STRUCTURE（全称・証明済み）**: 危険シナリオ D3x11
    （単一 shared 新素数 q・v_q(M) = 2・B < 4/3）は
    α = (t+hi)/π, β = (b+hi)/π の系に完全還元される:
    Norm(α) = u/q = d·s₀・Norm(β) = v/q = (Q/d)·s₁ がともに
    Q-smooth、α−β = π̄·m（m = (t−b)/q ≠ 0）、π² | B₁+2hy₂i。
    K3470 未解決 (1)(iii) の排除対象はこの S-unit 型構成の非存在に純化。

## gausspair census（gausspair-check.js、h ≤ 299999・1146855 候補）

BigInt 厳密ガウス整数演算（Cornacchia・π | x+yi ⟺ p | xa+yc ∧ p | ya−xc・
π² | z ⟺ p² | z·π̄² 両成分・α·π = t+hi・Norm(α) = u/p・α−β = π̄m の恒等式）:

| HMIN–HMAX | 候補 | shared | 素数inst | (1,1)inst | viol/gviol | 出力 |
|---|---|---|---|---|---|---|
| 3–99999 | 312176 | 93089 | 101050 | 71988 | {}/{} | gp-99999.json |
| 100003–199999 | 396007 | 117241 | 127430 | 91463 | {}/{} | gp-199999.json |
| 200003–299999 | 438672 | 129289 | 140350 | 102243 | {}/{} | gp-299999.json |
| 計 | 1146855 | 339619 | 368830 | 265694 | {}/{} | （全チェック違反 0） |

- shared-coverage（g の素因数 ⊆ primes(Q) ∪ primes(W) の候補ごと検証）・
  EXACT-ONE-OF・p ∤ h・p ∤ k・W-source ⟹ t−b・t+b ⟹ Q: 違反 0。
- AB-DICHOTOMY 368830 inst（t−b 側 167533 = Q-t−b 102401 + W-t−b 65132・
  t+b 側 201297）違反 0。GAUSS-PAIR 265694 inst
  （same-side 強制 121893・cross 強制 143801・W-source 49060）違反 0。
- **h ≤ 99999 の計数は K3469 census と完全一致**（3 実装目の独立一致）。
- 代表例: h=67, F=442, p=5（W-source）: α = 163−48i, β = 547−240i,
  m = −192。h=4059, F=332978（Q = 5741² 帯唯一の候補・shared 5741）:
  m = −12（全 (1,1) t−b inst で最小 |m|）。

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
node scripts/qparam-check.js 3 99999 outputs/qp-99999.json
node scripts/qparam-check.js 100003 199999 outputs/qp-199999.json
node scripts/qparam-check.js 200003 299999 outputs/qp-299999.json
node scripts/qparam-eq.js 3 99999 outputs/qe-99999.json
node scripts/qparam-eq.js 100003 199999 outputs/qe-199999.json
node scripts/qparam-eq.js 200003 299999 outputs/qe-299999.json
node scripts/gausspair-check.js 3 99999 outputs/gp-99999.json
node scripts/gausspair-check.js 100003 199999 outputs/gp-199999.json
node scripts/gausspair-check.js 200003 299999 outputs/gp-299999.json
```

## ファイル

- `scripts/sharedsource-check.js` — 本体（Q-DIV-M・三分法・
  biconditional・帯方程式・R ≥ R(Q)/2R(Q)・SHARED-SOURCE・dichotomy・
  W-coro・NO-INERT recheck・R ≥ 4R(Q)・u/v-new・boost 分類・
  shared-split 素剖検（R ≤ 28 全記録））
- `scripts/qparam-check.js` — 1630Z 追加・1700Z isqrt を Newton 法に
  修正（巨大 r₁ での D3x02 判定的高速化、判定結果は不変）
  （Q-PARAM 恒等式・q₀/q₁ ≥ 2・q₀ ≠ d・q₁ ≠ Q/d・q₀ = q₁・
  q₀/q₁ Q-smooth・危険クラス D1/D2u/D2v/D3x02/D3x11 の census）
- `scripts/qparam-eq.js` — 1630Z 追加（window 外を含む全約数での
  q₀ = q₁ Diophantine 方程式の census）
- `scripts/gausspair-check.js` — 1730Z 追加（AB-DICHOTOMY・GAUSS-PAIR・
  D3x11-STRUCTURE の機械検証: Cornacchia・厳密ガウス整数演算・
  shared-coverage・α/β/m 恒等式）
- `scripts/conic-class.js` / `scripts/lib-extra.js` /
  `scripts/ksmall-lib.js` — richfloor-1500z kit から無変更転用
  （blob sha1 照合済）
- `outputs/ss-9999.json` … `outputs/ss-90003-99999.json` — 6 チャンク
  （各: viol・R(Q) 分布・R/RQ 比分布・boost 分類・shared 素剖検・
  min 記録・smallR 全件）
- `outputs/qp-99999.json` / `outputs/qp-199999.json` /
  `outputs/qp-299999.json` / `outputs/qe-99999.json` /
  `outputs/qe-199999.json` / `outputs/qe-299999.json` —
  1630Z 追加 + 1700Z 範囲拡張（qparam census・全約数 q₀ = q₁ census）
- `outputs/gp-99999.json` / `outputs/gp-199999.json` /
  `outputs/gp-299999.json` — 1730Z 追加（gausspair census・
  代表例 α/β/m・min |m| 記録）
- `MANIFEST-sha256` — 全ファイルの sha256（MANIFEST 自身を除く）

## スコープと注意

- BAND-EQ / Q-DIV-M / R-GE-2RQ / RQ-GE-3 / SHARED-SOURCE /
  EXACT-ONE-OF / W-COROLLARY / Q-PARAM / NO-QQ / R12-GE-4 /
  R-GE-4RQ-REDUCTION は**全称・初等証明付き**（K3470 本文）。
  AB-DICHOTOMY / GAUSS-PAIR / D3x11-STRUCTURE も**全称・初等証明付き**
  （K3471 本文）。
  機械検証は証明の転写ミスに対する独立検証であり、有限計算を
  全称の根拠にはしていない。
- R ≥ 4R(Q)・v-new・boost 端のみ・R(Q) 分布は h ≤ 99999 全数による
  **有限法則**（全称ではない）。Q-both 0 と W-source ⟹ t−b は
  系として全称証明済み。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。

