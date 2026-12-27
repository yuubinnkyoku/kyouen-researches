# battery-log (34812, 1455z session)

- 15:22:06Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Kit sed 34070 ->
  34812, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged. 0/62 done.
- 15:23:24Z runner r1 launched (parallel_slice_34812.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid detached); 902977 +
  962220 cold first (dual keys priority 1-2).
- 15:31:17Z KEY_DONE 902977: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,815,924 4/4 result=2; third A/B
  pair-identical 6,907,270 / ttHits 3,664,370 clean; legal
  108=108. Dual {30541, 34812} priority 1. CROSS-KIT NODE-EXACT
  reproduction of the 30541 kit published raws (gate 5,815,924
  4/4, third 6,907,270 / ttHits 3,664,370, done 07:51:24Z) -
  same-engine cross-kit record. 1/62 done, 1 LOSS(2), WIN 0.
- 15:38:39Z KEY_DONE 962222: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,728,110 4/4 result=2; third A/B
  pair-identical 6,764,373 / ttHits 3,566,817 clean; legal
  108=108. Dual {34812, 34849} priority 3, cold (partner
  unclaimed). 2/62 done, 2 LOSS(2), WIN 0.
- 15:46:27Z KEY_DONE 962220: LOSS(2) @15M with third
  escalation. Gate pp1-pp4 node-exact 14,549,685 4/4
  result=2 (heaviest key so far, 215-228s/pass); third A/B
  @15M INDET runlimit:cap pair-identical 15,000,001 nodes ->
  A30/B30 @30M pair-identical 17,119,685 result=2 (the
  218829/660015/185861 accepted escalation pattern); legal
  106=106. Dual {34812, 34848} priority 2, cold (partner
  unclaimed). 3/62 done, 3 LOSS(2), WIN 0.
- 15:46:34Z KEY_DONE 956917: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,925,020 4/4 result=2; third A/B
  pair-identical 6,923,511 / ttHits 3,790,493 clean; legal
  106=106. Dual {34138, 34812} priority 4, cold (absent from
  the 34138 kit published raws). 4/62 done, 4 LOSS(2), WIN 0;
  fixed audit 4/4 PASS 0 FAIL; all four dual-service keys
  complete, all LOSS(2); 371126 + 455201 in flight.
- ~15:57Z sandbox env-reset (4th documented occurrence:
  12:06Z/12:18Z/13:45Z waves): work tree wiped, runner r1
  died mid-flight. Lost unpublished: 371126 (gate pp1-pp3
  local) + 455201 (gate pp1-pp4 local) - no done markers on
  main, resume-safe cold. Zero published loss (stake 150cb811
  + ck1 2eace661 on main).
- 16:02:38Z k18cal RECOVERY bracket PASS after full re-bridge
  (38 files from main, static shas exact, fixed audit 4/4
  PASS matching ck1 published state; gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199/1,825,665/66,792
  clean). Runner r2 relaunched (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached); 371126 + 455201 cold first.
- 16:12:13Z KEY_DONE 455201: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,034,680 4/4 result=2; third A/B
  pair-identical 8,340,950 / ttHits 4,233,390 clean; legal
  114=114. Non-dual. Cold re-measure after the env-reset loss
  (r1 gate pp1-pp4 was unpublished). 5/62 done, 5 LOSS(2),
  WIN 0.
- 16:14:00Z KEY_DONE 371126: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,152,574 4/4 result=2; third A/B
  pair-identical 9,605,163 / ttHits 5,008,673 clean; legal
  101=101. Non-dual. Cold re-measure after the env-reset loss
  (r1 gate pp1-pp3 was unpublished). 6/62 done, 6 LOSS(2),
  WIN 0; fixed audit 6/6 PASS 0 FAIL; 555813 + 648719 in
  flight (runner r2).
- 16:24:39Z KEY_DONE 648719: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,928,891 4/4 result=2; third A/B
  pair-identical 9,363,841 / ttHits 4,733,587 clean; legal
  115=115. Non-dual. 7/62 done, 7 LOSS(2), WIN 0; fixed
  audit 7/7 PASS 0 FAIL; 555813 (30M battery: gate pp1-pp4
  INDET 0 @15M budget-exact 15,000,000 x4 -> BATTERY30M b1-b4
  started, first 30M-battery key of this kit) + 748301 in
  flight (runner r2).
