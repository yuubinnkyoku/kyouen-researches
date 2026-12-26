---
id: K3332
title: "K63-GOODNESS（全称）: q0=6 のクラス点 goodness は「w ≡ ±1 (mod 3) かつ Im 偶」または「w ≡ ±i (mod 3) かつ Re 偶」で各ペアちょうど 1 点。R型（p ≡ 1 mod 3）のみの M では goodness が全ペア一斉（文字 ε_p = [π ≡ ±i mod 3] − [Re(π) 偶] で Σ e_p·ε_p ≡ 0 ⟺ 全 good）で k ∈ {0, ペア数}。系 K63-FORM: R型で k=3 ⟹ M ∈ {p⁵, p⁶, p·q²}（q0=4 FORM-REDUCTION と同形）+ ε 条件（p⁵ は ε_p=0・pq² は 1 乗素数の ε=0・p⁶ は自動）。I型（p ≡ 5 mod 12）は非一様（p⁶/p⁴ で k=1・5·17·37²=116365 が k=3 の実例）を含む k=3 分類は K3337（計数レベル）と K3354（明示 14 形式・γ-void）で完了"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- goodness
- finite-field
aliases:
- K63-GOODNESS (proved, universal): at q0=6 (w0x in {1,5}, class points A = kx mod 6, S = 0 mod 6, S > 0), for M odd, 3 not dividing M, all prime factors = 1 mod 4 (forced for k=3 D_x=3 classes by INERT-FREE + point structure), a non-real conjugate pair {w, w(conj)} contributes exactly one class point iff [w = +-1 (mod 3) and Im(w) even] (Re-flavor) or [w = +-i (mod 3) and Re(w) even] (Im-flavor), else zero. The candidates are w and -w(conj) (resp. iw and iw(conj)); the odd coordinate is not = 0 mod 3 hence not = 3 mod 6, so exactly one candidate matches kx in {1,5}. M = 1 (mod 3) makes every w U-type (w mod 3 in {+-1, +-i}); D-type (+-1+-i) pairs never occur.
- K63-UNIFORM (proved, universal, all-R): if every p | M is R-type (p = 1 mod 3), goodness is uniform across all pairs: with eps_p = [pi_p = +-i (mod 3)] - [Re(pi_p) even] (mod 2) (invariant under conjugation, associates, and (a,b)->(b,a)), all pairs are good iff sum_p e_p*eps_p = 0 (mod 2). Hence k in {0, #pairs}, never intermediate. Machine: 39-case test + 588-class scan (p <= 2000, e in {2,4,5,6}), theory vs direct enumeration 0 mismatches.
- K63-FORM (proved, universal, all-R): k = 3 with all-R M forces #pairs = 3, so prod(e+1) in {6,7}, so M in {p^5, p^6, p*q^2} (R-type) - same forms as the q0=4 FORM-REDUCTION - plus the eps conditions: p^5 needs eps_p = 0, p*q^2 needs eps of the linear prime = 0 (the squared prime is free), p^6 automatic. Verified: 37*13^2 k=3 vs 13*37^2 k=0; scan e=5: k=3 exactly for the 34 R-type p with eps_p = 0.
- K63-ITYPE-FRAMEWORK (proved framework, classification closed by K3337/K3354): I-type primes (p = 5 mod 12) have pi = +-1+-i (mod 3) (D-type); M = 1 (mod 3) forces sum of I-type exponents even; u is not additive across D-type factors, so goodness depends on the I-part exponent split f and is NON-uniform. Single I-type q^{2m}: u(w_I(f)) = (m - f) mod 2. Verified consequences: I-type p^6 has k=1, p^4 has k=1, p^2 has k=0; mixed forms 5^2*37^2 k=1, 5^4*37^2 k=4, 5^2*37^4 k=2, 5^3*17^3 k=4, 5^2*17^2*37^2 k=7, and 5*17*37^2 = 116365 has k=3 (an I-type-containing k=3 example). The full k=3 M-form classification with I-type primes is closed at count level by K3337 (C1/non-C1 families) and at explicit-form level by K3354 (14 forms + gamma conditions + 3 gamma-void patterns; per-pair closed form good iff A_I = gamma mod 2).
relations:
- type: depends_on
  target: K3330
  note: INERT-FREE（q0=6: c | 18・M ≡ 1 (mod 3)・3 ∤ M・分割素のみ）と Dx=h 構造理論を継承。本項目は K3330 の OPEN「K63 (q0=6) goodness 乗法理論」の前半（goodness 文字と R型形式還元）を閉じ、I型分類と gap-18 kill を残す
- type: depends_on
  target: K3331
  note: GOODNESS-UNIFORMITY（q0=4・p⁵/p⁶）の q0=6 類似を確立。q0=4 では素因数の mod 8 剰余で一斉性が決まったのに対し、q0=6 では R/I 型と parity の組合せ文字 ε で決まる
- type: depends_on
  target: K3328
  note: クラス点・ペア・goodness の定義枠組みを継承
- type: depends_on
  target: K3320
  note: D・z・D_x・D_y・クラス点の定義を継承
- type: related
  target: K3329
  note: EQ-LOW プログラムの一環。K63 (−3,3,0)@q0=6 の排除に必要な M 形式制限を供給する
- type: related
  target: K3337
  note: 本項目の OPEN「I型込みの k=3 分類」を計数レベル（C1 族 + 非 C1 族の閉形式）で閉じた
- type: related
  target: K3354
  note: 同 OPEN を明示形式レベル（14 形式 + γ 条件 + γ-void）で閉じ、ペア単位の goodness パリティ閉形式（K63-ITYPE-PARITY: good ⟺ A_I ≡ γ）を供給した
artifacts:
- path: research/experiments/k63good-0530z-20261226/README.md
  role: experiment-report
  note: K63-GOODNESS・K63-UNIFORM・K63-FORM の証明と I型枠組み・検証体制の全文書
- path: research/experiments/k63good-0530z-20261226/scripts/k63good.js
  role: computation
  note: 理論計算と直接列挙（全ガウス整数の単位倍全数え）を独立実装して比較する 2 モード検証器
- path: research/experiments/k63good-0530z-20261226/outputs/k63good-test.json
  role: data
  note: 39 ケース（R型・I型・混合形）・理論 vs 直接列挙 0 不一致
- path: research/experiments/k63good-0530z-20261226/outputs/k63good-scan-2000.json
  role: data
  note: p ≤ 2000・147 素数 × e ∈ {2,4,5,6} の 588 クラス・0 不一致
scope: K63-GOODNESS・K63-UNIFORM・K63-FORM は手証明（初等・全称・R型制約は明示）。I型を含む k=3 の M 形式分類は完了（計数レベル: K3337・明示形式レベル: K3354。5·17·37² = 116365 は I1I1R2 形式の実例）。R型 {p⁵,p⁶,pq²} の gap-18（A-gap = q0·h = 18）ペア方程式の kill は OPEN（P56-DEATH の約数束縛の q0=6 類似・18 = 2·3² の約数構造が新しい難点）。(−3,3,0)@q0=6 の全称排除には I型側の形状解析（Dx=3 ⟹ 25|M の証明・z=−3 ∧ Dx=3 の同時達成不可能性・K3338/K3353 参照）と R型 gap-18 kill が必要。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（goodness 文字 u(w) = [w ≡ ±i mod 3]・f(w) = [Re(w) 偶] のペア不変性と u = f による good 判定・R型での u・f の加法性と ε_p の同伴・共役・座標交換不変性・ペアあたり最大 1 点と奇座標 ≢ 3 (mod 6) によるちょうど 1 点・∏(e+1) ∈ {6,7} の場合分け）+ 決定的機械検証（理論計算と直接列挙の独立実装・39 ケース 0 不一致・588 クラス掃引 0 不一致・e=5 で k=3 が R型 ε_p=0 の 34 素数と厳密一致・e=6 で R型 k=3/I型 k=1 の全数一致）・決定的・stdlib のみ
---

# K3332: K63 goodness 乗法理論

## 問い

K3330 は EQ-LOW オープンコア 4 形のうち (−3,3,0)@q0=6（K63）に対し
INERT-FREE（M は分割素のみ・3 ∤ M・M ≡ 1 (mod 3)）まで示し、
goodness 乗法理論を OPEN に残した。本項目は q0=6 の goodness を
文字として定式化し、R型では形式還元まで到達する。

## K63-GOODNESS〔全称・初等〕

q0=6 のクラス点: A ≡ kx ∈ {1,5} (mod 6)・S ≡ 0 (mod 6)・S > 0。
M 奇数・3 ∤ M・素因数 ≡ 1 (mod 4)。ペア {w, w̄} の候補点は
Re-flavor なら w（Re = A）と −w̄（Re = −A）、Im-flavor なら
iw と iw̄（Re = ∓S・Im スロット = A ≡ 0 (mod 6)）の 2 つ。
奇座標は ≢ 0 (mod 3)（U-type）⟹ ≢ 3 (mod 6) ⟹ kx ∈ {1,5} への
一致がちょうど 1 回。よって

**good ⟺ w ≡ ±1 (mod 3) かつ Im(w) 偶　または　w ≡ ±i (mod 3) かつ Re(w) 偶**

で各ペアちょうど 1 点、それ以外 0 点。M ≡ 1 (mod 3) ⟹ 全 w は
U-type（w mod 3 ∈ {±1, ±i}）で D-type ペアは出現しない。

## K63-UNIFORM〔全称・R型〕

u(w) = [w ≡ ±i (mod 3)]・f(w) = [Re(w) 偶] はともに U-type 因子の
積について加法的（f は常に・u は U×U で）。good ⟺ u(w) = f(w)。
R型素数（p ≡ 1 mod 3）は π ≡ ±1, ±i (mod 3) で

**ε_p := u(π_p) − f(π_p) (mod 2)**

は共役・同伴・(a,b)→(b,a) で不変。よって

**ε(w) = Σ_p e_p·ε_p (mod 2)** は指数分割に依存せず、
全ペアが一斉に good（ε = 0）または bad（ε = 1）。
k ∈ {0, ペア数}。

## K63-FORM〔全称・R型〕

k = 3 ⟹ ペア数 = 3 ⟹ ∏(e_p+1) ∈ {6, 7} ⟹ M ∈ {p⁵, p⁶, p·q²}。
ε 条件: p⁵ は ε_p = 0・p·q² は 1 乗素数の ε = 0（2 乗素数は自由）・
p⁶ は自動。

## I型の枠組み（分類は K3337・K3354 で完了）

I型素数（p ≡ 5 (mod 12)）は π ≡ ±1±i (mod 3)（D-type）。
M ≡ 1 (mod 3) ⟹ Σ_I e_q 偶。u は D-type 因子をまたいで非加法的で、
goodness は I部の指数分割 f に依存する（単独 I型 q^{2m} では
u(w_I(f)) = (m−f) mod 2）。検証済み: I型 p⁶/p⁴ は k=1・p² は k=0・
5·17·37² = 116365 は k=3。**I型込みの k=3 の M 形式分類は K3337（計数レベル: C1 族 k = ∏(e+1)/4 or 0・非 C1 族 NC1 形）と K3354（明示 14 形式 + γ 条件 + γ-void 3 パターン）で完了**。

## 機器検証（決定的）

理論計算（文字による k 予測）と直接列挙（M の全ガウス整数の
単位倍を数え上げクラス点条件を直接適用）を独立に実装して比較:
39 テストケース + 588 スキャンクラス（p ≤ 2000・e ∈ {2,4,5,6}）で
**0 不一致**。e=5 で k=3 は R型 ε_p = 0 の 34 素数と厳密一致・
e=6 で R型 k=3・I型 k=1 が全数一致。

## エピステミック状態

K63-GOODNESS・K63-UNIFORM・K63-FORM は手証明（初等・全称）。
I型込みの k=3 分類は K3337/K3354 で完了。残る OPEN: R型 {p⁵,p⁶,pq²} の gap-18 ペア方程式
（P56-DEATH の q0=6 類似・18 = 2·3² の約数構造が難点）、
それらによる (−3,3,0)@q0=6 の全称排除。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
