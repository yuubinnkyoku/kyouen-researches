---
id: K3336
title: "K63-I-COUNT（全称）: I型を含む M（奇数・3∤M・素因数すべて ≡ 1 mod 4）の q0=6 クラス点数は k(M) = (G(M) − σ(M))/2。G(M) は goodness タプル数（FLAVOR F=∏π^e mod 2 が分割非依存、F=1 なら w ≡ ±1 mod 3、F=i なら w ≡ ±i mod 3 が good）、σ(M) = [M は平方数] は実数タプル w=√M の補正（常に good だが A=0 ≢ kx・S=0 で点を生まない）。R1-MULTIPLICITY: R1 素数は G を (e+1) 倍にし、π ≡ i (mod 2) かつ e 奇のとき target を反転させる（ナイーブな k(M)=k(M_red)·∏(e+1) は反例 M=325=5²·13 で偽）。I型素数は決して R1 にならない"
kind: proposition
status: proved
topics:
- rational-center
- class-invariant
- number-theory
- sum-of-two-squares
- goodness
aliases:
- K63-I-COUNT (proved, universal): for M odd, 3∤M, all primes ≡ 1 (mod 4), fix first-quadrant reps pi_p. Norm-M elements up to units biject with exponent tuples a in prod[0,e_p] via w(a) = prod pi^{a_p} conj(pi)^{e_p-a_p} (UFD; pi and conj(pi) non-associate). FLAVOR: pi ≡ conj(pi) (mod 2), so w(a) mod 2 = prod pi^{e_p} (mod 2) =: F is split-independent; F ∈ {1, i}. Goodness (K3332): w good ⟺ w ≡ +-1 (mod 3) if F=1, w ≡ +-i (mod 3) if F=i. CONJ-PAIRING: conj acts on tuples by a_p -> e_p - a_p; its only fixed point is the middle tuple (all e_p even), the REAL element w = sqrt(M). Each good non-real conj-pair yields exactly one class point; the real middle tuple is always good (sqrt(M) ≡ +-1 mod 3 and F = 1) but yields NO point (all rotations have A = 0 ≢ kx mod 6 or S = 0, failing S > 0). Hence k(M) = (G - sigma)/2, G = #good tuples, sigma = [M square]. R1-MULTIPLICITY: an R1 prime (pi ≡ +-1 mod 3) contributes the constant residue (+-1)^e to each of its (e+1) tuple choices and (+-1) preserves both target sets, so G(M) = prod_R1(e+1) * G_target(M_red); the flavor factor pi^e mod 2 flips the target iff pi ≡ i (mod 2) and e odd. Naive k(M) = k(M_red)*prod(e+1) is FALSE: counterexample M=325 = 5^2*13 (k=2, naive gives k(25)*2 = 0); 8,061 flipped M ≤ 2*10^7 have k_flip ≠ k_red. I-type primes are never R1 (p ≡ 2 mod 3 would force p = pi*conj(pi) ≡ 1 mod 3 if pi ≡ +-1), so M_red keeps an I-type prime.
- K63-I-SQUARE-CORRECTION: without sigma, the count formula fails exactly on square M (113 mismatches at M ≤ 2*10^6, all kFormula = kDirect + 0.5, all squares); with sigma, 0 mismatches over 1,145,317 I-type M ≤ 2*10^7.
relations:
- type: depends_on
  target: K3332
  note: goodness の残渣判定（FLAVOR・w mod 3 ⟺ 点存在）を継承。本項目はその計数側を閉じる
- type: depends_on
  target: K3328
  note: クラス点・ペアの定義枠組みを継承
- type: depends_on
  target: K3320
  note: k・Dx・Dy・z の定義を継承
artifacts:
- path: research/experiments/k63itype-0521z-20261226/README.md
  role: experiment-report
  note: K63-I-COUNT・R1-MULTIPLICITY の理論と検証体制・反例・教訓の全文書
- path: research/experiments/k63itype-0521z-20261226/scripts/k63icount.js
  role: computation
  note: 検証器（verify: 全 I型 M で kFormula vs kDirect・R1 分解・flip 統計 / check: 単一 M 詳細）
- path: research/experiments/k63itype-0521z-20261226/outputs/k63icount-verify-20000000.json
  role: data
  note: M ≤ 2×10⁷・1,145,317 個全一致（不一致 0）・R1 分解違反 0・flip 190,218 件中 8,061 件で実質
- path: research/experiments/k63itype-0521z-20261226/outputs/k63icount-verify-2000000.json
  role: data
  note: M ≤ 2×10⁶・121,375 個全一致・平方 113（σ 修正前の不一致 113 と完全一致）
scope: K63-I-COUNT は手証明（初等・全称・ℤ[i] の UFD と ℤ[i]/3・ℤ[i]/2 の剰余計算のみ）。適用範囲は M 奇数・3∤M・素因数すべて ≡ 1 (mod 4)・q0=6・w0x ∈ {1,5}（k の w0x 非依存は M ≤ 2×10⁶ の全 I型 M で確認済み）。残る OPEN: I型 k=3 の M 形式の完全分類（K3337 の C1 で ∏(e+1)=12 族は説明済み・非 C1 族の特徴づけ）、Dx=3 ⟹ 25|M の証明（K3338 の観察）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（タプル一対一対応・FLAVOR 分割非依存・共役対と実数例外の A=0 ≢ kx (mod 6) による点不存在・R1 定数残差と target 反転の初等場合分け）+ 決定的機器検証（kFormula vs 直接列挙: M ≤ 2×10⁷ の I型 1,145,317 個で不一致 0・R1 分解 G = ∏(e+1)·G_target(M_red) の違反 0・σ 修正が平方 113/337 件と完全対応）+ 反例の同定（M=325 でナイーブ乗法性の反例・8,061 件の flip 実質例）。stdlib のみ・決定的
---

