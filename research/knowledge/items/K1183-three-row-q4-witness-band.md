---
id: K1183
title: "3Ãmã»q=4: witness band m=4..23ã»m=24..40 ã¯ witness-freeï¼P(24..40)ï¼ â M_{3,4} â [24, 69]ï¼ä¸ç¢ºå®å¹ 41..68ã»mâ¥41 æªæå¼ï¼"
kind: proposition
status: computed
topics: [rectangles, maximal-safe, variants]
aliases: []
relations:
- type: depends_on
  target: K0024
  note: "ååé·ã T_{3,4} = min(A,B) = 69 ãä¸ç 69 ãä¸ããï¼å¼ç¨å¤ï¼"
- type: depends_on
  target: K0318
  note: "packing å¢çã® q=4 ã§ã®éæ¹å d1=C(2,3)=0ã»cross_cost=C(2,2)-1=0ã»U_{3,4}=69=old_Tï¼æ­£æ¬ã¹ã¯ãªããã®ç¬ç«å®è¡ã§ç¢ºèªã»å¼ç¨å¤ï¼"
- type: depends_on
  target: K1177
  note: "band-sweep è§£éè¦ç´ã»def-mode ç¬¦å·åï¼sat.js md5 0cc6021aâ¦, sat2.js md5 282ae832â¦ã»w ä»£å¥ã®ã¿ï¼ã»witness 2/3ç³»çµ±æ¤è¨¼ãã­ãã³ã«"
- type: generalizes
  target: K0071
  note: "3è¡åºå®å¹ qâ¤5 å®¶æï¼M_{3,5}=12, M_{3,6}=9ï¼ã® q=4 ã¡ã³ãã¼ã® band ç¢ºç«"
artifacts:
- path: research/experiments/three-row-q4-frontier-20261121/README.md
  role: proof
  note: "ä¸»å¼µã»band è¡¨ã»row-split é¨ååé¡ã®å¥å¨æ§ã»æ¤è¨¼ãã­ãã³ã«ã»ã¬ã¸ã¥ã¼ã ï¼åä¸ãªã¼ãã¼å®£è¨ 72fdd106 ã¬ã¼ã³ã»2026-11-21ï¼"
- path: research/experiments/three-row-q4-frontier-20261121/output/records.jsonl
  role: data
  note: "67ã¬ã³ã¼ã: 24 SAT (m=4..23 bandãm=23 ã¯ä¸­å¤®è¡ç³» wit_3x23_4 ã¨å¤å´è¡ç³» wit_3x23_outer_4 ã®ä¸¡ witnessã»2ç³»çµ±æ¤è¨¼ PASSã+ è¼æ­£ sat3 kex=2 piece + m=23 (2,3,3) å¤å´ piece + Vé¡åäº¤å·® (3,3,2)) + 35 UNSAT (m=24 è¡å63åå² 16 pieceãæ±ºå®æ (2,3,3) 2,671,271 conflictsã+ m=23 å¤å´åå² 17 piece + äº¤å·®ç¬¦å·å 2ä»¶) + 8 INDET ãã­ã¼ã (m=23 plain/lexH/row0-lexH, m=24 plain/row1-lexH/row1-lexHV/row0-lexH, m=25 plainã»capä¸ conflicts åèå¤)ãå¨åå²ãã¼ã¹ã¯ç¬¬äºç°å¢ã§ conflicts bit-exact åæ¤è¨¼æ¸ã¿"
- path: research/experiments/three-row-q4-frontier-20261121/output/brute_3x4_4.json
  role: data
  note: "m=4..8 å®å¨åé¡ï¼brute_3x{4..8}_4.jsonã»å®å¨éåå¨åæã«åºã¥ãæ¥µå¤§ã»æ¬ æå°å¸³ã»ç¬¬ä¸ç¬ç«ç³»ï¼"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/verify34.py
  role: verifier
  note: "ç¬ç« witness æ¤è¨¼å¨ï¼K0318 curve_key å¹¾ä½ã»å®å¨/æ¥µå¤§/æ¬ æã®è¨æ°æå³è«ï¼"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/brute34.py
  role: verifier
  note: "å®å¨éåæåãå¨åæã¨æ¥µå¤§åé¡ï¼å°ç¤ m<=8ï¼"
- path: research/experiments/three-row-q4-frontier-20261121/output/partition_closure.json
  role: data
  note: "m=24 63-triple / m=23 å¤å´ 48-triple ã®å®å¨è¢«è¦å°å¸³ï¼å triple ãæ®ºã piece ã¨ conflictsã»pending/uncovered 0ã»exactly-onceï¼"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/sat3.js
  role: verifier
  note: "row-k åå² piece ç¬¦å·å¨ï¼rowfixed-kex: ä¸è¶³è¡ã®ç³æ°ãå³å¯ã«åºå®ã»sat2.js æ­£æ¬ã«ä¾å­ï¼"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/sat4.js
  role: verifier
  note: "row-sum åå² piece ç¬¦å·å¨ï¼rspec: 3è¡ã®ç³æ°å®å¨æå®ã»Vä¸å¤æ§ã®æ©æ¢°æ¤æ»ã¤ãï¼"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/parity_lemmas.py
  role: verifier
  note: "S/X/Y è¢«è¦åããªãã£è£é¡ï¼æéå°ä½è¨¼æã»machine-completeï¼+ witness 794åäº¤å·®æ¤æ»"
- path: research/experiments/three-row-q4-frontier-20261121/output/wit_3x23_outer_4.witness.json
  role: data
  note: "m=23 å¤å´è¡æ¬ æ witness (2,3,3)å 8ç³ rows [2,3,3]ã»ä¸¡ç³»çµ±æ¤è¨¼ PASSï¼part4/5 ã§åºçæ¸ã¿ã»æ¬é ç®ã¯å°å¸³å®çµã®ããåæ²ï¼"
- path: research/experiments/three-row-q4-m25-partition-20261128/README.md
  role: proof
  note: "P(25) SAT è¡ååå²ç¬ç«ç¢ºèªã®ä¸»å¼µã»å°å¸³ã»leftmost-column åå²æ²»å·ã»éç¤ºï¼2026-11-28ã»åä¸ãªã¼ãã¼å®£è¨ 02307f675ï¼"
- path: research/experiments/three-row-q4-m25-partition-20261128/output/m25_partition_closure.json
  role: data
  note: "m=25 63-triple å®å¨è¢«è¦å°å¸³ï¼row-k 4 + row-sum 10 + åå²25çx2ã»decided 63 / pending 0 / uncovered 0ã»SAT 0ï¼"
- path: research/experiments/three-row-q4-m25-partition-20261128/output/records_m25.jsonl
  role: data
  note: "å¨64ãã¼ã¹å°å¸³ï¼conflictsã»CNF md5ã»åå²çæç´°ï¼ã»è¼æ­£å«ã"
- path: research/experiments/three-row-q4-m25-partition-20261128/scripts/split_piece.py
  role: verifier
  note: "leftmost-column åå²æ²»å·ï¼æ¬ æè¡æå·¦ç³ã®åã§ row-sum CNF ã25çã«å®ååå²ï¼ã»m>=26 æå¼ã§ãåå©ç¨å¯"
- path: research/experiments/three-row-q4-m26-partition-20261128/README.md
  role: proof
  note: "P(26) SAT è¡ååå²ç¬ç«ç¢ºèªã®ä¸»å¼µã»å°å¸³ã»m=25 kit ã¨ã®å·®åè¨è¿°ï¼2026-11-28ã»åä¸ãªã¼ãã¼å®£è¨ 02307f675 ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m26-partition-20261128/output/m26_partition_closure.json
  role: data
  note: "m=26 63-triple å®å¨è¢«è¦å°å¸³ï¼decided 63 / pending 0 / uncovered 0ã»SAT 0ï¼ã»å¨ãã¼ã¹åè¨ 6,538,493 conflicts"
- path: research/experiments/three-row-q4-m27-partition-20261128/README.md
  role: proof
  note: "P(27) SAT è¡ååå²ç¬ç«ç¢ºèªã®ä¸»å¼µã»å°å¸³ã»m=26 kit ã¨ã®å·®åè¨è¿°ï¼2026-11-28ã»ç¶ç¶åä¸ãªã¼ãã¼å®£è¨ 65e22558ã»åºçã¯ ddbe1392ã2026-11-28 ã®8ã³ãããä¿®å¾©ã§ kit å¨ãã¡ã¤ã« byte æ¤è¨¼æ¸ã¿ï¼"
- path: research/experiments/three-row-q4-m27-partition-20261128/output/m27_partition_closure.json
  role: data
  note: "m=27 63-triple å®å¨è¢«è¦å°å¸³ï¼decided 63 / pending 0 / uncovered 0ã»SAT 0ï¼ã»å¨ãã¼ã¹åè¨ 7,236,053 conflicts"
- path: research/experiments/three-row-q4-m28-partition-20261128/README.md
  role: proof
  note: "P(28) SAT è¡ååå²ç¬ç«ç¢ºèªã®ä¸»å¼µã»å°å¸³ã»m=26 ã¨ã®æ¯è¼ï¼2026-11-28ã»ç¶ç¶åä¸ãªã¼ãã¼å®£è¨ cfcdffdeï¼"
- path: research/experiments/three-row-q4-m28-partition-20261128/output/m28_partition_closure.json
  role: data
  note: "m=28 63-triple å®å¨è¢«è¦å°å¸³ï¼decided 63 / pending 0 / uncovered 0ã»SAT 0ï¼ã»å¨ãã¼ã¹åè¨ 8,381,193 conflicts"
- path: research/experiments/three-row-q4-m28-partition-20261128/output/records_m28.jsonl
  role: data
  note: "m=28 å°å¸³ï¼row-k 4 + row-sum 10 + (3,2,3)/(2,3,3) leftmost-column 28åå²x2ã»å¨ UNSATï¼ã»æ±ºå®æ§2ä»¶å«ã"
- path: research/experiments/three-row-q4-m29-partition-20261128/README.md
  role: proof
  note: "P(29) SAT è¡ååå²ç¬ç«ç¢ºèªã®ä¸»å¼µã»å°å¸³ã»m=28 ã¨ã®æ¯è¼ï¼2026-11-28ã»ç¶ç¶åä¸ãªã¼ãã¼å®£è¨ 400f7e86ï¼"
- path: research/experiments/three-row-q4-m29-partition-20261128/output/m29_partition_closure.json
  role: data
  note: "m=29 63-triple å®å¨è¢«è¦å°å¸³ï¼decided 63 / pending 0 / uncovered 0ã»SAT 0ï¼ã»å¨ãã¼ã¹åè¨ 8,915,494 conflicts"
- path: research/experiments/three-row-q4-m29-partition-20261128/output/records_m29.jsonl
  role: data
  note: "m=29 å°å¸³ï¼row-k 4 + row-sum 10 + (3,2,3)/(2,3,3) leftmost-column 29åå²x2ã»å¨ UNSATï¼ã»æ±ºå®æ§2ä»¶å«ã"
- path: research/experiments/three-row-q4-m26-partition-20261128/scripts/partition_closure_3row.py
  role: verifier
  note: "éåæ¤æ»ã®ä¸è¬åçï¼board_tag å¼æ°åã»m25 å°å¸³ã§ç­ä¾¡åçæãç¢ºèªï¼"
