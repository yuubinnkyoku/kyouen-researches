# 32518 battery log (0730z session, 2026-12-27)

- 07:3xZ stake prep: rank 204 = 32518@62 per
  queue-prestage-r190-211.csv. keys-32518.txt fetched from the
  2045z prestage (git blob
  5087dec5fa2e0f36e46bfc7d20c5255dd7b1d3e8 byte-exact on fetch;
  sha256
  2b4f7df3a4bc4d9e2974868c3cb6efc08a5bbd835df90a45957f91e055
  01eb8f matches the committed LF file directly - no erratum),
  legal mean 107.355 (min 92 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (cross-check vs the post-addendum-8 WIN kids
  list incl. 892850/900125/896783: 0 hits).
  Serves-closure {16831 32518 32892 33069 33072},
  dual_service_keys 4 per the queue row; 33069 unclaimed (rank
  205), 33072 CLOSED 1355z, 16831 1550z kit, 32892 2020z stake
  kit. Kit sed 30316 -> 32518 (inverse roundtrip 7/7, engine
  pins unchanged: jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce).
- 30541 YIELD DISCLOSURE: this lane had prepared a full 30541
  kit (sed from the same 30316 closure state, k18cal START PASS
  07:38:05Z, pre-stake re-check clean at ~07:35Z) but detected
  the parallel 0600z lane's stake d03d3056 (07:36:08Z) at
  fetch-back and yielded without pushing anything (first-claim
  precedent). Nothing of this lane exists in any 30541 path.
- 07:40:09Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- Dual-service identity confirmation (pre-stake):
  children-u62.csv lookup (0900z measure-order-validation kit
  input, git blob 102d34da47e23eb3fdfb9a5799f7139e14914aef,
  fetched byte-exact) confirms the 4 dual keys: 937848 serves
  {32518, 33069} (priority 21), 937853 serves {32518, 33072}
  (priority 22), 559646 serves {16831, 32518} (priority 35),
  937647 serves {32518, 32892} (priority 61) - the first four
  keys of this keyset; the runner's first wave (937848, 937853)
  is dual-heavy. A WIN on 937848 would be a fresh WIN witness
  for unclaimed 33069; a WIN on 937853 would be a cross-kit
  record vs the CLOSED 1355z 33072 battery (adoption-pending;
  chain-owner adjudication).
- 07:46:18Z 937853 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,659,392 4/4 result=2, third A/B
  pair-identical 4,238,663 / ttHits 2,331,306 / ttOv 414,013
  clean result=2 - gate/third verdict concordant; legal 94=94
  PASS). Dual-service {32518, 33072}: LOSS, no witness (33072
  already CLOSED 1355z). 1st key measured, cold-start.
- 07:50:52Z 937848 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,490,627 4/4 result=2, third A/B
  pair-identical 8,854,804 / ttHits 4,524,213 / ttOv 4,660,515
  clean result=2 - gate/third verdict concordant; legal 108=108
  PASS).
  Dual-service {32518, 33069}: LOSS, no fresh witness for
  unclaimed 33069. 2nd key measured, cold-start. First wave
  (both dual keys) complete: 2/62 LOSS(2), WIN 0. 559646
  (priority 3, dual {16831, 32518}) and 937647 (priority 4,
  dual {32518, 32892}) in flight.