# K3336: K63-I-COUNT（I型 goodness 計数理論）

## 問い

K3332 で q0=6 の goodness 理論（FLAVOR・残渣判定）を確立したが、
クラス点数 k(M) の値そのものは直接列挙に頼っていた。
本項目は k(M) をタプルの数え上げに帰着させ、R1 素数の寄与を
明示する。これにより k=3 となる M 形式の分類（K3337）と
I型センサスの解釈（K3338）が可能になる。

## 証明骨格〔全称・初等〕

1. **タプル一対一対応**: ℤ[i] は UFD。π_p と conj(π_p) は非同伴素数
   なので、w(a) = ∏ π^{a_p} conj(π)^{e_p−a_p}（a_p ∈ [0,e_p]）は
   ∏(e_p+1) 個の単位倍を除いたノルム M 要素を重複なく列挙する。
2. **FLAVOR（分割非依存）**: π ≡ conj(π) (mod 2)（虚部 2b ≡ 0）なので
   w(a) ≡ ∏ π^{a_p} π^{e_p−a_p} = ∏ π^{e_p} (mod 2)。よってすべての
   ノルム M 要素の mod 2 像は共通（F ∈ {1, i}）。K3332 の goodness:
   F=1（Re 奇）なら good ⟺ w ≡ ±1 (mod 3)、F=i なら good ⟺ w ≡ ±i (mod 3)。
3. **共役対と実数例外**: conj はタプルに a_p ↦ e_p−a_p として作用し、
   good は共役不変。固定点はすべての e_p が偶数のときの中央タプル
   （w = √M、実数）のみ。非実数の good 共役対はクラス点をちょうど
   1個生む（4回転のうち S>0 ∧ S≡0 (mod 6) ∧ A≡kx (mod 6) を満たす
   ものが w 側か conj(w) 側かのちょうど1つ）。実数 w = √M は
   常に good（√M ≡ ±1 mod 3、F = 1）が、回転 (√M,0), (0,√M),
   (−√M,0), (0,−√M) は A=0 ≢ kx (mod 6)（kx ∈ {1,5}）か S=0 で
   S>0 不成立のため点を生まない。
4. **K63-I-COUNT**: k(M) = (G(M) − σ(M))/2。
   σ(M) = [M は平方数]（平方 M では F=1 かつ √M ≡ ±1 (mod 3) が
   自動的に成立するため中央タプルは常に good）。
5. **R1-MULTIPLICITY**: R1 素数（π ≡ ±1 mod 3）は conj(π) ≡ π (mod 3)
   なので各タプル選択に定数 (±1)^e を寄与し、±1 は両 target 集合
   {±1}, {±i} を保つ。ゆえに G(M) = ∏_R1 (e+1) · G_{T(M)}(M_red)。
   flavor 因子 π^e mod 2 は π ≡ i (mod 2) かつ e 奇のとき target を
   反転させる。ナイーブな k(M) = k(M_red)·∏(e+1) は偽:
   **反例 M=325 = 5²·13**（k=2、ナイバー予測 k(25)·2 = 0。
   13 は π=2+3i ≡ i (mod 2), e=1 で flip）。
   I型素数は決して R1 にならない（π ≡ ±1 (mod 3) ⟹ p ≡ 1 (mod 3)
   が I型の p ≡ 2 (mod 3) と矛盾）。

## 機器検証（決定的）

- kFormula vs kDirect（直接点列挙）: I型を含む M ≤ 2×10⁶ は 121,375 個・
  M ≤ 2×10⁷ は 1,145,317 個、**すべて一致（不一致 0）**。
- σ 修正の必然性: 修正前は 113 件の不一致がすべて kFormula = kDirect+0.5
  型で平方数 M に集中。修正後は squares=113/337 と完全対応。
- R1 分解 G = ∏(e+1)·G_target(M_red) の違反は 0（2×10⁷ まで）。
  flip は 190,218 件中 8,061 件で実質（k_flip ≠ k_red）。
- 反例・実例: M=13 は flip の最小例（k=0、flip なければ 1）。
  M=325 は最小のナイーブ乗法性反例。M=1105 = 5·13·17 は flip が
  あるが偶然 k に効かない例（k=2 = k(85)·2）。
- 陽性対照: M=12325 が k=3・Dx=3・z=−4 を両 w0x で再現。

## エピステミック状態

K63-I-COUNT は手証明（初等・全称）。k の値の予測としては K3337 の
オイラー閉形式がより強く、R1-MULTIPLICITY の flip 条件も自動的に
吸収される。残る OPEN: 非 C1 族（I型素数の指数がすべて偶数）の
k=3 特徴づけ、Dx=3 ⟹ 25|M（K3338 観察）の証明。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
