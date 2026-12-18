---
id: K2624
title: "square-M 点集合レベル T1' 定理（全称・初等・手証明）: M ≠ 2a² なら D(X_M) < 2W(X_M)・例外族 M = 2a² では D = 2W ⟺ failure(X_{a²})（sharp・M=50 で実在）・系1: 偶数 failure(X_N) ⟺ N = 4a² ∧ failure(X_{a²})（even 側の点集合レベル完全決着）・系2: X_{2m²} は全 m で非 failure（K2616 r-交代の無条件化）・ギャップ双対性 gap(T'(Y)) = W(Y) − gap(Y)・コセットパリティギャップの有限実証（404 構成すべて boxCount = 5）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- point-set-level
- number-theory
- symmetry
- eps1
aliases:
- point-set level T1' theorem (universal, elementary, hand proof): for X_M = {(x,y) in Z^2: x^2+y^2=M} with |X_M| >= 5, if M is not twice a square then D(X_M) < 2W(X_M); the only possible locus of D = 2W is the exception family M = 2a^2, where D(X_M) = 2W(X_M) iff failure(X_{a^2}) (sharp: M = 50 has D = 16 = 2W with X_25 failing; M = 338 = 2*13^2 has D = 24 < 2W = 48 with X_169 not failing)
- proof skeleton: Lemma B (D <= 2W for any point set, ndiag(Q) <= range_x + range_y); case split on a W-achiever's bounding box: case A (ranges unequal) gives ndiag <= 2W-1; case B1 (square box, neither corner pair fully occupied) gives ndiag <= 2W-1 by integrality; case B2 (main corner pair occupied): corner circle equations force y_max = -x_min, y_min = -x_max, M = x_min^2 + x_max^2 (Pythagorean) and the box is the reflected square [x1,x2]x[-x2,-x1], iota(a,b) = (-b,-a) is a fixed-point-free involution on A = box cap X_M exactly when M != 2a^2, so |A| is even >= 6; core lemma (no circle point in the box has x+y = 1-W): with u = 1-W, v = x-y, s = x1+x2, box constraints pin v in {s-1, s, s+1} and v^2 - s^2 = 2W-1 kills all three (v = s gives 2W-1 = 0; v = s+-1 gives non-integer x by parity); excluding one main corner, range(x+y) <= 2W-2 and range(x-y) <= 2W-2 (anti corners would need 2x^2 = M), so ndiag(Q) <= 2W-2; case B3 (anti pair occupied) closes by the swap involution sigma with the reflected core lemma
- corollary 1 (even side fully settled at point-set level): failure(X_N) with N even iff N = 4a^2 and failure(X_{a^2}); combined with K2616's r-alternation and K2622, the complete point-set failure set is {4^k * b^2: b odd, failure(X_{b^2})}, base criterion open
- corollary 2 (original goal): X_{2m^2} never fails for any m, unconditionally; K2616's T-algebra gave this only when X_{m^2} fails; the non-failing-base case (e.g. X_625 non-failing, X_1250 = 2*625) was open and is now closed (D - 2W = -12 at M = 1250)
- gap duality identity (any point set Y, trivial from T'^2 = 2*id): gap(T'(Y)) = 2W(Y) - D(Y) = W(Y) - gap(Y), and failure(T'(Y)) iff D(Y) = 2W(Y); connects type-a cosets of 2m^2 to the K2623 gap program
- finite observations (not universal): case B2/B3 W-achievers occur ONLY in the exception family within M <= 50000 (73 instances, 0 off-exception); at coset level (type-a cosets T'(A), T'(B) of 2m^2, m odd <= 5000, 3228 cosets) all 404 case-3 configurations have boxCount exactly 5 - the iota/sigma fixed point (m,-m) / (m,m) lies in the box and breaks the parity argument in every observed instance (the coset parity gap is the norm, not an anomaly); all 3228 cosets have gap = D - W > 0 (min 2, no zero or negative; mod 8 histogram {0:470, 2:1246, 4:286, 6:1226}), i.e. D(B) < 2W(B) for all source parity cosets (coset-level T1' analogue, finite support)
- verification (finite machine support, all zero mismatch): JS verifier (A1) M <= 50000 all sets, (A2) exception family equivalence + T-identities, (A3) W(X_2M) = D(X_M), D(X_2M) = 2W(X_M), (A4) even failure implies N = 4a^2 with failing base, (A5) full failure census 41 records all squares matching the K2616 published q0=1 census EXACTLY (41 records, W/D/size all equal), (A6) 4^k orbit structure with 20 odd failing bases, (S) case-3 structural checks, (C) coset census with gap recording, (X1)(X2) brute-vs-window cross checks, (X3) K2615 witness criterion on all failures, (X4) anchors; Python independent implementation (candidate-span enumeration + two-pointer sweep, different algorithm) M <= 3000 agrees on all checks including the full failure census; determinism byte-identical (2 runs)
relations:
- type: depends_on
  target: K2572
  note: W・D・failure の点集合レベル定義は同項に依存（D(X) := W(T'(X))・failure ⟺ W = D）
- type: extends
  target: K2616
  note: K2616 の T-代数（r-交代）は「m² fail ⟹ 2m² 非 fail」の条件付き結果だった。本項の T1' が D < 2W（M ≠ 2a²）を全称証明し、2m² 非 failure を無条件化・M = 2·非平方 の D < 2W も新規決着・D = 2W の成立場所を例外族 2a² のみと完全決定
- type: related
  target: K2623
  note: コセットパリティギャップの実証データ（type-a coset の case-3 box がすべて 5 点）と gap 双対性 gap(T'(Y)) = W(Y) − gap(Y) は K2623 の gap ≥ 8 プログラム（T(B) に軸平行鏡映がなく K2615 型弦議論が移らない）に直接接続。T'(B) = 2m² の type-a coset そのものであり、コセット非 failure ⟺ D(B) ≠ 2W(B)
- type: related
  target: K2622
  note: 系 1 と K2622（平方M 側 ε=1）・K2616（r-交代）を合わせると点集合レベルの failure 全体が {4^k·b²: b 奇, failure(X_{b²})} に完全帰着。残る open は奇平方基底の failure 判定（size-12 族は K2616、size-20 は open）と square-M 予想（非平方 M のクラスレベル）
artifacts:
- path: research/experiments/squarem-even-fullset-1506z-20261218/README.md
  role: report
  note: 定理の要旨・既存成果に対する新規性の位置づけ・有限観察・検証表・own-bug 開示・制限
- path: research/experiments/squarem-even-fullset-1506z-20261218/proof.md
  role: proof
  note: T1'・系1・系2・ギャップ双対性の hand proof 全文（補題 B・場合分け A/B1/B2/B3・核心補題・パリティ論法）
- path: research/experiments/squarem-even-fullset-1506z-20261218/scripts/squarem_even_fullset.js
  role: verifier
  note: メイン検証器（A1-A6, S, C, X1-X4・コセット gap 記録込み）
- path: research/experiments/squarem-even-fullset-1506z-20261218/scripts/xcheck.py
  role: verifier
  note: Python 独立実装（候補差列挙+スイープ・brute 第三意見・センサス完全一致）
- path: research/experiments/squarem-even-fullset-1506z-20261218/outputs/main-report.json
  role: data
  note: 全集計（ok: true・違反 0・caseStats・coset gapStats）
- path: research/experiments/squarem-even-fullset-1506z-20261218/outputs/failures-fullset.csv
  role: data
  note: failure 全 41 記録（K2616 センサスと完全一致）
- path: research/experiments/squarem-even-fullset-1506z-20261218/outputs/coset-gaps.csv
  role: data
  note: type-a coset 3,228 件の W・D・gap 全記録
- path: research/experiments/squarem-even-fullset-1506z-20261218/outputs/coset-typea-report.json
  role: data
  note: コセット検査全文（gapConfigs 404 構成・boxCountHistogram）
scope: 定理 T1'・系1・系2・ギャップ双対性は全称・初等・手証明（proof.md）。機械検証（M ≤ 50000・コセット m ≤ 5000・Python M ≤ 3000・決定性）は有限支持で全称性の根拠ではない。コセットレベルの T1' 類似（D(B) < 2W(B)）は open（ι/σ 固定点がパリティ論法を破る・有限支持のみ）。square-M 予想・奇平方基底の failure 判定は open。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: point_set_level_T1_universal_elementary_hand_proof_M_not_twice_square_D_lt_2W_exception_family_2a2_D_eq_2W_iff_base_failure_sharp_M50_16_eq_2W_X25_fails_M338_D_24_lt_48_X169_not_failing_lemmaB_D_le_2W_any_point_set_case_split_W_achiever_box_caseA_2W_minus_1_caseB1_integrality_caseB2_corner_equations_force_reflected_square_ymin_eq_minus_xmax_pythagorean_M_eq_x1_sq_plus_x2_sq_iota_fixed_point_free_iff_M_not_2a2_parity_even_box_count_ge_6_core_lemma_no_circle_point_in_box_with_x_plus_y_eq_1_minus_W_v_in_s_minus_1_s_s_plus_1_all_die_2W_minus_1_eq_0_or_noninteger_x_excluding_corner_ndiag_le_2W_minus_2_caseB3_swap_involution_reflected_core_lemma_corollary1_even_failure_iff_4a2_and_base_failure_corollary2_2m2_never_fails_unconditional_K2616_r_alternation_was_conditional_X625_nonfailing_X1250_open_now_closed_D_minus_2W_minus_12_gap_duality_gap_T_prime_eq_W_minus_gap_failure_T_prime_iff_D_eq_2W_finite_observations_case3_achievers_only_in_exception_family_73_of_73_coset_case3_boxCount_5_all_404_configs_parity_gap_is_norm_coset_gaps_all_positive_min_2_mod8_hist_470_1246_286_1226_census_41_failures_match_K2616_published_q0_1_census_exactly_orbit_structure_4k_odd_failing_base_20_bases_python_independent_sweep_algorithm_full_agreement_determinism_2_runs_own_bugs_anchor_hand_calc_2_fixed_case3_aggregate_exception_family_split_fixed
---

# square-M 点集合レベル T1' 定理・even 側の完全決着

## 何が証明されたか

**定理 T1'（点集合レベル・全称・初等）**. $|X_M|\ge 5$ のとき:
1. $M \ne 2a^2$ なら $D(X_M) < 2W(X_M)$。
2. 例外族 $M = 2a^2$: $D(X_M) = 2W(X_M) \Leftrightarrow \mathrm{failure}(X_{a^2})$。sharp（$M=50$ で $D = 16 = 2W$・$X_{25}$ は failure。$M=338=2\cdot13^2$ は $D = 24 < 2W = 48$・$X_{169}$ は非 failure）。

**系 1（even 側の完全決着）**. $N$ 偶数: $\mathrm{failure}(X_N) \Leftrightarrow N = 4a^2 \wedge \mathrm{failure}(X_{a^2})$。

**系 2（元目標・無条件化）**. $X_{2m^2}$ は全 $m$ で非 failure。
K2616 の r-交代は「$m^2$ fail ⟹ $2m^2$ 非 fail」のみを与え、$X_{m^2}$ が非 failure の場合
（例: $X_{625}$ 非 fail のときの $X_{1250}$）は open だった。T1' の対偶で閉じた。

**ギャップ双対性（任意の点集合・自明だが有用）**.
$\mathrm{gap}(T'(Y)) = W(Y) - \mathrm{gap}(Y)$、$\mathrm{failure}(T'(Y)) \Leftrightarrow D(Y) = 2W(Y)$。

## 証明の骨子

補題 B（$D\le 2W$・任意の点集合）の後、$W$-achiever の bounding box で場合分け。
box の main/anti 隅ペアが両方占有される難所（B2/B3）では、隅の円方程式から
$y_{\max} = -x_{\min}$・$y_{\min} = -x_{\max}$・$M = x_{\min}^2 + x_{\max}^2$（Pythagorean）
が自動的に従い、box は鏈映正方形に落ちる。$\iota(a,b) = (-b,-a)$（B2）または
座標交換 $\sigma$（B3）は $X_M$ と box を保つ固定点なし対合（固定点は $2a^2 = M$ のときのみ）
で $|A|$ は偶数 $\ge 6$。核心補題「box 内の円周点で $x+y = 1-W$ は存在しない」は
$v\in\{s-1, s, s+1\}$ への割り込みで全滅。隅を 1 個除外した 5 点で
$\mathrm{ndiag} \le 2W-2$。仮定 $M\ne 2a^2$ の役割は固定点排除と anti 隅排除
（$2x^2 = M$）の両方。

## 有限観察（有限事実・全称ではない）

- case B2/B3 型 $W$-achiever は $M\le 50000$ では**例外族のみ**（73 例・非例外 0）。定理は
  非例外の B2/B3 も排除するが実例は未発見。
- コセットレベル（type-a coset・$m$ 奇 $\le 5000$・3,228 coset）: case-3 構成 404 個は
  **すべて boxCount = 5**。$\iota$/$\sigma$ の固定点 $(m,-m)$ / $(m,m)$ が box 内に入り、
  パリティ論法がすべての観測实例で破綻（パリティギャップは常態）。
  全コセットで $\mathrm{gap} = D - W > 0$（最小 2・mod 8 は {0:470, 2:1246, 4:286, 6:1226}）。
  双対性より元コセット $B$ で $D(B) < 2W(B)$（コセットレベル T1' 類似）の有限支持。
- failure センサス $M\le 50000$: 41 件・すべて平方数・**K2616 公表センサスと完全一致**
  （W/D/size 全等値）・$4^k\cdot$(奇 failing 基底) の軌道構造と完全一致（基底 20 個）。

## 検証

JS 検証器（A1-A6・S・C・X1-X4）$M\le 50000$・コセット $m\le 5000$、Python 独立実装
（別アルゴリズム）$M\le 3000$、全検査違反 0・センサス完全一致・決定性 byte-identical。
own-bug 2 件（アンカー手計算ミス・case3 集計の例外族取り込み）は発見・修正済みで開示。

詳細は research/experiments/squarem-even-fullset-1506z-20261218/
（README.md・proof.md・scripts・outputs・MANIFEST-sha256.txt）。

## エピステミック状態

定理 T1'・系1・系2・ギャップ双対性は全称・初等・手証明。機械検証は有限支持。
**コセットレベルの T1' 類似は open**（固定点がパリティの壁を正確に破る位置に
入る構成を gapConfigs に全件記録・次回レジューム候補）。
square-M 予想・奇平方基底の failure 判定は open（K2616/K2622/K2623 から継続）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