- path: research/log/2026-11-21-three-row-q4-frontier.md
  role: log
  note: "ã»ãã·ã§ã³ logï¼census äº¤å·®æ¤è¨¼ã»band æ§æã»row-split ã«ãã m=23 å¤å®ã»å¢ç INDETã»verify34.py åçãã°ã¨ä¿®æ­£ï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/README.md
  role: proof
  note: "ç¬ç«ç¬¬äºæ¹æ³ï¼åæéåã»SAT éä¾å­ï¼: 63ãã­ãã¡ã¤ã«å®å¨åå²ï¼family 9 / fast 13 / lemma 41ï¼ã®ä¸»å¼µè¡¨ã»æ¤è¨¼ãã§ã¼ã³ã»åç¾æé ï¼åä¸ãªã¼ãã¼å®£è¨ 7b5bdfec ã¬ã¼ã³ã»2026-11-21ï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/output/crossval_summary.json
  role: data
  note: "åæéåæ¤è¨¼ãã§ã¼ã³ç·æ¬ (overall PASS): dx34 direct â¡ brute m=4..8 å¨ãã­ãã¡ã¤ã«ä¸è´ã»fast â¡ direct m=4..12 mismatch 0ã»wsearch â¡ brute family 15å®è¡ä¸è´ã»m=23 witness é½æ§å¯¾ç§ï¼åè¡åºç wit_3x23_outer_4 ã¨ byte-exact åçºè¦ã»2ç³»çµ±æ¤è¨¼ PASSï¼ã»è£é¡ã­ã« â å¨æ°åæ çç¾ 0"
- path: research/experiments/three-row-q4-enumeration-20261121/output/family_sweep_23_27.jsonl
  role: data
  note: "family (3,3,a) 9ãã­ãã¡ã¤ã«æ§é å®å¨æ¢ç´¢: m=23 é½æ§å¯¾ç§ï¼witness åçºè¦ï¼ã»m=24..27 Ã Yâ{0,1,2} å¨ 0 witness"
- path: research/experiments/three-row-q4-enumeration-20261121/output/dx_sweep_24_27.jsonl
  role: data
  note: "fast 13ãã­ãã¡ã¤ã«ï¼(3,a,b) ç½®æ + (2,2,2)ï¼: m=24..27 å¨ count 0ï¼52/52ï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/output/closure_check_13_27.jsonl
  role: data
  note: "crossing-supply è£é¡ã«ãã lemma 41ãã­ãã¡ã¤ã«ç®è¡ã­ã«å°å¸³ï¼D(m)=Î£(mâráµ¢) > 2Â·nDefÂ·C(k,3)ã»mâ¥22 ã§41/41ã»m=4..12 ã§å¨æ°åæã¨çç¾ 0 ã validateï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/output/ext28plus/family_sweep_28_31.jsonl
  role: data
  note: "ext28plus æ¡å¼µ: m=28..31 family (m,Y) éè¨12è¡ï¼chunk ia åºéãªã¹ãã»configs/safe/deep åã»a0/a1/a2 å¨0ï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/output/ext28plus/dx_sweep_28_31.jsonl
  role: data
  note: "ext28plus æ¡å¼µ: fast 13ãã­ãã¡ã¤ã« Ã m=28..31 å¨ count 0ï¼52è¡ï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/output/ext28plus/crossval_summary_ext28_31.json
  role: data
  note: "ext28plus æ¤è¨¼ç·æ¬: åå²å®å¨æ§ï¼ia åºé exactly-onceã»configs å C(m,3)Â²ï¼ã»family/fast å¨0ã»éå 41/41ã»m=23 é½æ§å¯¾ç§ä¸è´ã®å¨æ¤æ» PASSï¼åä¸ dir ã® agg_chunks.py ãçæï¼"
- path: research/log/2026-11-21-three-row-q4-enumeration-m28-single-owner-note.md
  role: log
  note: "mâ¥28 æ¡å¼µã®åä¸ãªã¼ãã¼å®£è¨ï¼2026-11-21T08:38Zã»å®£è¨æ HEAD f57060f8ã»åºç commit e9c3cd86ã»åå¥æ¡ä»¶5é ç®ï¼"
- path: research/log/2026-11-21-three-row-q4-m28ext-session-log.md
  role: log
  note: "ext28plus ã»ãã·ã§ã³ logï¼æå¼å®è¡è¨é²ã»chunk éè¨ã»éç¨æè¨ã»æ¬¡èª²é¡ mâ¥32 æ²»å·æ¡å¼µï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/scripts/wsearch34.js
  role: verifier
  note: "family (3,3,a) åè¡¨æ§é å®å¨æ¢ç´¢å¨ï¼md5 526cf1c3ã»æçµæ­£æ¬ commit 01ac240cï¼"
- path: research/experiments/three-row-q4-enumeration-20261121/scripts/dx34.js
  role: verifier
  note: "def-mode åæå¨ direct/fastï¼md5 b02235a9ã»fast ã¯ familyã»(3,a,b)ã»(2,2,2) ã circle-class è¡¨ã§å³å¯å¦çã»selftest m=4..12 ã§ direct == fastï¼"
- path: research/experiments/three-row-q4-m32plus-20261213/README.md
  role: proof
  note: "P(32) åæéåã®ä¸»å¼µã»æ²»å·ï¼pinned æå°ããã wsearch34p.js + 2èªãã¹ã¯ç§»æ¤ wsearch34x.jsï¼ã»è¼æ­£ãã§ã¼ã³ã»éçã®éç¤ºï¼2026-12-13ã»åä¸ãªã¼ãã¼å®£è¨ 61e64f14ã»0625z fast laneï¼"
- path: research/experiments/three-row-q4-m32plus-20261213/output/agg_32.json
  role: data
  note: "m=32 éè¨: family 9/9 zeroï¼åãã£ã³ã¯ configs 24,601,600ã»safe 20,128,710ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼pinned==xword äº¤åä¸è´ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/experiments/three-row-q4-m32plus-20261213/scripts/wsearch34x.js
  role: verifier
  note: "2èª (lo,hi) int32 ãã¹ã¯ç§»æ¤çï¼mâ¤63ï¼ã»fast222 t7 ãã¼ãã«ã¯ãªã³ã¶ãã©ã¤åï¼å¤ã¯åä¸ï¼ã»mâ¥33 æå¼ã®æ²»å·"
- path: research/experiments/three-row-q4-m33plus-20261215/README.md
  role: proof
  note: "P(33) åæéåã®ä¸»å¼µã»æ²»å·ï¼2èªã¨ã³ã¸ã³åç¬ã»mâ¥33 é©å¿çéè¨å¨ agg_m33plus.pyï¼ã»è¼æ­£ã»ç°å¢ãªã»ãã2åã®éç¤ºï¼2026-12-15ã»0625z fast lane ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m33plus-20261215/output/agg_33.json
  role: data
  note: "m=33 éè¨: family 9/9 zeroï¼åãã£ã³ã¯ configs 3,720,992ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/experiments/three-row-q4-m33plus-20261215/scripts/agg_m33plus.py
  role: verifier
  note: "mâ¥33 é©å¿çéè¨å¨ï¼fast 13 ã 2èªã¨ã³ã¸ã³åç¬ã§æ¤è¨¼ã»pinned äº¤åã¯ mâ¤32 è¼æ­£ç³»è­ã§æä¿ã¨éç¤ºï¼"
- path: research/log/2026-12-15-three-row-q4-m33plus-session-log.md
  role: log
  note: "m=33 ã»ãã·ã§ã³ logï¼ç°å¢ãªã»ãã2åããã®åæ§ç¯ã»åæå¼ã»è¼æ­£ã»åºçè¨é²ã»æ®èª²é¡ m=34..68ï¼"
- path: research/experiments/three-row-q4-m34plus-20261215/README.md
  role: proof
  note: "P(34) åæéåã®ä¸»å¼µã»æ²»å·ï¼m33plus åºççã¨ byte-identicalã»agg_m33plus.py ã¯å¼æ°34ã§ãã®ã¾ã¾åä½ï¼ã»è¼æ­£ã»å®è¡è¨é²ï¼2026-12-15ã»0625z fast lane ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m34plus-20261215/output/agg_34.json
  role: data
  note: "m=34 éè¨: family 9/9 zeroï¼åãã£ã³ã¯ configs 4,476,032 = 748Â·5984ã»safe 29,669,840/(m,Y)ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/log/2026-12-15-three-row-q4-m34plus-session-log.md
  role: log
  note: "m=34 ã»ãã·ã§ã³ logï¼åæ§ç¯ã»æå¼ã»è¼æ­£ã»åºçè¨é²ã»æ®èª²é¡ m=35..68ï¼"
- path: research/experiments/three-row-q4-m35plus-20261215/README.md
  role: proof
  note: "P(35) åæéåã®ä¸»å¼µã»æ²»å·ï¼m34plus åºççã¨ byte-identicalã»agg_m33plus.py ã¯å¼æ°35ã§ãã®ã¾ã¾åä½ï¼ã»è¼æ­£ã»å®è¡è¨é²ã¨å®è¡æé/deep è¨æ°ã®è¦³å¯ï¼2026-12-15ã»0625z fast lane ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m35plus-20261215/output/agg_35.json
  role: data
  note: "m=35 éè¨: family 9/9 zeroï¼å(m,Y) configs 42,837,025 = 6545Â²ã»safe 35,697,926ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/log/2026-12-15-three-row-q4-m35plus-session-log.md
  role: log
  note: "m=35 ã»ãã·ã§ã³ logï¼m=34 åºçã«å¼ãç¶ãåä¸ã»ãã·ã§ã³ã»æå¼ã»è¦³å¯ã»åºçè¨é²ã»æ®èª²é¡ m=36..68ï¼"
- path: research/experiments/three-row-q4-m36plus-20261215/README.md
  role: proof
  note: "P(36) åæéåã®ä¸»å¼µã»æ²»å·ï¼m35plus åºççã¨ byte-identicalã»agg_m33plus.py ã¯å¼æ°36ã§ãã®ã¾ã¾åä½ï¼ã»ç°å¢ãªã»ãã1åã®éç¤ºã»è¼æ­£ã»å®è¡è¨é²ï¼2026-12-15ã»0625z fast lane ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m36plus-20261215/output/agg_36.json
  role: data
  note: "m=36 éè¨: family 9/9 zeroï¼å(m,Y) configs 50,979,600 = 7140Â²ã»safe 42,712,794ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/log/2026-12-15-three-row-q4-m36plus-session-log.md
  role: log
  note: "m=36 ã»ãã·ã§ã³ logï¼m=34/35 åºçã«å¼ãç¶ãåä¸ã»ãã·ã§ã³ã»ç°å¢ãªã»ãã1åããåæ§ç¯ã»åæå¼ã»åºçè¨é²ã»æ®èª²é¡ m=37..68ï¼"
