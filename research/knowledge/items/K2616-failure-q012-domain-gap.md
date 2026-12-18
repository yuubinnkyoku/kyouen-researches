---
id: K2616
title: "q0 â {1,2} é åã®ã£ãã â æªæ¢ç´¢åæ¯ã® failure ã»ã³ãµã¹ (0,4e7]ï¼13,948,423 é¡ã»1,245 failureã»å¨ã¦å¹³æ¹Mï¼ã»æå° failure M=25ï¼å¶æ°ãµã¤ãº12ã»witness çª = å¼¦2+é¡æ å¯¾1+ä¸è»¸ç¹1 ã®5ç¹ï¼ã»ãµã¤ãº12æå®çï¼m = restÂ·p ã® failure âº p+a â¥ 2b âº 2v â¤ u â¤ 3vã»W = min(2B, m+A)ï¼ã»T-ä»£æ° r-äº¤ä»£ï¼q0=1: mÂ² fail â¹ 2mÂ² é fail â¹ 4mÂ² failã»å¨ç§°ï¼ã»ãµã¤ãº20æï¼m = pÂ²ï¼å®å¨åæ p â¤ 3000ï¼63 failureã»æ¡ä»¶ã¯ openï¼ã»Îµ=1 äºæ³ï¼failure â¹ witness çªãä¸è»¸ç¹ãå«ã â¹ M å¹³æ¹ãq0=1 å¹³æ¹M å´ã¯ K2622 ã§ã»q0=2 å´ã¯ K2623 ã§å¨ç§°è¨¼æãã Îµ=1 ã¯ q0 â {1,2} ã§å®çåã»æ®ãã¯éå¹³æ¹M ã® square-M äºæ³ã®ã¿ï¼"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- first-appearance
- domain-gap
aliases:
- q0 in {1,2} domain gap (2026-12-18): all previous failure censuses (strict_two_hunt Q0S 3..33, sqhunt 3..99, K2573 root table, K2615 verification) enumerated only q0 odd >= 3; q0 in {1,2} was never explored. Full census of (0,4e7] x q0 in {1,2} x all types: 13,948,423 classes (q0=1: 7,586,775 single-class-per-M full circles; q0=2: 6,361,648 cosets), 1,245 failures (q0=1: 1,115 all type a; q0=2: 130 all type c/d pairs with M = m^2, m odd, M = 1 mod 4), witness-window criterion (K2615) agreement 0 mismatches on every class, ALL failures at square M (0 at non-square M). Smallest failure M = 25 (m=5, size 12, even; W = D = 8; witness window exactly 5 points = chord pair (Â±4,3) + mirror pair (Â±3,4) + top axis point (0,5)); previous published minimum was 42025. Even-size failures EXIST (the universal form of the even-size-absence conjecture is false); mechanism = both-axis classes (Lemma A: both axis points in class iff q0 | 2m and w0y = m mod q0, possible only for q0 in {1,2}; impossible for q0 odd >= 3 by the gcd(w0,q0)=1 condition), where eps=1 five-point windows suffice despite even size
- size-12 family theorem (universal, hand proof + full-domain machine verification): for m = rest*p with p = 1 mod 4 prime to the first power and rest = 2^a * (3 mod 4 primes), the full-circle class X_m (q0=1, size 12) has W(X_m) = min(2B, m+A) where (A,B) = (rest*a, rest*b) and (a,b) is the Pythagorean pair of p^2, and X_m fails iff p + a >= 2b iff 2v <= u <= 3v where p = u^2+v^2 = |u+iv|^2, u > v > 0. Verified both directions on all 2,896 family members with m^2 <= 4e7 (963 failures, 0 mismatches); the 963 census size-12 failures are exactly the family failures. Examples: p = 5 (2+i), 29 (5+2i), 73 (8+3i), 97 (9+4i) fail; 13 (3+2i), 17 (4+i) do not; m = 25 = 5^2 leaves the family (size 20)
- T-algebra / r-alternation for q0=1 (universal, elementary): every representation of 2m^2 is (1+i)w with |w|^2 = m^2, so the class of 2m^2 is exactly T(Y_m) with T(x,y) = (x-y, x+y), and the class of 4m^2 is 2*Y_m; since W(T(Y)) = D(Y), D(T(Y)) = W(T^2(Y)) = 2W(Y) (T^2 = 2*rot90), W(2Y) = 2W(Y), D(2Y) = 2D(Y): if Y_m fails then the class of 2m^2 never fails (W = D(Y), D = 2W(Y)) and the class of 4m^2 fails; inductively m^2*4^k fails for all k >= 0 and m^2*2*4^k never fails. Census check: 560/560 (4M side) and 790/790 (2M side), 0 violations. Since 2m^2 is never a square, the eps=1 conjecture predicts D(Y) = 2W(Y) never holds for full circles (0 occurrences in all 2,896 family members)
- size-20 family (m = p^2, p = 1 mod 4 prime): complete enumeration of all 211 primes p <= 3000 by full C(20,5) brute force (M = p^4 up to 7.8e13, far beyond the census range): 63 failures; every failure has the SAME universal witness window {(0,m), (Â±A,T), (Â±B,S)} with (A,T) = p*(min(|u^2-v^2|, 2uv), max(...)) and (B,S) = (4uv|u^2-v^2|, |u^4-6u^2v^2+v^4|) = (|Im pi^4|, |Re pi^4|), achieving W = D = 2B as both the W- and D-minimizer. The complete failure criterion (inequality system on (u,v)) is OPEN: the failure set is not a simple ratio band (e.g. (5,4) fail / (3,2) not / (10,1) fail / (6,1) not / (17,2) fail / (7,2) not / (41,4) fail / (25,4) not), and a 16-candidate window list fails to capture W for non-failures (59/80 mismatch, documented negative result). Scaling: m = rest*p^2 fails iff p^2 fails (census size-20 failures = rest*41^2 for rest in {1,2,3} and rest*61^2 for rest = 1). Four large failures (p = 101, 181, 197, 293; M up to 7.4e9) re-verified by independent Python brute force
- eps=1 conjecture (refinement of the square-M observation; NOW A THEOREM for all q0 in {1,2} â q0=1 square-M side by K2622, q0=2 side by K2623 â remaining content is exactly the square-M conjecture): every failure has a witness window containing the (top) axis point, hence M = m^2. K2622 (axis-point witness theorem, 2026-12-18 1245z) proves the q0=1 square-M side universally: a full-circle class X_m is rho-invariant and contains (0,m), so failure(X_m) implies a horizontal witness chord (+/-b, t2) with t2 > 0 whose window contains (0,m) â independent of the factorization of m, covering fam20 / inert rest / split rest / size-12 family and any future q0=1 square-M failure by one argument (the 1110z split-side proof task is closed as a corollary). K2622 corollary 2: for q0=1, eps=1 <==> (failure ==> M square). K2623 (orientation dichotomy theorem, 2026-12-18 1330z) closes the q0=2 orientation residual negatively: for m odd, type c coset points all have x = 0 mod 4 (Lemma 0), so horizontal chords have diff = 0 mod 8 and vertical chords diff = 2 mod 4; W = 4 mod 8 classes cannot fail (no chord with diff = W), and W = 2 mod 4 failures are impossible by S5 (vertical witness windows hold an even number of points, hence >= 6, and two extra mirror pairs at mod-4 distance >= 4 from the chord line yield a 5-subset with span <= W-2, contradicting minimality); hence every type c failure has W = 0 mod 8, a horizontal witness, and a window containing exactly one axis point (0,m) â eps = 1 (type d by the K2622 transpose theorem). The 0900z claim "eps=1 <==> square-M conjecture" is now confirmed for q0=1 and proved in the (==>) direction together with eps=1 for all q0 in {1,2}; the (<==) direction (non-square M never fails) is exactly the still-open square-M conjecture. Finite evidence: 1245/1245 census failures, 948 published witness records (404 distinct), 63/63 size-20 family, 2904/2904 extended census m <= 200000. Mechanism (elementary, z-coords): the top axis point (0,m) always lies in the L1 window of a centered horizontal witness chord (m <= b + t2 from b^2+t^2 = m^2), the bottom (0,-m) never does (m + t2 > b). Unifies the square-M observation and the even-size-absence failure mode: even-size failures exist exactly in both-axis classes (q0 in {1,2}) where eps = 1 is compatible with even size
- verification (finite machine support): all 1,245 failure records independently rebuilt in Python (independent class-point enumeration + C(n,5) brute force for n <= 40, exact candidate sweep for n > 40; the 15 records with n > 40 additionally full-brute-forced, size 84 in JS), 0 mismatches on size/W/D/failure predicate/5-point window structure; full independent re-enumeration of (0,1e5] (40,834 classes, 61 failures) and (1.9e6,2e6] (36,613 classes, 9 failures) with exact class-count and failure-set match; witness criterion 0 mismatches on all 13,948,423 classes; determinism byte-identical except elapsedMs; mutation battery: relaxing the witness window from >= 5 to >= 4 points explodes critTrue from 61 to 19,610 (19,549 mismatches) on (0,1e5]
relations:
- type: depends_on
  target: K2572
  note: failure ã®å®ç¾©ï¼ncut5 = ndiagMin+1 âº W = Dï¼ã¨ Wã»D ã®å®ç¾©ã¯åé ã«ä¾å­
