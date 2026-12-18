---
id: K2623
title: "q0=2 åãäºåæ³å®çï¼å¨ç§°ã»åç­ï¼: type c/d ã³ã»ãã failure ã® witness æ¹åã¯ W mod 8 ã§å®å¨æ±ºå® â è£é¡0ï¼mod 4 åé¢: B ã®ç¹ã¯ x â¡ 0 mod 4ã»A ã®ç¹ã¯ y â¡ 0 mod 4ï¼+ æ¹åäºåæ³ï¼B æ°´å¹³å¼¦å·® â¡ 0 mod 8ã»åç´å¼¦å·® â¡ 2 mod 4 â W â¡ 4 mod 8 ã¯ failure ä¸å¯è½ï¼+ S5ï¼W â¡ 2 mod 4 ã® failure ä¸å¯è½: åç´ witness çªã¯å¶æ°ç¹ â â¥ 6 ç¹ â å¼¦å¤é¡æ å¯¾ 2 çµã® 5 ç¹é¨åéå span â¤ Wâ2 ã§ W æå°æ§ã¨çç¾ï¼â type c failure â¹ W â¡ 0 mod 8ã»æ°´å¹³ witnessã»çªã (0,m) ãã¡ããã© 1 åå«ãï¼Îµ=1ï¼ã»type d ã¯è»¢ç½®ã§åç´ã»(m,0)ãK2622 residual (2) ãééã Îµ=1 äºæ³ã¯ q0 â {1,2} ã§å®å¨å®çåï¼æ®ãã¯ square-M äºæ³ã®ã¿ï¼+ ã»ã³ãµã¹ m â¤ 200000 å»¶é·ï¼2904 failure å¨ã¦ W â¡ 0 mod 8ã»åºçç¯å²ã® 1000 åï¼+ W â¡ 2 ã¯ã©ã¹ gap â¥ 8 è¦³å¯ï¼äºæ³åè£ã»openï¼"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- symmetry
- number-theory
- eps1
aliases:
- orientation dichotomy theorem for q0=2 cosets (universal, elementary, hand proof): for m odd, every point of B = {x even, y odd} (type c) has x = 0 mod 4 and every point of A = {x odd, y even} (type d) has y = 0 mod 4 (Lemma 0: x^2 = m^2 - y^2 = 0 mod 8 with x even forces x = 0 mod 4). Hence horizontal chords of B have coordinate diff = 0 mod 8 and vertical chords diff = 2 mod 4; by the K2615 witness-window theorem a failure needs a chord with diff = W, so W = 4 mod 8 classes never fail (no such chord exists) and the witness orientation is forced: horizontal iff W = 0 mod 8, vertical iff W = 2 mod 4
- S5 (no failure at W = 2 mod 4, universal, elementary): a vertical witness chord (t1, +/-c), 2c = W, c odd, t1 = 0 mod 4, has a sigma_y-symmetric window and B has no y = 0 points, so the window holds an even number of points; K2615 gives >= 5, so >= 6, i.e. at least two sigma_y-pairs beyond the chord; each extra pair has x_i = 0 mod 4 and x_i != t1 (a vertical line meets C_m in <= 2 points), so |x_i - t1| >= 4 and |y_i| >= 1; the 5-subset {P+, pair1, pair2} then has range_x <= W-2 (all x in [t1-(c-1), t1+(c-1)]) and range_y <= W-4 (c + max|y_i| <= c + (c-4)), contradicting the minimality of W(B). Type d follows by the K2622 transpose theorem B
- main theorem: a type c failure forces W = 0 mod 8, a horizontal witness chord (+/-W/2, +/-t2) with t2^2 = m^2 - (W/2)^2, and a window containing exactly one geometric axis point of B, namely (0, m) for t2 > 0 (resp. (0, -m)); the window point count is odd (sigma_x pairs + the one axis point). Type d: vertical witness, window contains (m, 0) (resp. (-m, 0)). In particular eps = 1 for every q0=2 failure â K2622 residual (2) is closed negatively (vertical-only witnesses are impossible for pure cosets)
- corollary (eps=1 fully theorem-ized for q0 in {1,2}): together with K2622 corollary 1 (q0=1 square-M side), eps=1 is now a theorem for all q0 in {1,2}; the only remaining open content of the eps=1 / square-M program is the square-M conjecture (non-square M classes never fail)
- sharpness (necessity of the coset hypothesis; finite constructions): X = A âª {(0,+/-m)} is NOT a pure coset; for m = 325, 493 it stays a failure (W = D = 160 / 464) with vertical-only witness chords (x = +/-315 / +/-435) â here the witness x-coordinates are odd, Lemma 0's mod 4 separation is unavailable, and S5 does not apply, exactly consistent with the theorem; for m = 85, 255 adding the axis points destroys the failure (W = 77 < D = 80 / 231 < 240). The m = 325 case shows W = 0 mod 8 with a vertical witness is possible off-cosets, so the dichotomy is genuinely coset-specific
- census extension (finite observation): q0=2 census extended from the published (0,4e7] to m <= 200000 (M <= 4e10, 1000x): 2904 failing pairs (65 at m <= 6324, 1377 at m <= 100000), ALL with W = 0 mod 8, type c horizontal + type d vertical witnesses, odd window counts, exactly one axis point per witness window â 0 violations, each pair recomputed from scratch; new failure sizes 42, 66, 90, 162, 270 appear; all 130 published q0=2 census records match at W_z = 2 W_p, D_z = 2 d_p
- gap observation (finite, conjecture candidate, open): all 12952 non-failing classes with W = 2 mod 4 up to m <= 200000 have gap D - W >= 8; the minimum 8 is attained only at m = 425, 1105, 15665; per-residue minima: gap 0 mod 8: 8, 2 mod 8: 26 (m=2669), 4 mod 8: 60 (m=8725), 6 mod 8: 30 (m=289). W = 0 mod 4 classes have gaps as small as 4 (m=1205) and 6 (m=5), so gap >= 8 is specific to W = 2 mod 4. S5 proves only D > W; proving D >= W + 8 needs new tools because T(B) has no axis-parallel mirror symmetry (the T-conjugates of sigma_x/sigma_y are (u,v)->(v,u) and (u,v)->(-v,-u)), so the K2615 chord analysis does not transfer to T(B) directly
- structural chord census (finite): all 131,156 mirror chords of both cosets for m <= 20000 checked â horizontal diffs = 0 mod 8 in B / 2 mod 4 in A, vertical diffs = 2 mod 4 in B / 0 mod 8 in A, no chord with diff = 4 mod 8 anywhere, window parity odd exactly when the window contains the one available axis point â 0 violations; S5 shadow: every chord with diff = W in a W = 2 mod 4 class has window count <= 4 (2414 cosets, 0 violations)
- verification (finite machine support, all zero mismatch): (a) all 130 published q0=2 census records recomputed from definitions, W_z = 2 W_p and D_z = 2 d_p confirmed; (b) all 1377 failing pairs m <= 100000 recomputed from scratch with theorem predictions (W mod 8, orientation, window parity, exactly-one-axis-point) â 0 violations; (b') same for all 2904 pairs m <= 200000 â 0 violations; (c) structural chord census m <= 20000; (d) S5 shadow; (e) sharpness cases m = 85/255/325/493 exact values reproduced; (f) brute-force C(n,5) cross-check on 1324 classes with size <= 30; Python independent re-implementation (y-scan point enumeration, candidate-difference spanW, brute force for size <= 22) agrees on all 299 classes m <= 1000, all 130 census records, all 237 failing pairs m <= 20000, and the 101 W = 2 mod 4 gap classes m <= 2000; determinism byte-identical except elapsedMs; one own-bug found and fixed during development (missing xs array initialization in verify.js spanW made all windows start at x = 0 â caught by 9738 errors, final run post-fix only)
relations:
- type: depends_on
  target: K2572
  note: Wã»Dã»failure ã®å®ç¾©ã¯åé ã«ä¾å­
- type: depends_on
  target: K2615
  note: witness-window å®çï¼å·® = W ã®å¼¦ã¨ â¥ 5 ç¹çªã®å­å¨ï¼ãè¨¼æã®ã¨ã³ã¸ã³ã
    å¯¾å¶ã§ W â¡ 4 mod 8 ã® failure ä¸å¯è½ã»S5 ã§çªåå¶æ°ç¹ â¥ 6 ãå°åº
- type: depends_on
  target: K2622
  note: å®çBï¼è»¢ç½®å¯¾å®çï¼ã§ type d å´ãå¸°çãããè£é¡Cï¼è»¸ç¹æç­å¼ï¼ã§
    çªã®è»¸ç¹ã¡ããã© 1 åãç¢ºå®ãresidual (2)ï¼åãæ®å·®ï¼ãæ¬é ã§éé
- type: supports
  target: K2616
  note: Îµ=1 äºæ³ã® q0=2 å´ãå¨ç§°è¨¼æãq0 â {1,2} ã§ Îµ=1 ãå®å¨å®çåããã
    Îµ=1 ãã­ã°ã©ã ã®æ®ãã¯ square-M äºæ³ï¼éå¹³æ¹ M ã®é failureï¼ã®ã¿
artifacts:
- path: research/experiments/eps1-q02-orientation-1330z-20261218/README.md
  role: report
  note: å®çã®è¦æ¨ã»æéè¦³å¯ã»æ¤è¨¼è¡¨ã»own-bug éç¤ºã»å¶é
- path: research/experiments/eps1-q02-orientation-1330z-20261218/proof.md
  role: proof
  note: è£é¡0ã»æ¹åäºåæ³ã»S5ã»å®çã»ç³»ã»é­ææ§ã»æéè¦³å¯ã® hand proof å¨æ
- path: research/experiments/eps1-q02-orientation-1330z-20261218/scripts/q02_orientation.js
  role: verifier
  note: ã»ã³ãµã¹æ¬ä½ï¼q0=2 type c/d ã³ã»ããã® Wã»Dã»failureã»witness è§£æï¼
- path: research/experiments/eps1-q02-orientation-1330z-20261218/scripts/verify.js
  role: verifier
  note: æ¤è¨¼ (a)-(f)ï¼ã»ã³ãµã¹ç§åã»failure å¨åè¨ç®ã»å¨å¼¦æ§é æ¤æ»ã»S5 å½±ã»é­ææ§ã»ç·å½ããäº¤å·®æ¤æ»ï¼
- path: research/experiments/eps1-q02-orientation-1330z-20261218/scripts/check200k.js
  role: verifier
  note: m â¤ 200000 ã®å¨ 2904 failure ã¸ã®å®çäºè¨æ¤æ»ï¼å®ç¾©ããåè¨ç®ï¼
- path: research/experiments/eps1-q02-orientation-1330z-20261218/scripts/xcheck.py
  role: verifier
  note: Python ç¬ç«å®è£ï¼y èµ°æ»ã»åè£å·®åæ spanWã»size â¤ 22 ç·å½ããï¼
- path: research/experiments/eps1-q02-orientation-1330z-20261218/outputs/failures-200000-compact.json
  role: data
  note: å¨ 2904 failureï¼[m, size, WB, DB, WA, DA, WB%8, Båã, Aåã, B.t2, A.t1]ï¼
- path: research/experiments/eps1-q02-orientation-1330z-20261218/outputs/w2-classes-200000.json
  role: data
  note: W â¡ 2 mod 4 é failure ã¯ã©ã¹ 12952 åï¼[m, W, D]ã»gap = D â Wï¼
- path: research/experiments/eps1-q02-orientation-1330z-20261218/outputs/verify-report.json
  role: data
  note: verify.js ã®å¨æ¤æ»çµæï¼ok: trueã»éå 0ï¼
- path: research/experiments/eps1-q02-orientation-1330z-20261218/outputs/xcheck-report.json
  role: data
  note: Python ç¬ç«æ¤è¨¼åºåï¼ok: trueï¼
scope: å®çã»ç³»ã»è£é¡0ã»S5 ã¯å¨ç§°ã»åç­ã»æè¨¼æï¼proof.mdï¼ãæ©æ¢°æ¤è¨¼ï¼ã»ã³ãµã¹å»¶é·ã»å¨å¼¦æ§é æ¤æ»ã»S5 å½±ã»Python äº¤åæ¤è¨¼ã»æ±ºå®æ§ï¼ã¯æéæ¯æã§å¨ç§°æ§ã®æ ¹æ ã§ã¯ãªããgap â¥ 8ï¼W â¡ 2 ã¯ã©ã¹ã® D â¥ W + 8ï¼ã¯æéè¦³å¯ããã¯ç¬ç«ã®äºæ³åè£ã¨ãã¦ openãÎµ=1 ã¯ q0 â {1,2} ã§å®çåãããæ®ã open ã¯ square-M äºæ³ã®ã¿ã11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»ã»check.py/build.py æªå®æ½ï¼repo checkout ãªãã»æ£ä¾éç¤ºï¼
evidence: orientation_dichotomy_q0_2_universal_elementary_hand_proof_lemma0_mod4_separation_B_x_0_mod4_A_y_0_mod4_horizontal_chord_diff_0_mod8_vertical_diff_2_mod4_W_4_mod8_no_chord_failure_impossible_K2615_contrapositive_S5_W_2_mod4_failure_impossible_vertical_witness_window_even_count_no_y0_points_6_points_two_mirror_pairs_x_i_t1_separation_ge4_yi_ge1_5subset_range_x_W_minus_2_range_y_W_minus_4_minimality_contradiction_type_c_failure_W_0_mod8_horizontal_witness_window_exactly_one_axis_point_eps1_type_d_transpose_vertical_K2622_residual_2_closed_negatively_eps1_fully_theoremized_q0_1_2_remaining_open_square_M_conjecture_only_census_m_200000_2904_failures_all_W_0_mod8_zero_violations_new_sizes_42_66_90_162_270_130_published_records_Wz_2Wp_gap_observation_12952_W2_classes_gap_ge8_min8_m425_1105_15665_conjecture_candidate_open_T_B_no_axis_parallel_mirror_chord_analysis_not_transferable_sharpness_m325_493_off_coset_vertical_only_witness_W_0_mod8_possible_m85_255_axis_destroys_failure_structural_chord_census_131156_chords_zero_violations_S5_shadow_2414_cosets_window_le4_brute_force_1324_classes_python_independent_299_classes_determinism_one_own_bug_xs_init_fixed
---

# q0=2 åãäºåæ³å®çã»Îµ=1 ã® q0=2 å´è§£æ±º

## ä½ãè¨¼æãããã

**è£é¡0ï¼mod 4 åé¢ã»å¨ç§°ã»åç­ï¼.**
m å¥ã® B (type c) ã®åç¹ã¯ x â¡ 0 (mod 4)ãA (type d) ã®åç¹ã¯
y â¡ 0 (mod 4)ã
ï¼xÂ² = mÂ² â yÂ² â¡ 1 â 1 â¡ 0 (mod 8) ã¨ x å¶ãã x = 2k ã®ã¨ã
4kÂ² â¡ 0 (mod 8) âº k å¶ãï¼

**æ¹åäºåæ³ï¼type cã»å¨ç§°ã»åç­ï¼.**
B ã®æ°´å¹³å¼¦ (Â±b, t2) ã¯å·® 2b â¡ 0 (mod 8)ãåç´å¼¦ (t1, Â±c) ã¯å·®
2c â¡ 2 (mod 4)ãK2615 ãã failure ã¯å·® = W ã® witness å¼¦ãè¦æ±ããã®ã§:
W â¡ 4 (mod 8) ãªããã®ãããªå¼¦ã¯å­å¨ãã failure ä¸å¯è½ã
W â¡ 0 (mod 8) ãªã witness ã¯æ°´å¹³ãW â¡ 2 (mod 4) ãªãåç´ã

**S5ï¼W â¡ 2 mod 4 ã® failure ä¸å¯è½ã»å¨ç§°ã»åç­ï¼.**
åç´ witness (t1, Â±c)ï¼2c = Wã»c å¥ã»t1 â¡ 0 mod 4ï¼ã®çªã¯ Ïy å¯¾ç§°ã§
B ã¯ y = 0 ã®ç¹ãæããªãããçªåç¹æ°ã¯å¶æ°ãK2615 ã® â¥ 5 ã¨åããã¦
â¥ 6ãããªãã¡å¼¦ä»¥å¤ã® Ïy å¯¾ã â¥ 2 çµãè¿½å å¯¾ã® x_i ã¯ t1 ã¨
mod 4 ã§åé¢ï¼|x_i â t1| â¥ 4ã»éç´ç·ã¨åã®äº¤ç¹ â¤ 2 ã«ãã x_i â  t1ï¼ã
|y_i| â¥ 1ã5 ç¹é¨åéå {P+, å¯¾1, å¯¾2} ã¯
range_x â¤ W â 2ã»range_y â¤ W â 4 ã§ span â¤ W â 2 < W ã¨ãªã
W ã®æå°æ§ã«çç¾ãtype d ã¯ K2622 å®çB ã®è»¢ç½®ã§å¾ãã

**å®çï¼q0=2 åãå®çï¼.**
type c failure â¹ W â¡ 0 (mod 8)ã»æ°´å¹³ witness (Â±W/2, Â±t2)ã»
çªã (0, m)ï¼t2 > 0ï¼ãã¡ããã© 1 åå«ãï¼K2622 è£é¡Cï¼ã»çªåç¹æ°ã¯å¥ã
type d failure â¹ åç´ witnessã»çªã (m, 0) ãã¡ããã© 1 åå«ãã
ããªãã¡ **Îµ = 1**ã

**ç³».** Îµ=1 ã¯ q0 â {1,2} ã§å®å¨ã«å®çåãããï¼K2622 ç³»1 ã¨æ¬é ï¼ã
Îµ=1 ãã­ã°ã©ã ã®æ®ãã¯ **square-M äºæ³ã®ã¿**ã

## é­ææ§

X = A âª {(0,Â±m)}ï¼ç´ã³ã»ããã§ãªãï¼ã§ã¯ m = 325, 493 ã
åç´ã®ã¿ witness ã® failure ã®ã¾ã¾ï¼W = D = 160 / 464ï¼ã
witness ã® x åº§æ¨ã¯å¥ã§è£é¡0 ãé©ç¨ã§ãã S5 ãå¹ããªãã
m = 325 ã§ã¯ W â¡ 0 (mod 8) ã§ãåç´ witness ãããå¾ããã¨ã§ããã
äºåæ³ãç´ã³ã»ããåºæã§ãããã¨ãç¤ºããm = 85, 255 ã§ã¯
è»¸ç¹è¿½å ã failure ãç ´å£ï¼77 < 80ã»231 < 240ï¼ã

## æéè¦³å¯

- ã»ã³ãµã¹ m â¤ 200000ï¼M â¤ 4Ã10Â¹â°ã»åºç 0900z ã® 1000 åï¼:
  failure 2904 ãã¢ã»å¨ã¦ W â¡ 0 (mod 8)ã»å®çäºè¨ã«å®å¨åè´ã
  æ°è¦ãµã¤ãº 42, 66, 90, 162, 270ã
- W â¡ 2 (mod 4) é failure ã¯ã©ã¹ 12952 åã¯ gap D â W â¥ 8
  ï¼æå° 8 ã¯ m = 425, 1105, 15665 ã®ã¿ï¼ã**äºæ³åè£ï¼openï¼**:
  W â¡ 2 ã¯ã©ã¹ã§ã¯ D â¥ W + 8ãS5 ã¯ D > W ã®ã¿è¨¼æã
  T(B) ã¯è»¸å¹³è¡é¡æ ãæããªããã K2615 åå¼¦è­°è«ã¯ T(B) ã«
  ç´æ¥é©ç¨ã§ãããè¨¼æã«ã¯æ°éå·ãå¿è¦ã

## æ¤è¨¼

(a) åºçã»ã³ãµã¹ q0=2 å¨ 130 ã¬ã³ã¼ãã W_z = 2W_pã»D_z = 2d_p ã§ä¸è´ã
(b/b') m â¤ 100000 ã® 1377ã»m â¤ 200000 ã® 2904 failure ãå®ç¾©ããåè¨ç®ã
å®çäºè¨ï¼W%8ã»æ¹åã»çªå¶å¥ã»è»¸ç¹ 1 åï¼ãæ¤æ»ã»éå 0ã
(c) m â¤ 20000 ã®å¨ 131,156 å¼¦ã®æ§é æ¤æ»ã»éå 0ã
(d) S5 ã®å½±ï¼å·® = W ã®å¼¦ã®çª â¤ 4 ç¹ã»2414 ã³ã»ããï¼ã»éå 0ã
(e) é­ææ§ 4 ä¾ã®åç¾ã(f) size â¤ 30 ã® 1324 ã¯ã©ã¹ã® C(n,5) ç·å½ããä¸è´ã
Python ç¬ç«å®è£ï¼ã¢ã«ã´ãªãºã ç¬ç«: y èµ°æ»ã»åè£å·®åæï¼ãå¨ç§å OKã
æ±ºå®æ§ byte-identicalï¼elapsedMs é¤ãï¼ã
own-bug 1 ä»¶ï¼verify.js spanW ã® xs åæåæ¬ è½ï¼ã¯çºè¦ã»ä¿®æ­£æ¸ã¿ã

è©³ç´°ã¯ research/experiments/eps1-q02-orientation-1330z-20261218/
ï¼README.mdã»proof.mdã»scriptsã»outputsã»MANIFEST-sha256.txtï¼ã

## ã¨ãã¹ãããã¯ç¶æ

å®çã»ç³»ã»è£é¡0ã»S5 ã¯å¨ç§°ã»åç­ã»æè¨¼æãæ©æ¢°æ¤è¨¼ã¯æéæ¯æã
gap â¥ 8 ã¯äºæ³åè£ã¨ãã¦ openã11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»
verdicts ä¸æ¶è²»ã»check.py/build.py æªå®æ½ï¼repo checkout ãªãã»æ£ä¾éç¤ºï¼ã