- path: research/experiments/three-row-q4-m37plus-20261216/README.md
  role: proof
  note: "P(37) åæéåã®ä¸»å¼µã»æ²»å·ï¼m36plus åºççã¨ byte-identicalã»agg_m33plus.py ã¯å¼æ°37ã§ãã®ã¾ã¾åä½ï¼ã»fast è£å®å®äºã®éç¤ºã»è¼æ­£ã»å®è¡è¨é²ï¼2026-12-16ã»0625z fast lane ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m37plus-20261216/output/agg_37.json
  role: data
  note: "m=37 éè¨: family 9/9 zeroï¼å(m,Y) configs 60,372,900 = 7770Â²ã»safe 50,840,790ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/log/2026-12-16-three-row-q4-m37plus-session-log.md
  role: log
  note: "m=37 ã»ãã·ã§ã³ logï¼m=34/35/36 åºçã«å¼ãç¶ãåä¸ã»ãã·ã§ã³ã»fast è£å®ã®éç¤ºã»åºçè¨é²ã»æ®èª²é¡ m=38..68ï¼"
- path: research/experiments/three-row-q4-m38plus-20261216/README.md
  role: proof
  note: "P(38) åæéåã®ä¸»å¼µã»æ²»å·ï¼m37plus åºççã¨ byte-identicalã»agg_m33plus.py ã¯å¼æ°38ã§ãã®ã¾ã¾åä½ï¼ã»fast å¨13ãã­ãã¡ã¤ã«æååå²å®è¡ã®éç¤ºã»è¼æ­£ã»å®è¡è¨é²ï¼2026-12-16ã»0625z fast lane ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m38plus-20261216/output/agg_38.json
  role: data
  note: "m=38 éè¨: family 9/9 zeroï¼å(m,Y) configs 71,166,096 = 8436Â²ã»safe 60,217,638ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/log/2026-12-16-three-row-q4-m38plus-session-log.md
  role: log
  note: "m=38 ã»ãã·ã§ã³ logï¼m=34..37 åºçã«å¼ãç¶ãåä¸ã»ãã·ã§ã³ã»fast åå²å®è¡ã®å®ååã»åºçè¨é²ã»æ®èª²é¡ m=39..68ï¼"
- path: research/experiments/three-row-q4-m39plus-20261216/README.md
  role: proof
  note: "P(39) åæéåã®ä¸»å¼µã»æ²»å·ï¼m38plus åºççã¨ byte-identicalã»agg_m33plus.py ã¯å¼æ°39ã§ãã®ã¾ã¾åä½ï¼ã»fast å¨13ãã­ãã¡ã¤ã«æååå²å®è¡ã¨ driver åèµ agg_m32plus å¼ã³åºãã¨ã©ã¼ã®æåè£å®ã®éç¤ºã»è¼æ­£ã»å®è¡è¨é²ï¼2026-12-16ã»0625z fast lane ç¶ç¶å®è¡ï¼"
- path: research/experiments/three-row-q4-m39plus-20261216/output/agg_39.json
  role: data
  note: "m=39 éè¨: family 9/9 zeroï¼å(m,Y) configs 83,521,321 = 9139Â²ã»safe 70,993,626ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/log/2026-12-16-three-row-q4-m39plus-session-log.md
  role: log
  note: "m=39 ã»ãã·ã§ã³ logï¼m=38 åºçå¾ã®æ°ã»ãã·ã§ã³ã§ã¯ã¼ã¯ãã£ã¬ã¯ããªã GitHub åºççããåæ§ç¯ã»fast åå²å®è¡ã®å®åç¶ç¶ã»åºçè¨é²ã»æ®èª²é¡ m=40..68ï¼"
- path: research/experiments/three-row-q4-m40plus-20261216/README.md
  role: proof
  note: "P(40) åæéåã®ä¸»å¼µã»æ²»å·ï¼m39plus åºççã¨ byte-identicalã»agg_m33plus.py ã¯å¼æ°40ã§ãã®ã¾ã¾åä½ï¼ã»fast å¨13ãã­ãã¡ã¤ã«æååå²å®è¡ï¼ééãã­ãã¡ã¤ã«ã®300ç§ä¸éè¶éã«ä¼´ãããã¯ã°ã©ã¦ã³ã2ä¸¦åå®è¡+æ¤è¨¼å¾è¿½è¨ã®æ¡å¼µï¼ã¨ driver åèµ agg_m32plus å¼ã³åºãã®æ­£å¸¸å®è¡ã®éç¤ºã»è¼æ­£ã»å®è¡è¨é²ï¼2026-12-16ã»0625z fast lane ç¶ç¶å®è¡ã»åè¡claim commit ffc7b655ï¼"
- path: research/experiments/three-row-q4-m40plus-20261216/output/agg_40.json
  role: data
  note: "m=40 éè¨: family 9/9 zeroï¼å(m,Y) configs 97,614,400 = 9880Â²ã»safe 83,329,554ã»åå² exactly-once OKï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 killedã»MANIFEST-sha256 ã§å¨ãã¡ã¤ã« pin"
- path: research/log/2026-12-16-three-row-q4-m40plus-session-log.md
  role: log
  note: "m=40 ã»ãã·ã§ã³ logï¼m=39 åºçå¾ã®æ°ã»ãã·ã§ã³ã§ã¯ã¼ã¯ãã£ã¬ã¯ããªã GitHub åºççããåæ§ç¯ã»åè¡claimã»fast åå²å®è¡ã®ããã¯ã°ã©ã¦ã³ãæ¡å¼µã»åºçè¨é²ã»æ®èª²é¡ m=41..68ï¼"