- 16:46:23Z KEY_DONE 748301: LOSS(2) @15M with third
  escalation. Gate pp1-pp4 node-exact 13,039,269 4/4
  result=2 (heavy); third A/B @15M INDET runlimit:cap
  pair-identical 15,000,001 -> A30/B30 @30M pair-identical
  15,684,046 result=2 (accepted escalation pattern); legal
  113=113. Non-dual. 8/62 done, 8 LOSS(2), WIN 0; fixed
  audit 8/8 PASS 0 FAIL; 555813 (BATTERY30M b3 done, b4 in
  flight) + 822618 in flight (runner r2).
- 19:26Z takeover (1907z lane): orphan takeover after ~2h35m
  publish silence (last publish ck4 b121667b 16:50Z, 8/62;
  runner r2 dead with the 1455z session sandbox). Kit re-bridge
  60/60 blob-sha1-exact, engine pins unchanged; k18cal TAKEOVER
  bracket PASS 19:25:50Z (gate pp1/pp2 node-exact 2,794,769
  result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792
  clean; wall inflated by host sharing with the 32518 runner
  r4, disclosed); fixed audit 8/8 PASS 0 FAIL. In-flight 555813
  + 822618 resume-safe cold. Runner r3 next (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 19:39:58Z KEY_DONE 822618 (r3): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,619,172 4/4 result=2; third A/B
  pair-identical 6,699,981 / ttHits 3,550,303 clean; legal
  113=113. Non-dual. Cold re-measure of the r2-death in-flight
  key (no done marker at takeover); LOSS => no witness.
  9/62 done, 9 LOSS(2), WIN 0; fixed audit 9/9 PASS 0 FAIL;
  555813 (30M battery, b-phase in progress) + 875788 in
  flight (runner r3, 1907z takeover lane).
- 19:54:17Z KEY_DONE 875788 (r3): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,049,927 4/4 result=2; third A/B
  pair-identical 7,188,116 / ttHits 3,687,816 clean; legal
  106=106. Non-dual. 10/62 done, 10 LOSS(2), WIN 0; fixed
  audit 10/10 PASS 0 FAIL; 555813 (30M battery b-phase) +
  925763 in flight (runner r3, 1907z takeover lane).
- ~20:07Z env reset (7th wave) killed runner r3 mid-flight with
  its session sandbox. In-flight 555813 (30M battery, partial
  15M gate + b1 @30M unpublished) + 925763 resume-safe cold
  (no done markers); zero completed-but-unpublished keys -
  both r3-era keys were published at ck5-ck6 (measured-evidence
  loss ZERO). Recovery: kit re-bridged 71/71 blob-sha1-exact
  from main, engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-34812
  ab5e7c19), k18cal RECOVERY2 bracket PASS 20:22:39Z (gate
  pp1/pp2 node-exact 2,794,769 result=2, third
  3,206,199/ttHits 1,825,665/ttOv 66,792 clean; solo wall
  14s/10.2s), fixed audit 10/10 PASS 0 FAIL. Runner r4
  relaunch (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached) on 555813 + 925763 cold.
- 22:07Z takeover3 (2157z lane): orphan takeover after ~2h11m
  publish silence (last publish ck6 dd27b827 19:56Z, 10/62; the
  20:23Z r4 relaunch of the 7th-wave recovery produced no
  further publishes in 1h44m - the 1907z session sandbox died
  with r4, typical key cadence 10-25 min). Kit re-bridged 71/71
  git-blob-SHA-1-exact from main, engine pins unchanged
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34812 ab5e7c19); k18cal TAKEOVER3 bracket
  PASS 22:07:33Z (gate pp1/pp2 node-exact 2,794,769 result=2
  both passes, solo wall 14s; third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean, wall 10.3s); fixed audit 10/10
  PASS 0 FAIL (audit-takeover3-2157z.log). In-flight 555813
  (30M battery, partial rows never published) + 925763
  resume-safe cold (no done markers on main). Runner r5 next
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached).
- 22:49:02Z KEY_DONE 925763 (r5): LOSS(2) @30M battery
  standard clean. Gate pp1-pp4 @15M INDET budget-exact
  15,000,000 x4 -> BATTERY30M b1-b4 node-exact 22,662,737 4/4
  result=2; third A/B @30M pair-identical 27,802,825 / ttHits
  13,851,400 clean result=2; legal 108=108. Non-dual. Cold
  re-measure of the r4-death in-flight key (no done marker at
  takeover3); LOSS => no witness. 11/62 done, 11 LOSS(2),
  WIN 0.