- 13:18:41Z takeover (1245z lane): orphan takeover after ~5h25m
  publish silence (last publish ck1 19269484 07:52:32Z, 2/62;
  runner r1 dead with the 0730z session sandbox). Kit re-bridge
  27/27 blob-sha1-exact, engine pins unchanged; k18cal TAKEOVER
  bracket PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199/ttHits 1,825,665/ttOv 66,792 clean; wall inflated
  by host sharing with the 33779 runner, disclosed); fixed
  audit 2/2 PASS 0 FAIL. In-flight 559646 + 937647 (dual keys
  3/4 and 4/4) resume-safe cold. Runner r2 next (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 13:31:17Z KEY_DONE 937647 (r2, dual 4/4 {32518, 32892}):
  LOSS(2) @15M standard clean. Gate pp1-pp4 node-exact
  5,169,712 4/4 result=2; third A/B pair-identical 6,097,267
  clean; legal 106=106. Cold re-measure of the r1 in-flight
  key; LOSS => no witness for 32892.
- 13:37:50Z KEY_DONE 559646 (r2, dual 3/4 {16831, 32518}):
  LOSS(2) @15M standard clean. Gate pp1-pp4 node-exact
  7,819,001 4/4 result=2; third A/B pair-identical 9,197,518
  clean; legal 108=108. Cold re-measure of the r1 in-flight
  key; LOSS => no witness for 16831. All 4 dual-service keys
  complete, all LOSS(2); 4/62 done, 4 LOSS(2), WIN 0; fixed
  audit 4/4 PASS 0 FAIL; 937729 + 937837 in flight.
- ~13:45Z env reset killed the takeover runner r2 mid-flight
  with its session sandbox (same failure class as the ~12:18Z
  reset on the 1130z lane; the 33779 runner r1 on this host
  died with it) - in-flight 937729 + 937837 resume-safe cold
  (no done markers, no completed-but-unpublished keys;
  measured-evidence loss ZERO for this battery). Recovery:
  kit re-bridged 38/38 blob-sha1-exact, engine pins unchanged,
  k18cal RECOVERY2 bracket PASS 13:55:21Z (gate 2,794,769
  node-exact pp1/pp2, third 3,206,199/ttHits 1,825,665/ttOv
  66,792 clean), fixed audit 4/4 PASS 0 FAIL; runner r3
  relaunch 13:56:28Z (single instance, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached) on 937729 + 937837 cold.
- 14:09:47Z KEY_DONE 937837: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,690,727 4/4 result=2; third A/B
  pair-identical 6,676,531 clean; legal 103=103. Non-dual.
  Cold re-measure of the ~13:45Z reset-lost in-flight key
  (r2-era, no done marker); LOSS => no witness.
- 14:11:05Z KEY_DONE 937729: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,185,583 4/4 result=2; third A/B
  pair-identical 7,353,408 clean; legal 110=110. Non-dual.
  Cold re-measure of the ~13:45Z reset-lost in-flight key
  (r2-era, no done marker); LOSS => no witness. 6/62 done,
  6 LOSS(2), WIN 0; fixed audit 6/6 PASS 0 FAIL; 937850 +
  937849 in flight.
- 14:22:52Z KEY_DONE 937850: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,676,050 4/4 result=2; third A/B
  pair-identical 6,679,430 clean; legal 115=115. Non-dual.
- 14:27:40Z KEY_DONE 937849: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,032,508 4/4 result=2; third A/B
  pair-identical 8,330,632 clean; legal 114=114. Non-dual.
  8/62 done, 8 LOSS(2), WIN 0; fixed audit 8/8 PASS 0 FAIL;
  937852 + 937851 in flight.
- 19:16Z takeover (1907z lane): orphan takeover after ~4h45m
  publish silence (last publish ck4 95c915e0 14:31Z, 8/62; runner
  r3 dead with the 1245z session sandbox). Kit re-bridge 59/59
  blob-sha1-exact, engine pins unchanged; k18cal TAKEOVER2
  bracket PASS 19:14:05Z (gate pp1/pp2 node-exact 2,794,769
  result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean;
  solo-host wall 14s/10.5s); fixed audit 8/8 PASS 0 FAIL.
  In-flight 937852 + 937851 resume-safe cold. Runner r4 next
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached).
- 19:23:22Z KEY_DONE 937852 (r4): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,558,267 4/4 result=2; third A/B
  pair-identical 7,891,134 / ttHits 4,116,049 clean; legal
  115=115. Non-dual. Cold re-measure of the r3-death in-flight
  key (no done marker at takeover); LOSS => no witness.
- 19:26:30Z KEY_DONE 937851 (r4): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,454,825 4/4 result=2; third A/B
  pair-identical 10,027,917 / ttHits 5,051,856 clean; legal
  106=106. Non-dual. Cold re-measure of the r3-death in-flight
  key; LOSS => no witness. 10/62 done, 10 LOSS(2), WIN 0;
  fixed audit 10/10 PASS 0 FAIL; 387173 + 469808 in flight
  (runner r4, 1907z takeover lane).
- 19:35:36Z KEY_DONE 387173 (r4): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,738,629 4/4 result=2; third A/B
  pair-identical 6,674,750 / ttHits 3,610,357 clean; legal
  111=111. Non-dual. 11/62 done, 11 LOSS(2), WIN 0; fixed
  audit 11/11 PASS 0 FAIL; 469808 + 659832 in flight (runner
  r4, 1907z takeover lane).