scope: "'æéæ©æ¢°æ¤è¨¼: (SAT å´ã»kissat 4.0.4 linux-amd64 md5 3a5eba830aa6008a604fcc9bbe99a325) 3Ãm q=4 å¹ 4..23 ã® def-mode SAT å¤å®ã¨ witnessãå¹ 4..8 ã®å¨æ°åé¡ã9å¹ã® census 2å®è£ä¸è´ãm=24 ã®è¡å63åå²å¨æ»ã«ãã witness-free å¤å®ï¼è¼æ­£1ä»¶å«ã35åå²ãã¼ã¹ã¯ç¬¬äºç°å¢ bit-exact åæ¤è¨¼ï¼ã(åæéåå´ã»SAT éä¾å­) 63ãã­ãã¡ã¤ã«å®å¨åå²ï¼family 9: wsearch34.js æ§é å®å¨æ¢ç´¢ / fast 13: dx34.js circle-class åæ / lemma 41: crossing-supply ç®è¡ã­ã«ï¼ã§ m=24..27 ãæå¼ãå¨ã¦ witness-free: P(25), P(26), P(27) ã¯ãã¡ãã®æ¹æ³ã®ã¿ã§ç¢ºå®ã»P(24) ã¯ä¸¡æ¹æ³ã§ä¸è´ãext28plus æ¡å¼µï¼åä¸ pin scriptsã»m=30/31 ã¯ A-side chunk åå²ã»éè¨å¨ agg_chunks.py ãåºéã® exactly-once åå²ãconfigs å = C(m,3)Â²ããæ©æ¢°æ¤æ»ï¼ã§ m=28..31 ãæå¼ãå¨ã¦ witness-free: P(28), P(29), P(30), P(31) ã¯åæéåã®ã¿ã§ç¢ºå®ãm=32 ã¯ 2026-12-13 ã«åæéåï¼three-row-q4-m32plus-20261213ã»pinned æå°ãããç wsearch34p ã¨ 2èªãã¹ã¯ç§»æ¤ç wsearch34x ã®äº¤åä¸è´ã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(32)ï¼ãm=33 ã¯ 2026-12-15 ã«åæéåï¼three-row-q4-m33plus-20261215ã»2èªã¨ã³ã¸ã³åç¬ãpinned ã¯ mâ¥33 ã§åççã«å®è¡ä¸è½ãã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(33)ï¼ãm=34 ã¯ 2026-12-15 ã«åæéåï¼three-row-q4-m34plus-20261215ã»2èªã¨ã³ã¸ã³åç¬ãpinned ã¯ mâ¥33 ã§åççã«å®è¡ä¸è½ãã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(34)ï¼ãm=35 ã¯ 2026-12-15 ã«åæéåï¼three-row-q4-m35plus-20261215ã»2èªã¨ã³ã¸ã³åç¬ã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(35)ï¼ãm=36 ã¯ 2026-12-15 ã«åæéåï¼three-row-q4-m36plus-20261215ã»2èªã¨ã³ã¸ã³åç¬ã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(36)ï¼ãm=37 ã¯ 2026-12-16 ã«åæéåï¼three-row-q4-m37plus-20261216ã»2èªã¨ã³ã¸ã³åç¬ã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(37)ï¼ãm=38 ã¯ 2026-12-16 ã«åæéåï¼three-row-q4-m38plus-20261216ã»2èªã¨ã³ã¸ã³åç¬ã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(38)ï¼ãm=39 ã¯ 2026-12-16 ã«åæéåï¼three-row-q4-m39plus-20261216ã»2èªã¨ã³ã¸ã³åç¬ã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(39)ï¼ãm=40 ã¯ 2026-12-16 ã«åæéåï¼three-row-q4-m40plus-20261216ã»2èªã¨ã³ã¸ã³åç¬ã»family 9/9ã»fast 13/13ã»lemma 41/41 å¨ zero/killedã»åå²å®å¨æ§æ©æ¢°æ¤æ»ï¼ã§æå¼ãã witness-freeï¼P(40)ï¼ãmâ¥41 ã¯æªæå¼ã§ããä¸åä¸»å¼µããªããä¸ç 69 ã¯ K0024 å¼ç¨ãæ¨æº 11Ã11 ç©ºç¤ç­ã«ã¯ç¡é¢ä¿ãP(25) ã¯ 2026-11-28 ã« SAT è¡ååå²ï¼m25-partition kitã»row-k 4 + row-sum 12ããã¡ (3,2,3)/(2,3,3) ã¯ leftmost-column 25åå²ãã§å¨63 triple UNSATã»closure pending/uncovered 0ã»è¼æ­£ bit-exactï¼ã§ç¬ç«åç¢ºèªãã 2æ¹æ³ä¸è´ãP(26) ã 2026-11-28 ã«åä¸ã® SAT è¡ååå²ï¼m26-partition kitã»(3,2,3)/(2,3,3) ã¯ leftmost-column 26åå²ã»å¨63 triple UNSATã»closure pending/uncovered 0ï¼ã§ç¬ç«åç¢ºèªãã 2æ¹æ³ä¸è´ãP(28) ã 2026-11-28 ã«åä¸ã® SAT è¡ååå²ï¼m28-partition kitã»(3,2,3)/(2,3,3) ã¯ leftmost-column 28åå²ã»å¨63 triple UNSATã»closure pending/uncovered 0ã»æ±ºå®æ§ä»£è¡¨2ä»¶ bit-exactï¼ã§ç¬ç«åç¢ºèªãã 2æ¹æ³ä¸è´ãP(27) ã 2026-11-28 ã«åä¸ã® SAT è¡ååå²ï¼m27-partition kitã»(3,2,3)/(2,3,3) ã¯ leftmost-column 27åå²ã»å¨63 triple UNSATã»closure pending/uncovered 0ï¼ã§ç¬ç«åç¢ºèªãã 2æ¹æ³ä¸è´ãP(24..28) ã®5å¹ã¯ãã¹ã¦ä¸¡æ¹æ³ä¸è´ã'"
evidence: "'SAT å´: åå¹ã®å¤å®ã¯æ±ºå®è«ç kissat runã»witness ã¯ 2ç³»çµ±ç¬ç«æ¤è¨¼ (sat.js verifyConfig + verify34.pyã»21/21 PASSãä¸­å¤®è¡ç³»20+å¤å´è¡ç³»1ã»witness 794åã®ç¬ç«äº¤å·®æ¤æ»ã¯ parity_lemmas.py ã§æ©æ¢°ç¢ºèªã)ã»m=4..8 ã§ã¯ç¬ç«å¨æ°åæ (brute34.py) ãæ¬ ææ¥µå¤§ã®å­å¨ä»¶æ°ã¾ã§ä¸è´ãm=23 ã¯ä¸­å¤®è¡ç³» row-split ã¨å¤å´è¡ç³»è¡ååå²ã®ä¸¡é¢ã§å¤å®ãcensus ã¯ JS/Python 2å®è£ã§ 9å¹ byte-identicalãUNSAT å´: m=24 ã®è¡å63åå² ({0..3}^3 â (3,3,3)) ã¯ row-k piece (sat3) 4ä»¶ + row-sum piece (sat4) 12ä»¶ã®è¨16ä»¶ã§ exactly-once è¢«è¦ (partition_closure.py æ©æ¢°æ¤æ»ã»pending/uncovered 0) ãå¨ UNSATã»æ±ºå®æã¯ (2,3,3) rs=2,671,271 conflictsãå¨35åå²ãã¼ã¹+è¼æ­£1ä»¶ã¯ç¬¬äºç°å¢ã§ CNF åçæã»kissat åå®è¡ãã conflicts ãåºçå°å¸³ã¨ bit-exact ä¸è´ã»äº¤å·®ç¬¦å·å (m=24 lexH-only åå¤å® x2 UNSATã»m=23 Vé¡å rspec (3,3,2) äº¤å·®ã§åä¸ witness ååç¾) ã§ verdict ä¸è´ãS/X/Y ããªãã£è£é¡ã¯æéå°ä½åæã§æ©æ¢°å®è¨¼æã»è¢«è¦åå®¶æ identity ã¯ exact-rational 2,124 checks 0 mismatchãåæéåå´: m=24..27 ã§ fast 52/52 count 0ã»family 12æå¼ 0 witnessã»lemma 41/41 ç®è¡ã­ã«(mâ¥22)ãæ¤è¨¼ãã§ã¼ã³ (crossval_summary.json overall PASS): dx34 direct â¡ brute34.py m=4..8 å¨ãã­ãã¡ã¤ã«ä¸è´ï¼def totals 182/674/1724/4607/11542ï¼ã»fast â¡ direct m=4..12ï¼selftestã»mismatch 0ï¼ã»wsearch34 â¡ brute family 15å®è¡ä¸è´ã»m=23 é½æ§å¯¾ç§ witness ã¯ sat.js verifyConfig + witness_check.py (æ´æ°è¡åå¼) ã®2ç³»çµ± PASS ãã¤åè¡åºç wit_3x23_outer_4 ã¨ç³éå byte-exact åçºè¦ã»è£é¡ã­ã«å°å¸³ã¯ m=4..12 å¨æ°åæã¨çç¾ 0ãext28plus: family 12æå¼ï¼m=28/29 ã¯å¨å1å®è¡ã»m=30 ã¯2chunkã»m=31 ã¯3chunkã»a è¨æ° 0ã»åå²å®å¨æ§ã¯ crossval_summary_ext28_31.json ãå¨æ¤æ» PASSï¼ã»fast 52/52 count 0ã»éåå°å¸³ m=28..31 ã¯41/41 closedã»m=23 é½æ§å¯¾ç§ã¯æ¡å¼µç°å¢ã§ãåä¸ witness 2ä»¶ï¼configs 3136441ï¼ãåçºè¦ãã¦è¼æ­£ãm32plus: family 9/9 zeroï¼3YÃ3ãã£ã³ã¯ã»configs ç·å 221,414,400 = 9Â·C(32,3)Â²ã»agg_m32plus.py ã exactly-once ã¨ pinned==xword fast äº¤åãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroã»closure 41/41 closedã»è¼æ­£ã¯ m=23 å¯¾ç§ã»m=28 published ä¸è´ã»selftest m=8/12ã»fast m=11/12 éé¶ã«ã¦ã³ãä¸è´ãm33plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 89,303,808 = 3Â·C(33,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 closedã»è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ï¼witness ç³éåå«ã published ã¨ä¸è´ï¼ã»selftest m=8ãm34plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 107,424,768 = 3Â·C(34,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 closedã»è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ï¼witness ç³éåå«ã published ã¨ä¸è´ï¼ã»selftest m=8ãm35plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 128,511,075 = 3Â·C(35,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 closedã»è¼æ­£ã¯åä¸ã»ãã·ã§ã³ã® m=23 é½æ§å¯¾ç§ã»selftest m=8ãm36plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 152,938,800 = 3Â·C(36,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»closure 41/41 closedã»è¼æ­£ã¯ç°å¢ãªã»ããå¾åå®æ½ã® m=23 é½æ§å¯¾ç§ã»selftest m=8ãm37plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 181,118,700 = 3Â·C(37,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ã»ç¬¬13ãã­ãã¡ã¤ã«(2,2,2)ã¯300ç§ä¸éã«ãã12/13å®äºå¾ã«åç¬è£å®ã»exactly-once ã¯ jq ç¢ºèªï¼ã»closure 41/41 closedã»è¼æ­£ã¯åä¸ã»ãã·ã§ã³ï¼ãªã»ããå¾åå®æ½ï¼ã® m=23 é½æ§å¯¾ç§ã»selftest m=8ãm38plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 213,498,288 = 3Â·C(38,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ã»å¨13ãã­ãã¡ã¤ã«æååå²å®è¡ãdriver åèµã«ã¼ãã¨åä¸ã³ãã³ããã»exactly-once ã¯è¡æ°13ã¨ profiles13.txt å¯¾å¿ã§ç¢ºèªï¼ã»closure 41/41 closedã»è¼æ­£ã¯åä¸ã»ãã·ã§ã³ï¼ãªã»ããå¾åå®æ½ï¼ã® m=23 é½æ§å¯¾ç§ã»selftest m=8ãm39plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 250,563,963 = 3Â·C(39,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ã»å¨13ãã­ãã¡ã¤ã«æååå²å®è¡ãdriver åèµã«ã¼ãã¨åä¸ã³ãã³ããã»exactly-once ã¯è¡æ°13ã¨ profiles13.txt å¯¾å¿ã§ç¢ºèªï¼ã»closure 41/41 closedã»è¼æ­£ã¯åä¸ã»ãã·ã§ã³ï¼ã¯ã¼ã¯ãã£ã¬ã¯ããªåæ§ç¯å¾åå®æ½ï¼ã® m=23 é½æ§å¯¾ç§ã»selftest m=8ãm40plus: family 9/9 zeroï¼3YÃ8ãã£ã³ã¯ã»configs ç·å 292,843,200 = 3Â·C(40,3)Â²ã»agg_m33plus.py ã exactly-once ãæ©æ¢°æ¤æ»ï¼ã»fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ã»å¨13ãã­ãã¡ã¤ã«æååå²å®è¡ãééãã­ãã¡ã¤ã«ã¯300ç§bashä¸éè¶éã®ããããã¯ã°ã©ã¦ã³ã2ä¸¦åå®è¡+ãã³ãã©ãªæ¤è¨¼å¾ã®è¿½è¨ãã»exactly-once ã¯è¡æ°13ã¨ profiles13.txt diff ä¸è´ã§ç¢ºèªï¼ã»closure 41/41 closedã»è¼æ­£ã¯åä¸ã»ãã·ã§ã³ï¼ã¯ã¼ã¯ãã£ã¬ã¯ããªåæ§ç¯å¾åå®æ½ï¼ã® m=23 é½æ§å¯¾ç§ã»selftest m=8ã»ä¸¦èµ°0100zå®è¡ã¨ã®ç¬ç«äº¤åæ¤è¨¼æç«ï¼fe757a40ã»å¨è¨æ°ä¸è´ï¼ã'"
---

# 3Ãmã»q=4 è¡æ¬ ææ¥µå¤§ witness band â M_{3,4} â [24, 69]

## ä¸»å¼µ

å®å®åé·ã¯ M_{w,q} = least m0 such that P(m) for all m >= m0ã
P(m) âºã3Ãm ã®å¨æ¥µå¤§å®å¨éç½®ãã¡ããã© (qâ1)Â·3 = 9 ç³ãï¼K1177 ã¨åä¸ã®å®å¼åï¼ã

1. **witness band m â {4,...,23}**: åå¹ã§è¡æ¬ æï¼ããè¡ â¤ 2 ç³ï¼ãã¤æ¥µå¤§ãªå®å¨éç½®ã
   å­å¨ããï¼def-mode SATã»å¨å¹æ±ºçã»INDET 0ï¼ãwitness ç³æ°ã¯ m=4: 5ã»m=5: 6ã»
   m â¥ 6: 8ï¼= æºå®¹éâ1ã»è¡å (3,3,2) ã®ç½®æï¼ã**M_{3,4} â¥ 24ã**
   m=4..22 ã¯ plain ç¬¦å·åã®å®çç CNFã**m=23 ã¯ä¸è¶³è¡åºå®ã® row-split é¨ååé¡**
   ï¼--rowY=1ã»ä¸­å¤®è¡æ¬ æ + --lex=Hã»è¡ãä¿å­ããåé¡æ å¯¾ç§°æ§ã¨ã®ä½µç¨ã¯å¥å¨ã»
   SAT 471,357 conflicts@106.83sï¼ã§å¤å®ãæ½åº witnessï¼8ç³ã»rows [3,2,3]ï¼ã¯
   plain board ä¸ã§ sat.js verifyConfig (ok) + verify34.py (pass) ãç´æ¥éãããã
   band ä¸»å¼µã¯ witness èªèº«ã«ç«èãé¨ååé¡ã®æå³è«ã«ã¯ä¾å­ããªãã
   m=23 ã®å¤å´è¡ç³»ï¼è¡0æ¬ æã»(2,3,3)å 8ç³ rows [2,3,3]ã»wit_3x23_outer_4ï¼ã
   è¡ååå² sat4 (2,3,3) piece SATï¼1,004,683 conflictsï¼ã§å¤å®ããwitness ã¯
   ä¸¡ç³»çµ±æ¤è¨¼ PASSã**ä¸¡è¡ç³»ã¨ã m=23 ã¾ã§ witness ãå­å¨ããã**