- type: depends_on
  target: K2615
  note: witness-window criterionï¼åé ï¼ãå¨ 13,948,423 ã¯ã©ã¹ã§å¤å®ä¸è´ç§åï¼ä¸ä¸è´ 0ï¼ãfailure å¤å®ã¯æ¬é ã§ã¯ç´æ¥ ncut5/ndiagMin ã§ãè¡ã
- type: corrects
  target: K2615
  note: C2 ã®ãå¶æ°ãµã¤ãº type c/d é¡ã¯è»¸ç¹ãªãï¼Îµ=0ï¼ãã¯ q0 odd â¥ 3 ã§ã®ã¿æå¹ï¼è£é¡A: ä¸¡è»¸ç¹é¡ã¯ q0 â {1,2} ã§ã®ã¿å­å¨ï¼ãq0=2 type c/d ã® Îµ=1ã»5ç¹çª failure 130 ä»¶ãåä¾ãæ­£ããå¨ç§°å½¢ã¯ãé¡ãè»¸ç¹ãå«ã¾ãªãå¶æ°ãµã¤ãº failure ã¯çªå6ç¹ä»¥ä¸å¿è¦ããæ§ãã¡ã¤ã³ã§ã¯ C2 çµè«ã¯ä¸å¤
- type: corrects
  target: K2573
  note: Lemma 2ãfailure â¹ type c/dãã q0 â {1,2} ã§ã¯ä¸æç«ï¼q0=1 ã¯å¨é¡ type aã»1,115 failureãq0=2 type aï¼M â¡ 2 mod 4 å¨ã¯ã©ã¹ï¼ããã¯ failure 0 ä»¶ã¨ããéå¯¾ç§°ãè¨é²ï¼ãæ§ãã¡ã¤ã³ï¼q0 odd â¥ 3ï¼ã§ã¯ Lemma 2 ã®è¦³æ¸¬ã¯ä¸å¤
