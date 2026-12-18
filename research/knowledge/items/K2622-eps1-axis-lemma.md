---
id: K2622
title: "è»¸ç¹ witness å®çï¼å¨ç§°ã»åç­ï¼: Ï ä¸å¤ã»ä¸è»¸ç¹ãå«ãåéåã® failure ã¯ä¸è»¸ç¹ãå«ãæ°´å¹³ witness çªãæã¤ â Îµ=1 äºæ³ã® q0=1 å¹³æ¹M å´ãå æ°åè§£ã±ã¼ã¹ã¯ã¼ã¯ãªãã§ä¸å¾è§£æ±ºï¼fam20ã»ä¸æ´»æ§ã»ã¹ããªããã»ãµã¤ãº12æã®åå¥è¨¼æãã­ã°ã©ã ãéããï¼+ è£é¡C è»¸ç¹æç­å¼ï¼t2>0 ã®é¡æ å¼¦ã®çªã¯å¹¾ä½è»¸ç¹ (0,m) ã®ã¿ãå³å¯ã«åé¨ã«å«ãï¼+ q0=2 è»¢ç½®å¯¾å®çï¼type c/d ã® Wã»Dã»failure ãå®å¨ä¸è´ã»ã»ã³ãµã¹ 65 å¯¾è¦³æ¸¬ã®å¨ç§°åï¼+ é­ææ§ï¼Ï ä¸å¤æ§ãªãã§ã¯ (0,m) â X ã§ãåä¾: X6 6ç¹æ§æã»m=325/493 ã® Aâª{(0,Â±m)} ã¯åç´ã®ã¿ witnessã»m=85/255 ã¯è»¸ç¹è¿½å ã§ failure ç ´å£ï¼ãq0=2 åãæ®å·®ã¯å¾ç¶ K2623ï¼åãäºåæ³å®çã»è£é¡0ã»S5ï¼ã§ééãã Îµ=1 ã¯ q0 â {1,2} ã§å®å¨å®çå"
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
- axis-point witness theorem (universal, elementary, hand proof): X subset C_m (origin-centered radius-m circle), |X| >= 5, rho-invariant (rho(x,y) = (-y,x), 90-degree rotation), (0,m) in X, failure(X) ==> there is a horizontal witness chord (+/-b, t2) with t2 > 0, 2b = W(X), b^2+t2^2 = m^2, whose L1 window contains (0,m). Proof = K2615 witness-window theorem (chord exists) + horizontalization by rho (vertical chord maps to horizontal chord, coordinate diff and window point count preserved, rho X = X) + sign correction by rho^2 (180-degree, t2 < 0 becomes t2 > 0) + t2 = 0 excluded (window intersect circle = 4 axis points < 5, K2615 C1(a) argument) + the axis-point identity m - t2 <= b from b^2 = (m-t2)(m+t2) >= (m-t2)^2
- corollary 1 (q0=1 eps=1 universally solved): the full-circle class X_m (M = m^2, q0=1) satisfies all hypotheses, so failure(X_m) ==> a witness window contains the top axis point (0,m) (eps = 1). Independent of the factorization structure of m: fam20 (m = p^2), inert rest, split rest (m = l^h p^2), size-12 family (m = rest*p), size 36/60/84 families, and any future q0=1 square-M failure are covered uniformly by one argument; the 1110z resume item (eps=1 split-side proof, 209/209 observation) is closed as a corollary
- corollary 2 (equivalence for q0=1): eps=1 <==> (failure ==> M square). The remaining open content of eps=1 for q0=1 is exactly the square-M conjecture (non-square M never fails)
- lemma C (axis-point identity, geometric, universal): the window of a mirror chord (+/-b, t2) with t2 > 0 contains strictly inside exactly one of the four geometric axis points, namely (0,m), and excludes (0,-m) and (+/-m, 0) (m - t2 < b since b^2 = (m-t2)(m+t2) > (m-t2)^2; m + t2 > b; m + |t2| > b); t2 < 0 gives (0,-m) only; t2 = 0 windows intersect the circle in the 4 axis points only. The "top axis point" of eps=1 is geometrically forced
- theorem B (q0=2 transpose pairing, universal, elementary): for m odd the two cosets A = {x odd, y even} (type d, w0 = (1,0)) and B = {x even, y odd} (type c, w0 = (0,1)) are exchanged by tau(x,y) = (y,x); W(tau Y) = W(Y) (range swap) and D(tau Y) = D(Y) (u = x-y maps to -u, v = x+y invariant), hence W(A) = W(B), D(A) = D(B), failure(A) <==> failure(B); witness chords correspond h <--> v with window point counts preserved; axis points (0,+/-m) in B correspond to (+/-m, 0) in A; also p_d(tau z) = tau(p_c(z)) so the statement is coordinate-system independent. Universalizes the census "type c/d pair" observation (65 pairs); if a type c failure has a horizontal witness chord then its window contains (0,m) (eps=1) by lemma C
- sharpness (necessity of hypotheses; counterexamples are universal evidence that dropping an assumption falsifies the conclusion): (a) X6 = {(+/-4,-3), (+/-3,-4), (0,-5), (0,5)} subset C_5 is a failure (W = D = 8) with the only witness chord at t2 = -3 whose window does NOT contain (0,5); X6 is not rho-invariant; the y-mirror X6flip has its only chord at t2 = +3 with the window containing (0,5) â the 180-degree step is essential. (b) natural lattice examples m = 325, 493: X = A (type d coset) union {(0,+/-m)} remains a failure (W = D = 160 / 464) with vertical-only witness chords (x = +/-315 / +/-435, 5-point windows) and no window contains (0,m) â hypothesis (ii) alone does not suffice; NOTE these X are NOT pure cosets (x-coordinates odd + 0 mixed), which is exactly why the later K2623 S5 argument (needing the mod-4 separation of Lemma 0) does not apply to them. (c) m = 85, 255: adding the axis point DESTROYS the failure (W = 77 < D = 80 / W = 231 < D = 240) â the axis point is not harmless
- residual open problems after this item: (1) square-M conjecture (non-square M classes never fail; for q0=1 this is the entire remaining content of eps=1 by corollary 2) â STILL OPEN; (2) q0=2 orientation residual: can a type c failure have vertical-only witness chords (window would need >= 6 points)? â CLOSED NEGATIVELY by the successor K2623 (orientation dichotomy theorem, 2026-12-18 1330z): Lemma 0 (all type c points have x = 0 mod 4) forces horizontal chord diffs = 0 mod 8 and vertical diffs = 2 mod 4, W = 4 mod 8 cannot fail at all, and W = 2 mod 4 failures are impossible by S5 (even window count >= 6, two extra mirror pairs at mod-4 distance >= 4 from the chord line give a 5-subset with span <= W-2, contradicting minimality); hence every type c failure has W = 0 mod 8 and a horizontal witness whose window contains exactly one axis point (0,m) â eps=1 is now a theorem for all q0 in {1,2}, and the 0900z claim "eps=1 <==> square-M conjecture" holds for q0=1 with the (<==) direction being exactly the open square-M conjecture
- verification (finite machine support, all zero mismatch): P1 independent JS enumeration q0=1 m <= 500 (268 classes, exact sliding-window W/D): 90 failures exactly match the 0900z census (M <= 250,000 q0=1 subset), all 90 topWindow/identityAllHpos/rhoCorrespondence true, brute C(n,5) recomputation 116/0; P2 q0=2 odd m <= 500 (286 classes = 143 pairs): transposeMismatch = 0, the 4 failing pairs (m = 85, 255, 325, 493) match the census (W_p = 2 W_z), B topWindow / A rightWindow / tau correspondence all OK, zero vertical-only witnesses; P3/P3b hand constructions brute-verified; P4 published chunk records (358 records, 6 chunks): q1 top 330/0, type c top 14/0, type d right 14/0, transpose pair 14/14; P6 large fam20/split direct verification m = 845, 169, 1681, 2969^2 = 8,814,961, 5*2969^2 = 44,074,805 all matching published values with topWindow and brute OK; Python independent implementation xcheck.py (definition-first brute force) X1 m <= 100 / X2 q0=2 odd m <= 99 transpose 24 pairs / X3-X5 vs JS: ALL_OK; determinism byte-identical across two runs; two own-bugs found and fixed during development (discarded sorted copy in feasible(); double-transpose in P4 pairing), final run is post-fix only
relations:
- type: depends_on
  target: K2572
  note: Wã»Dã»failure ã®å®ç¾©ã¯åé ã«ä¾å­
