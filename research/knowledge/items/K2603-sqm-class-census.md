---
id: K2603
title: "å¹³æ¹Mé¡ã»ã³ãµã¹ï¼å¨æ®å·®é¡ã»q0â[1,200]ã»Mâ¤2.5e9ã»ãªã¼ãã³4|Q 7åæ¯ã¯Mâ¤4e10ï¼: sqMin(q0) å®å¨è¡¨ã»å¹³ç­éå {7,8,17,30,31,40,49,120}ã»ãªã¼ãã³7åæ¯ã¸ã®åèªè¨¼ä¸çï¼168â¤337â¦200â¤1816ï¼ã»loophole å®éï¼164 gap 220ã»184 ã¯å¹³æ¹Mé¡ã¼ã­ï¼ã»K2573 è»¸ã»ã³ãµã¹ã®å®å¨åç¾ï¼3,608/140/21ï¼"
kind: computation
status: computed
topics:
- first-appearance
- minM
- loophole
- census
- number-theory
- square-M
- axis-classes
aliases:
- square-M class census over ALL residue classes w0 in [0,q0)^2, q0 in [1,200], m<=50000 (M<=2.5e9), deep extension m<=200000 (M<=4e10) for the 7 open 4|Q targets; 447,632 primitive >=5 classes enumerated; sqMin(q0) = min ncut5 over square-M classes determined for 200 denominators
- equality set {7,8,17,30,31,40,49,120}: sqMin(q0)=first(q0) exactly, i.e. first is achieved within the square-M subfamily; 30/120 were known (published witnesses are square-M), 7,8,17,31,40,49 are NEW (m=65,65,325,1025,1769,2501; all size-5 axis classes, single D4 orbit)
- first certified UPPER BOUNDS for the 7 open 4|Q targets: first(168)<=337 (m=31705, M=1,005,207,025), first(176)<=353 (M=1,318,053,025), first(180)<=811, first(188)<=1223, first(192)<=917, first(196)<=1391, first(200)<=1816 (m=195857, w0=(185,32), first NON-axis winner observed); hence minM(168)<=1,005,207,025 and minM(176)<=1,318,053,025, both inside the 1945z slab (4e8,2e9], and NO square-M class in (4e8,1e9] for 168/176
- 25 denominators get their first published first(q0) upper bound (18 odd q0 in [101,199] plus the 7 open targets), e.g. first(113)<=259, first(119)<=247, first(127)<=259, first(161)<=327, first(167)<=343, first(199)<=403
- loophole quantification: 120 gap 0 (square-M optimal), 164 gap 220 (first=191 needs non-square M; best square-M is 411 at m=34465), 184 has NO square-M primitive >=5 class at all with M<=2.5e9; 21 denominators {87,95,128,134,136,138,140,146,148,150,152,156,162,166,172,174,178,184,186,190,194} have known first but zero square-M classes below 2.5e9
- K2573 full third-party cross-check: restricting this census to axis classes, q0 odd 3..99, m<=3162 reproduces the published strict_two_sqhunt.js census EXACTLY (3,608 classes, 140 failures, 21 roots, all root rows field-identical); 2i orbit mechanism confirmed (failure (q0,m,w0)->(q0,2m,2i*w0) preserves n=d+1; every failure chains to a unique odd-m root)
- sqMin>=first holds for every known-first q0 (zero violations); type-c mirror lemma proved (class point sets are x-symmetric); axis winners observed as 1 axis rep + 2 conjugate pairs with rep x-legs = q0*j
relations:
- type: extends
  target: K2573
  note: å¹³æ¹Mè»¸é¡ã»ã³ãµã¹ãå¨æ®å·®é¡ã»q0â[1,200]ã¸æ¡å¼µãè»¸ã»å¥æ°åã®å¶éã§åºçã»ã³ãµã¹ï¼3,608é¡/140å¤±æ/21ã«ã¼ãï¼ãç¬ç«å®è£ã§å®å¨åç¾
- type: related
  target: K2597
  note: 120 loophole ã®å¹³æ¹Mæé©æ§ï¼gap 0ï¼ã¨ 164 ã® gap å®éï¼220ï¼ãloophole 3 æ¬ã®å¹³æ¹Må´ã®å®å¨ãªå®é
