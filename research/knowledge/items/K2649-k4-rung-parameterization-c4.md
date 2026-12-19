---
id: K2649
title: "定理 T4a（k=4 クラスの構造: |B| = 18・rung 5 本の陽パラメータ化・全称・手証明+機械検証）+ 定理 C4（k=4 failure 判定式: t ∈ (1, β₄) ∪ (γ₄, δ₄)・β₄ ≈ 1.138890 は 6 次式の根・γ₄ = √((11+4√6)/5)・δ₄ = √((5+√17)/2)・2549 ユニット+Farey 2666 厳密点検証・境界は Sturm 認証済み・全称機械証明は K2650 で完了）+ 系 Tka（k 一般: |B| = 4k+2・rung k+1 本・全 k で手証明+機械検証）+ k=4 での (★)・(P3)・mod 8 支持"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- THEOREM T4a (universal, hand proof + machine check, 0130z): for m = p^4*u (p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u a product of 3 mod 4 primes, odd), |B| = 18 with exactly 5 rungs {0, x1, x2, x3, x4}; rung 0 has 2 points (0, +/-H0), each other rung 4 points (+/-xj, +/-Hj); with c = A^2-B^2 (odd), d = 2AB (0 mod 4): x1 = 2ABp^3*u (H1 = c*p^3*u), x2 = 4ABcp^2*u (H2 = |A^4-6A^2B^2+B^4|*p^2*u), x3 = |2AB(3A^4-10A^2B^2+3B^4)|*p*u (H3 = |(A^2-B^2)(A^4-14A^2B^2+B^4)|*p*u), x4 = 8AB|A^2-B^2||A^4-6A^2B^2+B^4|*u (H4 = |A^8-28A^6B^2+70A^4B^4-28A^2B^6+B^8|*u), H0 = p^4*u; class representatives z_j = p^j*(c-di)^(4-j), j = 0..4 (label j = class number, NOT value order: x1 is largest near t = 1). Hand proof: Z[i] UFD, representations of p^8 = units x (A+iB)^j (A-iB)^(8-j), conjugate classes {j, 8-j} share a rung, j = 4 real class gives (0, +/-p^4); parity (Re odd, Im = 0 mod 4) selects exactly 2 of 4 unit multiples per class (x = 0 mod 4); 3 mod 4 primes of u divide both coordinates (u-reduction, homogeneity u = 3 spot-checked). Machine-verified: 2549 units (p <= 5e4), 0 mismatches
- THEOREM C4 (k=4 failure criterion, machine proof K2650, 0312z; originally CONJECTURE C4, 0130z): a k=4 class FAILS (D = W) iff t = A/B in (1, beta4) union (gamma4, delta4), where beta4 = sqrt(s_beta), s_beta = the unique root in (1, 1.3) of 9s^3-53s^2+59s-7 (beta4 = 1.1388902644450947...), gamma4 = sqrt((11+4*sqrt(6))/5) = 2.039507733... (root of 5t^4-22t^2+5), delta4 = sqrt((5+sqrt(17))/2) = 2.135779206... (root of t^4-5t^2+2). Integer criterion: s = (A/B)^2, P = 9s^3-53s^2+59s-7, Q = 5s^2-22s+5, R = s^2-5s+2, failure iff (P > 0 and Q < 0) or (Q > 0 and R < 0). All three boundaries are W-side crossings (x1 = 2|x4|, x2 = 2|x4|, x2 = 2x3) with machine-derived crossing polynomials C_beta = 2t(9t^6-53t^4+59t^2-7), C_gamma = 4t(t^2-1)(5t^4-22t^2+5), C_delta = -8t(t^2+1)(t^4-5t^2+2), Sturm-certified: no rational roots, 1 < beta4 < gamma4 < 2.1112 < delta4, sign patterns of P/Q/R verified. On failure W = D = 2*x4 (interval 1) or 2*max(x3, x4) (interval 2), winner {-xa, -xb, 0, xb, xa} with {xa, xb} = {x2, x4} (interval 1) or {x3, x4} (interval 2), x3 = x4 switch at the root of 7t^6-35t^4+21t^2-1 (t = 2.0765213965723364..., interior of interval 2); the D-side winner is the same subset on both sides of each boundary. The third root of f_beta (t = 2.1112, s3 = 4.4573) is an x1 = 2|x4| crossing inside interval 2 and non-binding. CONTRAST: k=2 unbounded (t > 2+sqrt(5)), k=3 bounded 1 interval, k=4 bounded 2 intervals — first case where the failure region is disconnected. The machine proof (K2650) additionally establishes: on R the failure set is the CLOSED union (1, beta4] union [gamma4, delta4] (ties exactly at beta4, gamma4, sigma4, delta4), the complete W/D map has 31 pieces and 30 irrational boundaries, and sqrt(3), 1+sqrt(2), 2+sqrt(3) recur as boundaries from the k=3 map
- VERIFICATION (finite, decisive, 0 violations): census 1125 units p <= 2e4 (119 failures: 92 interval 1 + 27 interval 2) + out-of-sample 1424 units (2e4 < p <= 5e4, 155 failures), integer criterion 0 mismatches, W = 2x4 / 2max 0 mismatches; Farey sweep 2666 exact-integer points (B <= 48, t in (1, 3]: 1424 points, 170 failures; B <= 12, t in (3, 30]: 1242 points, 0 failures) with exact integer brute vs criterion 0 mismatches and winner-structure 0 violations (primality NOT required: the T4a integer formulas give 18 points on x^2+y^2 = p^8 for any coprime (A, B), so this tests the model-level statement at all rational t); float map finds no other failure region (t = 1.0001 fails, so interval 1 is open at 1)
- COROLLARY Tka (universal structure for ALL k, hand proof + machine check, 0130z addendum): the Z[i] argument of T3a/T4a generalizes verbatim: for m = p^k*u (same hypotheses), |B(m)| = 4k+2 with exactly k+1 rungs; rung 0 has 2 points (0, +/-p^k*u), each other rung 4 points (+/-x_j, +/-H_j); class representatives z_j = p^j*(c-di)^(k-j), j = 0..k, rung value = |Im z_j|*u, height = |Re z_j|*u (proof: representations of p^(2k) are units x (A+iB)^j (A-iB)^(2k-j), j = 0..2k; conjugate classes {j, 2k-j} share a rung; the middle class j = k is real (rung 0); parity Re odd / Im = 0 mod 4 selects 2 of 4 unit multiples per class; inert 3 mod 4 primes of u divide both coordinates). This answers the "rung-count general rule" open question (k+1 rungs, NOT value-sorted labels); the k-specific explicit polynomial formulas and failure criteria (T3a/C3, T4a/C4) remain the hard part. Machine-verified: k = 2, 3, 4, 5 x 80 primes p <= 1000 (1 mod 4) x u in {1, 3}: point counts, rung counts, per-rung point counts, and rung/height values all match z_j formulas, 0 violations (k5check.py, K5CHECK OK)
- SUPPORT (finite, 2549 units): (star) 0 violations and pos <= 2 ({0: 225, 1: 395, 2: 505}) in k=4, supporting both conjectures beyond the universally proved k <= 2 range (k=3: K2647/K2648); w2 (W = 2 mod 4, 62 units) gap >= 10486, modified conjecture holds; all 274 failures have W = 0 mod 8 (K2623 supported at k=4), W mod 16 in {0: 245, 8: 29} so the mod-16 strengthening does not extend to k=4 either (same as k=3)
relations:
- type: depends_on
  target: K2643
  note: 記号（W/D/gap/failure・rung・(★)・(P3)・R0）と m = p^k u 素数べき族の枠組みを引用。T4a は T3a（K2645）の k=4 版・Z[i] 論法は S10a/T3a と同一