- type: related
  target: K2622
  note: Îµ=1 äºæ³ã® q0=1 å¹³æ¹M å´ã¯ K2622ï¼è»¸ç¹ witness å®çï¼ã§å¨ç§°è¨¼æãq0=1 ã§ã¯ Îµ=1 âº square-M äºæ³ã«å¸°çï¼K2622 ç³»2ï¼ãq0=2 ã¯è»¢ç½®å¯¾å®çï¼K2622 å®çBï¼ã§ type c/d ã® Wã»Dã»failure å¯¾å¿ãå¨ç§°å
- type: related
  target: K2623
  note: Îµ=1 äºæ³ã® q0=2 å´ï¼åãæ®å·®ï¼ã¯ K2623ï¼åãäºåæ³å®çã»è£é¡0ã»S5ï¼ã§å¨ç§°è¨¼æãÎµ=1 ã¯ q0 â {1,2} ã§å®çåãããæ¬é ã® Îµ=1 ã®æ®ãå¨åå®¹ã¯ square-M äºæ³ï¼éå¹³æ¹ M ã®é failureï¼ã®ã¿
artifacts:
- path: research/experiments/failure-q012-gap-0900z-20261218/README.md
  role: report
  note: é åã®ã£ããã®çºè¦çµç·¯ã»ã»ã³ãµã¹éè¨ã»å®çã»äºæ³ã»æ¤è¨¼ã»å¶éã®éç¤º