- type: related
  target: K2599
  note: ãªã¼ãã³ã¿ã¼ã²ãã 168/176 ã¸ã®åèªè¨¼ä¸çï¼minM(168)â¤1,005,207,025ã»minM(176)â¤1,318,053,025ã»(4e8,1e9] ã«å¹³æ¹Mé¡ã¼ã­ï¼ã1945z ã¹ã©ãèµ°æ»ã®æ¬¡ãããåè£
- type: related
  target: K2600
  note: 4|q0 ã»ã³ãµã¹ [20,164] å®äºé ç®ã¸ã®è£å®: æ®ããªã¼ãã³ 7 åæ¯ {168,176,180,188,192,196,200} ã® first ä¸çãä¾çµ¦
- type: related
  target: K2572
  note: strict-two off-by-one åä¾æ§é ã®å¹³æ¹Må¨æ®å·®é¡ã§ã®å®é
- type: related
  target: K2575
  note: q0â¡2 mod 4 å¸¯ [102,198] ã® sqMin æ¯è¼ãã¼ã¿ï¼å¨ 25 åæ¯ï¼
artifacts:
- path: research/experiments/sqm-class-census-2355z-20261217/README.md
  role: proof
  note: ä¸»çµæ 7 ä»¶ã»type-c é¡æ è£é¡ã»ææ³ã»æ¤è¨¼é»æ± ã»own-bug 4 ä»¶éç¤ºã»ã¨ãã¹ãããã¯ç¶æ
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/sqm_census.js
  role: verifier
  note: ã¡ã¤ã³ã»ã³ãµã¹ï¼ã¬ã¦ã¹å æ°åè§£ repsã»r2 assertã»åºç minWindow5ã»K2573 ã¯ã­ã¹ãã§ãã¯åèµï¼
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/verify_winners.py
  role: verifier
  note: ç¬ç« Python ãªã©ã¯ã«ï¼åç´æ¥æå¼ã»brute C(k,5) spanã»x-scan repsã»JS ã¨ã³ã¼ãå±æã¼ã­ã»failedChecks=0ï¼
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/dump_classes.js
  role: verifier
  note: æ¨æ¬ (q0,m) å¯¾ã®é¡è¡¨ãã³ãï¼Python æ¤è¨¼å¨ã®å¥åï¼
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/gen_pairs.py
  role: verifier
  note: æ¨æ¬å¯¾çæï¼seed 20261217ã»æ±ºå®çã»åå© 153+ã©ã³ãã  300+ã¼ã­ããã 39,998ï¼
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/mutation_battery.sh
  role: verifier
  note: å¤ç°é»æ±  4 ç¨®ï¼åå§æ§ãã£ã«ã¿é¤å»ã»span+1 ãªããã¤ã¯ã³ã»JS è² å°ä½ã»reps åçæï¼4/4 KILL
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/census.json
  role: data
  note: ä¸»åºåï¼200 åæ¯ã®åå©é¡å¨ç¹åã»K2573 ã¯ã­ã¹ãã§ãã¯ã»æ´åæ§æ¤æ»ã»M å¸¯å¥ãããæ°ï¼
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/sqmin-table.json
  role: data
  note: 200 åæ¯ã® sqMin/first/equality è¡¨ï¼èªè¨¼ M ç¯å²ä»ãï¼
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/analysis.json
  role: data
  note: å¹³ç­ 8ã»ä¸ç 25ã»loophole å®éã»è»¸åè j æ§é ã»ä¸¦èµ°ã¬ã¼ã³æ¥ç¶
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/class-dump.jsonl.0.part
  role: data
  note: æ¨æ¬ 40,449 å¯¾ã®é¡è¡¨ï¼3 åå² 0/3ã»cat ã§å¾©åã»sha256 e5ff46dcâ¦ï¼
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/class-dump.jsonl.1.part
  role: data
  note: 3 åå² 1/3
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/class-dump.jsonl.2.part
  role: data
  note: 3 åå² 2/3
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/pairs.json
  role: data
  note: æ¨æ¬å¯¾ãªã¹ãï¼543,663Bï¼
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/verify-output.txt
  role: verification
  note: ç¬ç« Python æ¤è¨¼ã­ã°ï¼A1 707 åå©ã»A2 906 é¡ã»A3 ã¼ã­ãããç¬ç«ç¢ºèªã»B ã¢ã³ã«ã¼ã»C 21 ã«ã¼ãã»failedChecks=0ï¼
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/determinism.txt
  role: verification
  note: 2 åå®è¡ã® census.json ã elapsedMs ä»¥å¤ byte-identicalï¼sha256 ä¸è´ï¼
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/mut-battery-output.txt
  role: verification
  note: å¤ç°é»æ±  4/4 KILLã»ç¡å¤ç°å¯¾ç§åæ ¼
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/run-summary.txt
  role: data
  note: æ¬çªå®è¡ãµããªã¼ï¼3 åç®å®è¡ã»åå®¹ã¯ 1ã»2 åç®ã¨åä¸ï¼
