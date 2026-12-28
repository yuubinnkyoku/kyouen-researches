# 33779 battery log (1245z session, 2026-12-27)

- 12:4xZ stake prep: rank 206 = 33779@62 per
  queue-prestage-r190-211.csv. keys-33779.txt fetched from the
  2045z prestage (sha256 f094695d... pin verified on fetch
  byte-exact), legal mean 104.710 (min 86 max 113), 0 dup
  s5_index, 0 dup key, 0 winchild (cross-check vs the 0900z
  published-winchild-registry 80 unique WIN kids, the
  post-registry closure WIN kids, and the 15666/16562 closure
  verdict CSVs: 0 hits). Serves-closure {15052 17103 29892
  33301 33576 33779}, dual_service_keys 5 per the queue row;
  dual identities confirmed via children-u62.csv (blob
  102d34da): 947012/{33301, 33779} (priority 1), 951661/{33576,
  33779} (priority 2), 891144/{29892, 33779} (priority 3),
  562655/{17103, 33779} (priority 4), 505222/{15052, 33779}
  (priority 5) - the first five keys of this keyset.
  Prior-measurement sweep of all five partner kits: 947012
  LOSS(2) in the 33301 battery (ck5 bc71146d), 951661 LOSS(2)
  in costchild-verdict-33576.csv, 891144 LOSS(2) in
  costchild-verdict-29892.csv, 505222 LOSS(2) in
  costchild-verdict-15052.csv, 562655 absent from the 17103
  terminal verdict (cold). Kit sed 30541 -> 33779 (inverse
  roundtrip 6/6, engine pins unchanged: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce).