- type: depends_on
  target: K2615
  note: witness-window å®çï¼å¼¦ã®å­å¨ï¼ãè¨¼æã®ã¨ã³ã¸ã³ãæ°´å¹³åã»æ­£å·åã»è»¸ç¹æç­å¼ãè¿½å 
- type: supports
  target: K2616
  note: Îµ=1 äºæ³ã® q0=1 å¹³æ¹M å´ãå¨ç§°è¨¼æï¼ç³»1ï¼ãq0=1 ã§ã¯ Îµ=1 âº square-M äºæ³ï¼ç³»2ï¼ã
    q0=2 ã¯è»¢ç½®å¯¾å®çã§ Wã»Dã»failure å¯¾å¿ãå¨ç§°å
- type: related
  target: K2623
  note: å¾ç¶é ãæ¬é ã® residual (2)ï¼q0=2 åãæ®å·®ï¼ã K2623 ã®è£é¡0ã»æ¹åäºåæ³ã»S5 ã§
    ééãÎµ=1 ã¯ q0 â {1,2} ã§å®å¨å®çåï¼æ®ãã¯ square-M äºæ³ã®ã¿ï¼ã
    å®çBï¼è»¢ç½®å¯¾ï¼ã¯ K2623 ã® type d å´å¸°çã®éå·
