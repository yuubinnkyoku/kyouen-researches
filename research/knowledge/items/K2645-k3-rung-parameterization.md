---
id: K2645
title: "定理 T3a（k=3 クラスの構造: |B| = 14・rung 4 本の陽パラメータ化・全称・手証明+機械検証）+ 定理 C3（k=3 failure 判定式: 2max(x2,x3) ≤ min(H0+H1, x1+x3) ⟺ t ∈ (α, β)・α は 5 次式の唯一根・β = √(1+2√3/3)・2549 ユニット厳密検証 + 0110z 全称機械証明 K2646）+ k=3 での (★)・(P3)・mod 8 支持 + PQ 族（m = pq）の予備観察（n=18・rung 5 本）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- THEOREM T3a (universal, hand proof + machine check, 0010z): for m = p^3*u (p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u a product of 3 mod 4 primes, odd), |B| = 14 with exactly 4 rungs {0, x1, x2, x3}, each column exactly 2 points (x, +/-H): with c = A^2-B^2 (odd), d = 2AB (0 mod 4), x1 = 2ABp^2*u (H1 = c*p^2*u), x2 = 4ABcp*u (H2 = |A^4-6A^2B^2+B^4|*p*u), x3 = |d(d^2-3c^2)|*u = |2AB(10A^2B^2-3A^4-3B^4)|*u (H3 = |c(c^2-3d^2)|*u = |(A^2-B^2)(A^4-14A^2B^2+B^4)|*u), column 0 (H0 = p^3*u). Hand proof: Z[i] UFD gives all representations of p^6 as units x (A+iB)^j (A-iB)^(6-j), j=0..6 (28 points); parity (c odd, d = 0 mod 4) selects exactly one coordinate per class; 3 mod 4 primes of u divide both coordinates (u-reduction). Machine-verified: 2549 units (p <= 5e4), 0 mismatches
- THEOREM C3 (k=3 failure criterion, exact verification on 2549/2549 units, PROVED 0110z by complete cell enumeration machine proof, see K2646): a k=3 class FAILS (D = W) iff 2*max(x2,x3) <= min(H0+H1, x1+x3), iff t = A/B in (alpha, beta), where alpha = the unique root in (1, 1.5) of t^5+6t^4+2t^3-20t^2+t+6 (squarefree, no rational roots, Sturm-verified; alpha = 1.342923...), beta = sqrt(1+2*sqrt(3)/3) = 1.467890... (from x1+x3 = 2x2, i.e. 3t^4-6t^2-1 = 0); the W-winner switches at x2 = x3 (t = sqrt(1+2*sqrt(5)/5) = 1.376382...); on failure W = D = 2*max(x2,x3) with winning 5-set {-xa,-xb,0,xb,xa}, {xa,xb} = {x2,x3}. CONTRAST with Theorem F (k=2): k=3 failures cluster in a BOUNDED interval around t = sqrt(2) (balanced Gaussian representations), not at unbalanced large t
- COROLLARY (finite, decisive): among 1125 units p <= 2e4, 66 failures; out-of-sample 1424 units (2e4 < p <= 5e4), 82 failures; ALL checks pass on both sets (integer criterion, exact interval test via quintic numerator sign + 9(t^2-1)^2 vs 12, W = D = 2max, W = 0 mod 8, (star) 0 violations, pos <= 2, w2 gap >= 4). All 148 failures have W = 0 mod 8 (K2623 supported at k=3); W = 0 mod 16 holds only on the 2x2 side (t > mid, 47/47), the 2x3 side has W mod 16 in {0, 8} (8 units = 8 mod 16), so Corollary F1's mod-16 strengthening does NOT extend to k=3
- SUPPORT (finite, 2549 units): (star) 0 violations (W/2 never a rung height) and (P3) pos = #{heights < W/2} <= 2 always in k=3, supporting both conjectures beyond the universally proved k <= 2 range; w2 gap >= 4 (min 9662), modified conjecture holds
- PQ FAMILY (preliminary, 210 pairs p<q <= 200): m = p*q gives n = 18, rungs 5, failures 27/210 (all W = 0 mod 8), (star) 0, pos <= 2; a distinct family from p^3 (n=14) and p^2 (n=10); parameterization not yet derived at 0930z claim time; DERIVED AND VERIFIED in K2662 (TPQ1/TPQ2 proved, C(PQ) verified conjecture, failure-region boundary curves E1/E2/E3/corner identified)
relations:
- type: depends_on
  target: K2643
  note: 記号（W/D/gap/failure・rung・(★)・(P3)・R0）と m = p^k u 素数べき族の枠組みを引用。T3a は S10a（k=2 rung パラメータ化）の k=3 版