- path: research/experiments/sqm-class-census-2355z-20261217/MANIFEST-sha256
  role: manifest
  note: å¨ 18 ãã¡ã¤ã«ã® SHA-256 + å¾©åæç¤º
scope: sqMin(q0) ã®åå¤ã¯æç¤º M ç¯å²ï¼2.5e9ã»ãªã¼ãã³ 7 åæ¯ã®ã¿ 4e10ï¼ã§ã®å®å¨æéåæã«ããç¢ºå®å¤ãfirst(q0) ã®ä¸çã¯æ¬é ç®ã§ã¯ä¸»å¼µããªãï¼ä¸çã®ã¿ï¼ãå¹³ç­éåã»loophole å®éã»ã¼ã­å¹³æ¹Mé¡ã®è¨æã¯ãã¹ã¦ä¸è¨ M ç¯å²åãj æ§é ã»D4 è»éã¯æéè¦³å¯ãtype-c é¡æ è£é¡ã¯è¨¼ææ¸ã¿ï¼3 è¡ï¼ã11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»
evidence: square_M_class_census_all_residue_classes_q0_1_200_m_le_50000_deep_200000_open_targets_447632_primitive_classes_sqMin_table_200_denominators_sqMin_ge_first_zero_violations_equality_set_7_8_17_30_31_40_49_120_six_new_first_certified_upper_bounds_168_337_176_353_180_811_188_1223_192_917_196_1391_200_1816_minM_168_le_1005207025_minM_176_le_1318053025_no_square_M_class_in_4e8_1e9_for_168_176_25_first_published_upper_bounds_18_odd_101_199_loophole_quantified_120_gap_0_164_gap_220_184_zero_square_M_classes_below_2p5e9_21_denominators_known_first_zero_square_M_K2573_cross_check_3608_classes_140_failures_21_roots_field_identical_independent_implementation_2i_orbit_failure_preservation_confirmed_anchors_q120_19729_pts_match_q30_901_pts_match_q3_205_root_match_independent_python_oracle_circle_direct_scan_brute_C_k_5_span_707_winners_906_sample_classes_1956_zerohit_classes_all_match_zerohit_independently_confirmed_q0_168_176_m_le_20000_determinism_two_runs_sha256_identical_mutation_battery_4_over_4_KILL_primfilter_offbyone_jsnegmod_halfreps
---

# å¹³æ¹Mé¡ã»ã³ãµã¹ â sqMin(q0) è¡¨ã»å¹³ç­éåã»ãªã¼ãã³ã¿ã¼ã²ããä¸çï¼2355zï¼

## ä¸»çµæ

1. **sqMin(q0) å®å¨è¡¨ï¼200 åæ¯ï¼**: å¹³æ¹Mé¡ï¼M=mÂ²ï¼ã®å¨æ®å·®é¡ w0 â [0,q0)Â²
   ã q0 â [1,200]ã»m â¤ 50000ï¼M â¤ 2.5e9ï¼ã§å®å¨åæï¼447,632 åå§ â¥5 é¡ï¼ã
   ãªã¼ãã³ 4|Q 7 åæ¯ {168,176,180,188,192,196,200} ã¯ m â¤ 200000
   ï¼M â¤ 4e10ï¼ã¾ã§å»¶é·ãå¨æ¢ç¥ first ã«å¯¾ã **sqMin â¥ firstï¼éåã¼ã­ï¼**ã
2. **å¹³ç­éå {7,8,17,30,31,40,49,120}**: first ãå¹³æ¹Mé¨åæã ãã§éæå¯è½ãª
   åæ¯ã30ã»120 ã¯æ¢ç¥ã**7,8,17,31,40,49 ãæ°è¦**ï¼m=65,65,325,1025,1769,2501ã»
   ãã¹ã¦ size-5 è»¸é¡ã»D4 è»é 1 æ¬ï¼ã
