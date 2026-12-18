---
id: K2617
title: "サイズ20族（m = p²）の完全 failure 条件 — X が failure ⟺ p ≥ 4a ⟺ b² ≥ 15a² ⟺ t = b/a ≥ √15（(a,b) は p² のピタゴラス対・a = min leg）・W(X) = min(2B, max(T,B), T+S) の全実数 t > 1 での完全決定（達成者 F/St1/St3 + 15,504 部分集合の厳密機械認証・弦値分析 μ=2A⟺t=2・μ=2S⟺φ・μ=2T 決してない・μ=2B⟺t≥√15・B弦窓5点）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- first-appearance
aliases:
- size-20 family complete failure criterion (universal, hand proof + exact machine certification; solves the OPEN problem of K2616): for m = p^2 with p = 1 mod 4 prime and (a,b) the Pythagorean pair of p (a = min(|u^2-v^2|,2uv), b = max, a^2+b^2 = p^2, p = u^2+v^2), the size-20 class X = units x {(m,0),(A,T),(T,A),(B,S),(S,B)} (A = pa, T = pb, B = 2ab, S = b^2-a^2) fails (W = D) IF AND ONLY IF p >= 4a, equivalently b^2 >= 15a^2, equivalently the leg ratio t = b/a >= sqrt(15)
- W-formula (universal, all real t > 1): W(X) = mu(t) = min(2B, max(T,B), T+S). Upper bound by three achiever 5-subsets F = {(0,m),(+-A,T),(+-B,S)} (span 2B), St1 = {(0,m),(A,T),(T,A),(B,S),(S,B)} (span max(T,B)), St3 = {(-S,B),(S,B),(0,m),(T,A),(A,T)} (span T+S); lower bound (completeness) certified exactly for all 15,504 5-subsets and all real t > 1 by Sturm root isolation + exact rational sign evaluation on regime pieces R1 = (1,sqrt3) (per-subset constant C = B or C = T+S; global disjunct, NEITHER = 0: both 15,468 / B-only 28 / T+S-only 8), R2 = (sqrt3,1+sqrt2) and R3a = (1+sqrt2,sqrt15) (C = T), R3b = (sqrt15,inf) (C = 2B), plus special points sqrt3 / 1+sqrt2 / sqrt15 by exact algebraic evaluation; 0 failures
- chord-value analysis (hand proof): witness chords have lengths in {2m,2A,2T,2S,2B} (at rational t the six base values are pairwise distinct); mu < m excludes 2m; mu = 2T never (mu <= max(T,B) < 2T); mu = 2A iff t = 2; mu = 2S iff t = phi (golden ratio); mu = 2B iff t >= sqrt15 (T >= 2B iff s >= 4; T+S >= 2B via g(t) = t^2+ts-4t-1 >= g(sqrt15) = 14 > 0, g' > 0). Pythagorean t is rational: t = 2 forces p^2 = 5a^2 (impossible), phi is irrational, so failure forces t >= sqrt15; conversely at t >= sqrt15 the B-chord (±B,S) has >= 5 points in its closed L1 window ((±B,S),(0,m),(±A,T); A+(T-S) <= B via h(t) = t^2+2t-1-s(1+t) > 0 on [sqrt15,inf)), so K2615's witness-window theorem gives failure in both directions
- K2616's "not a simple ratio band" examples all resolved: the threshold is on the leg ratio b/a of the p^2-triple (double angle), not on u/v; the min in a = min(|u^2-v^2|,2uv) folds the condition into a broken line in the (u,v) plane
relations:
- type: depends_on
  target: K2572
  note: failure の定義（ncut5 = ndiagMin+1 ⟺ W = D）と W・D の定義は同項に依存
- type: depends_on
  target: K2615
  note: witness-window 定理（同項・既証明）で failure ⟺ witness 弦存在に帰着。⟸ は B弦窓5点構成、⟹ は弦長 ∈ {2m,2A,2T,2S,2B} と弦値分析
- type: extends
  target: K2616
  note: 同項が open と記録した「サイズ20族の完全 failure 条件」を解決（p ≥ 4a）。スケーリング観測の p² 側は本項で証明済み、rest·p² 側は観測のまま
- type: verifies
  target: K2616
  note: 出版 211 素数表（fail flag・W・D）を Python 独立 C(20,5) 総当たりで再計算し 0 不一致。63 failure の witness 窓構造（{(0,m),(±A,T),(±B,S)}・W = D = 2B）も厳密整数検査で確認
artifacts:
- path: research/experiments/fam20-criterion-1030z-20261218/proof.md
  role: proof
  note: 主定理の手証明（達成者・完全性認証の方法論と正当化・弦値分析・B弦窓点数・K2615 帰着・エピステミック状態）
- path: research/experiments/fam20-criterion-1030z-20261218/scripts/fam20_exact_cert.py
  role: verifier
  note: 完全性の厳密機械認証（Sturm 孤立 + 有理サンプル厳密符号判定・浮動小数点なし・15,504×4 ピース + 特殊点・不成立 0）
- path: research/experiments/fam20-criterion-1030z-20261218/scripts/fam20_independent.py
  role: verifier
  note: Python 独立実装（定義のみの W/D 総当たり・211 + 240 素数・B弦窓点数・弦値スクリーン）
- path: research/experiments/fam20-criterion-1030z-20261218/scripts/fam20_criterion_verify.js
  role: verifier
  note: 候補窓 W/D と総当たりの照合（211 + 695 素数）と p ≤ 10⁶ 拡張（39,175 素数・12,546 failure・基準 0 不一致）
- path: research/experiments/fam20-criterion-1030z-20261218/outputs/fam20-exact-cert.json
  role: data
  note: 厳密認証の結果（R1 選言 15,468/28/8/0・不成立 0）
- path: research/experiments/fam20-criterion-1030z-20261218/outputs/fam20-extend-1000000.json
  role: data
  note: p ≤ 10⁶ 拡張（12,546 failure・境界 t = 3.872853 < √15 < 3.873113）
scope: 主定理・W 式・弦値分析・B弦窓点数は全称（全 p ≡ 1 mod 4 素数・全実数 t > 1）。完全性の認証は有限の厳密符号判定による機械証明で、正しさは認証スクリプトに依存（スクリプト・出力を kit 収録・own-bug 3件は最終実行前に修正済み）。p ≤ 10⁶ 拡張・695/240 素数の総当たり・弦値スクリーンは有限機械支持。スケーリング観測の rest·p² 側は経験的のまま。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: universal_hand_proof_achievers_F_St1_St3_exact_machine_certification_15504_subsets_all_real_t_sturm_isolation_exact_rational_sign_checks_zero_failures_R1_global_disjunct_neither0_matches_numeric_screen_chord_value_analysis_hand_proof_mu_equals_2A_iff_t2_2S_iff_phi_2T_never_2B_iff_t_sqrt15_float_screen_agrees_Bchord_window_5_points_hand_proof_h_monotonicity_exact_integer_check_63_failures_python_independent_bruteforce_211_primes_W_D_fail_mu_zero_mismatch_published_table_240_extension_samples_zero_mismatch_js_695_bruteforce_zero_mismatch_p_le_1e6_39175_primes_12546_failures_criterion_zero_mismatch_sharp_boundary_t_3_872853_lt_sqrt15_lt_3_873113
---

# サイズ20族 (m = p²) の完全 failure 条件

## 定理

p ≡ 1 (mod 4) 素数、p = u² + v²、(a, b) = p² のピタゴラス対
(a = min(|u²−v²|, 2uv) < b = max)、m = p²、
X = units × {(m,0), (A,T), (T,A), (B,S), (S,B)} (A = pa, T = pb, B = 2ab,
S = b²−a²) とする。このとき

**X が failure（W = D）⟺ p ≥ 4a ⟺ b² ≥ 15a² ⟺ t = b/a ≥ √15。**

## 証明の骨組み (proof.md 参照)

1. **W(X) = μ(t) = min(2B, max(T,B), T+S)** (全実数 t > 1):
   上界は達成者 F/St1/St3 (span = 2B / max(T,B) / T+S・手証明)、
   下界 (完全性) は 15,504 部分集合 × レジームピースの厳密機械認証
   (Sturm 根孤立 + 有理サンプルの厳密符号判定・R1 は部分集合ごとの
   定数 C = B / T+S 選言で3次無理交点 t₁ を回避・特殊点は代数的厳密評価)。
2. **弦値分析**: μ = 2A ⟺ t = 2、μ = 2S ⟺ φ、μ = 2T は決してない、
   μ = 2B ⟺ t ≥ √15 (いずれも手証明)。
3. **帰着 (K2615)**: failure ⟺ witness 弦 (長さ = W) が存在。
   有理 t で弦長は {2m, 2A, 2T, 2S, 2B} で、μ < m より 2m は不可。
   ⟹: t ∈ {2, φ} ∪ [√15,∞) で、t = 2 (p² = 5a² 不可能) と φ (無理) が
   排除され t ≥ √15。⟸: t ≥ √15 で B弦 (±B,S) の閉 L1 窓に
   (±B,S), (0,m), (±A,T) の5点が入る (h(t) = t²+2t−1−s(1+t) > 0 の
   単調性) ので witness 弦が存在。

## K2616 の open 問題の解決

- 「failure は (u,v) の単純な比の帯ではない」難例
  ((5,4) fail / (3,2) not / (10,1) fail / (6,1) not / (17,2) fail /
  (7,2) not / (41,4) fail / (25,4) not) はすべて脚比 t = b/a の
  単一閾値 √15 で説明される (t = 4.44/2.4/4.95/2.92/4.19/1.61/5.08/3.045)。
  a = min(|u²−v²|, 2uv) の min の入れ替わりで (u,v) 平面では条件が
  折れ線になるのが「帯に見えない」原因。
- 63 出版 failure の witness 窓 {(0,m),(±A,T),(±B,S)} (W = D = 2B) は
  本定理の構成そのもの (上軸点を常に含む ⟹ ε=1 予想のサイズ20側は
  定理化で裏付け)。

## 検証 (有限機械支持)

- 厳密認証: 15,504 × 4 ピース + 3 特殊点、不成立 0
  (fam20_exact_cert.py・fam20-exact-cert.json・決定性あり)。
- Python 独立総当たり: 出版 211 素数の W・D・fail・μ が出版値と 0 不一致、
  基準 0 不一致。p ≤ 10⁶ から無作為 240 素数 (120 fail + 120 非) 0 不一致。
- JS: 695 素数の総当たり照合 0 ミスマッチ。p ≤ 10⁶ (39,175 素数):
  12,546 failure、基準 0 不一致。境界は鋭い
  (t = 3.872853 < √15 = 3.8729833 < 3.873113)。
- B弦窓点数: 63 failure すべてで厳密整数検査 0 違反。
- own-bug 3 件 (認証器の代数的境界スキップ漏れ・Expr 係数誤配置・
  y 座標 span 選択) は最終実行前に発見・修正。最終出力のみ出版。

## エピステミック状態

主定理は全称。完全性の機械認証は有限の厳密判定による証明で
スクリプト依存 (kit 収録)。スケーリング観測 (m = rest·p² ⟺ p²) の
rest 側は観測のまま。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