- path: research/experiments/failure-q012-gap-0900z-20261218/proof.md
  role: proof
  note: è£é¡Aï¼ä¸¡è»¸ç¹è£é¡ï¼ã»C2 é åå¢çã»Îµ=1 æ©æ§ã»ãµã¤ãº12æå®çã»T-ä»£æ°å®çã»ãµã¤ãº20æè¦³æ¸¬ã®æè¨¼æã¨ã¨ãã¹ãããã¯ç¶æ
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/q012_hunt.js
  role: verifier
  note: ã»ã³ãµã¹æ¬ä½ï¼q0 â {1,2}ã»å¨ã¿ã¤ãã»witness criterion ç§åã»failure ã¬ã³ã¼ãè¨é²ï¼
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/family12_check.js
  role: verifier
  note: ãµã¤ãº12æå®çã®å¨æ°ä¸¡æ¹åæ¤è¨¼ï¼mÂ² â¤ 4e7ã»2,896 æå¡ã»0 ä¸ä¸è´ï¼
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/family20_check.js
  role: verifier
  note: ãµã¤ãº20æã®å®å¨åæï¼p â¤ 3000ã»C(20,5) ç·å½ããã»63 failureï¼
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/crosscheck.py
  role: verifier
  note: Python ç¬ç«å®è£ï¼Part A å¨ failure åæ¤è¨¼ã»Part B ãµãã¬ã³ã¸å¨ååæï¼
- path: research/experiments/failure-q012-gap-0900z-20261218/outputs/summary-q012-0-40000000.json
  role: data
  note: å¨ 1,245 failure ä¸è¦§ã¨éè¨ï¼ãµã¤ãºåå¸ã»q0 å¥ï¼
scope: è£é¡Aã»ãµã¤ãº12æå®çã»T-ä»£æ°ï¼r-äº¤ä»£ï¼ã¯å¨ç§°ã»åç­è¨¼æãã»ã³ãµã¹ã»Python äº¤åæ¤è¨¼ã»å¤ç°é»æ± ã»ãµã¤ãº20æåæã¯æéæ©æ¢°çµæã§å¨ç§°ã®ä¸é¨ã§ã¯ãªããÎµ=1 ã¯ q0=1 å¹³æ¹M å´ã K2622 ã§ã»q0=2 å´ã K2623 ã§å¨ç§°è¨¼ææ¸ã¿ï¼Îµ=1 ã¯ q0 â {1,2} ã§å®çåï¼ã»æ®ã open ã¯éå¹³æ¹M ã® square-M äºæ³ã®ã¿ããµã¤ãº20æã®å®å¨ failure æ¡ä»¶ã¯ openã11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»ã»check.py/build.py æªå®æ½ï¼repo checkout ãªãã»æ£ä¾éç¤ºï¼
evidence: domain_gap_q012_never_enumerated_before_full_census_0_4e7_13948423_classes_1245_failures_all_square_M_witness_criterion_zero_mismatch_min_failure_M25_even_size_failures_exist_both_axis_lemma_universal_size12_family_theorem_hand_proof_full_domain_machine_verification_2896_members_963_failures_T_algebra_r_alternation_universal_q0_1_census_560_560_790_790_zero_violations_size20_family_complete_enumeration_p_le_3000_63_failures_open_criterion_eps1_now_theorem_for_q0_1_and_q0_2_K2622_axis_point_witness_theorem_q0_1_square_M_K2623_orientation_dichotomy_lemma0_S5_q0_2_side_remaining_open_square_M_conjecture_only_all_1245_plus_948_plus_63_plus_2904_extended_census_m_200000_python_independent_partA_1245_records_partB_two_subranges_exact_match_determinism_mutation_battery
---

# q0 â {1,2} é åã®ã£ãã: failure ã»ã³ãµã¹ã¨æ°å®ç

## çºè¦

K2573/K2615 ã® failure ã»ã³ãµã¹ã¯ q0 odd â¥ 3 ã®ã¿ãåæãã¦ãã
ï¼strict_two_hunt.js ã® Q0S = 3..33 ãã¼ãã³ã¼ããsqhunt 3..99ï¼ã
q0 â {1,2} ã¯ä¸åº¦ãæ¢ç´¢ããã¦ããªãã£ãããã®é åãå¨åæããçµæ:

- **M = 25 ã¯ failure**ï¼q0=1, m=5, ãµã¤ãº12ã»å¶æ°ã»W = D = 8ï¼ã
  witness çª = å¼¦å¯¾ (Â±4,3) + é¡æ å¯¾ (Â±3,4) + ä¸è»¸ç¹ (0,5) ã®ã¡ããã©5ç¹ã
  å¬è¡¨æå° failureï¼å¾æ¥ 42025ï¼ã
- **å¶æ°ãµã¤ãº failure ã¯å®å¨**ï¼1,245 ä»¶å¨ã¦å¶æ°ãµã¤ãºï¼ã
  K2615 C2 ã®ãå¶æ°ãµã¤ãº â¹ Îµ=0ãã q0 â {1,2} ã§ã¯å½ã ããï¼è£é¡Aï¼ã
