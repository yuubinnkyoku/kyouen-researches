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

## 1630Z 追加セッション: Q-PARAM / NO-QQ / r₁r₂ ≥ 4（同一セッション継続）

### 発見経緯

1. 危険ケース M = Q·q² の合同系が自動充足することから、
   F の約数構造を精密化しようと F = cd（c | k, d | Q）と
   書き直したところ、u = d·q₀・v = (Q/d)·q₁・M = Q·q₀·q₁ という
   **恒等式**（Q-PARAM）が直接出た。q₀ ≥ 2 は u > Q ≥ d、
   q₁ ≥ 2 は v > Q ≥ Q/d から従う。
2. これで R ≥ 4R(Q) の危険ケースが「q₀q₁ の新素数構造」に
   厳密に還元されると考えたが、boost 積の評価で (e+2)/(e+1)
   が e ≥ 2 で 4/3 未満になるため分類が D1/D2/D3 の 3 層に
   広がった（最初の D3-(1,1) の取りこぼしは執筆中に発見・修正）。
3. M = Q·q² ⟹ q₀ = q₁ = q ⟹ q | u ∧ q | v ⟹ t ≡ ±b (mod q)。
   M の二平方和表示 A₁² + (2hy₁)²（A₁ = tb+h²）に q | y₁ を
   入れると q² | A₁² が従い、A₁'² + 4h²y₁'² = Q が出る。
   4h² > Q（h ≥ 2）でサイズ矛盾 — **NO-QQ 全称証明**。
   t+b 側は B₁ = tb−h² で対称。前回「初等合同式では排除不可・
   指数構造が必要」と記録した予言どおりの排除方法だった。
4. Q-PARAM を r₁ = 3（u = p²）に適用: u = p² ⟺ d = q₀ = p で、
   q₀ = d の二次方程式の判別式が Q − c²h² < 0（c ≥ 2）。
   v 側は判別式 c²(Qc² − k²h²) < 0（c ≤ k/2）。
   **r₁ ≥ 4・r₂ ≥ 4 が全称証明され K3469 未解決 (2) 解決。**
5. qparam-eq.js で window 外の全約数に対しても q₀ = q₁ を探索:
   h ≤ 99999 の 25000 帯で解は h = 3（F = 10, c² = k = 4,
   d² = Q = 25, F² = N）の 1 件のみ — 自明族は window が排除。

### 検証（qparam-check.js・qparam-eq.js、新規）

- 312176 候補で Q-PARAM 恒等式・q₀, q₁ ≥ 2・q₀ ≠ d・q₁ ≠ Q/d:
  違反 0（NO-QQ・系 6.1 の機械確認を含む）。
- q₀ = q₁: 0 件。q₀ Q-smooth: 8 件（uNew1 と完全一致、すべて
  c = 2）。q₁ Q-smooth: 0 件（v-new の独立実装による再確認）。
- 危険クラス D1/D2u/D2v/D3x02/D3x11: すべて 0 件
  （D3x11 は構造的前提 r₀ = r₁ 自体が 0 件）。

### 成果

- K3470 に定理 6–8 を追加（Q-PARAM / NO-QQ / R-GE-4RQ-REDUCTION）、
  系 6.1 で r₁r₂ ≥ 4（K3469 未解決 (2) の解決）。
- kit に qparam-check.js・qparam-eq.js・qp-99999.json・qe-99999.json。
- 危険ケース M = Q·q² は全称排除済み。R ≥ 4R(Q) の全称化は
  v-new 補題 + D2u/D3x02（u-smooth ⟹ c = 2 の全称化が候補）+
  D3x11 の 3 点に還元（すべて h ≤ 99999 で空）。

11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 1700Z 追加: 範囲拡張 h ≤ 299999・c = 2 予想の反例

- 定理 8（R-GE-4RQ-REDUCTION、証明済み）により「危険クラス
  census が空 ⟹ R ≥ 4R(Q)」が従うため、qparam-check.js の
  拡張は直接 R 計算より桁違いに安価に有限法則の範囲を広げられる
  （4.1–4.5 秒/10万 h）。
- 100003–199999（396007 候補）・200003–299999（438672 候補）:
  恒等式違反 0・q₀ = q₁ 0・q₁ Q-smooth 0・D1/D2u/D2v/D3x02/D3x11
  すべて 0・r₀ = r₁ 0。**R ≥ 4R(Q) は h ≤ 299999
  （1146855 候補）に拡大**（拡張分は還元+census 経由）。
- qparam-eq.js も 100003–299999（50000 帯）に拡張: q₀ = q₁ の解は
  引き続き h = 3 の自明族（c² = k, d² = Q, F² = N）のみ。