- type: related
  target: K2645
  note: k=3 プログラム（T3a + 定理 C3）との対照: k=2 非有界 → k=3 有界 1 区間 → k=4 有界 2 区間。failure 領域の非連結化の初例。C4 の機械証明は C3 と同一方式（セル完全列挙）で次セッションに予定（原子は列差 72 + y 差 90 + 回転差 306 程度・W メニューは V1(a,b) 型+5 列複合・k=3 の 14 区分に対し 20–30 区分と予想）
- type: depends_on
  target: K2623
  note: failure ⟹ W ≡ 0 mod 8 の必要条件は k=4 の 274 failure すべてで支持。mod 16 強化（系 F1）は k=4 にも拡張しない（W ≡ 8 mod 16 の failure が両区間に存在）
- type: related
  target: K2647
  note: (★)・(P3) の k=3 全称化（正本）に対する k=4 有限支持（2549 ユニット 0 違反）。k=4 全称化は C4 機械証明の後に同一の枠組みで取り組む予定
- type: related
  target: K2650
  note: C4 の全称機械証明（31 ピース完全地図・ℝ版閉区間・tie 特徴づけ・境界の構造同定）。本項目の C4 を conjecture から theorem に格上げ。β₄ float 1.138890264606 → 1.1388902644450947・σ₄ float ≈2.0768 → 2.0765213965723364 の訂正も K2650（多項式定義は不変）
