---
id: K2260
title: n11ãã­ã¼ãworklistã¯åçµupdate8è¨ç»ã®è¦æ±S5ã®16.0%ã®ã¿ãã«ãã¼ï¼26,757ä»¶ã¯æ§é çã«æªå°éãè¨ç»é¸æ352 classä¸­290ãworklistæªåè¶³ï¼
kind: computation
status: computed
topics: [square-outcomes, search-methods, certificates, verification, provenance]
aliases: [n11-plan-alignment-0830z]
relations:
- type: depends_on
  target: K0417
  note: åçµupdate8å±åè¨ç»ï¼è¦æ±S5åéå31,859ã»19 rootã»2,261 thirdæã»é¸æS4 class 352ï¼
- type: depends_on
  target: K0424
  note: å±¤å¥è¨ç»ã¨S5çµå±verdictï¼WINå­ã¯é¸æç ´å£ã¨ãã¦æ±ãè¦åã®ç±æ¥ï¼
artifacts:
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/README.md
  role: source
  note: ç¬¬11åcoverage census + æ°è¦plan-alignmentæ¸¬å®ã®æ¹æ³ã»çµæã»åç¾æé 
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/scripts/plan_align.py
  role: verifier
  note: worklistÃè¨ç»Ãä¾å­ã°ã©ãÃå®æ¸¬setã®æ©æ¢°æ¤è¨¼joinï¼indexç©ºéæ¤è¨¼è¾¼ã¿ãæ±ºå®è«çï¼
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-summary.txt
  role: data
  note: å°éå¯è½æ§5,102/31,859ã»é²æL516/W288/I2ã»æ³¨ææ¸ã
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-per-root.csv
  role: data
  note: 19 rootå¥ã®è¦æ±ã»å°éå¯è½ã»å®æ¸¬ï¼åéå==Rã®å³å¯å¸°å±ï¼
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-queue.csv
  role: data
  note: plan-requiredæªæ¸¬å®è¡ã«ããclassé ä½ï¼679 classãä¸ä½ã¯active windowå¤ï¼
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-classes.csv
  role: data
  note: 789 serving classå¥ã®plan-requiredè¡ã»å®æ¸¬ã»secured
---

2026-12-13 0830Z plan-align censusï¼ç¬¬11åï¼ã§åãã¦æ©æ¢°æ¤è¨¼ãããã
åçµupdate8å±åè¨ç»ï¼K0417ãè¦æ±S5åéå31,859ï¼ã¨ãã­ã¼ãworklist
ï¼789 serving classã»63,758è¡ã»59,962 keyï¼ã®æ´åæ§æ¸¬å®ã

## ä¸»è¦çµæ

- **indexç©ºé**: worklistã®s5_indexåã¨è¨ç»ã®required_new_s5ã¯
  ã©ã¡ããä¾å­ã°ã©ãã®s5_masksè¡¨ï¼962,525ï¼ã¸ã®indexã§ããã
  63,758è¡ãã¹ã¦ã§ s5_index -> s5_masks -> "lo:hi" ãè¡èªèº«ã®keyã¨
  ä¸è´ï¼ä¸ä¸è´0ï¼ãè¨ç»å´31,859 indexã¯ãã¹ã¦s4_costè¦ªãæã¤ï¼å­¤ç«0ï¼ã
- **å°éå¯è½æ§**: è¨ç»è¦æ±S5ã®ãã¡worklistè¡ãæã¤ã®ã¯
  **5,102/31,859ï¼16.0%ï¼**ãæ®ã**26,757ï¼84.0%ï¼ã¯worklistè¡ãæããã
  ç¾è¡census lane programã§ã¯æ¸¬å®ä¸è½**ãè¨ç»ãé¸æãã352åã®S4 classã®
  ãã¡worklistã®serving classã¯62ã®ã¿ã**290 classãæªåè¶³**ã
  worklistå¨ä½ãå®èµ°ãã¦ãåçµè¨ç»ã¯éããªããè¨ç»laneãé²ããã«ã¯
  (a) æªåè¶³290 classã®å­ãå«ãplan-serving worklistæ¡å¼µãã¾ãã¯
  (b) è¦æ±éåãã®ãã®ãå¤ããåé¸ærefresh ãæ§é çã«å¿è¦ã