- 22:50:34Z KEY_DONE 555813 (r5): LOSS(2) @30M battery
  standard clean. Gate pp1-pp4 @15M INDET budget-exact
  15,000,000 x4 -> BATTERY30M b1-b4 node-exact 22,760,975 4/4
  result=2; third A/B @30M pair-identical 27,206,183 / ttHits
  13,565,905 clean result=2; legal 106=106. Non-dual. Cold
  re-measure of the r3/r4-death in-flight key (the kit's
  second 30M-battery key, partial rows never published);
  LOSS => no witness. 12/62 done, 12 LOSS(2), WIN 0; fixed
  audit 12/12 PASS 0 FAIL; 944268 + 954846 in flight (runner
  r5, 2157z takeover3 lane).
- ~22:57Z env reset (9th wave) killed runner r5 mid-flight
  with its session sandbox (work tree wiped). In-flight 944268
  + 954846 resume-safe cold (launched 22:49:02Z/22:50:34Z, no
  done markers, ~8 min of partial gate rows local-only); zero
  completed-but-unpublished keys - both r5-era completions
  (555813, 925763) were published at ck7 1eb9f48f
  (measured-evidence loss ZERO). Recovery: kit re-bridged
  84/84 git-blob-SHA-1-exact from main (mechanical listing
  table), engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-34812
  ab5e7c19), k18cal RECOVERY4 bracket PASS 23:07:12Z (gate
  pp1/pp2 node-exact 2,794,769 result=2, third
  3,206,199/ttHits 1,825,665/ttOv 66,792 clean, solo wall
  15s/10.5s), fixed audit 12/12 PASS 0 FAIL
  (audit-recovery4-2300z.log). Runner r6 relaunch (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) on 944268 +
  954846 cold.
- 23:13:06Z KEY_DONE 954846: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,114,242 4/4 result=2; third A/B
  pair-identical 3,181,882 clean; legal 114=114. Non-dual.
  Cold re-measure of the r5-death in-flight key (resume-safe,
  r6 first completion). 13/62 done, 13 LOSS(2), WIN 0.
- 23:22:55Z KEY_DONE 944268: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,343,825 4/4 result=2; third A/B
  pair-identical 6,121,121 clean; legal 107=107. Non-dual.
  Cold re-measure of the r5-death in-flight key (resume-safe).
  14/62 done, 14 LOSS(2), WIN 0.
- 23:24:28Z KEY_DONE 958297: WIN(1) @15M standard clean.
  Gate pp1-pp4 node-exact 6,106,456 4/4 result=1; third A/B
  pair-identical 3,917,223 clean result=1 (two-impl WIN,
  gate+third agree); legal 86=86. Single-service key (absent
  from children-u62.csv - no dual, no cross-class witness
  implication). STOP_FIRST_WIN marker written 23:24:28Z;
  runner r6 launch loop: the already-read next lines
  (961118 read ~23:13Z, 962223 read 23:22:55Z - both
  pre-marker, the loop checks the marker per-line at read
  time) still launched as slots freed; both ran to
  completion within the call (see their entries below); the
  961970 line then hit STOP_AT_WIN_PRESENT and the loop
  broke. 15/62 done at this timestamp, 14 LOSS(2) + 1
  WIN(1). TERMINAL: STOP_AT_WIN.
- 23:29:59Z k18cal END PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- 23:47:16Z KEY_DONE 962223: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,500,325 4/4 result=2; third A/B
  pair-identical 5,762,544 clean; legal 106=106. Non-dual.
  Read into the launch loop at 23:22:55Z (pre-marker; the
  loop checks the stop marker per-line at read time, not at
  launch time), launched 23:24:28Z when the 958297 slot
  freed; completed within the runner call. The next line
  (961970) hit the STOP_AT_WIN_PRESENT check and the loop
  broke - no further keys launched. 17/62 done, 16 LOSS(2)
  + 1 WIN(1). Runner r6 SLICE_END 23:47:17Z done=17/62
  elapsed=2399 - battery TERMINAL (STOP_AT_WIN), no further
  measurement.
- 23:43:40Z KEY_DONE 961118: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,134,471 4/4 result=2; third A/B
  pair-identical 4,965,118 clean; legal 105=105. Non-dual. Launched
  23:22:55Z pre-marker (the launch loop checks the stop
  marker per-line at read time, not at launch time - 961118
  was read into the loop before 958297's STOP_FIRST_WIN
  marker existed, so it launched when the 944268 slot
  freed at 23:22:55Z, one launch before the WIN); completed
  within the runner call. 16/62 done at that point, 15
  LOSS(2) + 1 WIN(1).