- type: related
  target: K2617
  note: fam20 ã® witness çª {(0,m),(Â±A,T),(Â±B,S)} ã¯å®çA ã®å·è±¡ã¤ã³ã¹ã¿ã³ã¹ã
    family åå¥ã® Îµ=1 ãã­ã°ã©ã ã¯ä¸å¾å¼æ°ã§ä¸è¦ã«ãªã£ãï¼å®å¨ failure æ¡ä»¶ã¯ open ã®ã¾ã¾ï¼
- type: related
  target: K2618
  note: ä¸æ´»æ§ rest å´ãç³»1 ã«ä¸å¾åå«
- type: related
  target: K2619
  note: ã¹ããªãã 209/209 è¦³æ¸¬ã¯ç³»1 ã®å½ç¶ã®å¸°çµãF_h ç¹å¾´ä»ãã¯ç¬ç«ã« open
artifacts:
- path: research/experiments/eps1-axis-lemma-1245z-20261218/README.md
  role: report
  note: çºè¦çµç·¯ã»å®çã»é­ææ§ã»æ¤è¨¼è¡¨ï¼P1-P6ã»Pythonã»æ±ºå®æ§ã»own-bug éç¤ºï¼ã»å¶é
- path: research/experiments/eps1-axis-lemma-1245z-20261218/proof.md
  role: proof
  note: å®çAã»ç³»1/2ã»è£é¡Cã»å®çBã»é­ææ§ (a)(b)(c) ã®æè¨¼æå¨æã¨æ®ã openã»ã¨ãã¹ãããã¯ç¶æ
- path: research/experiments/eps1-axis-lemma-1245z-20261218/scripts/eps1_axis_lemma_check.js
  role: verifier
  note: P1/P2/P3/P3b/P4/P6 æ¤è¨¼æ¬ä½ï¼CHUNKS ç°å¢å¤æ°ã§ chunk æå®ã»OUT ã§åºååï¼
- path: research/experiments/eps1-axis-lemma-1245z-20261218/scripts/eps1_axis_lemma_xcheck.py
  role: verifier
  note: Python ç¬ç«å®è£ï¼å®ç¾©ããã®ç·å½ããã»X1-X5ï¼
- path: research/experiments/eps1-axis-lemma-1245z-20261218/outputs/main-check.json
  role: data
  note: ææ°å®è¡åºåï¼P1-P6 å¨æ¤è¨¼çµæï¼
- path: research/experiments/eps1-axis-lemma-1245z-20261218/outputs/main-check-run1.json
  role: data
  note: æ±ºå®æ§æ¯è¼ç¨ã®ç¬¬ 1 åå®è¡åºåï¼byte-identicalï¼
- path: research/experiments/eps1-axis-lemma-1245z-20261218/outputs/xcheck-python.json
  role: data
  note: Python ç¬ç«æ¤è¨¼åºåï¼ALL_OKï¼