- 19:46:07Z KEY_DONE 469808 (r4): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,080,339 4/4 result=2; third A/B
  pair-identical 9,529,417 / ttHits 4,910,285 clean; legal
  109=109. Non-dual. 12/62 done, 12 LOSS(2), WIN 0; fixed
  audit 12/12 PASS 0 FAIL; 659832 + 756619 in flight (runner
  r4, 1907z takeover lane).
- 19:50:00Z KEY_DONE 659832 (r4): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,968,994 4/4 result=2; third A/B
  pair-identical 7,030,451 / ttHits 3,614,217 clean; legal
  107=107. Non-dual. 13/62 done, 13 LOSS(2), WIN 0; fixed
  audit 13/13 PASS 0 FAIL; 756619 + 829032 in flight (runner
  r4, 1907z takeover lane).
- 19:55:59Z KEY_DONE 756619 (r4): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,230,286 4/4 result=2; third A/B
  pair-identical 4,899,943 / ttHits 2,665,184 clean; legal
  104=104. Non-dual. 14/62 done, 14 LOSS(2), WIN 0; fixed
  audit 14/14 PASS 0 FAIL; 829032 + 880502 in flight (runner
  r4, 1907z takeover lane).
- ~20:07Z env reset (7th wave) killed runner r4 mid-flight with
  its session sandbox (same failure class as the ~13:45Z wave).
  In-flight 829032 + 880502 resume-safe cold (no done markers);
  zero completed-but-unpublished keys - all 6 r4-era keys were
  published at ck5-ck9 (measured-evidence loss ZERO). Recovery:
  kit re-bridged 90/90 blob-sha1-exact from main, engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-32518 2b4f7df3), k18cal
  RECOVERY3 bracket PASS 20:21:53Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199/ttHits 1,825,665/ttOv
  66,792 clean; solo wall 14-15s), fixed audit 14/14 PASS
  0 FAIL. Runner r5 relaunch (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached) on 829032 + 880502 cold.
- 20:35:49Z KEY_DONE 880502 (r5): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,568,741 4/4 result=2; third A/B
  pair-identical 6,515,604 / ttHits 3,438,404 clean; legal
  114=114. Non-dual. Cold re-measure of the ~20:07Z env-reset
  in-flight key (r4 death, no done marker); LOSS => no witness.
  15/62 done, 15 LOSS(2), WIN 0.
- 20:46:05Z KEY_DONE 903290 (r5): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,459,484 4/4 result=2; third A/B
  pair-identical 5,115,335 / ttHits 2,882,394 clean; legal
  92=92. Non-dual. 16/62 done, 16 LOSS(2), WIN 0.
- 20:48:18Z KEY_DONE 829032 (r5): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,502,029 4/4 result=2; third A/B
  pair-identical 12,512,188 / ttHits 6,103,370 clean; legal
  113=113. Non-dual. Cold re-measure of the ~20:07Z env-reset
  in-flight key (r4 death, no done marker); LOSS => no witness.
  17/62 done, 17 LOSS(2), WIN 0; fixed audit 17/17 PASS 0 FAIL;
  927110 + 936432 in flight (runner r5, 1907z recovery lane).
- 20:52:26Z KEY_DONE 927110 (r5): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 2,765,300 4/4 result=2; third A/B
  pair-identical 3,147,363 / ttHits 1,811,201 clean; legal
  109=109. Non-dual. 18/62 done, 18 LOSS(2), WIN 0.
- 20:57:09Z KEY_DONE 936432 (r5): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,816,384 4/4 result=2; third A/B
  pair-identical 4,450,332 / ttHits 2,391,648 clean; legal
  102=102. Non-dual. 19/62 done, 19 LOSS(2), WIN 0; fixed
  audit 19/19 PASS 0 FAIL; 935558 + 934658 in flight (runner
  r5, 1907z recovery lane).
- 22:44Z inheritance takeover 3 (2220z lane, same long-term lane
  as the dead 1907z owner): last battery publish ck11 36c9ba01
  20:59:38Z (19/62); runner r5 (relaunched 20:23:03Z) killed
  mid-flight with the 1907z session sandbox on 935558 + 934658
  (resume-safe cold, no done markers published); published ground
  truth 19/62 done, 19 LOSS(2), WIN 0; bridge 116/116
  git-blob-exact; engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-32518
  2b4f7df3); k18cal TAKEOVER3 bracket PASS 22:44:16Z (gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean; wall_s
  inflated by the co-hosted 33779 maxpar-2 runner); fixed audit
  19/19 PASS 0 FAIL; runner r6 relaunch next (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached); measurement
  ownership moves to the 2220z sandbox lineage, foreign publish
  triggers yield.