3. **ãªã¼ãã³ 7 åæ¯ã¸ã®åã®èªè¨¼æ¸ã¿ first ä¸ç**: 168â¤337ã»176â¤353ã»180â¤811ã»
   188â¤1223ã»192â¤917ã»196â¤1391ã»200â¤1816ï¼witness ä»ãã»ç¬ç«æ¤è¨¼æ¸ã¿ï¼ã
   **minM(168) â¤ 1,005,207,025ã»minM(176) â¤ 1,318,053,025**ï¼1945z ã¹ã©ã
   (4e8,2e9] åã»(4e8,1e9] ã«å¹³æ¹Mé¡ã¼ã­ â ã¹ã©ãèµ°æ»ã®æ¬¡ãããåè£ï¼ã
   q0=200 ã®åè w0=(185,32) ã¯**éè»¸**ï¼åè¦³å¯ï¼ã
4. **25 åæ¯ã¸ã®åã® first ä¸ç**ï¼å¥æ° 101..199 ã® 18 åæ¯ãå«ãï¼ã
5. **loophole å®é**: 120 gap 0ã»164 gap 220ï¼å¹³æ¹Mæå° 411 @ m=34465ï¼ã»
   184 ã¯ M â¤ 2.5e9 ã§å¹³æ¹Mé¡ã¼ã­ãããã« 21 åæ¯ã§ãfirst æ¢ç¥ã»
   M â¤ 2.5e9 ã«å¹³æ¹Mé¡ã¼ã­ããèªè¨¼ã
6. **K2573 å®å¨åç¾**: è»¸é¡ã»å¥æ° q0â[3,99]ã»mâ¤3162 å¶éã§åºçã»ã³ãµã¹ã¨
   3,608 é¡ã»140 å¤±æã»21 ã«ã¼ãå®å¨ä¸è´ï¼ç¬ç«å®è£ï¼ã2i è»éæ©æ§
   ï¼(q0,m,w0)â(q0,2m,2iÂ·w0) ã n=d+1 ãä¿å­ã»å¨å¤±æã¯å¥æ° m ã«ã¼ãã¸å¸°çï¼
   ãå¨å¤±æã«ã¤ãã¦ç¢ºèªã

## æ¤è¨¼

ã¢ã³ã«ã¼ 3 ç¨®ï¼q120: åºç witness ç¹å+shift(0,â164) éåä¸è´ã»q30: åºç
q30-s60 config+shift(0,â30) ä¸è´ã»q3: K2573 ã«ã¼ãè¡¨ä¸è´ï¼ã»K2573 ã¯ã­ã¹ãã§ãã¯
å®å¨ä¸è´ã»ç¬ç« Python ãªã©ã¯ã«ï¼åç´æ¥æå¼+brute spanã»JS ã¨ã³ã¼ãå±æã¼ã­ï¼:
707 åå©é¡å¨æ¤è¨¼ã»æ¨æ¬ 906 é¡å¨ä¸è´ã»ã¼ã­ãããï¼168/176ã»Mâ¤4e8ï¼ç¬ç«ç¢ºèªã»
21 ã«ã¼ãåå°åºã»failedChecks=0ãæ±ºå®æ§ï¼2 åå®è¡ sha256 ä¸è´ï¼ã»å¤ç°é»æ± 
4/4 KILLï¼åå§æ§ãã£ã«ã¿é¤å»ã»span+1ã»JS è² å°ä½ã»reps åçæï¼ã

## ã¨ãã¹ãããã¯ç¶æ

sqMin å¤ã¯æç¤º M ç¯å²ã®å®å¨æéåæ«ã«ããç¢ºå®ãfirst ä¸çã¯ä¸»å¼µå¤ã
type-c é¡æ è£é¡ï¼w0=(0,b) é¡ã®ç¹éåã¯ x é¡æ å¯¾ç§°ï¼ã¯è¨¼ææ¸ã¿ãj æ§é ã»
D4 è»éã¯æéè¦³å¯ã11Ã11 ç©ºç¤ã¯ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»ã»
check.py/build.py æªå®æ½ï¼repo checkout ãªãã»æ£ä¾éç¤ºï¼ã