- type: related
  target: K2644
  note: 定理 F（k=2 failure ⟺ t > 2+√5・非有界）と対照的な予想 C3（k=3 は √2 を含む有界区間 (α, β)）。C3 の機械証明は failchar.py と同一方式（セル完全列挙・(α, β) 上の C(14,5) 支配 + D = 2max）で 0110z に完結（K2646）
- type: depends_on
  target: K2623
  note: failure ⟹ W ≡ 0 mod 8 の必要条件は k=3 の 148 failure すべてで支持。mod 16 強化（系 F1）は k=3 には拡張しない（2x₃ 側に W ≡ 8 mod 16 の実例）
- type: related
  target: K2646
  note: 予想 C3 は 0110z に全称機械証明され定理化（K2646・kit c3-proof-0110z・k=3 の W/D 完全地図 14 区分つき）
- type: related
  target: K2662
  note: PQ 族の予備観察は 0930z に昇格（TPQ1/TPQ2 証明・C(PQ) 検証済み予想・failure 領域境界曲線 E1/E2/E3/コーナーの特定・帯 tip と rung 0 を含まない killer アーキタイプ）
artifacts:
- path: research/experiments/k3-prelim-0010z-20261219/proof.md
  role: proof
  note: T3a の手証明（Z[i] 一意分解+偶奇）と C3 の導出（境界多項式・検証表・エピステミック状態表）
- path: research/experiments/k3-prelim-0010z-20261219/scripts/k3scan.py
  role: enumeration
  note: 主走査（P3 族 p ≤ 2×10⁴ 1125 ユニット + PQ 族 210 対・C(n,5) 総当たり W/D・T3a assert 検証・決定的 21 秒）
- path: research/experiments/k3-prelim-0010z-20261219/scripts/k3analyze.py
  role: verification
  note: 予想の整数判定検証（failure 判定式 1125/1125・区間判定 66/66・勝者マップ）
- path: research/experiments/k3-prelim-0010z-20261219/scripts/k3out.py
  role: verification
  note: アウトオブサンプル検証（p ∈ (2×10⁴, 5×10⁴]・1424 ユニット・全 8 検査 0 違反）
- path: research/experiments/k3-prelim-0010z-20261219/scripts/k3bounds.py
  role: proof
  note: 境界多項式の Sturm 厳密検証（α の 5 次式は (1,1.5) に唯一根・有理根なし・β/mid/gamma の根の位置）
- path: research/experiments/k3-prelim-0010z-20261219/scripts/poly.py
  role: proof
  note: 分数係数多項式機械（failchar kit からの無変更コピー）
- path: research/experiments/k3-prelim-0010z-20261219/outputs/k3scan.log
  role: data
  note: 主走査ログ（n/rungs/pos/failure/(★) 集計・u=3 ホモジェニティ確認）
- path: research/experiments/k3-prelim-0010z-20261219/outputs/k3analyze.log
  role: data
  note: 判定式検証ログ（1125/1125・勝者マップ・α/β/mid の数値）
- path: research/experiments/k3-prelim-0010z-20261219/outputs/k3out.log
  role: data
  note: アウトオブサンプルログ（1424 ユニット・違反 0・K3OUT OK）
- path: research/experiments/k3-prelim-0010z-20261219/outputs/k3bounds.log
  role: data
  note: 境界検証ログ（K3BOUNDS OK）
- path: research/log/2026-12-19-k3-prelim-0010z.md
  role: log
  note: セッション記録（定理 F 出版・k=3 予備調査・次回レジューム）
---

## 命題

**定理 T3a（全称）**: m = p³u（p = A²+B² 素数 ≡ 1 mod 4、A > B ≥ 1、
gcd(A,B) = 1、A,B 偶奇逆、u は 3 mod 4 素数のみからなる奇数）のとき
|B| = 14 で、rung はちょうど 4 本 {0, x₁, x₂, x₃}（各列 2 点）:

- x₁ = 2ABp²u（高さ H₁ = (A²−B²)p²u）
- x₂ = 4AB(A²−B²)pu（H₂ = |A⁴−6A²B²+B⁴|pu）
- x₃ = |2AB(10A²B²−3A⁴−3B⁴)|u（H₃ = |(A²−B²)(A⁴−14A²B²+B⁴)|u）
- x = 0（H₀ = p³u）

**定理 C3（0110z 全称機械証明・K2646・元は予想として 2549 ユニット厳密検証）**: k=3 クラスの failure ⟺
2max(x₂,x₃) ≤ min(H₀+H₁, x₁+x₃) ⟺ t = A/B ∈ (α, β)。
α = t⁵+6t⁴+2t³−20t²+t+6 の (1, 1.5) の唯一根（1.342923…）、
β = √(1+2√3/3)（1.467890…）、勝者交代 x₂ = x₃ は t = √(1+2√5/5)
（1.376382…）。failure のとき W = D = 2max(x₂,x₃)
（勝者 {−x_a, −x_b, 0, x_b, x_a}）。

**系（有限）**: p ≤ 5×10⁴ の 2549 ユニット・148 failure で
判定式（整数）・区間（厳密）・W = D = 2max・W ≡ 0 mod 8・
(★) 0 違反・pos ≤ 2・w2 gap ≥ 4 がすべて 0 違反。
W ≡ 0 mod 16 は 2x₂ 側のみ（47/47）で、2x₃ 側は W mod 16 ∈ {0, 8}
（系 F1 の mod 16 強化は k=3 に拡張しない）。

## 対象範囲

T3a はすべての k=3 クラス（m = p³u・p・u 上限なし）について全称。
C3 も全称機械証明済み（0110z・K2646）。境界多項式の根構造
（α の唯一性・有理根の不在など）は Sturm により全称確定。
PQ 族の観察は 210 対の有限計算。

## 現在の根拠

- T3a: 手証明（Z[i] 一意分解による p⁶ 表現の完全分類 + c 奇/d ≡ 0 mod 4
  の偶奇論証 + u の 3 mod 4 素数による座標割り切り）+ 機械検証
  （k3scan.py 1125 単位・k3out.py 1424 単位・列/高さ/点数 0 不一致・
  u=3 スケーリング直接確認 3 例）。
- C3: k3scan.py の総当たり W/D（閉形式不使用）から failure 集合を抽出し、
  (1) 整数判定 2max ≤ min との一致（2549/2549）、
  (2) 境界の t 多項式（H₀+H₁ = 2x₃ → 5 次式、x₁+x₃ = 2x₂ → 3t⁴−6t²−1、
  x₂ = x₃ → 5t⁴−10t²+1）からの区間判定との一致（148/148・区間外 0）。
  アウトオブサンプル 1424 単位は予想定式化後に独立生成。
- 境界の根構造: k3bounds.py（poly.py の Sturm 機械）で
  5 次式の (1, 1.5) 唯一根・squarefree・有理根 0 を厳密検証。

## 限界

- C3 は 0110z に全称機械証明された（K2646・セル完全列挙・原子 463 本・
  14 区分・違反 0・8.3 秒・決定的）。Lean 形式化は未実施。
- k=3 の W の完全閉形式は K2646 で確定（14 区分の区分多項式・13 無理境界）。
  勝者マップ（x₁+x₃ 386 / H₀+H₁ 206 / H₀+H₂ 178 / H₀+H₃ 136 / x₂+x₃ 95 /
  2max 66 / その他 58・1125 単位）はその有限観察版。
- (★)・(P3) の k=3 支持は有限（2549 単位）。全称証明は k ≤ 2 のみ
  （S10f・S10g）。
- T3a の機械検証は有限範囲だが、手証明が全称をカバー。
  Lean 形式化は未実施。
- PQ 族のパラメータ化は 0930z に導出・検証済み（K2662・TPQ1/TPQ2 は証明、C(PQ) は 10731+560+14280 点検証の予想、境界曲線特定）。
- 開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
  verdicts 不消費・11×11 空盤 UNKNOWN 不変。