- 23:08:19Z KEY_DONE 935558 (r6, cold re-measure of the r5-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,445,935 4/4 result=2 (budget-exact); third A/B
  pair-identical 3,977,546 clean; legal 110=110. Non-dual key.
- 23:08:59Z KEY_DONE 934658 (r6, cold re-measure of the r5-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,707,472 4/4 result=2; third A/B pair-identical
  4,289,067 clean; legal 110=110. Non-dual key.
- 21/62 done, 21 LOSS(2), WIN 0; fixed audit 21/21 PASS 0 FAIL;
  runner r6 continues (839817 + 415747 in flight), STOP_AT_WIN
  active.
- 23:15:57Z KEY_DONE 415747 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,126,885 4/4 result=2; third A/B
  pair-identical 3,601,475 clean; legal 102=102. Non-dual key.
- 23:19:18Z KEY_DONE 839817 (r6): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,719,318 4/4 result=2; third A/B
  pair-identical 5,526,611 clean; legal 111=111. Non-dual key.
- 23/62 done, 23 LOSS(2), WIN 0; runner r6 continues (854840 +
  933648 in flight), STOP_AT_WIN active.
- ~23:25Z env reset (9th documented wave) killed runner r6
  mid-flight with the session sandbox (in-flight 854840 +
  933648 resume-safe cold; zero published-evidence loss, ck13
  d2030023 23/62). Recovery: kit re-bridged 137/137
  git-blob-exact, engine pins unchanged, k18cal RECOVERY4
  bracket PASS 23:40:31Z (gate pp1/pp2 node-exact 2,794,769
  result=2; third 3,206,199/ttHits 1,825,665/ttOv 66,792
  clean), fixed audit 23/23 PASS 0 FAIL; runner r7 relaunch
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached) on
  854840 + 933648 cold.
- 23:47:33Z KEY_DONE 854840 (r7, cold re-measure of the reset-lost
  r6 in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,055,040 4/4 result=2; third A/B pair-identical
  3,517,573 clean; legal 101=101. Non-dual key.
- 23:54:49Z KEY_DONE 932606 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,287,914 4/4 result=2; third A/B
  pair-identical 3,793,018 clean; legal 99=99. Non-dual key.
- 25/62 done, 25 LOSS(2), WIN 0; runner r7 continues (933648 +
  931523 in flight), STOP_AT_WIN active.
- 00:00:46Z KEY_DONE 933648 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,066,551 4/4 result=2; third A/B
  pair-identical 8,291,807 / ttHits 4,363,381 clean; legal
  104=104. Non-dual key.
- 26/62 done, 26 LOSS(2), WIN 0; runner r7 continues (931523 +
  next key in flight), STOP_AT_WIN active.
- 00:05:07Z KEY_DONE 931523 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,360,393 4/4 result=2; third A/B
  pair-identical 5,062,072 / ttHits 2,786,167 clean; legal
  110=110. Non-dual key.
- 27/62 done, 27 LOSS(2), WIN 0; runner r7 continues (930449 +
  937407 in flight), STOP_AT_WIN active.
- 00:07:01Z KEY_DONE 930449 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,923,303 4/4 result=2; third A/B
  pair-identical 4,577,959 / ttHits 2,459,101 clean; legal
  103=103. Non-dual key.
- 28/62 done, 28 LOSS(2), WIN 0; runner r7 continues (937407 +
  937448 in flight), STOP_AT_WIN active.
- 00:11:00Z KEY_DONE 937407 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 2,526,267 4/4 result=2; third A/B
  pair-identical 2,899,912 / ttHits 1,636,086 clean; legal
  98=98. Non-dual key.
- 29/62 done, 29 LOSS(2), WIN 0; runner r7 continues (937448 +
  930728 in flight), STOP_AT_WIN active.
- 00:18:53Z KEY_DONE 937448 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,018,543 4/4 result=2; third A/B
  pair-identical 5,877,615 / ttHits 3,128,628 clean; legal
  107=107. Non-dual key.
- 30/62 done, 30 LOSS(2), WIN 0; runner r7 continues (930728 +
  next key in flight), STOP_AT_WIN active.
- 00:20:13Z KEY_DONE 930728 (r7): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,875,336 4/4 result=2; third A/B
  pair-identical 4,487,200 / ttHits 2,475,340 clean; legal
  96=96. Non-dual key.
- 31/62 done, 31 LOSS(2), WIN 0; runner r7 continues (772685 +
  325500 in flight), STOP_AT_WIN active.
- ~02:44Z orphan takeover 4 (0220z lane): last battery publish ck20
  1dec786a 00:22:45Z (31/62), ~120 min silence vs the ~120 min
  orphan bar; runner r7 (relaunched 23:40:56Z, last KEY_DONE 930728
  00:20:13Z) dead with the 2220z session sandbox (silent since the
  ~00:57Z 10th-wave env reset window, no recovery publish),
  in-flight 772685 + 325500 resume-safe cold (no done markers
  published); published ground truth 31/62 done, 31 LOSS(2), WIN 0;
  bridge 178/178 git-blob-exact (19 kit/doc files + 159 raw files);
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys-32518 2b4f7df3);
  k18cal TAKEOVER4 bracket PASS 02:39:56Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOv 66,792 clean); fixed audit 31/31 PASS 0
  FAIL; runner r8 relaunch next (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached); measurement ownership moves to the
  0220z sandbox lineage, foreign publish triggers yield.