scope: å®çAã»ç³»1ã»ç³»2ã»è£é¡Cã»å®çB ã¯å¨ç§°ã»åç­ã»æè¨¼æï¼proof.mdï¼ãæ©æ¢°æ¤è¨¼ï¼P1-P6ã»Pythonã»åºçã¬ã³ã¼ãç§åã»æ±ºå®æ§ï¼ã¯æéæ¯æã§å¨ç§°æ§ã®æ ¹æ ã§ã¯ãªããé­ææ§ (a)(b)(c) ã¯æéæ§æã ããä»®å®ãå¤ãã°çµè«ã¯å½ãã®å¨ç§°çä¸»å¼µã®åä¾ã«ããè¨¼æ ãresidual (1) square-M äºæ³ï¼q0=1 ã® Îµ=1 ã®æ®ãå¨åå®¹ï¼ã¯ open ã®ã¾ã¾ãresidual (2) q0=2 åãæ®å·®ã¯å¾ç¶ K2623 ã§ééæ¸ã¿ï¼Îµ=1 ã¯ q0 â {1,2} ã§å®çåï¼ã11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»ã»check.py/build.py æªå®æ½ï¼repo checkout ãªãã»æ£ä¾éç¤ºï¼
evidence: axis_point_witness_theorem_universal_elementary_hand_proof_rho_invariant_top_axis_point_in_X_failure_implies_horizontal_witness_chord_t2_positive_window_contains_top_axis_point_identity_m_minus_t2_le_b_eps1_q0_1_square_M_universally_solved_no_factorization_casework_fam20_inert_split_size12_all_covered_1110z_resume_item3_closed_corollary2_equivalence_q0_1_eps1_iff_square_M_conjecture_lemma_C_axis_point_identity_strict_interior_exactly_one_geometric_axis_point_transpose_pairing_theorem_q0_2_type_c_d_W_D_failure_identical_65_pairs_universalized_sharpness_X6_not_rho_invariant_t2_sign_essential_m325_m493_axis_point_added_coset_failure_vertical_only_witness_off_coset_examples_later_explained_by_K2623_lemma0_inapplicability_m85_m255_axis_point_destroys_failure_P1_90_failures_census_match_P2_transposeMismatch_zero_P4_358_records_330_14_14_14_P6_large_fam20_split_python_xcheck_ALL_OK_determinism_byte_identical_two_own_bugs_fixed_residual_2_orientation_closed_by_successor_K2623_S5_eps1_theoremized_q0_1_2
---

# è»¸ç¹ witness å®çã»q0=2 è»¢ç½®å¯¾å®çã»é­ææ§

## ä½ãè¨¼æãããã

**å®çAï¼è»¸ç¹ witness å®çã»å¨ç§°ã»åç­ï¼.**
X â C_mã|X| â¥ 5ãÏX = Xï¼90Â° åè»¢ä¸å¤ï¼ã(0,m) â Xãfailure(X)
â¹ æ°´å¹³ witness å¼¦ (Â±b, t2)ï¼t2 > 0, 2b = W(X), bÂ² + t2Â² = mÂ²ï¼ãå­å¨ãã
ãã®çªã (0,m) ãå«ãã

è¨¼æã¯ 3 è¦ç´ ã®åæ: K2615 witness-window å®çï¼å¼¦ã®å­å¨ï¼â Ï ã«ããæ°´å¹³åã»
ÏÂ² ã«ããæ­£å·åã»t2 = 0 æé¤ï¼çªâ©å = 4 è»¸ç¹ï¼â è»¸ç¹æç­å¼
m â t2 â¤ bï¼bÂ² = (mât2)(m+t2) â¥ (mât2)Â²ã»ä¸è¡ï¼ã

**ç³»1.** M = mÂ² ã® q0=1 full circle ã¯ã©ã¹ã¯ä»®å®ããã¹ã¦æºããã®ã§
failure â¹ Îµ=1ã**å æ°åè§£æ§é ã«ä¾å­ããªã**ã®ã§ fam20ã»ä¸æ´»æ§ restã»
ã¹ããªãã restã»ãµã¤ãº12æã»ä»»æã®å°æ¥ã® q0=1 å¹³æ¹M failure ã«ä¸å¾é©ç¨ããã
family åå¥ã® Îµ=1 è¨¼æãã­ã°ã©ã ï¼1110z resume é ç®â¢ï¼ã¯éããã

**ç³»2.** q0=1 ã§ã¯ Îµ=1 âº failure â¹ M å¹³æ¹ãÎµ=1 ã®æ®ãå¨åå®¹ã¯
square-M äºæ³ï¼éå¹³æ¹ M ã¯ failure ããªãï¼ã«å¸°çã

**è£é¡C.** t2 > 0 ã®é¡æ å¯¾å¼¦ã®çªã¯å¹¾ä½è»¸ç¹ (0,m) ã®ã¿ãå³å¯ã«åé¨ã«å«ãã
Îµ=1 ã®ãä¸è»¸ç¹ãæå®ã¯å¹¾ä½çã«å¼·å¶ãããã