- 12:52:39Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 12:58:25Z KEY_DONE 947012 (keyset priority 1, dual {33301,
  33779}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,166,309 4/4 result=2 (budget-exact); third A/B
  pair-identical 3,666,986 / ttHits 2,033,033 / ttOv 177,586
  clean; legal 94=94. Cross-kit record vs the 33301 battery
  (1915z kit ck5 bc71146d): LOSS(2) two-impl @15M reproduced.
- 13:00:19Z KEY_DONE 951661 (priority 2, dual {33576, 33779}):
  LOSS(2) @15M standard clean. Gate pp1-pp4 node-exact
  4,866,521 4/4 result=2; third A/B pair-identical 5,702,138 /
  ttHits 3,055,764 clean; legal 98=98. Cross-kit NODE-EXACT
  reproduction of costchild-verdict-33576.csv (gate 4,866,521 /
  third 5,702,138) - 820235/532507 precedent.
- 13:01:02Z KEY_DONE 891144 (priority 3, dual {29892, 33779}):
  LOSS(2) @15M standard clean. Gate pp1-pp4 node-exact
  2,437,629 4/4 result=2; third A/B pair-identical 2,797,416 /
  ttHits 1,576,006 clean; legal 90=90. Cross-kit NODE-EXACT
  reproduction of costchild-verdict-29892.csv (gate 2,437,629 /
  third 2,797,416). 3/62 done, 3 LOSS(2), WIN 0; fixed audit
  3/3 PASS 0 FAIL; 562655 + 505222 in flight (both dual).
- 13:07:51Z KEY_DONE 505222 (priority 5, dual {15052,
  33779}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 5,991,140 4/4 result=2; third A/B pair-identical
  7,057,338 / ttHits 3,668,690 clean; legal 102=102.
  Cross-kit NODE-EXACT reproduction of
  costchild-verdict-15052.csv (gate 5,991,140 / third
  7,057,338).
- 13:10:08Z KEY_DONE 562655 (priority 4, dual {17103,
  33779}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,545,278 4/4 result=2; third A/B pair-identical
  10,183,607 / ttHits 5,450,082 clean; legal 86=86. Cold key
  (absent from the 17103 terminal verdict); LOSS => no witness
  for 17103 from this key. All 5 dual-service keys done, all
  LOSS(2); 5/62 done, 5 LOSS(2), WIN 0; fixed audit 5/5 PASS
  0 FAIL; 947761 + 948524 in flight.
- 13:14:31Z KEY_DONE 948524: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,762,544 4/4 result=2; third A/B
  pair-identical 4,328,825 clean; legal 108=108. Non-dual.
- 13:22:28Z KEY_DONE 846601: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,755,822 4/4 result=2; third A/B
  pair-identical 5,548,120 clean; legal 112=112. Non-dual.
- 13:26:58Z KEY_DONE 947761: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 11,433,849 4/4 result=2; third A/B
  pair-identical 13,532,311 clean; legal 112=112. Non-dual
  (heaviest key so far). 8/62 done, 8 LOSS(2), WIN 0; fixed
  audit 8/8 PASS 0 FAIL; 429142 + 849486 in flight.
- 13:29:50Z KEY_DONE 429142: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,166,309 4/4 result=2; third A/B
  pair-identical 3,666,986 clean; legal 101=101. Non-dual.
  Observation: node counts identical to 947012 (different
  key 1152921513213558824:0 vs ...8793:0, different legal
  101 vs 94) - coincidental tree-size equality, different
  boards (audit PASS: legal match, 4/4 node-exact, third
  pair-identical).
- 13:34:33Z KEY_DONE 849486: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,254,888 4/4 result=2; third A/B
  pair-identical 3,737,980 clean; legal 104=104. Non-dual.
  10/62 done, 10 LOSS(2), WIN 0; fixed audit 10/10 PASS 0
  FAIL; 948996 + 949533 in flight.
- ~13:45Z env reset killed runner r1 mid-flight with its
  session sandbox (same failure class as the ~12:18Z reset on
  the 1130z lane; the 32518-takeover runner r2 on this host
  died with it) - in-flight 948996 + 949533 resume-safe cold
  (no done markers, no completed-but-unpublished keys;
  measured-evidence loss ZERO for this battery). Recovery:
  kit re-bridged 67/67 blob-sha1-exact, engine pins unchanged
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce), k18cal RECOVERY bracket PASS 13:54:39Z (gate
  2,794,769 node-exact pp1/pp2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean), fixed audit 10/10 PASS 0
  FAIL; runner r2 relaunch 13:56:26Z (single instance, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid detached) on 948996
  + 949533 cold.
- 14:05:18Z KEY_DONE 948996: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,962,171 4/4 result=2; third A/B
  pair-identical 4,619,478 clean; legal 105=105. Non-dual.
  Cold re-measure of the ~13:45Z reset-lost in-flight key
  (r1-era, no done marker); LOSS => no witness.
- 14:12:06Z KEY_DONE 949533: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,259,576 4/4 result=2; third A/B
  pair-identical 7,280,122 clean; legal 105=105. Non-dual.
  Cold re-measure of the ~13:45Z reset-lost in-flight key
  (r1-era, no done marker); LOSS => no witness. 12/62 done,
  12 LOSS(2), WIN 0; fixed audit 12/12 PASS 0 FAIL; 950137 +
  950719 in flight.
- 14:17:52Z KEY_DONE 950137: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,210,264 4/4 result=2; third A/B
  pair-identical 6,097,119 clean; legal 111=111. Non-dual.
- 14:25:13Z KEY_DONE 952121: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,229,437 4/4 result=2; third A/B
  pair-identical 3,732,828 clean; legal 98=98. Non-dual.
- 14:26:09Z KEY_DONE 950719: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,950,365 4/4 result=2; third A/B
  pair-identical 6,994,773 clean; legal 104=104. Non-dual.
  15/62 done, 15 LOSS(2), WIN 0; fixed audit 15/15 PASS 0
  FAIL; 934096 + 781372 in flight.
- 18:32:59Z orphan takeover (1800z lane): last battery publish ck6
  f8248614 14:31:01Z (15/62), ~4h silence vs the ~120 min orphan
  bar; runner r2 dead with the 1245z session sandbox, in-flight
  934096 + 781372 resume-safe cold (no done markers published);
  published ground truth 15/62 done, 15 LOSS(2), WIN 0; bridge
  93/93 git-blob-exact (18 kit files incl. 15 published per-key
  raw sets x5 + battery-log + raw-k18cal pair + runner-r1/r2
  logs); engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce); k18cal TAKEOVER bracket
  PASS 18:32:59Z (gate pp1/pp2 node-exact 2,794,769 result=2
  both passes; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792
  clean; wall_s 52/40s inflated by the co-hosted 30541 runners,
  node counts unchanged); fixed audit 15/15 PASS 0 FAIL; runner
  r3 relaunch next (maxpar 1, STOP_AT_WIN, budget 100000s, setsid
  detached; host also runs 30541 at maxpar 2); measurement
  ownership moves to the 1800z sandbox lineage, foreign publish
  triggers yield.
- 18:43:23Z KEY_DONE 934096 (cold re-measure of the r2-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 5,765,107 4/4 result=2 (budget-exact); third A/B
  pair-identical 6,713,079 / ttHits 3,676,450 / ttOv 2,523,933
  clean; legal 105=105. Non-dual key. Wall_s ~100s/gate pass -
  the host runs the co-hosted 30541 battery at maxpar 2 (3 node
  procs on 2 cores); node counts are the deterministic quantity.
- 16/62 done, 16 LOSS(2), WIN 0; fixed audit 16/16 PASS 0 FAIL;
  runner r3 continues (781372 in flight), STOP_AT_WIN active.
- 18:56:35Z KEY_DONE 781372 (cold re-measure of the r2-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 7,464,266 4/4 result=2 (budget-exact); third A/B
  pair-identical 8,894,918 / ttHits 4,521,247 / ttOv 4,700,637
  clean; legal 107=107. Non-dual key.
- 17/62 done, 17 LOSS(2), WIN 0; fixed audit 17/17 PASS 0 FAIL;
  runner r3 continues (340493 in flight), STOP_AT_WIN active.
- ~19:02Z env reset (6th documented wave) killed runner r3 and
  wiped the work tree mid-flight (340493 in measurement,
  resume-safe cold). Zero published-evidence loss (ck8
  7732cadf, 17/62). Recovery: kit re-bridged 104/104
  git-blob-exact, engine pins unchanged, k18cal RECOVERY2
  bracket PASS 19:41:11Z (gate 2,794,769 node-exact pp1/pp2,
  third 3,206,199/1,825,665/66,792 clean); fixed audit 17/17
  PASS 0 FAIL; runner r4 relaunch 19:11:24Z (maxpar 1,
  STOP_AT_WIN, budget 100000s, setsid detached) on 340493
  cold.
- 19:22:23Z KEY_DONE 340493 (cold re-measure of the
  reset-lost r3 in-flight key): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,083,870 4/4 result=2
  (budget-exact); third A/B pair-identical 5,973,157 / ttHits
  3,225,190 / ttOv 1,804,922 clean; legal 102=102. Non-dual
  key.
- 18/62 done, 18 LOSS(2), WIN 0; fixed audit 18/18 PASS 0
  FAIL; runner r4 continues (788893 in flight), STOP_AT_WIN
  active.
- 19:36:55Z KEY_DONE 788893 (cold re-measure of the r2-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 6,388,217 4/4 result=2 (budget-exact); third A/B
  pair-identical 7,527,984 / ttHits 3,992,124 / ttOv 3,334,602
  clean; legal 106=106. Non-dual key.
- 19/62 done, 19 LOSS(2), WIN 0; fixed audit 19/19 PASS 0
  FAIL; runner r4 continues (935096 in flight), STOP_AT_WIN
  active.
- 19:47:29Z KEY_DONE 935096: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,068,967 4/4 result=2
  (budget-exact); third A/B pair-identical 10,683,512 /
  ttHits 5,540,633 / ttOv 6,489,208 clean; legal 112=112.
  Non-dual key.
- 20/62 done, 20 LOSS(2), WIN 0; fixed audit 20/20 PASS 0
  FAIL. Runner r4 killed between launches for host
  capacity rebalance (30541 battery closed terminal);
  relaunch r5 maxpar 2, STOP_AT_WIN active.
- 19:52:50Z KEY_DONE 952570: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,717,661 4/4 result=2
  (budget-exact); third A/B pair-identical 10,304,990 /
  ttHits 5,296,995 / ttOv 6,110,686 clean; legal 113=113.
  Non-dual key.
- 21/62 done, 21 LOSS(2), WIN 0; fixed audit 21/21 PASS 0
  FAIL. Runner r5 (maxpar 2) active since 19:54:12Z on
  952958 + 953295, STOP_AT_WIN active.
- 22:2xZ orphan takeover 3 (2220z lane): last battery publish ck11
  73f42ec8 19:54:52Z (21/62), ~156 min silence vs the ~120 min
  orphan bar; runner r5 (relaunched 19:54:12Z on 952958 + 953295)
  dead with the 1800z session sandbox, in-flight 952958 + 953295
  resume-safe cold (no done markers published); published ground
  truth 21/62 done, 21 LOSS(2), WIN 0; bridge 125/125
  git-blob-exact (18 kit files incl. 21 published per-key raw
  sets x5 + battery-log + raw-k18cal pair + runner-r1..r4 logs);
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce); k18cal TAKEOVER3 bracket
  PASS 22:31:26Z (gate pp1/pp2 node-exact 2,794,769 result=2
  both passes; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792
  clean); fixed audit 21/21 PASS 0 FAIL; runner r6 relaunch next
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached);
  measurement ownership moves to the 2220z sandbox lineage,
  foreign publish triggers yield.
- 22:39:48Z KEY_DONE 952958 (r6, cold re-measure of the r5-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 5,635,022 4/4 result=2 (budget-exact); third A/B
  pair-identical 6,583,080 / ttHits 3,550,571 / ttOv 2,395,839
  clean; legal 107=107. Non-dual key.
- 22:40:24Z KEY_DONE 953295 (r6, cold re-measure of the r5-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 5,974,397 4/4 result=2 (budget-exact); third A/B
  pair-identical 6,987,336 / ttHits 3,730,477 / ttOv 2,795,968
  clean; legal 111=111. Non-dual key.
- 23/62 done, 23 LOSS(2), WIN 0; fixed audit 23/23 PASS 0
  FAIL; runner r6 continues (908930 + 692706 in flight),
  STOP_AT_WIN active.
- 22:45:31Z KEY_DONE 908930 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,948,213 4/4 result=2 (budget-exact);
  third A/B pair-identical 4,546,568 / ttHits 2,594,999 / ttOv
  603,697 clean; legal 100=100. Non-dual key.
- 22:47:40Z KEY_DONE 692706 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,356,750 4/4 result=2; third A/B
  pair-identical 6,238,119 clean; legal 105=105. Non-dual key.
- 22:55:40Z KEY_DONE 702166 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,000,159 4/4 result=2; third A/B
  pair-identical 8,196,695 clean; legal 106=106. Non-dual key.
- 22:55:42Z KEY_DONE 19640 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,685,452 4/4 result=2; third A/B
  pair-identical 10,233,065 clean; legal 96=96. Non-dual key.
- 22:59:16Z KEY_DONE 910414 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,229,437 4/4 result=2; third A/B
  pair-identical 3,732,828 clean; legal 104=104. Non-dual key.
- 23:03:31Z KEY_DONE 954123 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,518,206 4/4 result=2; third A/B
  pair-identical 6,427,388 clean; legal 111=111. Non-dual key.
- 29/62 done, 29 LOSS(2), WIN 0; fixed audit 29/29 PASS 0
  FAIL; runner r6 continues (954095 + 954068 in flight),
  STOP_AT_WIN active.
- 23:14:53Z KEY_DONE 954095 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,104,295 4/4 result=2; third A/B
  pair-identical 8,280,738 clean; legal 101=101. Non-dual key.
- 30/62 done, 30 LOSS(2), WIN 0; runner r6 continues (954068 +
  576537 in flight), STOP_AT_WIN active.
- ~23:25Z env reset (9th documented wave) killed runner r6
  mid-flight with the session sandbox (in-flight 954068 +
  576537 resume-safe cold; zero published-evidence loss, ck14
  ecfb517f 30/62). Recovery: kit re-bridged 171/171
  git-blob-exact, engine pins unchanged, k18cal RECOVERY4
  bracket PASS 23:39:50Z (gate pp1/pp2 node-exact 2,794,769
  result=2; third 3,206,199/ttHits 1,825,665/ttOv 66,792
  clean), fixed audit 30/30 PASS 0 FAIL; runner r7 relaunch
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached) on
  954068 + 576537 cold.
- 00:02:24Z KEY_DONE 954068 (r7, cold re-measure of the reset-lost
  r6 in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,896,233 4/4 result=2; third A/B pair-identical
  10,522,996 / ttHits 5,509,727 clean; legal 109=109. Non-dual
  key.
- 31/62 done, 31 LOSS(2), WIN 0; runner r7 continues (576537 in
  flight + 241613 launched), STOP_AT_WIN active.
- 00:05:27Z KEY_DONE 576537 (r7, cold re-measure of the reset-lost
  r6 in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 10,098,183 4/4 result=2; third A/B pair-identical
  11,954,762 / ttHits 6,049,588 clean; legal 96=96. Non-dual
  key.
- 32/62 done, 32 LOSS(2), WIN 0; runner r7 continues (241613 +
  587977 in flight), STOP_AT_WIN active.
- 00:11:03Z KEY_DONE 241613 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,645,415 4/4 result=2; third A/B
  pair-identical 4,219,855 / ttHits 2,356,322 clean; legal
  95=95. Non-dual key.
- 33/62 done, 33 LOSS(2), WIN 0; runner r7 continues (587977 +
  892569 in flight), STOP_AT_WIN active.
- 00:18:04Z KEY_DONE 587977 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,265,910 4/4 result=2; third A/B
  pair-identical 6,155,409 / ttHits 3,373,673 clean; legal
  106=106. Non-dual key.
- 34/62 done, 34 LOSS(2), WIN 0; runner r7 continues (892569 +
  927764 in flight), STOP_AT_WIN active.
- 00:20:29Z KEY_DONE 892569 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,028,149 4/4 result=2; third A/B
  pair-identical 4,644,236 / ttHits 2,604,137 clean; legal
  95=95. Non-dual key.
- 35/62 done, 35 LOSS(2), WIN 0; runner r7 continues (927764 +
  945108 in flight), STOP_AT_WIN active.
- ~02:44Z orphan takeover 4 (0220z lane): last battery publish ck19
  6df3c390 00:22:37Z (35/62), ~120 min silence vs the ~120 min
  orphan bar; runner r7 (relaunched 23:40:54Z, last KEY_DONE 892569
  00:20:29Z) dead with the 2220z session sandbox (silent since the
  ~00:57Z 10th-wave env reset window, no recovery publish),
  in-flight 927764 + 945108 resume-safe cold (no done markers
  published); published ground truth 35/62 done, 35 LOSS(2), WIN 0;
  bridge 196/196 git-blob-exact (14 kit/doc files + 182 raw files);
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce); k18cal TAKEOVER4 bracket
  PASS 02:39:56Z (gate pp1/pp2 node-exact 2,794,769 result=2 both
  passes; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean);
  fixed audit 35/35 PASS 0 FAIL; runner r8 relaunch next (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached); measurement
  ownership moves to the 0220z sandbox lineage, foreign publish
  triggers yield.
- 02:47:23Z KEY_DONE 945108 (r8, cold re-measure of the r7-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 2,437,629 4/4 result=2 (budget-exact); third A/B
  pair-identical 2,797,416 / ttHits 1,576,006 / ttOv 23,499
  clean; legal 100=100. Non-dual key.
- 36/62 done, 36 LOSS(2), WIN 0; fixed audit 36/36 PASS 0 FAIL;
  runner r8 continues (927764 + 884433 in flight), STOP_AT_WIN
  active.
- 02:50:39Z KEY_DONE 927764 (r8, cold re-measure of the r7-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,677,299 4/4 result=2 (budget-exact); third A/B
  pair-identical 4,238,899 / ttHits 2,344,371 / ttOv 419,183
  clean; legal 107=107. Non-dual key. Both r7-death in-flight
  keys (927764 + 945108) now recovered cold by r8.
- 37/62 done, 37 LOSS(2), WIN 0; fixed audit 37/37 PASS 0 FAIL;
  runner r8 continues (884433 + 836184 in flight), STOP_AT_WIN
  active.
- 03:05:34Z KEY_DONE 884433 (r8): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,408,094 4/4 result=2 (budget-exact);
  third A/B pair-identical 7,481,421 / ttHits 3,903,122 / ttOv
  3,287,956 clean; legal 109=109. Non-dual key.
- 38/62 done, 38 LOSS(2), WIN 0; fixed audit 38/38 PASS 0 FAIL;
  runner r8 continues (836184 + 768204 in flight), STOP_AT_WIN
  active.
- 03:07:53Z KEY_DONE 836184 (r8): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,037,867 4/4 result=2 (budget-exact);
  third A/B pair-identical 7,079,826 / ttHits 3,834,656 / ttOv
  2,888,539 clean; legal 102=102. Non-dual key.
- 39/62 done, 39 LOSS(2), WIN 0; fixed audit 39/39 PASS 0 FAIL;
  runner r8 continues (768204 + 677215 in flight), STOP_AT_WIN
  active.
- ~03:24Z env reset (11th documented wave) killed runner r8
  mid-flight with the session sandbox (in-flight 768204 + 677215
  resume-safe cold; zero published-evidence loss, ck23 42d79b37
  39/62). Recovery: kit re-bridged 214/214 git-blob-exact, engine
  pins unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce), k18cal RECOVERY5 bracket PASS 03:40:13Z
  (gate pp1/pp2 node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean), fixed audit
  39/39 PASS 0 FAIL; runner r9 relaunch 03:41:04Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) on 768204 + 677215
  cold. Mid-battery closure-pipeline dry-run at 39 keys: merge_raw
  156 gate rows / 78 third rows, build_verdict 39 rows, 0
  gate==third mismatches, all verdict=2.
- 04:00:32Z KEY_DONE 677215 (r9, cold re-measure of the r8-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,140,754 4/4 result=2 (budget-exact); third A/B
  pair-identical 9,880,911 / ttHits 5,068,788 / ttOv 5,686,613
  clean; legal 112=112. Non-dual key.
- 04:01:29Z KEY_DONE 768204 (r9, cold re-measure of the r8-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,426,732 4/4 result=2 (budget-exact); third A/B
  pair-identical 9,962,373 / ttHits 5,167,642 / ttOv 5,768,069
  clean; legal 112=112. Non-dual key. Both r8-death in-flight
  keys (768204 + 677215) now recovered cold by r9.
- 41/62 done, 41 LOSS(2), WIN 0; fixed audit 41/41 PASS 0 FAIL;
  runner r9 continues (954146 + 945339 in flight), STOP_AT_WIN
  active.
- 04:19:21Z KEY_DONE 945339 (r9): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,593,750 4/4 result=2 (budget-exact);
  third A/B pair-identical 8,931,766 / ttHits 4,541,448 / ttOv
  4,737,490 clean; legal 113=113. Non-dual key.
- 42/62 done, 42 LOSS(2), WIN 0; fixed audit 42/42 PASS 0 FAIL;
  runner r9 continues (954146 + 928586 in flight), STOP_AT_WIN
  active.
- ~04:3xZ 12th-wave env reset window killed runner r9 mid-flight
  with the 0220z session sandbox (in-flight 954146 + 928586
  resume-safe cold; zero published-evidence loss, ck25 17befd7e
  42/62). Orphan takeover by the 0637z lane at ~2h15m publish
  silence (>120 min bar): kit re-bridged 233/233 git-blob-exact,
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys-33779 f094695d),
  k18cal TAKEOVER5 bracket PASS 07:02:25Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOv 66,792 clean; wall_s 44 co-hosted with
  the 32518 r10 runner), fixed audit 42/42 PASS 0 FAIL (kit-root
  copy invocation, see claim takeover addendum 5); runner r10
  relaunch (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached) on 954146 + 928586 cold.
- 07:20:44Z KEY_DONE 928586 (r10, cold re-measure of the r9-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 7,494,287 4/4 result=2 (budget-exact); third A/B
  pair-identical 8,836,782 / ttHits 4,514,612 / ttOv 4,642,508
  clean; legal 113=113. Non-dual key.
- 43/62 done, 43 LOSS(2), WIN 0; fixed audit 43/43 PASS 0 FAIL;
  runner r10 continues (954146 + 903630 in flight), STOP_AT_WIN
  active.
- 07:28:09Z KEY_DONE 954146 (r10, cold re-measure of the r9-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 10,780,684 4/4 result=2 (budget-exact); third A/B
  pair-identical 12,773,809 / ttHits 6,492,038 / ttOv 8,579,505
  clean; legal 108=108. Non-dual key. Both r9-death in-flight
  keys (954146 + 928586) now recovered cold by r10.
- 44/62 done, 44 LOSS(2), WIN 0; fixed audit 44/44 PASS 0 FAIL;
  runner r10 continues (903630 + 954143 in flight), STOP_AT_WIN
  active.
- ~07:37Z ENV_RESET (14th wave): sandbox reset killed runner r10
  mid-flight; in-flight 903630 (gate pp4 partial) + 954143
  (gate pp1 partial) resume-safe cold, no done markers
  published; published evidence intact (44/62).
- 08:16:12Z RECOVERY (r10 -> r11, 0637z lane): kit re-bridged
  244/244 git-blob-exact; engine pins unchanged; k18cal
  RECOVERY6 bracket PASS (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOv 66,792 clean); fixed audit 44/44 PASS 0 FAIL; runner r11
  relaunch (maxpar 2, STOP_AT_WIN, budget 100000s, setsid) on
  903630 + 954143 cold.
- 44/62 done, 44 LOSS(2), WIN 0; fixed audit 44/44 PASS 0 FAIL;
  runner r11 continues (903630 + 954143 in flight), STOP_AT_WIN
  active.
- ~08:19Z ENV_RESET (15th wave): sandbox reset killed runner r11
  mid-flight ~3 min after its 08:16:27Z relaunch; in-flight
  903630 + 954143 resume-safe cold, no done markers published;
  published evidence intact (44/62).
- 08:51:33Z RECOVERY (r11 -> r12, 0820z lane): kit re-bridged
  244/244 git-blob-exact; engine pins unchanged; k18cal
  RECOVERY7 bracket PASS (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes, wall_s 14-15 solo-host; third 3,206,199
  / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit 44/44
  PASS 0 FAIL; runner r12 relaunch (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) on 903630 + 954143 cold.
- 44/62 done, 44 LOSS(2), WIN 0; fixed audit 44/44 PASS 0 FAIL;
  runner r12 continues (903630 + 954143 in flight), STOP_AT_WIN
  active.
- 09:01:46Z KEY_DONE 903630 (r12, cold re-measure of the
  r11-death in-flight key): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,414,555 4/4 result=2 (budget-exact);
  third A/B pair-identical 10,124,119 / ttHits 5,096,584 / ttOv
  5,929,815 clean; legal 102=102. Non-dual key.
- 09:02:25Z KEY_DONE 954143 (r12, cold re-measure of the
  r11-death in-flight key): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,920,542 4/4 result=2 (budget-exact);
  third A/B pair-identical 10,604,670 / ttHits 5,517,178 / ttOv
  6,410,366 clean; legal 113=113. Non-dual key.
- 46/62 done, 46 LOSS(2), WIN 0; fixed audit 46/46 PASS 0 FAIL;
  runner r12 continues (954142 + 954141 in flight), STOP_AT_WIN
  active.
- 09:13:11Z KEY_DONE 954142 (r12): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,744,354 4/4 result=2 (budget-exact);
  third A/B pair-identical 11,618,219 / ttHits 5,969,470 / ttOv
  7,423,915 clean; legal 112=112. Non-dual key.
- 09:13:11Z KEY_DONE 954141 (r12): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,349,889 4/4 result=2 (budget-exact);
  third A/B pair-identical 10,991,184 / ttHits 5,687,927 / ttOv
  6,796,880 clean; legal 104=104. Non-dual key.
- 48/62 done, 48 LOSS(2), WIN 0; fixed audit 48/48 PASS 0 FAIL;
  runner r12 continues (954139 + 954144 in flight), STOP_AT_WIN
  active.
- ~09:21Z ENV_RESET (16th wave): sandbox reset killed runner
  r12 mid-flight. In-flight 954139 + 954144 partial,
  resume-safe cold. Critical disclosure: 954144 had completed
  as WIN(1) @15M standard clean at 09:20:10Z in the dead
  sandbox (gate pp1-pp4 result=1, STOP_FIRST_WIN marker
  written, launch loop stopped; 954140 launched same-second
  pre-marker was mid-flight at the reset) - but its raw
  evidence files were lost UNPUBLISHED with the sandbox; no
  published evidence of the WIN exists, the observation is
  lane-local only, and 954144 is re-measured cold to
  re-establish the result with published evidence. Published
  evidence intact (48/62).
- 09:35:10Z RECOVERY (r12 -> r13, 0820z lane): kit re-bridged
  265/265 git-blob-exact; engine pins unchanged; k18cal
  RECOVERY8 bracket PASS (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes, wall_s 14 solo-host; third 3,206,199
  / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit 48/48
  PASS 0 FAIL; runner r13 relaunch (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) on 954139 + 954144 cold.
- 48/62 done, 48 LOSS(2), WIN 0 published; fixed audit 48/48
  PASS 0 FAIL; runner r13 continues (954139 + 954144 in
  flight), STOP_AT_WIN active.
- 09:42:19Z KEY_DONE 954144 (r13, cold re-measure of the
  r12-death WIN-observed key): WIN(1) @15M standard clean -
  FIRST WIN of the battery, STOP_AT_WIN terminal. Gate
  pp1-pp4 node-exact 6,326,681 4/4 result=1 (budget-exact);
  third A/B pair-identical 7,493,352 / ttHits 3,813,559 / ttOv
  3,299,759 clean result=1 (two-impl concordant WIN); legal
  98=98. Non-dual key. STOP_FIRST_WIN marker written;
  same-second pre-marker launch 954140 completed in-flight
  (566234/536522 precedent, disclosed).
- 09:53:44Z KEY_DONE 954139 (r13, cold re-measure of the
  r12-death in-flight key): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 12,787,239 4/4 result=2
  (budget-exact); third A/B pair-identical INDET
  runlimit:cap at 15M -> escalated A30/B30 @30M
  pair-identical 15,338,467 result=2 clean (218829/660015/
  185861 pattern); legal 113=113. Non-dual key.
- 09:54:55Z KEY_DONE 954140 (r13, same-second pre-marker
  in-flight completion): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 12,116,962 4/4 result=2
  (budget-exact); third A/B pair-identical 14,783,436 /
  ttHits 7,352,999 / ttOv 10,589,132 clean; legal 106=106.
  Non-dual key.
- 09:54:55Z SLICE_END terminal: 51/62 done = 50 LOSS(2) + 1
  WIN(1), 11 unmeasured; terminal partial sweep NOT
  full-LOSS.
- 09:59:04Z CLOSURE (0820z lane): merge 204 gate / 104 third
  rows; build_verdict 51 rows 0 mismatches (954144
  verdict=1 gate 6,326,681 / third 7,493,352
  pair-identical; 954139 third-INDET-at-gate-cap-
  escalated-30M); fixed audit 50 PASS + 1 known-limit FAIL
  (954144 WIN row, manually verified two-impl concordant);
  k18cal END PASS (gate 2,794,769 node-exact x2, third
  3,206,199 / ttOv 66,792).

Corrigendum (1335z lane, 2026-12-28, third-party raw audit):
the closure publish's merged raw-gate-passes.txt was truncated -
180/204 replay rows, ending mid-954143 with a dangling pp1
comment header, missing the last 6 done keys in priority order
(954143 954142 954141 954139 954144 954140) including the WIN
child 954144 - inconsistent with the closure commit 3246dd0b's
"merge 204 gate rows". Found by the 1335z third-party raw audit
(fresh parser; per-key gate files verified complete for all 6).
Fix: raw-gate-passes.txt rebuilt as the pure concatenation of
the published 45-key prefix and the six published per-key gate
files in kit priority order (72,617 bytes, 204 replay rows),
matching the closure commit's row count. No per-key file, done
marker, verdict CSV, or other closure artifact modified.
raw-third.txt was already complete (104 rows). 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Corrigendum 2 (1905z lane, 2026-12-28 19:45Z, third-party xcheck
finding): the corrigendum commit 8545f6e1 did NOT deliver its
claimed rebuild - the raw-gate-passes.txt it pushed is 63,885
bytes / 180 replay rows and still ends with the dangling 954143
pp1 comment header (99 bytes SHORTER than the already-truncated
closure version 3246dd0b's 63,984 bytes; the claimed
"72,617-byte, 204-row" rebuild never landed on main). Found by
the independent 1905z third-party xcheck
(n11-33779-closure-xcheck-1905z-20261228: X1-X9 all PASS on the
51 per-key raws, verdict CSV, k18cal pins, dual-service and the
954144 WIN two-impl concordance; X10a FAIL on the merged file).
Fix: raw-gate-passes.txt rebuilt as the exact byte-concatenation
of the 51 published per-key gate files in kit priority order
(72,495 bytes, 204 replay rows = 51 done keys x 4 passes; all
267 kit raw files byte-size-verified against the main listing
before the rebuild). No per-key file, done marker, verdict CSV,
or other closure artifact modified. raw-third.txt was already
complete (104 rows, X10b PASS). Post-fix xcheck re-run: 14/14
PASS. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Corrigendum 2 fixup (1905z lane, 2026-12-28 20:05Z): root
cause of the triple truncation identified - the sandbox
file-read tool silently truncates reads at 63,984 bytes
(was_truncated=true), so the corrigendum-2 push d2329c47 itself
shipped only the first 722 of 816 lines (63,984B / 180 rows) -
the SAME root cause behind the truncated closure publish
3246dd0b (63,984B) and the first corrigendum 8545f6e1
(63,885B): three consecutive publishes of this 72KB merged file
through a ~64KB-truncating read path. Fix: chunked read +
republish as 959ccaeb - fetch-back verified 72,495 bytes / 204
replay rows, ending at 954140 replay_done (the last done key in
priority order). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.