- 02:50:10Z KEY_DONE 325500 (r8, cold re-measure of the r7-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,478,812 4/4 result=2 (budget-exact); third A/B
  pair-identical 4,011,685 / ttHits 2,232,128 / ttOv 305,502
  clean; legal 106=106. Non-dual key.
- 32/62 done, 32 LOSS(2), WIN 0; fixed audit 32/32 PASS 0 FAIL;
  runner r8 continues (772685 + 794952 in flight), STOP_AT_WIN
  active.
- 02:52:54Z KEY_DONE 772685 (r8, cold re-measure of the r7-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 4,490,398 4/4 result=2 (budget-exact); third A/B
  pair-identical 5,187,956 / ttHits 2,897,038 / ttOv 1,087,287
  clean; legal 110=110. Non-dual key. Both r7-death in-flight
  keys (772685 + 325500) now recovered cold by r8.
- 33/62 done, 33 LOSS(2), WIN 0; fixed audit 33/33 PASS 0 FAIL;
  runner r8 continues (794952 + 937359 in flight), STOP_AT_WIN
  active.
- 03:06:23Z KEY_DONE 937359 (r8): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,884,431 4/4 result=2 (budget-exact);
  third A/B pair-identical 5,729,561 / ttHits 3,033,156 / ttOv
  1,568,588 clean; legal 112=112. Non-dual key.
- 34/62 done, 34 LOSS(2), WIN 0; fixed audit 34/34 PASS 0 FAIL;
  runner r8 continues (794952 + 937319 in flight), STOP_AT_WIN
  active.
- 03:12:33Z KEY_DONE 794952 (r8, cold re-measure of the r7-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,309,634 4/4 result=2 (budget-exact); third A/B
  pair-identical 9,882,053 / ttHits 5,181,783 / ttOv 5,687,749
  clean; legal 114=114. Non-dual key.
- 35/62 done, 35 LOSS(2), WIN 0; fixed audit 35/35 PASS 0 FAIL;
  runner r8 continues (937319 + 937285 in flight), STOP_AT_WIN
  active.
- 03:17:32Z KEY_DONE 937319 (r8): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,855,281 4/4 result=2 (budget-exact);
  third A/B pair-identical 5,708,975 / ttHits 2,997,003 / ttOv
  1,551,641 clean; legal 108=108. Non-dual key.
- 36/62 done, 36 LOSS(2), WIN 0; fixed audit 36/36 PASS 0 FAIL;
  runner r8 continues (937285 + 904253 in flight), STOP_AT_WIN
  active.
- ~03:24Z env reset (11th documented wave) killed runner r8
  mid-flight with the session sandbox (in-flight 937285 + 904253
  resume-safe cold; zero published-evidence loss, ck25 cef6e752
  36/62). Recovery: kit re-bridged 201/201 git-blob-exact, engine
  pins unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce), k18cal RECOVERY5 bracket PASS 03:40:55Z
  (gate pp1/pp2 node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean), fixed audit
  36/36 PASS 0 FAIL; runner r9 relaunch 03:41:04Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) on 937285 + 904253
  cold. Mid-battery closure-pipeline dry-run at 36 keys: merge_raw
  141 gate rows / 68 third rows, build_verdict 34 rows at the time
  of the run, 0 gate==third mismatches.
- 03:56:58Z KEY_DONE 904253 (r9, cold re-measure of the r8-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 6,746,019 4/4 result=2 (budget-exact); third A/B
  pair-identical 7,878,752 / ttHits 4,114,586 / ttOv 3,684,757
  clean; legal 115=115. Non-dual key.
- 03:57:48Z KEY_DONE 937285 (r9, cold re-measure of the r8-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 6,963,026 4/4 result=2 (budget-exact); third A/B
  pair-identical 8,226,307 / ttHits 4,331,823 / ttOv 4,032,119
  clean; legal 115=115. Non-dual key. Both r8-death in-flight
  keys (937285 + 904253) now recovered cold by r9.
- 38/62 done, 38 LOSS(2), WIN 0; fixed audit 38/38 PASS 0 FAIL;
  runner r9 continues (682406 + 1606 in flight), STOP_AT_WIN
  active.
- 04:04:35Z KEY_DONE 1606 (r9): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 2,936,483 4/4 result=2 (budget-exact);
  third A/B pair-identical 3,352,260 / ttHits 1,939,013 / ttOv
  96,340 clean; legal 108=108. Non-dual key.
- 04:07:06Z KEY_DONE 682406 (r9): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,461,732 4/4 result=2 (budget-exact);
  third A/B pair-identical 5,237,422 / ttHits 2,760,911 / ttOv
  1,126,501 clean; legal 102=102. Non-dual key.
- 40/62 done, 40 LOSS(2), WIN 0; fixed audit 40/40 PASS 0 FAIL;
  runner r9 continues (709874 + 913721 in flight), STOP_AT_WIN
  active.
- 04:14:06Z KEY_DONE 709874 (r9): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,211,397 4/4 result=2 (budget-exact);
  third A/B pair-identical 4,914,796 / ttHits 2,619,318 / ttOv
  865,774 clean; legal 101=101. Non-dual key.
- 41/62 done, 41 LOSS(2), WIN 0; fixed audit 41/41 PASS 0 FAIL;
  runner r9 continues (913721 + 937620 in flight), STOP_AT_WIN
  active.
- 04:19:32Z KEY_DONE 913721 (r9): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,253,068 4/4 result=2 (budget-exact);
  third A/B pair-identical 6,133,412 / ttHits 3,317,101 / ttOv
  1,956,961 clean; legal 113=113. Non-dual key.
- 42/62 done, 42 LOSS(2), WIN 0; fixed audit 42/42 PASS 0 FAIL;
  runner r9 continues (937620 + 937560 in flight), STOP_AT_WIN
  active.
- ~04:3xZ 12th-wave env reset window killed runner r9 mid-flight
  with the 0220z session sandbox (in-flight 937620 + 937560
  resume-safe cold; zero published-evidence loss, ck29 0eaf5365
  42/62). Orphan takeover by the 0637z lane at ~2h15m publish
  silence (>120 min bar): kit re-bridged 235/235 git-blob-exact,
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys-32518 2b4f7df3),
  k18cal TAKEOVER5 bracket PASS 06:51:12Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOv 66,792 clean; wall_s 14 solo-host),
  fixed audit 42/42 PASS 0 FAIL (kit-root copy invocation, see
  claim takeover addendum 5); runner r10 relaunch (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) on 937620 +
  937560 cold.
- 06:59:26Z KEY_DONE 937620 (r10, cold re-measure of the r9-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 5,661,906 4/4 result=2 (budget-exact); third A/B
  pair-identical 6,422,843 / ttHits 3,554,203 / ttOv 2,237,888
  clean; legal 102=102. Non-dual key.
- 07:02:21Z KEY_DONE 937560 (r10, cold re-measure of the r9-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 7,262,661 4/4 result=2 (budget-exact); third A/B
  pair-identical 8,563,066 / ttHits 4,297,171 / ttOv 4,368,795
  clean; legal 111=111. Non-dual key. Both r9-death in-flight
  keys (937620 + 937560) now recovered cold by r10.
- 44/62 done, 44 LOSS(2), WIN 0; fixed audit 44/44 PASS 0 FAIL;
  runner r10 continues (937496 + 886967 in flight), STOP_AT_WIN
  active.
- 07:05:20Z KEY_DONE 937496 (r10): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,973,511 4/4 result=2 (budget-exact);
  third A/B pair-identical 4,588,123 / ttHits 2,557,036 / ttOv
  625,963 clean; legal 115=115. Non-dual key.
- 07:14:44Z KEY_DONE 886967 (r10): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,741,445 4/4 result=2 (budget-exact);
  third A/B pair-identical 6,695,272 / ttHits 3,569,433 / ttOv
  2,506,343 clean; legal 106=106. Non-dual key.
- 46/62 done, 46 LOSS(2), WIN 0; fixed audit 46/46 PASS 0 FAIL;
  runner r10 continues (563902 + 225487 in flight), STOP_AT_WIN
  active.
- 07:16:26Z KEY_DONE 563902 (r10): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,922,665 4/4 result=2 (budget-exact);
  third A/B pair-identical 5,788,786 / ttHits 3,037,253 / ttOv
  1,624,845 clean; legal 103=103. Non-dual key.
- 07:21:57Z KEY_DONE 597408 (r10): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 2,549,583 4/4 result=2 (budget-exact);
  third A/B pair-identical 2,928,611 / ttHits 1,611,139 / ttOv
  33,408 clean; legal 104=104. Non-dual key.
- 48/62 done, 48 LOSS(2), WIN 0; fixed audit 48/48 PASS 0 FAIL;
  runner r10 continues (225487 + 895809 in flight), STOP_AT_WIN
  active.
- 07:26:10Z KEY_DONE 225487 (r10): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,977,371 4/4 result=2 (budget-exact);
  third A/B pair-identical 5,811,832 / ttHits 3,134,294 / ttOv
  1,649,273 clean; legal 102=102. Non-dual key.
- 49/62 done, 49 LOSS(2), WIN 0; fixed audit 49/49 PASS 0 FAIL;
  runner r10 continues (895809 + 926463 in flight), STOP_AT_WIN
  active.
- ~07:37Z ENV_RESET (14th wave): sandbox reset killed runner r10
  mid-flight; in-flight 895809 (gate pp3 partial) + 926463
  (gate pp2 partial) resume-safe cold, no done markers
  published; published evidence intact (49/62).
- 07:54:54Z RECOVERY (r10 -> r11, 0637z lane): kit re-bridged
  271/271 git-blob-exact; engine pins unchanged; k18cal
  RECOVERY6 bracket PASS (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOv 66,792 clean); fixed audit 49/49 PASS 0 FAIL; runner r11
  relaunch (maxpar 2, STOP_AT_WIN, budget 100000s, setsid) on
  895809 + 926463 cold.
- 49/62 done, 49 LOSS(2), WIN 0; fixed audit 49/49 PASS 0 FAIL;
  runner r11 continues (895809 + 926463 in flight), STOP_AT_WIN
  active.
- 08:04:13Z KEY_DONE 926463 (r11): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,517,341 4/4 result=2 (budget-exact);
  third A/B pair-identical 9,054,275 / ttHits 4,654,233 / ttOv
  4,859,994 clean; legal 113=113. Non-dual key.
- 08:06:32Z KEY_DONE 895809 (r11): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,643,076 4/4 result=2 (budget-exact);
  third A/B pair-identical 11,491,541 / ttHits 5,898,297 / ttOv
  7,297,237 clean; legal 108=108. Non-dual key.
- 08:10:50Z KEY_DONE 937720 (r11): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,886,192 4/4 result=2 (budget-exact);
  third A/B pair-identical 6,919,865 / ttHits 3,616,072 / ttOv
  2,728,198 clean; legal 98=98. Non-dual key.
- 08:13:17Z KEY_DONE 937671 (r11): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,909,705 4/4 result=2 (budget-exact);
  third A/B pair-identical 6,971,954 / ttHits 3,651,145 / ttOv
  2,780,443 clean; legal 115=115. Non-dual key.
- 08:16:21Z KEY_DONE 116777 (r11): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,153,991 4/4 result=2 (budget-exact);
  third A/B pair-identical 4,811,052 / ttHits 2,622,425 / ttOv
  784,434 clean; legal 110=110. Non-dual key.
- 54/62 done, 54 LOSS(2), WIN 0; fixed audit 54/54 PASS 0 FAIL;
  runner r11 continues (524926 + 651817 in flight), STOP_AT_WIN
  active.
- 08:28:14Z KEY_DONE 651817 (r11): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,169,481 4/4 result=2 (budget-exact);
  third A/B pair-identical 6,003,374 / ttHits 3,261,131 / ttOv
  1,829,786 clean; legal 108=108. Non-dual key.
- 08:29:10Z KEY_DONE 524926 (r11): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,523,260 4/4 result=2 (budget-exact);
  third A/B pair-identical 8,871,753 / ttHits 4,572,683 / ttOv
  4,677,482 clean; legal 108=108. Non-dual key.
- 56/62 done, 56 LOSS(2), WIN 0; fixed audit 56/56 PASS 0 FAIL;
  runner r11 continues (750765 + 824569 in flight), STOP_AT_WIN
  active.
- ~08:38Z ENV_RESET (15th wave): sandbox reset killed runner r11
  mid-flight; in-flight 750765 + 824569 resume-safe cold, no done
  markers published; published evidence intact (56/62, ck35
  c8d3cb8c 08:34:10Z). The 0637z lane session did not recover
  from this wave (no recovery publish in the 57 min to 09:31Z,
  while the 0738z and 0820z lanes recovered from the same wave
  within ~30 min).
- 09:31:00Z TAKEOVER6 (r11 -> r12, 0930z long-term lane): orphan
  takeover at 57 min publish silence, below the 120 min bar,
  justified by the 15th-wave reset evidence + the lane-death
  pattern above (disclosed here for the record; first-claim
  yield precedent applies if the 0637z lineage returns). Kit
  re-bridged 305/305 git-blob-exact + the raw-k18cal pair as
  published-prefix + bracket (excluded from the blob count per
  lane convention); engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-32518
  2b4f7df3); k18cal TAKEOVER6 bracket PASS 09:35:35Z (gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed
  audit 56/56 PASS 0 FAIL (kit-root copy invocation per the
  takeover5 addendum); runner r12 relaunch (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached) on 750765 + 824569 cold.
  Single runner instance verified via /proc cmdline scan.
- 09:47:18Z KEY_DONE 750765 (r12, cold re-measure of the
  r11-death in-flight key): LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 4,669,841 4/4 result=2 (budget-exact);
  third A/B pair-identical 5,486,915 / ttHits 2,863,886 / ttOv
  1,342,976 clean; legal 101=101. Non-dual key.
- 09:53:15Z KEY_DONE 824569 (r12, cold re-measure of the
  r11-death in-flight key): LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 9,354,797 4/4 result=2 (budget-exact);
  third A/B pair-identical 10,957,541 / ttHits 5,579,590 / ttOv
  6,763,237 clean; legal 115=115. Non-dual key. Both r11-death
  in-flight keys (750765 + 824569) now recovered cold by r12.
- 09:54:20Z KEY_DONE 877273 (r12): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,852,269 4/4 result=2 (budget-exact);
  third A/B pair-identical 6,970,850 / ttHits 3,623,473 / ttOv
  2,779,154 clean; legal 110=110. Non-dual key.
- 09:58:10Z KEY_DONE 293715 (r12): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,183,246 4/4 result=2 (budget-exact);
  third A/B pair-identical 3,658,848 / ttHits 2,055,632 / ttOv
  172,360 clean; legal 109=109. Non-dual key.
- 10:04:46Z KEY_DONE 76728 (r12): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,209,051 4/4 result=2 (budget-exact);
  third A/B pair-identical 6,058,930 / ttHits 3,273,365 / ttOv
  1,884,055 clean; legal 114=114. Non-dual key.
- 10:05:21Z KEY_DONE 189844 (r12): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,108,292 4/4 result=2 (budget-exact);
  third A/B pair-identical 11,816,610 / ttHits 6,038,946 / ttOv
  7,622,306 clean; legal 113=113. Non-dual key. Runner r12
  SLICE_END 10:05:21Z done=62/62 elapsed=1420.
- 62/62 done, 62 LOSS(2), WIN 0; STOP_AT_WIN never triggered
  (no stop-first-win marker); fixed audit 62/62 PASS 0 FAIL
  (audit-closure-1015z.log, kit-root copy invocation).