2. **m=24..40 ã¯ witness-freeï¼P(24), â¦, P(40)ï¼**: m=24 ã¯è¡ååå²ï¼3è¡ã®ç³æ° (a,b,c) â {0..3}^3 â
   (3,3,3) ã® 63 triple ã exactly-once ã«è¢«è¦ï¼ã§æå¼ãããrow-k pieceï¼sat3ã»
   ä¸è¶³è¡ã®ç³æ° k â {0,1} ãå±æãã 4 ã°ã«ã¼ã Ã(H,Vé¡å)=4ä»¶ãrowY=1ç³»2ä»¶+é£æ¥
   è¡çº¦æãªãã®å¯¾è§é¡å2ä»¶ãâ¦å®éã®æ§æã¯ãããããã®è¡ãç³æ° â¤ 1ããæ®ºã 4 piece
   ï¼ãåè¡ 2..3 ç³ãã¤ 3è¡å â  9ãã rspec å®å¨æå®ã§æ®ºã 12 piece ã® 16 ä»¶ã§
   63 triple ã exactly-once è¢«è¦ï¼partition_closure.py å°å¸³ã»pending/uncovered 0ï¼ã
   å¨ 16 piece ã UNSATï¼æ±ºå®æ (2,3,3) 2,671,271 conflicts@476sã»Vé¡å (3,3,2)
   ãåå¤ï¼â m=24 ã® 3Ã24 æ¿ã«è¡æ¬ æãã¤æ¥µå¤§ãªå®å¨éç½®ã¯å­å¨ããªããã¨ã«å ãã
   **SAT ã«ä¾å­ããªãç¬ç«ã®åæéåï¼ç¬¬äºæ¹æ³ï¼ã m=24..27 å¨å¹ãç¢ºå®ãã**
   ãthree-row-q4-enumeration-20261121ã: å®å¨éç½®ã®åè¡åç³æ° â¤ 3ï¼æ°´å¹³ç¦æ­¢æ²ç·ï¼ãã
   æ¬ ææ¥µå¤§ã®è¡ãã­ãã¡ã¤ã«ã¯ (r0,r1,r2) â {0..3}Â³ â {(3,3,3)} ã® 63 éããããã
   familyï¼9: 2è¡æºæ¯ã»æ®ãè¡ a â {0,1,2}ã»wsearch34.js åè¡¨æ§é å®å¨æ¢ç´¢ï¼/
   fastï¼13: (3,a,b) ç½®æ 12 + (2,2,2)ã»dx34.js fast circle-class åæï¼/
   lemmaï¼41: ç³æ°å k â¤ 5ã»crossing-supply è£é¡ D(m) > 2Â·nDefÂ·C(k,3) ã®ç®è¡ã­ã«ã»
   m â¥ 22 ã§41/41ï¼ã« exactly-once åå²ããm=24..27 ã§ familyã»fast ã¨ãå¨ 0
   ï¼family: 12æå¼å¨ 0 witnessã»fast: 52/52 count 0ï¼ããã£ã¦
   **witness bandï¼æ¬ ææ¥µå¤§ã®å­å¨å¹ï¼ã¯ã¡ããã© {4,...,23} ã§çµç«¯**ãã
   P(24) ã¯ SAT åå²ã¨åæéåã® 2 æ¹æ³ã§ä¸è´ãP(25), P(26), P(27) ã¯
   åæéååç¬ã§ç¢ºå®ï¼æ°è¦ï¼ãext28plus æ¡å¼µï¼å®£è¨ e9c3cd86ã»åä¸ pin
   scriptsã»m=30/31 ã¯ A-side chunk åå²ã»åæ¢±éè¨å¨ agg_chunks.py ã
   exactly-once åå²ãconfigs å = C(m,3)Â²: m=30 16,483,600ã»m=31 20,205,025ãã
   æ©æ¢°æ¤æ»ï¼ã m=28..31 ãåæ§ã«æå¼ã P(28), P(29), P(30), P(31) ã
   åæéååç¬ã§ç¢ºå®ããï¼family 12æå¼ã»fast 52è¡å¨0ã»éå 41/41ï¼ã
   **è¿½è¨ (2026-11-28): P(25) ã¯ SAT è¡ååå²ï¼three-row-q4-m25-partition-20261128ã»
   åä¸ãªã¼ãã¼å®£è¨ 02307f675ï¼ã§ç¬ç«ã«åç¢ºèªããã**: m=24 ã¨åä¸ã® row-k 4ä»¶ +
   row-sum 12ä»¶åå²ã§å¨63 triple UNSATã»exactly-once è¢«è¦ï¼closure æ©æ¢°æ¤æ»
   pending 0 / uncovered 0ï¼ãéã (3,2,3)/(2,3,3) ã¯æ°è¦ leftmost-column 25åå²æ²»å·
   ï¼split_piece.pyï¼ã§æ±ºçï¼åè¨ 2,468,531 / 2,988,508 conflictsã»25/25 UNSATï¼ã
   **P(25) ã¯ P(24) ã¨åãã 2æ¹æ³ä¸è´** ã«ãªã£ããè¼æ­£ (3,23,4) rowY=1 lexH
   SAT 471,357 conflicts bit-exactã»witness 2ç³»çµ±æ¤è¨¼ PASSãmâ¥26 ã®æ°å¹ä¸»å¼µãªãã
   **è¿½è¨2 (2026-11-28): P(26) ãåä¸ã® SAT è¡ååå²
   ï¼three-row-q4-m26-partition-20261128ï¼ã§ç¬ç«ç¢ºèª**: row-k 4ä»¶ + row-sum 10ä»¶ +
   (3,2,3)/(2,3,3) ã® leftmost-column 26åå²ï¼åè¨ 2,727,793 / 3,222,643 conflictsã»
   26/26 UNSATï¼ã§å¨63 triple UNSATã»closure pending 0 / uncovered 0ã»
   å¨ãã¼ã¹åè¨ 6,538,493 conflictsã»ä»£è¡¨2ä»¶ã®åå®è¡ã§ conflicts bit-exactã
   **P(26) ã 2æ¹æ³ä¸è´** ã«ãªã£ããmâ¥27 ã®æ°å¹ä¸»å¼µãªãã
   **è¿½è¨3 (2026-11-28): P(28) ãåä¸ã® SAT è¡ååå²
   ï¼three-row-q4-m28-partition-20261128ã»ç¶ç¶åä¸ãªã¼ãã¼å®£è¨ cfcdffdeï¼ã§
   ç¬ç«ç¢ºèª**: row-k 4ä»¶ + row-sum 10ä»¶ + (3,2,3)/(2,3,3) ã®
   leftmost-column 28åå²ï¼åè¨ 3,364,388 / 4,220,958 conflictsã»28/28 UNSATã»
   ä¸¡å®¶æ c27 ã¯ lex å¶ç´ã§å³æ UNSATï¼ã§å¨63 triple UNSATã»closure pending 0 /
   uncovered 0ã»å¨ãã¼ã¹åè¨ 8,381,193 conflictsã»ä»£è¡¨2ä»¶ï¼s233_c11ã»(2,2,2)ï¼ã®
   åå®è¡ã§ conflicts bit-exactãè¼æ­£ã¯ m=26 å¨16 CNF md5 16/16 ä¸è´ + ä»£è¡¨4ç
   conflicts 4/4 bit-exactã**P(28) ã 2æ¹æ³ä¸è´** ã«ãªã£ãï¼P(29..31) ã¯
   åæéååç¬ã®ã¾ã¾ï¼ãmâ¥29 ã®æ°å¹ä¸»å¼µãªãã
   **è¿½è¨4 (2026-11-28): P(27) ãåä¸ã® SAT è¡ååå²
   ï¼three-row-q4-m27-partition-20261128ã»åä¸ãªã¼ãã¼å®£è¨ 65e22558ï¼ã§
   ç¬ç«ç¢ºèª**: row-k 4ä»¶ + row-sum 10ä»¶ + (3,2,3)/(2,3,3) ã®
   leftmost-column 27åå²ï¼åè¨ 2,882,830 / 3,693,193 conflictsã»27/27 UNSATã»
   ä¸¡å®¶æ c26 ã¯ lex å¶ç´ã§å³æ UNSATã0 conflictsãï¼ã§å¨63 triple UNSATã»closure
   pending 0 / uncovered 0ã»å¨ãã¼ã¹åè¨ 7,236,053 conflictsã»
   æ±ºå®æ§åå®è¡ã§ conflicts bit-exactãè¼æ­£ã¯ m=26 å¨16 CNF md5 16/16
   byte-exactã**P(27) ã 2æ¹æ³ä¸è´ã«ãªããP(24..28) ã®5å¹ãã¹ã¦ã
   SAT åå²ã¨åæéåã®ä¸¡æ¹æ³ã§ç¢ºå®**ããï¼P(29..31) ã¯åæéååç¬ã®ã¾ã¾ï¼ã
   mâ¥29 ã®æ°å¹ä¸»å¼µãªãããªã m27 kit ã¯ 2026-11-28 ã«åºçç ´æ
   ï¼ddbe1392ã»äºéã¨ã³ã³ã¼ã mojibake ã¨æåãè»¢åæå·ã»2ãã¡ã¤ã«ã¯ raw 404ï¼
   ãæ¤åºããã8ã³ãããï¼5e03ad29, 07d32e0e, 751d9046, 3e83f45b, dfc8b856,
   2fe61d9e, 98f9bcd2, d4979501ï¼ã§å¨ãã¡ã¤ã«ã byte-CRC æ¤è¨¼ã®ããä¿®å¾©ã»
   commit-pinned fetch-back æ¤è¨¼æ¸ã¿ã§ãããã¨ãéç¤ºããã¦ããã
   - **m=29 å¢åï¼2026-11-28ã»ç¶ç¶åä¸ãªã¼ãã¼å®£è¨ 400f7e86ã»kit
     three-row-q4-m29-partition-20261128ï¼**: åä¸ 63 è¡ååå²ã§å¨ triple UNSAT
     ï¼72å®è¡ã»åè¨ 8,915,494 conflictsã»(3,2,3)/(2,3,3) ã¯ leftmost-column 29åå²ã
     æ±ºå®æ§ä»£è¡¨2ä»¶ bit-exactã»éå decided 63 / pending 0 / uncovered 0ï¼ã
     **P(29) ã 2æ¹æ³ä¸è´ã«ãªããP(24..29) ã®6å¹ãã¹ã¦ã SAT åå²ã¨åæéåã®
     ä¸¡æ¹æ³ã§ç¢ºå®**ï¼P(30), P(31) ã¯åæéååç¬ã®ã¾ã¾ï¼ãmâ¥30 ã®æ°å¹ä¸»å¼µãªãã
     éç¤º: m=29 ã® s:3,2,2 ãã¼ã¹çã¯æ¬ç°å¢ã§ 107sï¼272,177 conflictsã»æ±ºå®ã»UNSATï¼ã
   **è¿½è¨5 (2026-12-13): P(32) ãåæéåã§ç¢ºå®ï¼three-row-q4-m32plus-20261213ã»
   åä¸ãªã¼ãã¼å®£è¨ 61e64f14ã»0625z fast laneï¼**: pinned wsearch34.js ã® mâ¤31
   ä¸éã®åå ã¯ JS int32 ã§ (1<<32)â1 === 0 ã¨ãªããªã¼ãã¼ãã­ã¼ã®ã¿ã§ããããã
   æå°ãããç wsearch34p.jsï¼å½è©²ç®æã®ã¿ä¿®æ­£ã»ä»ã¯ byte-identicalï¼ã§ m=32 ã
   ç´æ¥æå¼ãããããã¦å¨è¡ãã¹ã¯ã (lo,hi) 2èª int32 ã§è¡¨ç¾ããå¿ å®ç§»æ¤ç
   wsearch34x.jsï¼mâ¤63ã»fast222 ã® t7 ãã¼ãã«ã¯ãªã³ã¶ãã©ã¤åã»å¤ã¯åä¸ï¼ã
   ä½æãã¦ m=32 ã§ pinned/xword äº¤åä¸è´ãæ©æ¢°æ¤æ»ãããfamily 9/9 zero
   ï¼Yâ{0,1,2}Ã3ãã£ã³ã¯ã»åãã£ã³ã¯ configs 24,601,600 = C(32,3)Â² = 4,960Â²ã»
   safe 20,128,710ã»åå² exactly-once å®å¨æ§ OKï¼ã»fast 13/13 zeroï¼pinned==xword
   äº¤åä¸è´ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ãè¼æ­£ã¯ m=23 é½æ§
   å¯¾ç§ï¼configs 3,136,441ã»witness 2ä»¶ã®ç³éåã published ã¨ä¸è´ï¼ã»m=28 Y=0
   published å¨ãã£ã¼ã«ãä¸è´ã»selftest m=8/12ã»fast 13ãã­ãã¡ã¤ã« m=11/12/28
   ã®éé¶ã«ã¦ã³ãå«ã published ã¨å®å¨ä¸è´ã**P(32) ã¯åæéååç¬ã§ç¢ºå®**
   ï¼P(30..32) ã¯åæéååç¬ï¼ãmâ¥33 ã®æ°å¹ä¸»å¼µãªãã
   ãã ã P ã¯åèª¿ã§ãªãï¼m=31 witness-free ã§ã mâ¥32 ã§ã® witness å¾©æ´»ã¯å¦å®
   ãããªãï¼ã**M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: M=24 âº P(m) ã m â¥ 32 ã§ããã¹ã¦
   æç«ãæ®ãä¸ç¢ºå®å¹ã¯ 33..68 ã® 36 å¹ã®æå¼ã§ããï¼mâ¥33 ã¯ wsearch34x.js
   2èªãã¹ã¯çã§æå¼å¯è½ã»fast ãã­ãã¡ã¤ã«ã¯ xword åç¬ãpinned ã¯ mâ¥33 ã§
   åççã«å®è¡ä¸è½ãï¼ã
   **è¿½è¨6 (2026-12-15): P(33) ãåæéåã§ç¢ºå®ï¼three-row-q4-m33plus-20261215ã»
   0625z fast lane ç¶ç¶å®è¡ï¼**: mâ¥33 ã¯ pinned 32bit ã¨ã³ã¸ã³ãåççã«å®è¡ä¸è½
   ãªãã 2èªã¨ã³ã¸ã³åç¬ã§æå¼ããï¼wsearch34x.js/dx34x.js ã¯ m32plus ã­ãã
   åºççã¨ byte-identicalã»sha256 pinãfast 13 ãã­ãã¡ã¤ã«ã® pinned äº¤åã¯
   mâ¤32 è¼æ­£ç³»è­ãéé¶ã«ã¦ã³ãå«ãå®å¨ä¸è´ãã§æä¿ããæ¨ã agg_m33plus.py ã¨
   ã­ãã README ã§éç¤ºï¼ãfamily 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã»åãã£ã³ã¯
   configs 3,720,992 = 682Â·5456ã»safe 24,515,130/(m,Y)ã»åå² exactly-once å®å¨æ§ OKï¼ã»
   fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict
   closedï¼ãè¼æ­£ã¯ m=23 é½æ§å¯¾ç§ï¼configs 3,136,441ã»witness 2ä»¶ã®ç³éåã
   published ã¨ä¸è´ï¼ã»selftest m=8ã**P(33) ã¯åæéååç¬ã§ç¢ºå®**
   ï¼P(30..33) ã¯åæéååç¬ï¼ãmâ¥34 ã®æ°å¹ä¸»å¼µãªãã
   **M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 34..68 ã® 35 å¹ã®æå¼ã§ãã
   ï¼mâ¥34 ã¯ wsearch34x.js 2èªãã¹ã¯çã§æå¼å¯è½ã»fast ãã­ãã¡ã¤ã«ã¯ xword
   åç¬ï¼ããªãæ¬ã»ãã·ã§ã³ã§ã¯ç°å¢ãªã»ãã2åï¼K2419 ãã¿ã¼ã³ï¼ã«ããä½æ¥­
   ãã¡ã¤ã«ãåªå¤±ãããããã¹ã¯ãªããã¯ GitHub åºççãã sha256 æ¤è¨¼ã®ãã
   åæ§ç¯ã m=33 ãæå¼ãç´ãããã¨ãã­ãã README ã¨ã»ãã·ã§ã³ log
   ï¼research/log/2026-12-15-three-row-q4-m33plus-session-log.mdï¼ã§éç¤ºããã¦ããã
   **è¿½è¨7 (2026-12-15): P(34) ãåæéåã§ç¢ºå®ï¼three-row-q4-m34plus-20261215ã»
   0625z fast lane ç¶ç¶å®è¡ï¼**: mâ¥33 ã¯ pinned 32bit ã¨ã³ã¸ã³ãåççã«å®è¡ä¸è½
   ãªãã 2èªã¨ã³ã¸ã³åç¬ã§æå¼ããï¼æ²»å· 7ç¹ã¯ m33plus ã­ããåºççã¨
   byte-identicalã»sha256 pinãagg_m33plus.py ã¯å¼æ° 34 ã§ãã®ã¾ã¾åä½ããï¼ã
   family 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã»åãã£ã³ã¯ configs 4,476,032 = 748Â·5984ã»
   safe 29,669,840/(m,Y)ã»åå² exactly-once å®å¨æ§ OKï¼ã»fast 13/13 zero
   ï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ãè¼æ­£ã¯
   m=23 é½æ§å¯¾ç§ï¼configs 3,136,441ã»witness 2ä»¶ã®ç³éåã published ã¨ä¸è´ï¼ã»
   selftest m=8ã**P(34) ã¯åæéååç¬ã§ç¢ºå®**ï¼P(30..34) ã¯åæéååç¬ï¼ã
   mâ¥35 ã®æ°å¹ä¸»å¼µãªãã**M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 35..68 ã®
   34 å¹ã®æå¼ã§ããï¼mâ¥35 ã¯ wsearch34x.js 2èªãã¹ã¯çã§æå¼å¯è½ã»fast
   ãã­ãã¡ã¤ã«ã¯ xword åç¬ï¼ãæ¬ã»ãã·ã§ã³ã§ã¯ç°å¢ãªã»ããã¯çºçãã¦ãããã
   familyã»fastã»closureã»aggã»è¼æ­£ã¯åä¸ç°å¢ã§é£ç¶ãã¦å®äºãããã¨ãã­ãã
   README ã¨ã»ãã·ã§ã³ logï¼research/log/2026-12-15-three-row-q4-m34plus-session-log.mdï¼
   ã§éç¤ºããã¦ããã
   **è¿½è¨8 (2026-12-15): P(35) ãåæéåã§ç¢ºå®ï¼three-row-q4-m35plus-20261215ã»
   0625z fast lane ç¶ç¶å®è¡ã»m=34 åºçã¨åä¸ã»ãã·ã§ã³ï¼**: æ²»å· 7ç¹ã¯ m34plus
   ã­ããåºççã¨ byte-identicalã»sha256 pinï¼agg_m33plus.py ã¯å¼æ° 35 ã§ãã®ã¾ã¾
   åä½ï¼ãfamily 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã7ãã£ã³ã¯å818+æ«å°¾819ãã»
   å (m,Y) configs 42,837,025 = 6545Â²ã»safe 35,697,926ã»åå² exactly-once å®å¨æ§ OKï¼ã»
   fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ã
   è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ã»selftest m=8ï¼åä¸ã»ãã·ã§ã³åã§å®æ½ï¼ã**P(35) ã¯åæéå
   åç¬ã§ç¢ºå®**ï¼P(30..35) ã¯åæéååç¬ï¼ãmâ¥36 ã®æ°å¹ä¸»å¼µãªãã
   **M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 36..68 ã® 33 å¹ã®æå¼ã§ããã
   è¦³å¯: m=35 ã§ã¯ family ãã£ã³ã¯ãç´ 37-40s ã¨ m=34ï¼ç´95-100sï¼ã®4å²ç¨åº¦ã«
   ç­ç¸®ããengine ã® deep è¨æ°ã (m,Y) ãããç´ 3.85-4.44Mï¼m=34 ã¯ç´ 10.4-11.1Mï¼
   ã«ä½ä¸ããï¼æ¢ç´¢æ¨ãæµããªã£ã engine ç±æ¥ã®è¦³å¯ã»å¤å®æ ¹æ ã¯æ©æ¢°æ¤æ»ï¼ã
   fast ã¯éã«éé3ãã­ãã¡ã¤ã«åç´90s ã¨ m=34ï¼ç´44sï¼ããå¢å ããã
   **è¿½è¨9 (2026-12-15): P(36) ãåæéåã§ç¢ºå®ï¼three-row-q4-m36plus-20261215ã»
   0625z fast lane ç¶ç¶å®è¡ã»m=34/35 åºçã¨åä¸ã»ãã·ã§ã³ï¼**: æ²»å· 7ç¹ã¯ m35plus
   ã­ããåºççã¨ byte-identicalã»sha256 pinï¼agg_m33plus.py ã¯å¼æ° 36 ã§ãã®ã¾ã¾
   åä½ï¼ãfamily 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã7ãã£ã³ã¯å892+æ«å°¾896ãã»
   å (m,Y) configs 50,979,600 = 7140Â²ã»safe 42,712,794ã»åå² exactly-once å®å¨æ§ OKï¼ã»
   fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ã
   è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ã»selftest m=8ï¼ãªã»ããå¾ã«åå®æ½ï¼ã**P(36) ã¯åæéå
   åç¬ã§ç¢ºå®**ï¼P(30..36) ã¯åæéååç¬ï¼ãmâ¥37 ã®æ°å¹ä¸»å¼µãªãã
   **M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 37..68 ã® 32 å¹ã®æå¼ã§ããã
   éç¤º: m=36 ã®æå¼ä¸­ï¼family å®äºç´å¾ã»fast åï¼ã«ç°å¢ãªã»ããã1åçºçãã
   family åºåãåªå¤±ãããããã¹ã¯ãªããã GitHub åºççããåæ§ç¯ï¼sha256 å¨ä¸è´ï¼
   ãè¼æ­£ããããç´ãã¦åæå¼ããï¼åæå¼ run 23:33:05Z ãæ­£æ¬ã»ã­ãã README ã¨
   ã»ãã·ã§ã³ log ã§éç¤ºï¼ãè¦³å¯: family ãã£ã³ã¯æéã¯ m=34 ç´95-100s â m=35
   ç´37-40s â m=36 ç´18-40s ã¨åèª¿ã«ç­ç¸®ããdeep è¨æ°ã (m,Y) ãããç´ 10.4-11.1M
   â ç´3.85-4.44M â ç´3.29-3.38M ã¨ä½ä¸ãfast éé3ãã­ãã¡ã¤ã«ã¯éã«ç´44s â
   ç´90s â ç´2.5åã¨åèª¿ã«å¢å ï¼family ã¨ fast ã®è²»ç¨éè»¢ãç¶ç¶ï¼ã
   **è¿½è¨10 (2026-12-16): P(37) ãåæéåã§ç¢ºå®ï¼three-row-q4-m37plus-20261216ã»
   0625z fast lane ç¶ç¶å®è¡ã»m=34/35/36 åºçã¨åä¸ã»ãã·ã§ã³ï¼**: æ²»å· 7ç¹ã¯
   m36plus åºççã¨ byte-identicalã»sha256 pinï¼agg_m33plus.py ã¯å¼æ° 37 ã§ãã®ã¾ã¾
   åä½ï¼ãfamily 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã7ãã£ã³ã¯å971+æ«å°¾973ãã»
   å (m,Y) configs 60,372,900 = 7770Â²ã»safe 50,840,790ã»åå² exactly-once å®å¨æ§ OKï¼ã»
   fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ã
   è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ã»selftest m=8ï¼åä¸ã»ãã·ã§ã³ã»ãªã»ããå¾åå®æ½ï¼ã
   **P(37) ã¯åæéååç¬ã§ç¢ºå®**ï¼P(30..37) ã¯åæéååç¬ï¼ãmâ¥38 ã®æ°å¹ä¸»å¼µãªãã
   **M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 38..68 ã® 31 å¹ã®æå¼ã§ããã
   éç¤º: fast æå¼ã¯ 300ç§ bash ä¸éã§ 12/13 ãã­ãã¡ã¤ã«å®äºæç¹ã§åæ­¢ããããã
   æ®ãç¬¬13ãã­ãã¡ã¤ã« (2,2,2) ãåç¬å®è¡ãã¦ dx37_x.jsonl ã 13è¡ã«è£å®ãã
   ï¼exactly-once ã¯ jq ç¢ºèªã»fast 13/13 zero ã¯ agg_37.json ãæ©æ¢°æ¤æ»ã»ãã®ãã
   driver_37.log ã« "fast m=37 xword done" è¡ã¯ç¡ãï¼ãè¦³å¯: family ã¯ç´5åã§
   å®äºãï¼ãã£ã³ã¯ç´5-25sï¼ãdeep è¨æ°ã¯ (m,Y) ãããç´ 0.84-1.13M ã¨ m=36
   ï¼ç´3.29-3.38Mï¼ããããã«ä½ä¸ãfast éé3ãã­ãã¡ã¤ã«ã¯åç´2.5-3åã¨
   å¼ãç¶ãå¢å å¾åï¼family ã¨ fast ã®è²»ç¨éè»¢ãç¶ç¶ï¼ã
   **è¿½è¨11 (2026-12-16): P(38) ãåæéåã§ç¢ºå®ï¼three-row-q4-m38plus-20261216ã»
   0625z fast lane ç¶ç¶å®è¡ã»m=34..37 åºçã¨åä¸ã»ãã·ã§ã³ï¼**: æ²»å· 7ç¹ã¯ m37plus
   åºççã¨ byte-identicalã»sha256 pinï¼agg_m33plus.py ã¯å¼æ° 38 ã§ãã®ã¾ã¾åä½ï¼ã
   family 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã7ãã£ã³ã¯å1054+æ«å°¾1058ãã»
   å (m,Y) configs 71,166,096 = 8436Â²ã»safe 60,217,638ã»åå² exactly-once å®å¨æ§ OKï¼ã»
   fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ã
   è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ã»selftest m=8ï¼åä¸ã»ãã·ã§ã³ã»ãªã»ããå¾åå®æ½ï¼ã
   **P(38) ã¯åæéååç¬ã§ç¢ºå®**ï¼P(30..38) ã¯åæéååç¬ï¼ãmâ¥39 ã®æ°å¹ä¸»å¼µãªãã
   **M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 39..68 ã® 30 å¹ã®æå¼ã§ããã
   éç¤º: fast ã¯ driver åèµã«ã¼ãã§ãªãå¨ 13 ãã­ãã¡ã¤ã«ããã­ãã¡ã¤ã«åä½ã§
   æååå²å®è¡ããï¼driver åèµã«ã¼ãã¨åä¸ã³ãã³ãã»300ç§ bash ä¸éã§éä¸­æã¡åãæ
   ã«å¨ãã­ãã¡ã¤ã«ããç´ãã«ãªãéå¹çãåé¿ãexactly-once ã¯è¡æ° 13 ã¨
   profiles13.txt å¯¾å¿ã§ç¢ºèªã»fast 13/13 zero ã¯ agg_38.json ãæ©æ¢°æ¤æ»ããã®ãã
   driver_38.log ã« "fast m=38 xword done" è¡ã¯ç¡ãï¼ãè¦³å¯: family ã¯ç´5å
   ï¼m=37 ã¨åç¨åº¦ï¼ã»deep è¨æ°ã¯ (m,Y) ãããç´ 0.59-0.69M ã¨ããã«ä½ä¸ã
   fast ã¯ (3,2,2) ã ms=90,800 ã¨è»½éåã«è»¢ããï¼è¨ç´5åï¼ã
   **è¿½è¨12 (2026-12-16): P(39) ãåæéåã§ç¢ºå®ï¼three-row-q4-m39plus-20261216ã»
   0625z fast lane ç¶ç¶å®è¡ã»m=38 åºçå¾ã®æ°ã»ãã·ã§ã³ã§ã¯ã¼ã¯ãã£ã¬ã¯ããªã
   GitHub åºççããåæ§ç¯ï¼**: æ²»å· 7ç¹ã¯ m38plus åºççã¨ byte-identicalã»
   sha256 pinï¼agg_m33plus.py ã¯å¼æ° 39 ã§ãã®ã¾ã¾åä½ï¼ã
   family 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã7ãã£ã³ã¯å1142+æ«å°¾1145ãã»
   å (m,Y) configs 83,521,321 = 9139Â²ã»safe 70,993,626ã»åå² exactly-once å®å¨æ§ OKï¼ã»
   fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ã
   è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ã»selftest m=8ï¼ã¯ã¼ã¯ãã£ã¬ã¯ããªåæ§ç¯å¾ã«åå®æ½ï¼ã
   **P(39) ã¯åæéååç¬ã§ç¢ºå®**ï¼P(30..39) ã¯åæéååç¬ï¼ãmâ¥40 ã®æ°å¹ä¸»å¼µãªãã
   **M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 40..68 ã® 29 å¹ã®æå¼ã§ããã
   éç¤º: fast ã¯ driver åèµã«ã¼ãã§ãªãå¨ 13 ãã­ãã¡ã¤ã«ããã­ãã¡ã¤ã«åä½ã§
   æååå²å®è¡ããï¼m=38 ã¨åä¸ã®å®åã»exactly-once ã¯è¡æ° 13 ã¨
   profiles13.txt å¯¾å¿ã§ç¢ºèªã»fast 13/13 zero ã¯ agg_39.json ãæ©æ¢°æ¤æ»ããã®ãã
   driver_39.log ã« "fast m=39 xword done" è¡ã¯ç¡ãï¼ãdriver åèµã® agg_m32plus.py
   å¼ã³åºãã¯ã¯ã¼ã¯ãã£ã¬ã¯ããªåæ§ç¯æã«åãã¡ã¤ã«ãæªåå¾ã ã£ããã
   file-not-found ã¨ã©ã¼ã¨ãªããm32plus ã­ããããåå¾ï¼sha256 pin å¤ä¸è´ï¼ãã¦
   æåå®è¡ãã INCOMPLETE OR WITNESS å¤å®ã¨ agg_m33plus.py 39 ã®æçµ verdict ã
   driver_39.log ã«è¿½è¨ããï¼æçµå¤å®ã¯ agg_m33plus.py 39 ã®ã¿ï¼ã
   è¦³å¯: family ã¯ç´55ç§ã¨ m=38ï¼ç´5åï¼ããå¤§å¹ç­ç¸®ã»deep è¨æ°ã¯ (m,Y) ããã
   ç´ 0.16-0.19M ã¨ m=38ï¼ç´0.59-0.69Mï¼ããç´4åã®1ã«ä½ä¸ã
   fast ã¯éé3ãã­ãã¡ã¤ã«ãå msâ109,000-110,000 ã¨ m=38 (3,2,2) ms=90,800 ãã
   å¢å ã«è»¢ããï¼è¨ç´7åï¼ã
   **è¿½è¨13 (2026-12-16): P(40) ãåæéåã§ç¢ºå®ï¼three-row-q4-m40plus-20261216ã»
   0625z fast lane ç¶ç¶å®è¡ã»m=39 åºçå¾ã®æ°ã»ãã·ã§ã³ã§ã¯ã¼ã¯ãã£ã¬ã¯ããªã
   GitHub åºççããåæ§ç¯ã»åè¡claim commit ffc7b655ã»claim-before-measureï¼**:
   æ²»å· 7ç¹ã¯ m39plus åºççã¨ byte-identicalã»sha256 pinï¼agg_m33plus.py ã¯å¼æ° 40
   ã§ãã®ã¾ã¾åä½ï¼ã
   family 9/9 zeroï¼Yâ{0,1,2}Ã8ãã£ã³ã¯ã7ãã£ã³ã¯å1235+æ«å°¾1235ãã»
   å (m,Y) configs 97,614,400 = 9880Â²ã»safe 83,329,554ã»åå² exactly-once å®å¨æ§ OKï¼ã»
   fast 13/13 zeroï¼2èªã¨ã³ã¸ã³åç¬ï¼ã»lemma 41/41 ç®è¡ã­ã«ï¼closure verdict closedï¼ã
   è¼æ­£ã¯ m=23 é½æ§å¯¾ç§ã»selftest m=8ï¼ã¯ã¼ã¯ãã£ã¬ã¯ããªåæ§ç¯å¾ã«åå®æ½ï¼ã
   **P(40) ã¯åæéååç¬ã§ç¢ºå®**ï¼P(30..40) ã¯åæéååç¬ï¼ãmâ¥41 ã®æ°å¹ä¸»å¼µãªãã
   **M_{3,4} â [24, 69]ï¼ä¸å¤ï¼**: æ®ãä¸ç¢ºå®å¹ã¯ 41..68 ã® 28 å¹ã®æå¼ã§ããã
   éç¤º: fast ã¯ driver åèµã«ã¼ãã§ãªãå¨ 13 ãã­ãã¡ã¤ã«ããã­ãã¡ã¤ã«åä½ã§
   åå²å®è¡ããï¼m=38/m39 ã¨åä¸ã®å®åã®æ¡å¼µãééãã­ãã¡ã¤ã« ((3,2,2)/(2,3,2)) ã
   å msâ315,000 ã¨åä¸ bash å¼ã³åºãã® 300 ç§ä¸éãè¶ãããã nohup ããã¯ã°ã©ã¦ã³ã
   2ä¸¦åå®è¡+ãã³ãã©ãªï¼1è¡ JSONã»prof/count/m å¦¥å½ï¼æ¤è¨¼å¾ã® grep è¿½è¨ã«æ¡å¼µã
   exactly-once ã¯è¡æ° 13 ã¨ profiles13.txt ã¨ã® diff ä¸è´ã§ç¢ºèªã»fast 13/13 zero ã¯
   agg_40.json ãæ©æ¢°æ¤æ»ããã®ãã driver_40.log ã« "fast m=40 xword done" è¡ã¯ç¡ãï¼ã
   driver åèµã® agg_m32plus.py å¼ã³åºãã¯ m32plus ã­ããããäºååå¾ããåãã¡ã¤ã«
   ï¼sha256 2a3f1c71â¦ã»pin å¤ä¸è´ï¼ã«ããæ­£å¸¸å®è¡ãããINCOMPLETE OR WITNESS å¤å®
   ï¼åèæå ±ï¼ã driver_40.log ã«è¨é²ãããï¼æçµå¤å®ã¯ agg_m33plus.py 40 ã®ã¿ï¼ã
   è¦³å¯: family ã¯ç´45ç§ã¨ m=39ï¼ç´55ç§ï¼ã¨åç¨åº¦ã»deep è¨æ°ã¯ (m,Y) ããã
   ç´ 0.09-0.11Mï¼Y0/Y2 92,452ã»Y1 110,784ï¼ã¨ m=39ï¼ç´0.16-0.19Mï¼ããããã«ä½ä¸ã
   fast ã¯éé2ãã­ãã¡ã¤ã« ((3,2,2)/(2,3,2)) ãå msâ315,000 ã¨ m=39ï¼ç´110,000ï¼
   ããç´3åã«æ¥å¢ï¼(2,2,3) ms=148,165ã»æ®ã10ãã­ãã¡ã¤ã« msâ¤36,122ã»2ä¸¦åã§è¨ç´10.5åï¼ã
   ç¬ç«äº¤åæ¤è¨¼: ä¸¦èµ°0100zå®è¡ï¼P(39) åºçèï¼ã claim 17ç§åã«åä¸æå¼ãéå§ã
   ç¬ç«ã« WITNESS-FREE ãç¢ºèªãfamilyï¼configsã»safeã»deep è¨æ°å«ãï¼ã»fast 13/13 zeroã»
   closure 41/41 ã¾ã§å¨è¨æ°ä¸è´ï¼commit fe757a40ã»fast ã® ms è¨æå¤ã®ã¿ç°å¢å·®ï¼ã
   ã­ããåºçã¯åè¡claim ããæ¬ã¬ã¼ã³ã«ä¸æ¬åãããm=40 ã¯
   2 å®è¡ã®ç¬ç«å®äºä¸è´ã§ç¢ºå®ï¼m=33..39 ã¯åä¸å®è¡ã»æ¬å¹ãä¸¦èµ°ç¬ç«äº¤åæ¤è¨¼ã®åæç«ï¼ã