- **å¨ 1,245 failure ãå¹³æ¹ M**ããfailure â¹ å¹³æ¹Mãè¦³æ¸¬ã¯æ°é åã§ãæç«ãã
  çã®åå®¹ã¯ Îµ=1 äºæ³ï¼failure â¹ witness çªãä¸è»¸ç¹ãå«ã â¹ M å¹³æ¹ï¼ã

## è£é¡Aï¼ä¸¡è»¸ç¹è£é¡ã»å¨ç§°ï¼

M = mÂ² ã®åã®è»¸ç¹ (0,Â±m) ãé¡ï¼q0, M, w0ï¼ã«ä¸¡æ¹å«ã¾ãã
âº 2m â¡ 0 (mod q0) ãã¤ w0y â¡ m (mod q0)ã
q0 = 1 ã§ã¯å¸¸ã«æç«ãq0 = 2ã»m å¥æ°ã»type cï¼w0=(0,1)ï¼ã§ãæç«ã
**q0 odd â¥ 3 ã§ã¯ä¸æç«**ï¼q0 | m â¹ w0y â¡ 0 â¹ gcd(w0, q0) > 1 ã§é¡ã®æ­£å½æ§ã«çç¾ï¼ã
ãã£ã¦ K2615 C2 ã®æ¨è«ãå¶æ°ãµã¤ãº â¹ Îµ=0ãã¯ q0 odd â¥ 3 ã®ã¿ã§æå¹ã

## ãµã¤ãº12æå®çï¼å¨ç§°ã»æè¨¼æ + å¨æ°æ©æ¢°æ¤è¨¼ï¼

m = restÂ·pï¼p â¡ 1 mod 4 ç´ æ°ã»ææ°1ãrest = 2^aÂ·3mod4 ç´ æ°ï¼ã® full circle ã¯ã©ã¹ã¯
W = min(2B, m+A)ï¼(A,B) = (restÂ·a, restÂ·b)ã(a,b) ã¯ pÂ² ã®ãã¿ã´ã©ã¹å¯¾ï¼ã§

**failure âº p + a â¥ 2b âº 2v â¤ u â¤ 3v**ï¼p = uÂ²+vÂ², Ï = u+ivï¼ã

mÂ² â¤ 4Ã10â· ã®å¨ 2,896 æå¡ã§ 0 ä¸ä¸è´ï¼failure 963 ä»¶ã¯ã»ã³ãµã¹ã®
ãµã¤ãº12 failure ã¨å®å¨ä¸è´ï¼ã

## T-ä»£æ°ï¼r-äº¤ä»£ã»q0=1ã»å¨ç§°ï¼

2mÂ² ã®ã¯ã©ã¹ã¯ T(Y_m)ï¼å¨è¡¨ç¾ã (1+i)w å½¢ï¼ã4mÂ² ã®ã¯ã©ã¹ã¯ 2Y_mã
W(T(Y)) = D(Y)ãD(T(Y)) = 2W(Y)ãW(2Y) = 2W(Y)ãD(2Y) = 2D(Y) ãã

**mÂ² failure â¹ 2mÂ² é failure â¹ 4mÂ² failure**ï¼å¸°ç´çã« 4^k äº¤ä»£ï¼ã

ã»ã³ãµã¹ç§å: 4M å´ 560/560ã»2M å´ 790/790ã»éå 0ã

## ãµã¤ãº20æï¼m = pÂ²ï¼: å®å¨åæã»æ¡ä»¶ã¯ open

p â¤ 3000 ã®å¨ 211 ç´ æ°ã C(20,5) ç·å½ããã§å¤å®: **63 failure**
ï¼p = 41, 61, 101, 113, 181, 197, â¦, 2917, 2969ãM â¤ 7.8Ã10Â¹Â³ï¼ã
å¨ failure ãåä¸ witness çª {(0,m), (Â±A,T), (Â±B,S)}ï¼(B,S) = (|Im Ïâ´|, |Re Ïâ´|)ï¼
ã§ W = D = 2Bã**å®å¨æ¡ä»¶ã¯ open**ï¼åç´ãªæ¯ã®å¸¯ã§ã¯ãªãã
16 åè£çªãªã¹ãã§ã¯é failure ã® W ãåãéããfam20fit.js ã« Negative result è¨é²ï¼ã
å¤§ããæ¹ã® 4 failure ã¯ Python ç¬ç«åè¨ç®ã§ç¢ºèªã

## Îµ=1ï¼q0 â {1,2} ã§å®çåã»æ®ãã¯ square-M äºæ³ã®ã¿ï¼