artifacts:
- path: research/experiments/k4-prelim-0130z-20261219/proof.md
  role: proof
  note: T4a の手証明（Z[i] 一意分解+偶奇）と C4 の導出（境界多項式・Sturm 認証・検証プロトコル・エピステミック状態表）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k4scan.py
  role: enumeration
  note: 主走査（P4 族 p ≤ 2×10⁴ 1125 ユニット・σx/σy 軌道正規化 2156 reps・T4a assert・決定的・byte-identical 再実行）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k4bounds.py
  role: proof
  note: 交差多項式の機械導出 + Sturm 厳密認証（根分離 zone < 10⁻⁶・有理根 0・順序 1 < β₄ < γ₄ < s₃根 < δ₄・P/Q/R 符号パターン）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k4farey.py
  role: verification
  note: Farey 格子 2666 点の厳密整数 brute vs 判定式（素数性不要のモデル族・float 事前フィルタ+境界近傍厳密・0 不一致）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k4map.py
  role: enumeration
  note: float モデル地図（発見専用・isfail/WD を k4map2/k4farey から import）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k4map2.py
  role: enumeration
  note: 境界二分+勝者構造表示（発見用・認証は k4bounds）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k4analyze.py
  role: verification
  note: A1–A6 整合（T4a 式直接計算との交叉・0 不一致）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k4out.py
  role: verification
  note: アウトオブサンプル (2×10⁴, 5×10⁴] 1424 ユニット・155 failure・全チェック 0 違反
- path: research/experiments/k4-prelim-0130z-20261219/scripts/poly.py
  role: proof
  note: 分数係数多項式機械（Sturm 根分離・c3-proof-0110z kit と同一・無変更）
- path: research/experiments/k4-prelim-0130z-20261219/outputs/k4prelim-20000-summary.json
  role: evidence
  note: センサス summary（1125 ユニット軽量+failure 119 全レコード・実体 932KB は sha256 参照のみ）
- path: research/experiments/k4-prelim-0130z-20261219/outputs/k4farey.json
  role: evidence
  note: Farey 掃引結果（1424+1242 点・0 不一致）
- path: research/experiments/k4-prelim-0130z-20261219/outputs/k4bounds-log.txt
  role: evidence
  note: Sturm 認証ログ（K4BOUNDS OK）
- path: research/experiments/k4-prelim-0130z-20261219/scripts/k5check.py
  role: verification
  note: 系 Tka の機械検証（k = 2..5 × 80 素数 × u ∈ {1,3}・点数・rung 数・rung 内点数・rung/高さ値が z_j 式と全一致・K5CHECK OK）
- path: research/experiments/k4-prelim-0130z-20261219/outputs/k5check-log.txt
  role: evidence
  note: k5check 実行ログ（K5CHECK OK）
- path: research/experiments/k4-prelim-0130z-20261219/README.md
  role: doc
  note: キット概要・再現手順・エピステミックな位置づけ
---

## 定理 T4a + 予想 C4（k=4 プログラム）

### 背景

k=3 プログラム（K2645 T3a・K2646 C3 機械証明・K2647/K2648 (★)(P3)）
に続き、k=4 族 m = p⁴u の構造決定と failure 判定に着手した
（高速レーン 0130z・0110z ログのレジューム項目 1）。

### 定理 T4a（新規・全称・手証明+機械検証）