3. **ä¸ç 69 ã¯ K0024 ã®å¼ç¨å¤ã®ã¾ã¾**: K0318 ã®ä¸ã¤çµã»ç¹å¯¾åå¡«ã¯ q=4 ã§ã¯æ¹åã
   ä¸ããªãï¼r = 3 ã§ d1 = C(2,3) = 0ã»cross_cost = C(2,2) â 1 = 0ï¼ãK0318 æ­£æ¬ã®
   curve_packing_fixed_width.py ãå®è¡ãã¦ U_{3,4} = 69 = min(A,B) ãç¢ºèª
   ï¼æ´æ°æé©åè§£ [x=18, y=30]ï¼ãéåæå¼ã®ç®æ¨å¹ã¯ 69ã
4. **å°ç¤å®å¨åé¡ (m = 4..8)**: ç¬¬ä¸ã®ç¬ç«ç³»ï¼æåãå¨åæï¼ãå¨æ¥µå¤§å®å¨éç½®ãæ±ºå®ã
   m=4,5,6 ã§ã¯å¨æ¥µå¤§ãæ¬ æï¼æºå®¹éæ¥µå¤§ã¯ 0 åï¼ãæºå®¹é (3,3,3) æ¥µå¤§ã¯ m=7 ã§
   ååºï¼64 åï¼ã m=8 ã§ 976 åãæå°æ¬ ææ¥µå¤§ã¯å¨å¹ 5 ç³ã
   kissat ã® SAT å¤å®ï¼æ¬ ææ¥µå¤§ã®å­å¨ï¼ã¨å¨å¹ã§ä¸è´ã