failure â¹ witness çªãä¸è»¸ç¹ãå«ãï¼â¹ M = mÂ²ï¼ã
ä¸è»¸ç¹ (0,m) ã¯ä¸­å¿ä»ãæ°´å¹³ witness å¼¦ã® L1 çªã«å¸¸ã«å«ã¾ãï¼m â¤ b + t2ï¼ã
ä¸è»¸ç¹ (0,âm) ã¯æ±ºãã¦å«ã¾ããªãï¼m + t2 > bï¼ã
ãå¹³æ¹Mãè¦³æ¸¬ã¨ãå¶æ°ãµã¤ãºä¸å¨ãã®å¤±æå½¢ãçµ±ä¸ããã

**K2622ï¼è»¸ç¹ witness å®çã»1245zï¼ã§è§£æ±ºããé¨å**:
q0=1 å¹³æ¹M ã¯ã©ã¹ï¼full circle X_mï¼ã¯ Ï ä¸å¤ãã¤ (0,m) â X_m ãªã®ã§ã
failure â¹ æ°´å¹³ witness å¼¦ (Â±b, t2)ï¼t2 > 0ï¼ã®çªã (0,m) ãå«ãã
å æ°åè§£ã±ã¼ã¹ã¯ã¼ã¯ãªãã§ fam20ã»ä¸æ´»æ§ã»ã¹ããªããã»ãµã¤ãº12æã«ä¸å¾é©ç¨
ï¼1110z resume é ç®â¢ãã¹ããªããå´è¨¼æãã¯ç³»ã¨ãã¦éããï¼ã
q0=1 ã§ã¯ Îµ=1 âº failure â¹ M å¹³æ¹ï¼K2622 ç³»2ï¼ã

**K2623ï¼åãäºåæ³å®çã»1330zï¼ã§è§£æ±ºããé¨å**:
q0=2 ã®åãæ®å·®ï¼type c ã® failure ãåç´ã®ã¿ witness ãæã¡å¾ããï¼ã¯å¦ã¨ç¢ºå®ã
è£é¡0ï¼B ã®ç¹ã¯ x â¡ 0 mod 4ï¼ããæ°´å¹³å¼¦ã®å·® â¡ 0 (mod 8)ã»åç´å¼¦ã®å·® â¡ 2 (mod 4)
ãªã®ã§ W â¡ 4 (mod 8) ã¯ failure ä¸å¯è½ã»W â¡ 2 (mod 4) ã¯ S5 ã§ failure ä¸å¯è½
ï¼åç´ witness çªã¯å¶æ°ç¹ â¥ 6 â å¼¦å¤é¡æ å¯¾ 2 çµã® mod 4 åé¢ã§
5 ç¹ span â¤ Wâ2 ãæ§æã§ã W ã®æå°æ§ã¨çç¾ï¼ã
ãã£ã¦ type c failure ã¯ W â¡ 0 (mod 8)ã»æ°´å¹³ witnessã»çªã (0,m) ã
ã¡ããã© 1 åå«ãï¼Îµ=1ï¼ãtype d ã¯è»¢ç½®ã§åç´ã»(m, 0)ã

**å¸°çµ**: Îµ=1 ã¯ q0 â {1,2} ã§å®å¨ã«å®çåãããã
**æ®ã open ã¯ square-M äºæ³ã®ã¿**ï¼éå¹³æ¹ M ã®ã¯ã©ã¹ã¯ failure ããªãï¼ã

## æ¤è¨¼ã¨å¶é

README.md ã®æ¤è¨¼ã»ã¯ã·ã§ã³åç§ï¼Part A 1,245/1,245ã»Part B 2 ãµãã¬ã³ã¸å®å¨ä¸è´ã»
witness criterion å¨ã¯ã©ã¹ 0 ä¸ä¸è´ã»æ±ºå®æ§ã»å¤ç°é»æ± ï¼ã
ã»ã³ãµã¹ã¯æéï¼(0,4Ã10â·]ã»K2623 ã«ãã q0=2 å´ã¯ m â¤ 2Ã10âµ ã«å»¶é·æ¸ã¿ï¼ã
å¨ç§°ä¸»å¼µã¯è£é¡Aã»ãµã¤ãº12æå®çã»T-ä»£æ°ï¼Îµ=1 ã¯ K2622+K2623 ã§å¨ç§°è¨¼æï¼ã
11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»ã»check.py/build.py æªå®æ½
ï¼repo checkout ãªãã»æ£ä¾éç¤ºï¼ã