m = p⁴u のとき |B(m)| = 18・rung ちょうど 5 本 {0, x₁..x₄}
（rung 0 は 2 点・他は各 4 点）で、座標は
z_j = p^j(c−di)^{4−j}（j = 0..4・c = A²−B²・d = 2AB）の
実部・虚部の多項式として完全決定される（値の表は kit proof.md）。
証明は Z[i] UFD: p⁸ の表現は単位×(A+iB)^j(A−iB)^{8−j}、
共役類対 {j, 8−j} が rung を共有し、j = 4 の実類は (0, ±p⁴)。
偶奇（Re 奇・Im ≡ 0 mod 4）で各類から x ≡ 0 mod 4 の点が
ちょうど 2 個。u の 3 mod 4 素数は惰性素数として両座標を割る。
機械検証 2549/2549 ユニット 0 不一致。

### 定理 C4（機械証明済み・K2650・2026-12-19 昇格）

failure ⟺ t ∈ (1, β₄) ∪ (γ₄, δ₄)。3 境界はすべて W 側交差
（x₁ = 2|x₄|・x₂ = 2|x₄|・x₂ = 2x₃）で、交差多項式は
機械導出+Sturm 認証済み（有理根 0・順序・符号パターン。
k=3 で確立した「float 地図は発見専用・境界は Sturm 認証後に
使用」の規律を踏襲）。整数判定式
(P > 0 ∧ Q < 0) ∨ (Q > 0 ∧ R < 0) は K2645 の k=3 版と同型。

**2026-12-19 昇格**: 高速レーン 0312z で全称機械証明が完了
（K2650・c3core 方式の k=4 版・31 ピース・境界 30 個）。
ℝ 上は閉区間 (1, β₄] ∪ [γ₄, δ₄]（境界は tie・tie は
{β₄, γ₄, σ₄, δ₄} のみ）。β₄ float は 1.1388902644450947
（本項目旧記載の 1.138890264606 は誤り・多項式定義は不変）、
σ₄ float は 2.0765213965723364。

**k=2 非有界 → k=3 有界 1 区間 → k=4 有界 2 区間**という
failure 領域の複雑化の初例で、領域の非連結化が k=4 で初めて
起こる。区間 1 は t → 1⁺ まで開いている（c → 0 の退化端）。

検証: センサス+アウトオブサンプル 2549 ユニット・
Farey 2666 厳密整数点（素数性を外したモデル族で全 有理 t を
サンプル・T4a 整数式は任意の互いに素 (A,B) で
x²+y² = p⁸ 上の 18 点を生成することを利用）・float 地図。
すべて 0 違反。

### k=4 での (★)・(P3)・mod 8 支持（有限）

2549 ユニットで (★) 違反 0・pos ≤ 2・failure 274 すべて
W ≡ 0 mod 8（K2623 支持）。mod 16 強化は k=3 同様拡張しない
（W ≡ 8 mod 16 の failure が存在）。w2 の gap ≥ 10486。

### 系 Tka（k 一般の構造・0130z addendum）

T3a/T4a の Z[i] 論法は一般 k にそのまま一般化する: m = p^k u のとき
|B(m)| = 4k+2・rung ちょうど k+1 本（rung 0 は 2 点・他は各 4 点）・
類代表 z_j = p^j(c−di)^{k−j}（j = 0..k）。これは「rung 本数の一般則」
の開示問題（k+1 本・ラベルは類番号で値ソートではない）に答える。
k 固有の陽多項式と failure 判定（T3a/C3・T4a/C4）が難所のまま。
機械検証: k = 2..5 × 80 素数（p ≤ 1000）× u ∈ {1,3} で点数・rung 数・
rung 内点数・rung/高さ値がすべて z_j 式と一致（k5check.py・K5CHECK OK）。

## 開示

- C4 は全称機械証明（K2650・2026-12-19）により定理となった。
  本項目で全称を主張するのは T4a と C4（K2650 経由）。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費。11×11 空盤 UNKNOWN 不変。Lean 形式化未実施。

## 次の課題

- C4 の全称機械証明 — 完了（K2650・2026-12-19）。
- PQ 族（m = pq）の 2 変数パラメータ化（K2645 予備観察:
  n=18・rung 5 本・failure 27/210）。
- (★)(P3) の k=4 全称化（C4 機械証明の後・K2647/K2648 の枠組み）。
- C5（k=5 failure 判定）: 構造は系 Tka で確定済み（22 点・rung 6 本）。
  残るは z_j = p^j(c−di)^{5−j} の陽多項式と failure 領域の導出。
  k=2 非有界 → k=3 有界 1 区間 → k=4 有界 2 区間の trend が
  k=5 でどう続くか（3 区間? 領域個数の一般則?）。