**å®çBï¼q0=2 è»¢ç½®å¯¾å®çï¼.** m å¥æ°ã® 2 ã³ã»ãã Aï¼type dï¼/ Bï¼type cï¼ã¯
Ï(x,y) = (y,x) ã§å¯¾å¿ã W(A) = W(B)ãD(A) = D(B)ã
failure(A) âº failure(B)ãwitness å¼¦ã¯ h â vã»çªç¹æ°ä¿å­ã»
è»¸ç¹ (0,Â±m) â B â (Â±m,0) â Aãã»ã³ãµã¹ãtype c/d å¯¾ã65 å¯¾è¦³æ¸¬ã®å¨ç§°åã
type c failure ãæ°´å¹³ witness å¼¦ãæã¦ã°è£é¡C ã«ãã Îµ=1ã

**é­ææ§.** (a) X6 â C_5ï¼Ï ä¸å¤ã§ãªãï¼ã¯ failure ã ã (0,5) ã¯ã©ã®çªã«ã
å¥ããªãï¼å¯ä¸ã®å¼¦ã¯ t2 = â3ï¼ãy-é¡æ ã¯ t2 = +3 ã§å¥ãã180Â° ã¹ããããæ¬è³ªã
(b) m = 325, 493 ã§ã¯ A âª {(0,Â±m)} ã failure ã®ã¾ã¾åç´ã®ã¿ witness ã§
(0,m) ã¯ã©ã®çªã«ãå¥ããªãï¼ä»®å® (ii) ããã£ã¦ã (i) ãå¿è¦ã
ãããã® X ã¯ç´ã³ã»ããã§ãªã x åº§æ¨ãå¥ã¨ 0 ã®æ··åã§ãããã¨ã
å¾ç¶ K2623 ã® S5 ãé©ç¨ã§ããªãçç±ï¼ã
(c) m = 85, 255 ã§ã¯è»¸ç¹è¿½å ã failure ãç ´å£ï¼W < Dï¼ãè»¸ç¹ã¯ç¡å®³ã§ã¯ãªãã

## æ®ã openï¼2026-12-18 1330z æç¹ï¼

1. **square-M äºæ³**: éå¹³æ¹ M ã®ã¯ã©ã¹ã¯ failure ããªã
   ï¼q0=1 ã® Îµ=1 ã®æ®ãå¨åå®¹ã»q0 â {1,2} ã§ Îµ=1 ãå®çåãããå¾ã®
   Îµ=1 ãã­ã°ã©ã ã®å¯ä¸ã® openï¼ã
2. ~~q0=2 åãæ®å·®~~: **K2623 ã§éé**ãtype c ã® failure ã¯åç´ã®ã¿
   witness ãæã¡å¾ãªãï¼è£é¡0 ã® mod 4 åé¢ã¨ S5 ã«ãã
   W â¡ 2 (mod 4) ã® failure ã¯ä¸å¯è½ã»W â¡ 4 (mod 8) ãä¸å¯è½ï¼ã
   type c failure ã¯ãã¹ã¦ W â¡ 0 (mod 8)ã»æ°´å¹³ witnessã»Îµ=1ã

## æ¤è¨¼

P1ï¼q0=1 m â¤ 500 ç¬ç«åæã»90 failure ã»ã³ãµã¹å®å¨ä¸è´ã»å¨ 90 ä»¶
topWindow/identityAllHpos/rhoCorrespondenceï¼ã»P2ï¼q0=2 m â¤ 500ã»
transposeMismatch = 0ã»4 å¯¾ã»ã³ãµã¹ä¸è´ï¼ã»P3/P3bï¼ææ§æ bruteï¼ã»
P4ï¼åºç 358 ã¬ã³ã¼ãã»330/14/14/14 å¨ä¸è´ï¼ã»P6ï¼m = 845/169/1681/
2969Â²/5Â·2969Â² åºçå¤å®å¨ä¸è´ï¼ã»Python ç¬ç«å®è£ ALL_OKã»æ±ºå®æ§
byte-identicalã»own-bug 2 ä»¶ã¯éçºä¸­ã«çºè¦ã»ä¿®æ­£æ¸ã¿ï¼æçµå®è¡ã¯ä¿®æ­£å¾ã®ã¿ï¼ã

è©³ç´°ã¯ research/experiments/eps1-axis-lemma-1245z-20261218/ï¼README.mdã»
proof.mdã»scriptsã»outputsã»MANIFEST-sha256.txtï¼ã

## ã¨ãã¹ãããã¯ç¶æ

å®çã»ç³»ã»è£é¡ã¯å¨ç§°ã»åç­ã»æè¨¼æãæ©æ¢°æ¤è¨¼ã¯æéæ¯æã
11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»ã»check.py/build.py æªå®æ½
ï¼repo checkout ãªãã»æ£ä¾éç¤ºï¼ã