## è¦³å¯ï¼äºæ³ã¨ãã¦è¨é²ã»æªè¨¼æï¼

- m â¥ 6 ã® witness ãä¸æ§ã« 8 ç³ã»(3,3,2)/(2,3,3) åã§ãããã¨ãããæ¬ ææ¥µå¤§ã¯
  ãä¸è¶³è¡ã®ç©ºç¹ãã¹ã¦ããæ®ã2è¡ã® â¤ 6 ç³ã«ãã£ã¦å¼µãããåï¼3è¡æ¿ä¸ â¤ 6 ç¹ã»åè¡
  â¤ 2 ç¹ï¼ã§è¢«è¦ããããã¿ã¼ã³ã«å¸°çãã¦ããã¨è¦³å¯ãããããã¤ã¦ãm=23 ãè¢«è¦ç ´ç¶»ã®
  åè£å¹ãã¨ããäºæ³ãè¨é²ãã¦ããã m=23 witnessï¼ä¸­å¤®è¡ç³»ã»å¤å´è¡ç³»ã¨ãï¼ã«ãã
  åè¨¼ããã**m=24 ã®è¡ååå²å¨æ»ã«ããè¢«è¦ç ´ç¶»ã¯ã¡ããã©å¹ 24 ã§åãã¦æç«ãã**
  ãã¨ãæ©æ¢°è¨¼æããããæ±ºå®æã (2,3,3)ï¼å¤å´è¡æ¬ æåï¼ã§ãããã¨ããã
  ãã³ãçµç«¯ã¯ä¸­å¤®è¡ç³»ããå¤å´è¡ç³»ã§åã«æ¥ã: ä¸­å¤®è¡æ¬ æç³»ã® m=24 æå¼ã¯
  rowY=1+lexH pieceï¼1.16M conflicts capä¸ï¼ãæªæ±ºã§ãå¤å´è¡ç³»ãåã«å°½ããå½¢ã
  å¹ 25..40 ã¯åæéåã§ witness-freeã»41 ä»¥éã§ã® witness å¾©æ´»ã®æç¡ã¯ open
  ï¼mâ¥41 ã¯ wsearch34x.js 2èªãã¹ã¯çã§æå¼å¯è½ï¼ã