- **u Q-smooth 13 件**（+148903, 162575, 190511, 227011, 273383）。
  **「u-smooth ⟹ c = 2」は h = 162575 で反例（c = 8,
  F = 8·41801, u = 13²·89²·41801, B = 4, R = 512 = 32·RQ）**。
  1630Z に記録した予想は撤回。13 件すべて r₁ 合成数 ∨ B ≥ 2 で
  安全（境界例 h = 227011 は B = 2 ちょうど）。次の予想候補:
  「u Q-smooth ⟹ r₁ 合成数 ∨ B ≥ 2」（13/13）— これが D2u/D3x02
  排除の全称化の本体。
- 教訓: 有限パターン（8/8）への依存は範囲拡張で簡単に壊れる。
  拡張は安価にできるので予想の記録前に広げておくべきだった。

11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 1730Z 追加: AB-DICHOTOMY / GAUSS-PAIR（K3471・D3x11 の構造定理）

### 発見経緯

1. NO-QQ の証明で使った二平方和表示 M = A₁²+(2hy₁)² = B₁²+(2hy₂)²
   （A₁ = tb+h², B₁ = tb−h², y₁ = (b−t)/2, y₂ = (t+b)/2）を
   shared 素数一般に適用してみた。p | g ⟹ v_p(M) ≥ 2 と
   EXACT-ONE-OF（p | y₁ xor p | y₂）を組み合わせると、
   A₁² = M−(2hy₁)² と B₁² = M−(2hy₂)² の付値比較で
   **p | A₁ と p | B₁ の厳密 xor**（AB-DICHOTOMY）が直ちに出た。
   W-source は t−b 側固定なので常に p | A₁ 側。
2. D3x11（単一 shared 新素数）を Z[i] で分解すると p = ππ̄ の
   どちらのガウス素数が t±hi・b±hi を割るかが問題になる。
   v_p(u) = v_p(v) = 1 と gcd(t+hi, t−hi) = 1（u 奇・gcd(t,h) = 1）
   から π, π̄ の exactly one が t+hi を 1 回割る。ここで
   cross（π | t+hi ∧ π | b−hi）を仮定すると
   v_π̄((t+hi)(b−hi)) = 0 となり、AB-DICHOTOMY の p | A₁ ∧ p | y₁
   （= π̄ | A₁+2hy₁i）と矛盾 — **cross は全称的に不可能**。
   t+b 側は逆に same-side が不可能で cross 強制。完全に対称。
3. これで D3x11 は α = (t+hi)/π, β = (b+hi)/π（Norm(α) = u/q,
   Norm(β) = v/q）の系に落ちる: α−β = π̄·m（m = (t−b)/q）、
   π² | B₁+2hy₂i、A₁+2hy₁i = q·αβ̄（αβ̄ は q と互い素）。
   **D3x11 ⟺ Q-smooth ノルムの α, β ≠ α+π̄m 型構成** —
   S-unit 型問題に純化（K3470 未解決 (1)(iii) の最初の構造定理）。
4. 検証器 gausspair-check.js を新規作成（Cornacchia で π を構成し
   BigInt 厳密ガウス演算で π | z ⟺ p | 成分・π² | z ⟺ p² | z·π̄²
   成分・α·π = t+hi・Norm(α) = u/p・α−β = π̄m を全部検証）。
   h ≤ 299999・1146855 候補: shared 339619・素数 inst 368830・
   (1,1) inst 265694 すべて違反 0。h ≤ 99999 の計数は K3469 census
   と完全一致（3 実装目の独立一致）。
5. 副産物: h = 4059（Q = 5741² 帯の唯一の候補）の shared 5741 は
   Q-source t−b 側で m = −12（全 (1,1) t−b inst で最小 |m|）。
   Q = p² 帯の解剖データとして未解決 (2) に接続。

### 判断・失敗メモ

- D3x11 の完全排除には至らず。q | W の合同系は自動充足される
  （既知）上に、Q-smooth ノルムの非存在は S-unit 型で初等手法の
  範囲外。ただし「cross 構成の全称的不可能性」は D3x11 の探索空間
  を半分に割ったことと同じ意味を持つ。
- 高付値版（v_p(u) = v_p(v) ≥ 2、例 h = 119 の g = 13²）の
  ペアリングは π の配分 (a,0) vs (a−1,1) が自明でなく未解決化。

### 成果

- K3471 AB-DICHOTOMY / GAUSS-PAIR / D3x11-STRUCTURE
  （全称・手証明 + 1146855 候補の機械検証・違反 0）。
- kit に gausspair-check.js・gp-99999/199999/299999.json を追加。
- K3470 未解決 (1)(iii) に構造的還元を明記。

11×11 空盤は UNKNOWN 不変・verdicts 不消費。
