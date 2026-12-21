---
id: K2644
title: "定理 F（k=2 failure の完全特徴付け: failure ⟺ A²−4AB−B² > 0 ⟺ A/B > 2+√5・W = D = 2x₂ = 8AB(A²−B²)u・全称機械証明）+ 系 F1（failure ⟹ W ≡ 0 mod 16・非 w2）+ 系 F2（k ≤ 2 の failure 完全決定）+ 系 F3（閾値直下 gap = 2u(A²−B²)|A²−4AB−B²|・負 Pell 構造）+ エラッタ（k2scan-1e7 走査は A ≤ 2236 で打ち切り・完全列挙は 332,180 ユニット/98,079 failure）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- THEOREM F (universal, machine proof, 2330z): for EVERY k=2 class (m = p^2*u, p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd(A,B)=1, opposite parity, u a 3-mod-4-smooth odd number), the class FAILS (D = W) if and only if A^2 - 4AB - B^2 > 0, i.e. t = A/B > 2+sqrt(5), and then W = D = 2*x2 = 8AB(A^2-B^2)u. Proof: Part 1 (t > 2+sqrt5 => failure) by an elementary factorization chain (M-h2 = 8t^2, M-h1 = 2t^2+2, M-x2 = (t^2-2t-1)^2, 2x2-M-h2 = -2(t^2-1)(t^2-4t-1), etc., all coefficient identities machine-checked) plus exact Sturm root isolation on (2+sqrt5, inf) and exact Q(sqrt5) evaluation at the threshold, concluding W = C4 = 2x2 and D = delta1 = 2x2 (lemma L2: delta2 - delta1 >= 2h2 > 0); Part 2 (1 < t < 2+sqrt5 => gap > 0) by complete cell decomposition per h2-sign region (Rminus 1<t<1+sqrt2, Rplus 1+sqrt2<t<2+sqrt5) w.r.t. 269 atom polynomials (325 pairwise element differences for selection constancy + 96 gap atoms (delta-variant) - (candidate element) for gap positivity), exact Sturm root isolation, zone refinement to pairwise disjoint (same-root zones merged by gcd root-identity), rational-root cuts, and a tiling coverage audit; gap = D - W > 0 verified exactly at every cell midpoint (Rminus 33 cells, Rplus 16 cells) and every rational breakpoint (t=2, t=3). Primality of p plays no role in the decision
- COROLLARY F1 (universal): failure implies W = 8AB(A^2-B^2)u with AB even, hence W = 0 mod 16 (strengthening K2623's W = 0 mod 8 for the k=2 family); every k=2 failure class is non-w2
- COROLLARY F2 (universal): combined with S6 (k=1 classes never fail, gap >= 6), the failure status of ALL k<=2 classes is closed-form decidable
- COROLLARY F3 (universal): on the top Rplus cells (W = M+h2 winner C3, D = delta1 = 2x2, t >~ 3.43), gap = 2u(A^2-B^2)*|A^2-4AB-B^2| via 2x2-M-h2 = -2(t^2-1)(t^2-4t-1); the minimal near-threshold gaps are governed by the negative Pell equation (A-2B)^2 - 5B^2 = -1, smallest solution (A,B) = (4,1), p = 17, gap = 30u
- COROLLARY F4 (finite, decisive): among the 332,180 units with p <= 1e7, 98,079 (29.5%) are failures (failcount.py); failures occur exactly at unbalanced Gaussian representations B/A < 1/(2+sqrt5) ~ 0.236
- ERRATUM (confirmed, 2330z): the published k2scan-1e7 sweep (217,866 primes, 52,284 failure families, 29,272 w2 units) was TRUNCATED at A = 2236 by the outer loop bound `while 2*A*A - 1 < Pmax + 2*A`, so it covered only (A,B) with A <= 2236, not all p <= 1e7. failcount2.py reproduces the published numbers exactly under the published loop bound; the complete p <= 1e7 enumeration (failcount.py) gives 332,180 units and 98,079 failures. The 52,284 families each remain valid infinite failure families (gap1 = 0 + R0, independent of D2) and the list is complete for p <= 2236^2 = 4,999,696 (failures have t > 2+sqrt5, so A > 2236 forces p > 5e6). S10e's count claim and S10d-2's sweep-range wording are corrected; S10d-2's conclusion is unaffected because S10f (universal) supersedes it
- VERIFICATION: three independent legs, all deterministic byte-identical: failchar.py (Sturm machine proof, ALL CHECKS PASSED, 1.1s); failcount.py (complete p<=1e7 sweep, gap1==0 <=> A^2-4AB-B^2>0 with 0 mismatches on all 332,180 units, W=D=2x2 on all 98,079 failures, 15s); brutefail.py (fully independent brute-force leg: m <= 3e5, all 2902 classes, 10-point sets rebuilt from S10a and verified by full circle enumeration (m <= 1e5), W/D computed by brute force over all C(10,5)=252 subsets in both coordinate systems, failure agreement 78/78 with 0 mismatches, W=0 mod 16, W=D=2x2, and closed-form S10b/D2 cross-checks 0 mismatches, 46s)
relations:
- type: depends_on
  target: K2643
  note: 定理 S10b（W 閉形式）・D2（D 閉形式）・S10a（rung パラメータ化）を前提として failure ⟺ min(δ1,δ2)=W を t の半代数条件に還元。S10e の 52,284 族の特徴付け（K2643 resume ⑤）を完了し、S10e/S10d-2 の走査範囲記載をエラッタ訂正
- type: depends_on
  target: K2634
  note: R0（任意の 5 点 S で span_rot(S) ≥ span(S) ⟹ D ≥ W）を failure 確定と非 failure 確定の両方向で使用
- type: depends_on
  target: K2623
  note: failure ⟹ W ≡ 0 mod 8 の必要条件の k=2 部分を系 F1 で mod 16 に強化・構造的説明
artifacts:
- path: research/experiments/k2-failure-characterization-2330z-20261218/proof.md
  role: proof
  note: 定理 F の主張・証明構造（Part 1 恒等式連鎖 + Part 2 セル完全列挙）・系 F1〜F4・エラッタ詳細・エピステミック状態表
- path: research/experiments/k2-failure-characterization-2330z-20261218/scripts/failchar.py
  role: proof
  note: 定理 F 検証本体（269 原子・Sturm 根分離・ゾーン精密化・セル完全列挙・タイル被覆監査・決定的 1.1 秒）
- path: research/experiments/k2-failure-characterization-2330z-20261218/scripts/failcount.py
  role: verification
  note: p ≤ 10⁷ 完全列挙（332,180 ユニット・gap₁=0 ⟺ A²−4AB−B²>0 完全一致・98,079 failure・W=D=2x₂ 全数確認）
- path: research/experiments/k2-failure-characterization-2330z-20261218/scripts/failcount2.py
  role: verification
  note: k2scan ループ複製（217,866/52,284・max A = 2236 再現・エラッタ診断）
- path: research/experiments/k2-failure-characterization-2330z-20261218/scripts/brutefail.py
  role: verification
  note: 完全独立ブルートレッグ（m ≤ 3×10⁵・2902 クラス・252 総当たり W/D・円周全列挙点検証・78/78 一致）
- path: research/experiments/k2-failure-characterization-2330z-20261218/scripts/poly.py
  role: proof
  note: 分数係数多項式機械（rung-census kit から無変更コピー）
- path: research/experiments/k2-failure-characterization-2330z-20261218/outputs/failchar.log
  role: data
  note: failchar.py 実行ログ（ALL CHECKS PASSED・セル表・カバレッジ監査）
- path: research/experiments/k2-failure-characterization-2330z-20261218/outputs/failcount.log
  role: data
  note: 完全列挙ログ（FAILCOUNT OK・初頭 20 例）
- path: research/experiments/k2-failure-characterization-2330z-20261218/outputs/failcount2.log
  role: data
  note: k2scan 複製ログ（エラッタ診断）
- path: research/experiments/k2-failure-characterization-2330z-20261218/outputs/brutefail.log
  role: data
  note: ブルートレッグログ（BRUTEFAIL OK・failure 例）
- path: research/log/2026-12-18-1e7-census-k1k2-closedform-2100z.md
  role: log
  note: セッション記録（2330z 追記・定理 F・エラッタ・次回レジューム）
---

## 命題

**定理 F（全称）**: すべての k=2 クラス（m = p²u、p = A²+B² 素数
≡ 1 mod 4、A > B ≥ 1、gcd(A,B) = 1、A,B 偶奇逆、u は 3-mod-4-smooth
奇数）において、そのクラスが failure（D = W）であることと
**A² − 4AB − B² > 0**（すなわち t = A/B > 2+√5・t²−4t−1 の根）
であることは同値。このとき W = D = 2x₂ = 8AB(A²−B²)u。

系:
- **F1**: failure ⟹ W ≡ 0 mod 16（AB 偶）。k=2 の failure はすべて非 w2。
- **F2**: S6（k=1 は決して failure にならない）と合わせ、k ≤ 2 の
  failure はすべて閉形式で完全決定可能。
- **F3**: 閾値直下のセル（W = M+h₂ 勝者・D = δ₁ = 2x₂・t ≳ 3.43）で
  gap = 2u(A²−B²)|A²−4AB−B²|。最小近傍例は負 Pell 方程式
  (A−2B)²−5B² = −1 の解 (A,B) = (4,1)（p = 17・gap = 30u）。
- **F4**（有限）: p ≤ 10⁷ の 332,180 ユニット中 98,079（29.5%）が failure。

**エラッタ（確定）**: 公表の k2scan-1e7 走査（217,866 素数・52,284
failure 族・29,272 w2 ユニット）は外側ループ上限で A ≤ 2236 に
打ち切られており、p ≤ 10⁷ の完全列挙ではなかった。完全列挙は
332,180 ユニット・98,079 failure。52,284 族の各々は正当な無限
failure 族のまま（p ≤ 4,999,696 で完全なリスト）。

## 対象範囲

k=2 クラス（m = p²u）のすべて（p・u 上限なし）。k=1 は S6 で
既に完全決定済み（failure なし）。k ≥ 3 は対象外。

## 現在の根拠

- **機械証明（failchar.py・poly.py）**: Part 1 は t > 2+√5 での
  初等因数分解連鎖（恒等式全部機械検証）+ Sturm 根不存在 + 閾値の
  Q(√5) 厳密評価で W = D = 2x₂ を確定。Part 2 は (1, 2+√5) を
  h₂ 符号で 2 領域に分け、269 原子多項式（選択定数性 325 ペア差 +
  gap 正値性 96 原子）の厳密 Sturm 根分離・ゾーン精密化（互いに疎・
  gcd 根同一性マージ）・有理根カット・セル完全列挙（R⁻ 33 + R⁺ 16
  セル・有理根 t = 2・3）で全セル gap > 0、タイル被覆カバレッジ監査
  で被覆を機械検証。決定的・2 回実行 byte-identical・1.1 秒。
- **有限交差検証（failcount.py）**: p ≤ 10⁷ 完全列挙 332,180
  ユニットで gap₁ = 0 ⟺ A²−4AB−B² > 0 が 0 不一致、98,079 failure
  すべてで W = D = 2x₂。
- **独立ブルート（brutefail.py）**: m ≤ 3×10⁵ 全 2902 クラスで
  点集合から C(10,5) = 252 総当たりで W/D を直接計算（閉形式不使用）。
  failure 78/78 一致・W ≡ 0 mod 16・W = D = 2x₂・S10b/D2 閉形式との
  照合も 0 不一致。円周全列挙（m ≤ 10⁵）で S10a 点集合自体を検証。
- **エラッタ診断（failcount2.py）**: k2scan のループ構造複製が
  217,866/52,284・max A = 2236 を正確に再現。

## 限界

- 機械証明であり Lean 等での形式化は未実施。セル被覆の健全性は
  failchar.py の明示的検証条件として実行時に全部件チェックされる。
- W・D の閉形式（S10b・D2・K2643）に依存するため、その適用範囲
  （k=2 クラス）に限定される。ただし t に関する判定式自体は
  p の素性を使わない。
- 系 F4 の密度は p ≤ 10⁷ の有限値。
- エラッタは S10e（52,284 の計数）と S10d-2（走査範囲の記載）に
  対するもの。52,284 族の各々の正当性（gap₁ = 0 + R0）は不変。
