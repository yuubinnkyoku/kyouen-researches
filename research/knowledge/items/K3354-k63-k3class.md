---
id: K3354
title: "K63-K3-CLASS（全称）: q0=6 でペア goodness はスプリットの I型指数和のパリティのみで決まる（K63-ITYPE-PARITY: good ⟺ A_I ≡ γ (mod 2)・γ = F ⊕ (C/2)、F = Σ e_p[Re(π_p) 偶]、C = Σ_R 2e_p[π_p ≡ ±i mod 3] + Σ_I e_p ℓ_p (mod 4)）。k=3 ⟺ (パターン, γ) 21 コンボ = 14 実現形式（3 全R + 11 I型込み）+ 3 γ-void（I10・I2R2・I4R2: 全指数偶数レジメで γ ≡ E_I/2 が強制され非強制側の k=3 が空）"
kind: proposition
status: proved
topics:
- rational-center
- class-invariant
- number-theory
- sum-of-two-squares
- goodness
- classification
aliases:
- K63-ITYPE-PARITY (proved, universal): for M odd, 3 not dividing M, all prime factors 1 mod 4, M = 1 (mod 3) (E_I even), a conjugate pair {w, w(conj)} with split w = prod pi^f pi-bar^(e-f) is good iff A_I(f) = sum_{I-type} f_p = gamma (mod 2), where gamma = F xor (C/2 mod 2) is an M-level constant: F = sum_p e_p*[Re(pi_p) even] (mod 2), C = sum_R 2e_p*[pi_p = +-i mod 3] + sum_I e_p*ell_p (mod 4), ell = dlog in F_9^x (g = 1+i). Proof route (independent of K3337's character sum): pi = pi-bar (mod 2) makes the coordinate-parity vector split-independent (w = i^F mod 2), so K3332's goodness becomes u(w) = F with u(w) = [dlog(w) = 2 mod 4]; dlog(w) = sum ell_p(3e_p - 2f_p) is affine in A_I(f), and solving u(w) = F gives A_I = gamma (mod 2). Pair well-definedness (A_I(e-f) = A_I(f) since E_I even), rep-independence (pi <-> pi-bar shifts A_I and C/2 by e_p together), and the middle-tuple identity (all e even => gamma = E_I/2 mod 2 identically => middle tuple always good, sigma term of K3336) all follow.
- K63-COUNT-CASES (proved, universal, equivalent to K3337 C1/C3 + K3332 K63-FORM, independently derived): with sq = [all e even], A = prod_R(e+1), I0 = prod_I(e+1): Case 0 (no I prime) k(gamma=0) = (A-sq)/2, k(gamma=1) = 0; Case 1 (some I-type e odd) k = A*I0/4 gamma-independent; Case 2 (I present, all I e even) k(gamma) = (A*D_gamma - sq*[E_I/2 = gamma])/2 with D_0 = (I0+1)/2, D_1 = (I0-1)/2.
- K63-K3-CLASS (proved, universal): k=3 iff (pattern, gamma) is one of 21 combos: 18 realized (R5:0, R6:0, R1R2:0, I1I5:0/1, I1I1I2:0/1, I1I1R2:0/1, I4R1:0, I6R1:1, I2R1R2:1, I2R5:1, I12:0/1, I14:1, I2R6:1, I2I4:1) + 3 gamma-void (I10:0, I2R2:0, I4R2:1 - pattern-level k=3 at a gamma that is never realized because the all-even-exponent regime forces gamma = E_I/2 mod 2; I10 has gamma always 1 so k=2, I2R2 always 1 so k=1, I4R2 always 0 so k=4). Case-1 forms (I1I5, I1I1I2, I1I1R2) are gamma-independent (= K3337 C1 with prod(e+1)=12); Case-2 forms carry the gamma conditions; Case-0 forms are K3332 K63-FORM (p^5, p^6, pq^2). 12325 = 5^2*17*29 is I1I1I2; 116365 = 5*17*37^2 is I1I1R2.
relations:
- type: depends_on
  target: K3332
  note: goodness 残渣判定・クラス点・枠組みを継承。K3332 の OPEN「I型込みの k=3 分類」を計数レベル（K3337）に加えて明示形式レベルで閉じる
- type: depends_on
  target: K3320
  note: k・クラス点の定義を継承
- type: related
  target: K3337
  note: 計数公式は C1/C3 と等価（独立のアフィン/パリティ路線による導出・二重検証）。γ-void パターンと明示 14 形式リストは本項目が初出
- type: related
  target: K3336
  note: k = (G−σ)/2 と整合（middle tuple は常に good だが点を生まない・γ ≡ E_I/2 恒等式が σ の構造を説明）
- type: related
  target: K3338
  note: センサスの k=3 型パターン集計（奇数指数 D 素数は偶数個・C1 族 ∏(e+1)=12・非 C1 族）の完全な理論的説明
- type: related
  target: K3353
  note: 同一キット。XMOD3 は形状側・本項目は計数・形式側
artifacts:
- path: research/experiments/k63class-0535z-20261226/README.md
  role: experiment-report
  note: 定理A・計数公式・K3-CLASS・γ-void の証明全文と検証設計
- path: research/experiments/k63class-0535z-20261226/scripts/k63class.js
  role: computation
  note: 検証器（parity: ペア単位の定理A 検証 / patterns: 21 コンボ列挙 / scan1-3: k 公式 vs 直接列挙 / control / dx3 / xmod3）
- path: research/experiments/k63class-0535z-20261226/outputs/k63class-parity.json
  role: data
  note: 4,200 インスタンス・28,010 ペア + 719 middle で定理A vs 点計数 不一致 0
- path: research/experiments/k63class-0535z-20261226/outputs/k63class-patterns.json
  role: data
  note: 349 パターン列挙・k3 コンボ 21・手解析と完全一致
- path: research/experiments/k63class-0535z-20261226/outputs/k63class-scan1-5000-14.json
  role: data
  note: 単一素数 1,473 インスタンス・0 不一致・k=3 36 件表内
- path: research/experiments/k63class-0535z-20261226/outputs/k63class-scan2.json
  role: data
  note: 2 素素数 10,627 インスタンス・0 不一致・k=3 702 件表内
- path: research/experiments/k63class-0535z-20261226/outputs/k63class-scan3.json
  role: data
  note: 3-4 素数 739,860 インスタンス・0 不一致・k=3 29,952 件表内
- path: research/experiments/k63class-0535z-20261226/outputs/k63class-control.json
  role: data
  note: 17 ケース PASS・M=12325 shape (27,28,3,0,−4) 両 w0x 再現
scope: 手証明（初等・全称・適用範囲は K3332 と同じ）。計数公式は K3337 C1/C3 と等価（独立導出）なので計数レベルの新規性は導出経路と二重検証にとどまる。新規は (1) ペア単位の goodness パリティ閉形式（定理A）・(2) 明示 14 形式リストと γ 条件・(3) γ-void パターンとその機構（全指数偶数レジメで γ ≡ E_I/2 が強制）。E_I 奇数（M ≡ 2 mod 3）では全スプリット D-type でクラス点なし（k=0）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（π ≡ π̄ (mod 2) による座標偶奇のスプリット非依存性・u(w) = F への簡約・dlog の A_I アフィン性・場合分け計数・k=3 方程式の全パターン解）+ 決定的機器検証（parity: 28,010 ペアで定理A vs ground-truth 点計数 不一致 0・k = #good ペア 不一致 0。scan1/2/3: 751,960 インスタンスで k 公式 vs 直接列挙 0 不一致・k=3 の (形式, γ) が表と完全一致。patterns: 349 パターンで 21 コンボ完全）。stdlib のみ・決定的・別 cwd 再実行でバイト一致
---

# K3354: K63-ITYPE-PARITY + K63-K3-CLASS（k=3 形式の完全分類）

## 問い

K3337 で I型込みの計数レベルの分類は完了した（C1 族 + 非 C1 族）。
残るのは (1) ペア単位の goodness の閉形式（どのスプリットが good か）、
(2) k=3 の M 形式の明示リストと各形式の γ 条件、(3) パターンレベルと
インスタンスレベルの差（K3338 センサスの型パターンの理論的説明）。

## 定理A（K63-ITYPE-PARITY）〔全称・初等〕

M ≡ 1 (mod 3)（E_I 偶）のもと、スプリット
w(f) = ∏ π_p^{f_p} π̄_p^{e_p−f_p} のペアについて

**good(f) ⟺ A_I(f) ≡ γ (mod 2)**

- A_I(f) = Σ_{I型} f_p (mod 2)・γ = F ⊕ (C/2 mod 2)（M レベル定数）
- F = Σ_p e_p·[Re(π_p) 偶] (mod 2)
- C = Σ_R 2e_p·[π_p ≡ ±i (mod 3)] + Σ_I e_p·ℓ_p (mod 4)
  （ℓ = 𝔽₉* の離散対数・g = 1+i・conj(g^k) = g^{3k}）

**証明**（K3337 の指標和とは独立のアフィン路線）:

1. π ≡ π̄ (mod 2)（a²+b² = p 奇 ⟹ a,b の偶奇は片方だけ偶で
   π mod 2 ∈ {1, i} は共役不変）⟹ w(f) ≡ ∏ (π_p mod 2)^{e_p} (mod 2)
   は**スプリット非依存**。w ≡ i^F (mod 2) なので
   [Re(w) 偶] = F・[Im(w) 偶] = 1⊕F。
2. K3332 の goodness 判定は **good ⟺ u(w) = F** と簡約される
   （u(w) = [w ≡ ±i (mod 3)]）。
3. w ≡ g^{D(f)}・D(f) = Σ ℓ_p(3e_p − 2f_p) (mod 8)・
   u(w) = [D(f) ≡ 2 (mod 4)]。E_I 偶 ⟹ D(f) 偶（全 w U-type）。
4. D(f) ≡ Σ_R 2e[±i] + Σ_I (3ℓe − 2f) (mod 4)（ℓ 偶: ℓ ≡ 2 (mod 4) の
   み寄与 2e・ℓ 奇: 2ℓ ≡ 2 (mod 4)）で、A_I についてアフィン。
   Σ_I 3ℓe ≡ Σ_I ℓe (mod 4)（E_I 偶）を代入して整理すると
   good ⟺ 2A_I(f) ≡ C − 2F (mod 4) ⟺ A_I(f) ≡ γ (mod 2)。∎

**系（整合性）**: ペアの well-definedness（A_I(e−f) ≡ A_I(f)・E_I 偶）・
表現非依存性（π ↔ π̄ で A_I と C/2 が同時に e_p ずれる）・
**全指数偶数レジメでは γ ≡ E_I/2 (mod 2) が恒等的に成立**
（F ≡ 0・C ≡ E_I (mod 4)）⟹ middle tuple は常に good だが
A = 0 ≢ kx で点を生まない（K3336 の σ の構造説明）。

## 計数公式（Case 0/1/2）〔全称・定理A の系〕

sq = [全 e 偶]・A = ∏_R(e+1)・I0 = ∏_I(e+1) として:

- **Case 0（I型なし）**: k(γ=0) = (A − sq)/2・k(γ=1) = 0
- **Case 1（奇数指数の I型あり）**: k = A·I0/4（γ 非依存）
- **Case 2（I型あり・I型指数全偶数）**:
  k(γ) = (A·D_γ − sq·[E_I/2 ≡ γ])/2・D_0 = (I0+1)/2・D_1 = (I0−1)/2

K3337 C1（Case 1 ≡ k = ∏(e+1)/4・R 部非依存）・C3/NC1（Case 2 の
G = A·D_γ は (P+δQ)/2 形）・K3332 K63-FORM（Case 0）と等価。
独立導出による二重検証（scan1/2/3: 751,960 インスタンス 0 不一致）。

## K63-K3-CLASS〔全称〕

k=3 ⟺ (パターン, γ) が次の 21 コンボ:

- **全R（Case 0・K3332 K63-FORM 再導出）**: R5(γ=0)・R6(γ=0)・R1R2(γ=0)
- **Case 1（A·I0 = 12・γ 非依存）**: I1I5・I1I1I2・I1I1R2
- **Case 2（γ 条件つき）**: I4R1(γ=0)・I6R1(1)・I2R1R2(1)・I2R5(1)・
  I12(0/1)・I14(1)・I2R6(1)・I2I4(1)
- **γ-void（パターンレベル k=3 だが実現なし）**: I10(γ=0 側)・
  I2R2(γ=0 側)・I4R2(γ=1 側)。機構: 全指数偶数レジメでは
  γ ≡ E_I/2 (mod 2) が強制され、k=3 が非強制側の γ でのみ
  起きるパターンは空（I10 は γ 常時 1 ⟹ k=2・I2R2 は k=1・
  I4R2 は k=4）。

実例: 12325 = 5²·17·29 は I1I1I2・116365 = 5·17·37² は I1I1R2・
23125 = 5⁴·37 は I4R1（γ=0 側）・37·17⁴ は k=3・13·17⁴ は k=2
（I4R1 の γ 条件の実例）。

## 機器検証（決定的）

- **parity**: 4,200 インスタンス・28,010 ペア + 719 middle で
  定理A（A_I ≡ γ）vs ground-truth 点計数が**不一致 0**・
  ペア点数 > 1 違反 0・k = #good ペア不一致 0。
- **patterns**: 349 パターン（prod(e+1) ≤ 64・≤ 4 素数・e ≤ 14）
  の全列挙で k3 コンボ 21 個・手解析（18 実現 + 3 void）と
  missing 0・extra 0。
- **scan1/2/3**: 1,473 + 10,627 + 739,860 インスタンスで
  k 公式 vs 直接列挙 0 不一致・k=3 の 36 + 702 + 29,952 件すべて
  (形式, γ) 表内（k3formMismatch 0）。
- **control**: 17 ケース PASS（K3332 の I型枠組み例・全R 形式例・
  γ/ε 条件例）+ M=12325 shape (27,28,3,0,−4) 両 w0x 再現。

## エピステミック状態

定理A・計数公式・K3-CLASS は手証明（初等・全称）。計数公式の
帰結は K3337 と等価（独立導出・二重検証）。ペア単位閉形式・
明示 14 形式リスト・γ-void は本項目が初出。K3338 の k=3 型パターン
集計（奇数指数 D 素数は常に偶数個・C1 族 ∏(e+1)=12）は
本分類の完全な理論的説明となる。形状側（Dx=3 ⟹ 25|M・
(−3,3,0) 同時達成不可能性）は OPEN のまま（K3353 が Dx ≡ 0 (mod 3)
まで全称的に確定）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。