- **å°éå¯è½é¨åã®é²æ**ï¼0830Z censuså®æ¸¬setãadoption-pendingçå®æ¸¬ã
  å«ããverdictä¸æ¶è²»ï¼: LOSS 516 / WIN 288ï¼é¸æç ´å£ï¼ / INDET 2 /
  æªæ¸¬å® 4,296ãæ­£æºï¼æ¡ç¨æ¸ã¿ã®ã¿ï¼ã®åç§ç¹ã¯2026-11-29 refreshã®
  remaining_now 31,321ï¼resolved 310ï¼ã
- **rootå¥**ï¼å³å¯å¸°å±: 19 rootå¥è¦æ±åéåã®union == Rï¼: è¦æ±ã¯
  first=38ã®3,024ããfirst=1ã®6,146ã¾ã§ãå®æ¸¬ãé²ãã§ããã®ã¯
  first=48ï¼278: L169/W109ï¼ã»first=5ï¼228ï¼ã»first=12ï¼167ï¼ã
  æªé²å±ã¯first=3ï¼0ï¼ã»first=1ï¼13ï¼ã»first=26ï¼19ï¼ã
  WINéä¸­ï¼æ°è¦å®æ¸¬ãªãã§ãåé¸æãå¿è¦ï¼: first=36/48/12/25/24/49ã
- **plan-aligned queue**: plan-requiredæªæ¸¬å®è¡ã®å¤ãclassé ä½ã¯
  327ï¼107ï¼ã»33260ï¼103ï¼ã»11009ï¼102ï¼ã»25956ï¼102ï¼â¦ï¼679 classï¼ã
  ä¸ä½ã¯ãã¹ã¦è¨ç»é¸æclassãã¤93-100% plan-requiredã ãã
  probe_order 45k-60k ã«ä½ç½®ãcensus active windowï¼1..2165ï¼ã®å¤ã
- **census queueã¨ã®æ´å**: ç¾è¡closeout queueé ­ã®ãã¡
  4137ï¼56/56ï¼ã»8816ï¼56/56ï¼ã»7948ï¼57/57ï¼ã»7791ï¼56/56ï¼ã¯
  å®å¨plan-requiredï¼åä¸ã³ã¹ãã§è¨ç»ãé²ãï¼ã20423ã»4725ã»8247ã»6239
  ã¯1-2/56ã®ã¿ï¼class closureã»free classç¢ºä¿ãä¾¡å¤ï¼ã

## è§£éä¸ã®æ³¨æ

- ãå®æ¸¬ãã¯battery/ledger coverageã§ããæ­£æºchainæ¡ç¨ã§ã¯ãªã
  ï¼æ¥½è¦³ä¸çï¼ãWINã¯é¸æç ´å£ã ãè¨ç»ã¯åé¸æã§åé¿å¯è½ï¼plan-fatal
  ã§ã¯ãªãï¼ãcloseout queueï¼free classç¢ºä¿ã»åé¸æéè²¨ï¼ã¨
  plan-aligned queueï¼åçµè¨ç»ã®è¦æ±æ¸¬å®ï¼ã¯å¥ç®çã®é ä½ã§ããã
  2026-11-29æç¹ã®joint greedyåé¸æã¯43,163 > 31,859ã§ç¾ç¶ã¯
  åçµè¨ç»ã®æ¹ãå®ãã
- æ¸¬å®æç¹: 2026-12-13 0830Z censusï¼measured keys 3,078/59,962ã
  row-secured 58 classãç«¶å0ï¼ãworklistãåæ§ç¯ãããå ´åã¯
  æ¬é ã®æ°å¤ã¯éå»ã®æ¸¬å®å¤ã¨ãªãï¼statusã¯computedã®ã¾ã¾æ®ãï¼ã

æ¨æº11x11ç©ºç¤ã¨19åã®ä¸­å¤®å¿ærootã¯ãã¹ã¦UNKNOWNã®ã¾ã¾ã