- è¨¼æåè£ã¯ K0077 åã®ãåã®å±æå½¢åé¡ + ä¸è¬è¨æ°ãï¼3è¡æ¿ä¸ã® 4 ç¹ä»¥ä¸åã¯
  3è¡ã¸ã®åãæ¹ã§æéåé¡å¯è½ï¼ãããã¯ K1177 è¦³å¯ã¨ååã®ãã­ãã­ã³ã°è¨æ°ã
  q=4 ã¯ r=3 ã®å¢çå½¢ç¶ã§ K0318 åã®è¢«è¦è¨æ°ã®é ãå¨ã¦éåããããã
  åºå®å¹ q=4 ã¯ packing å®çã®åãæãå¼±ãé åã§ããã

## è§£éè¦ç´

- åå¹ã® SAT ã¯å®å¨ witnessï¼2ç³»çµ±æ¤è¨¼æ¸ã¿ï¼ã«ããå­å¨è¨¼æãm=24 ã® witness-free
  ï¼P(24)ï¼ã¯ 63 åå² piece ã®å¨ UNSAT + exactly-once è¢«è¦å°å¸³ã«ããæéæ©æ¢°è¨¼æ
  ï¼witness ãç¡ãã®ã§ witness æ¤è¨¼æ¹å¼ã§ã¯ãªãå°å¸³æ¤æ»æ¹å¼ï¼ãm=25..27 ã®
  witness-freeï¼P(25), P(26), P(27)ï¼ã¨ ext28plus æ¡å¼µã® m=28..31 ã®
  witness-freeï¼P(28), P(29), P(30), P(31)ï¼ã¯ SAT éä¾å­ã®åæéå
  ï¼63ãã­ãã¡ã¤ã«å®äºåå²ã»åãã witness ãç¡ãã®ã§æ¤è¨¼ã¯æ¤è¨¼ãã§ã¼ã³ä¸è´ã»
  é½æ§å¯¾ç§ã»å¨æ°åæäº¤å·®ã»m=30/31 ã§ã¯ chunk åå²å®å¨æ§ã®æ©æ¢°æ¤æ»ã«ããï¼ã
   P(25) ã® SAT è¡ååå²ã«ããç¬ç«åç¢ºèªï¼2026-11-28ï¼ãåããå°å¸³æ¤æ»æ¹å¼
   ï¼å¨ UNSATã»exactly-onceã»closure æ©æ¢°æ¤æ»ï¼ã§ãããwitness ãç¡ããã¨ã«å¤ããã¯ãªãã
  m â¥ 41 ã«ã¯ãããªãå­å¨/éå­å¨ä¸»å¼µãããªãï¼æªæå¼ãm=32 ã¯ m32plus kit ã®
  åæéåã§ witness-free ç¢ºå®æ¸ã¿ã»æ¤è¨¼ã¯ pinned/xword äº¤åä¸è´ã¨è¼æ­£ãã§ã¼ã³ã«
  ãããm=33 ã¯ m33plus kit ã®ã»m=34 ã¯ m34plus kit ã®ã»m=35 ã¯ m35plus kit ã®ã»
  m=36 ã¯ m36plus kit ã®ã»m=37 ã¯ m37plus kit ã®ã»m=38 ã¯ m38plus kit ã®ã»
  m=39 ã¯ m39plus kit ã®ã»m=40 ã¯ m40plus kit ã®åæéåã§
  witness-free ç¢ºå®æ¸ã¿ã»æ¤è¨¼ã¯ 2èªã¨ã³ã¸ã³åç¬ã®å°å¸³æ¤æ»ã¨è¼æ­£ãã§ã¼ã³ã«ããï¼ã
  M_{3,4} â [24,69] ã¯
  K0024 ä¸çã®å¼ç¨ã¨ witness band + P(24..40) ã«ããåºéã§ãã£ã¦ãM ã®ç¢ºå®å¤ã®
  ä¸»å¼µã§ã¯ãªãã
- æ±ºå®ã¤ã³ã¹ã¿ã³ã¹ã® conflicts ã¯ pinned kissat ã®æ±ºå®è«çåç¾å¯¾è±¡ã
  INDET ã® cap ä¸ conflicts ã¯ç°å¢ä¾å­ã®åèå¤ã
- æ¨æº 11Ã11 ç©ºç¤ã»äºç³root {49,60}/{59,60}ã»S2 {59,60}ã»class 1/2/4 ã¯
  ãã¹ã¦ UNKNOWN ã®ã¾ã¾ï¼åºå®å¹ w=3 ã¬ã¼ã³ã¯æ¨æºç¤ã¨ç¡é¢ä¿ï¼ã
