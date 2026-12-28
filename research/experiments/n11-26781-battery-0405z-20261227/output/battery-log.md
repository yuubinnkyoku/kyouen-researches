# 26781 battery log (0405z session, 2026-12-27)

- 04:0xZ stake prep: keys-26781 fetched from the 2045z prestage
  (sha256 62aad7b4... verified), extraction filter reproduction
  4/4 (26781/26226/24707/26881), registry 0 hits (86-row
  baseline + addendum-9 draft 29 + 556600/655219/561426/507434 +
  773819/556254), 9 dual-service keys identified, 1 prior
  measurement (800302, 25487-26776 kit) disclosed for cold
  cross-kit re-measure. Kit sed 26226 -> 26781 (inverse
  roundtrip 6/6, engine pins unchanged).
- 04:09:33Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 04:11Z runner incident (disclosed): the first launch attempt
  backgrounded a duplicate runner tree (the log-path error in the
  launching shell masked the successful start); two runner
  instances ran 04:11:17-04:11:44Z with concurrent measure_one on
  the same two keys. Both trees killed 04:11:44Z, zero done
  markers at the time, the partial gate/legal files of both
  first keys deleted, and a single clean runner r1 relaunched
  04:11:49Z (pid 2399, maxpar 2). Lesson: verify the runner
  instance count via /proc cmdline before walking away.
- 04:11:49Z runner r1 up (maxpar 2, STOP_AT_WIN, budget 100000s,
  first keys 831047 + 528746, legal probes 106/106 PASS both).
- 04:24:34Z 831047 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 11,272,252 4/4 result=2, third A/B pair-identical
  13,427,850 / ttHits 6,589,169 / ttOv 9,233,546 clean, legal
  106; dual-service {26781, 26782}). Fixed audit 1/1 PASS.
  831028 launched the same second (running=2, 528746 still
  in-flight: 15M pp1-pp4 budget-exact INDET, 30M battery
  started ~04:25Z).
- 04:32:55Z 831028 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 7,569,665 4/4 result=2, third A/B pair-identical
  8,955,480 / ttHits 4,746,172 / ttOv 4,761,222 clean, legal
  96; dual-service {26776, 26781}). Fixed audit 2/2 PASS.
  831044 launched the same second; 528746 30M battery in
  progress (b1 LOSS(2) 16,913,411 @30M).
- 04:43:36Z 528746 KEY_DONE LOSS(2) @30M battery (15M pp1-pp4
  budget-exact INDET, b1-b4 @30M node-exact 16,913,411 4/4
  result=2, third A/B @30M pair-identical 20,341,601 / ttHits
  9,858,193 / ttOv 16,147,297 clean, legal 106; dual-service
  {17044, 26781}). First 30M battery of this kit.
- 04:45:20Z 831044 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 10,890,265 4/4 result=2, third A/B pair-identical
  13,224,529 / ttHits 6,498,007 / ttOv 9,030,225 clean, legal
  108; dual-service {26779, 26781}). Fixed audit 4/4 PASS.
  773825 launched 04:43:36Z, 800302 (prior-measured dual key,
  25487-26776 kit) launched 04:45:20Z for the cross-kit
  node-exact reproduction (expected gate 2,988,960 / third
  3,402,219 @15M per the published 25487-26776 verdict row).
- 04:48:33Z 800302 KEY_DONE LOSS(2) @15M two-impl - CROSS-KIT
  NODE-EXACT REPRODUCTION of the published 25487-26776 verdict
  row (2010z-20261218 kit): gate pp1-pp4 node-exact 2,988,960
  4/4 result=2 (published 2,988,960), third A/B pair-identical
  3,402,219 / ttHits 1,976,526 (published 3,402,219), legal 96,
  all fields equal except wall_s. Confirms the 820235/532507
  same-engine cross-kit precedent on a 9-day-old measurement.
- 04:53:17Z 773825 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 4/4 result=2, third A/B pair-identical clean, legal
  106; dual-service {24707, 26781}; cold-start - the 24707
  battery went terminal without measuring it). Fixed audit
  6/6 PASS. 816230 + 826475 in flight (both dual-service).
- 04:56:44Z 826475 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 3,319,143 4/4 result=2, third A/B pair-identical
  3,811,806 / ttHits 2,110,991 clean, legal 104; dual-service
  {26516, 26781}).
- 04:57:43Z 816230 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 8,288,067 4/4 result=2, third A/B pair-identical
  9,910,754 / ttHits 5,192,242 clean, legal 96; dual-service
  {26060, 26781}). Fixed audit 8/8 PASS. All 9 dual-service
  keys measured or in flight: 8 done + 535367 (launched
  04:56:44Z, last dual key). 830987 launched 04:57:43Z.
- 05:05Z ENV RESET (sandbox restart, cause external): work tree
  and runner r1 lost mid-flight. Loss audit: 8 completed keys
  (831047 528746 831028 831044 773825 800302 816230 826475)
  were all published (ck1-ck5) before the reset, so measured
  evidence loss = ZERO; only 2 in-flight keys lost their
  partial progress (535367, 830987, no done markers ->
  resume-safe cold re-measurement, 474374 precedent).
- 05:05-05:09Z RECOVERY: kit re-bridged from repo main (59
  files), done markers x8 restored, engine pins re-verified
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce). MANIFEST re-verified 16/17 OK (battery-log
  expected drift vs stake-time pin; note: MANIFEST uses
  single-space separators so `sha256sum -c` needs awk
  normalization - parsing quirk only, hashes all match).
- 05:09:41Z k18cal START recovery bracket PASS: gate pp1/pp2
  node-exact 2,794,769 4/4 result=2 (all four passes incl.
  pre-reset pair identical), third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean, wall 9.74/10.04s. Engine
  state after reset = byte-identical to stake state.
- 05:10Z fixed audit 8/8 PASS (audit-recovery-0405z.log).
  Runner r2 launched on remaining 54 keys, head = 535367 +
  830987 cold re-measurement (done-marker skip verified).
- 05:18:04Z 830987 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 7,469,496 4/4 result=2, third A/B pair-identical
  8,824,608 / ttHits 4,564,315 / ttOv 4,630,347 clean, legal
  114; cold re-measurement after env reset, first r2 key).
- 05:19:08Z 535367 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 8,403,092 4/4 result=2, third A/B pair-identical
  9,961,983 / ttHits 5,170,895 / ttOv 5,767,679 clean, legal
  98; dual-service {15831, 26781}). ALL 9 DUAL-SERVICE KEYS NOW
  MEASURED, ALL LOSS(2): 831047 528746 831028 831044 773825
  800302 816230 826475 535367. Fixed audit 10/10 PASS
  (audit-ck6-0405z.log). Runner r2 continues: 800722 + 717042
  in flight (10/62 done, WIN 0).
- 05:24:08Z 800722 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 5,561,116 4/4 result=2, third A/B pair-identical
  6,476,419 / ttHits 3,439,046 / ttOv 2,290,700 clean, legal
  106).
- 05:31:03Z 717042 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 10,569,743 4/4 result=2, third A/B pair-identical
  12,387,141 / ttHits 6,202,337 / ttOv 8,192,837 clean, legal
  110). Fixed audit 12/12 PASS (audit-ck7-0405z.log). Runner r2
  continues: 606215 + 830995 + 831004 in flight window (12/62
  done, WIN 0).
- 05:29:29Z 606215 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 4,912,787 4/4 result=2, third A/B pair-identical
  5,803,518 / ttHits 3,072,782 / ttOv 1,640,714 clean, legal
  112). Included in the 13/13 audit PASS above.
- 05:37:39Z 830995 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 7,410,040 4/4 result=2, third A/B pair-identical
  8,658,145 / ttHits 4,602,315 / ttOv 4,463,890 clean, legal
  108).
- 05:37:43Z 831004 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 5,994,822 4/4 result=2, third A/B pair-identical
  7,095,973 / ttHits 3,710,796 / ttOv 2,904,336 clean, legal
  112). Fixed audit 15/15 PASS (audit-ck8-0405z.log). Runner r2
  continues: 831023 + 831030 in flight (15/62 done, WIN 0).
- 05:43:19Z 831023 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 5,180,075 4/4 result=2, third A/B pair-identical
  6,102,810 / ttHits 3,287,138 / ttOv 1,927,658 clean, legal
  112).
- 05:45:41Z 831030 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 7,191,832 4/4 result=2, third A/B pair-identical
  8,652,616 / ttHits 4,440,981 / ttOv 4,458,354 clean, legal
  106). Fixed audit 17/17 PASS (audit-ck9-0405z.log). Runner r2
  continues: 831038 + 831045 in flight (17/62 done, WIN 0).
- 05:48:52Z 831038 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 5,177,663 4/4 result=2, third A/B pair-identical
  6,069,270 / ttHits 3,186,090 / ttOv 1,892,146 clean, legal
  110).
- 05:55:31Z 796123 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 6,034,469 4/4 result=2, third A/B pair-identical
  7,190,775 / ttHits 3,643,727 / ttOv 2,997,928 clean, legal
  112).
- 05:57:04Z 831045 KEY_DONE LOSS(2) @15M two-impl (gate pp1-pp4
  node-exact 10,356,748 4/4 result=2, third A/B pair-identical
  12,247,840 / ttHits 6,133,673 / ttOv 8,053,536 clean, legal
  112). Fixed audit 20/20 PASS (audit-ck10-0405z.log). Runner r2
  continues: 793961 + 791709 in flight (20/62 done, WIN 0).

- 08:10-08:31Z TAKEOVER (0805z long-term lane): the 0405z lineage
  orphaned (last commit ck10 05:57:28Z, runner r2 dead with the
  session sandbox, 2h13m > 120 min orphan bar; in-flight 793961 +
  791709 partials lost, resume-safe cold re-measurement). Kit
  re-bridged from main 127/127 blob-sha1 exact, engine pins
  unchanged, k18cal START takeover bracket PASS 08:31:31Z (gate
  pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean), fixed audit 20/20 PASS 0 FAIL
  (audit-takeover-0805z.log). Runner r3 launched on the remaining
  42 keys, head = 793961 + 791709 cold (20/62 done, WIN 0).

- 09:07Z ENV RESET (sandbox restart, cause external): work tree
  and runner r3 lost mid-flight (784650 + 782037 partials, no
  done markers -> resume-safe cold re-measurement). Measured
  evidence loss ZERO: ck11-ck13 (793961, 791709, 787067, 789459,
  451457) were all published before the reset.
- 09:08-09:14Z RECOVERY: kit re-bridged from repo main (158
  files git blob sha1-exact vs fresh listings; engine pins
  unchanged). Runner incident (disclosed): r4 was launched before
  the done-marker bridge was complete (23/25) and started cold
  re-measures of the already-published 793961 + 796123; killed at
  once (ran 09:13:22-09:14Z), partial gate/legal/slice files
  deleted, zero done markers touched, zero published files
  affected. Lesson: verify the local done-marker count against
  the published ck state before launching the runner. Runner r5
  launched 09:14:08Z on the correct head (784650 + 782037 cold).
- 09:41:46Z k18cal START recovery bracket PASS: gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean (rows appended to the
  raw-k18cal files, pins identical to all three earlier
  brackets). Fixed audit 28/28 PASS 0 FAIL (audit-ck14-0805z.log,
  published with ck14).
- 12:06:03Z orphan takeover (1130z lane, second battery of the
  session): last battery publish ck15 b5916751 09:53:24Z,
  ~134 min silence vs the ~120 min orphan bar
  (12741/23766/20117/29762/33069/30541 takeover precedents);
  runner r5 dead with the 0805z session sandbox, in-flight
  810161 + 806746 resume-safe cold (no done markers published);
  published ground truth 31/62 done, 31 LOSS(2), WIN 0; bridge
  171/171 blob-sha1-exact (16 kit files + 31 published per-key
  raw sets x5 + battery-log + raw-k18cal pair; 20 historical
  audit/k18cal/runner logs already on main not re-bridged);
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce); k18cal TAKEOVER bracket
  PASS 12:06:03Z (gate pp1/pp2 node-exact 2,794,769 result=2,
  third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean; wall x2-3
  vs solo disclosed - 4 node processes on 2 cores with the
  30541 r2 runner, within the 4-parallel guideline); fixed
  audit 31/31 PASS 0 FAIL; runner r6 relaunch next (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached); measurement
  ownership moves to the 1130z sandbox lineage, foreign
  publish triggers yield.
- ~12:18Z env reset killed runner r6 mid-flight with its
  session sandbox (same reset as the 30541 r2 death, both
  runners of the 1130z lane lost) - in-flight 810161 + 806746
  resume-safe cold (no done markers, no completed-but-
  unpublished keys; measured-evidence loss ZERO for this
  battery). Recovery: kit re-bridged 171/171 blob-sha1-exact,
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce), k18cal RECOVERY
  bracket PASS 12:51:09Z (gate 2,794,769 node-exact pp1/pp2,
  third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean), fixed
  audit 31/31 PASS 0 FAIL; runner r7 relaunch next (single
  instance, maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached) on 810161 + 806746 cold.
- 13:15:57Z KEY_DONE 806746 (cold re-measure of the
  r5/r6-death in-flight key): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,277,041 4/4 result=2
  (budget-exact); third A/B pair-identical 12,109,657 /
  ttHits 6,216,023 clean; legal 109=109. Non-dual key.
- 32/62 done, 32 LOSS(2), WIN 0; fixed audit 32/32 PASS
  0 FAIL; runner r7 continues (810161 in flight + 805289
  launched 13:15:57Z), STOP_AT_WIN active.
- 17:44Z orphan takeover (1730z lane): last battery publish ck16
  e041a1b2 13:17:04Z, ~4h30m silence vs the ~120 min orphan bar
  (12741/23766/20117/29762/33069/30541 takeover precedents);
  runner r7 dead with the 1130z session sandbox, in-flight
  810161 + 805289 resume-safe cold (no done markers published);
  published ground truth 32/62 done, 32 LOSS(2), WIN 0; bridge
  177/177 blob-sha1-exact (16 kit files + 32 published per-key
  raw sets x5 + battery-log + raw-k18cal pair + runner-r7.log;
  20 historical audit/k18cal/runner logs already on main not
  re-bridged); engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce); k18cal
  TAKEOVER bracket PASS 17:45:00Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199/ttHits 1,825,665/ttOv
  66,792 clean); fixed audit 32/32 PASS 0 FAIL
  (audit-takeover-1730z.log).
- Runner incident at relaunch (disclosed): two launch attempts
  both backgrounded live runner trees (17:45:32Z, pids
  14554/14682, ~3 min of concurrent measure_one on 810161 +
  805289) because the launching shell's runner-log redirect is
  asynchronously visible and masked the first start (same
  failure class as the 04:11Z incident). Both trees killed
  17:47Z, partial gate/legal/third/slice files of both keys
  deleted, zero done markers touched, zero published files
  affected. Lesson: count runner instances via /proc cmdline
  (not the log file) before walking away. Clean runner r8
  relaunched 17:48:08Z (pid 15186, single instance, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) on 810161 +
  805289 cold.
- 32/62 done, 32 LOSS(2), WIN 0; runner r8 in flight (810161 +
  805289), STOP_AT_WIN active.
- 17:56:40Z KEY_DONE 805289 (cold re-measure of the r7-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 7,551,295 4/4 result=2; third A/B pair-identical
  8,856,015 / ttHits 4,602,645 clean; legal 105=105.
  Fixed audit 33/33 PASS 0 FAIL (audit-ck17-1730z.log).
- 33/62 done, 33 LOSS(2), WIN 0; runner r8 continues (810161
  in flight: 15M pp1/pp2 budget-exact INDET, the heavy-key
  profile that outlived r7), STOP_AT_WIN active.
- 18:02:49Z KEY_DONE 366880: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,628,373 4/4 result=2; third A/B
  pair-identical 6,557,577 / ttHits 3,523,713 clean; legal
  104=104. Fixed audit 34/34 PASS 0 FAIL (audit-ck18-1730z.log).
- 34/62 done, 34 LOSS(2), WIN 0; runner r8 continues (810161
  30M battery in flight after 15M pp1-pp4 budget-exact INDET +
  804092 launched 18:02:49Z), STOP_AT_WIN active.
- 18:14:12Z KEY_DONE 804092: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,109,796 4/4 result=2; third A/B
  pair-identical 11,846,869 / ttHits 6,036,072 clean; legal
  110=110. Fixed audit 35/35 PASS 0 FAIL (audit-ck19-1730z.log).
- 35/62 done, 35 LOSS(2), WIN 0; runner r8 continues (810161
  30M battery in flight, b1 @30M budget-exact INDET + 802111
  launched 18:14:12Z), STOP_AT_WIN active.
- 18:18:14Z KEY_DONE 802111: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,771,601 4/4 result=2; third A/B
  pair-identical (see raw); legal per raw. Fixed audit 36/36
  PASS 0 FAIL (audit-ck20-1730z.log).
- 36/62 done, 36 LOSS(2), WIN 0; runner r8 continues (810161
  30M battery b1/b2 budget-exact INDET - supp60 candidate
  profile + 822332 launched 18:18:14Z), STOP_AT_WIN active.
- ~18:25Z env reset (5th documented wave) wiped the session work
  tree with runner r8 mid-flight; in-flight 810161 + 822332
  resume-safe cold (no done markers); measured-evidence loss
  ZERO (ck17-ck20 all published pre-reset: 805289, 366880,
  804092, 802111). Recovery: essentials + 36 done markers
  re-bridged blob-exact first, runner r9 relaunched 18:31:18Z
  only after the local done-marker count matched the published
  36/36 (0805z r4 incident protocol), then the 144 done-key
  raws re-bridged (190/190 total vs main, the 2 raw-k18cal
  files excluded from the comparison because they carry the
  new RECOVERY bracket rows). k18cal RECOVERY bracket PASS
  18:30:53Z (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199/ttHits 1,825,665/ttOv 66,792 clean), engine pins
  unchanged.
- 18:45:18Z KEY_DONE 822332 (cold re-measure of the reset-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,838,742 4/4 result=2; third A/B pair-identical
  10,602,080 / ttHits 5,321,534 clean; legal 113=113. Fixed
  audit 37/37 PASS 0 FAIL (audit-recovery2-1730z.log).
- 37/62 done, 37 LOSS(2), WIN 0; runner r9 continues (810161
  30M battery re-run in flight + 821204 launched 18:45:18Z),
  STOP_AT_WIN active.
- 18:54:35Z KEY_DONE 821204 LOSS(2) @15M standard clean
  (runner r9 second key). Gate pp1-pp4 node-exact 7,848,382
  4/4 result=2; third A/B pair-identical 9,077,144 /
  ttHits 4,742,559 clean; legal 108=108. Fixed audit 38/38
  PASS 0 FAIL (audit-ck22-1730z.log).
- 38/62 done, 38 LOSS(2), WIN 0; runner r9 continues (810161
  30M battery re-run in flight, b1 done 18:55:13Z), STOP_AT_WIN
  active.
- 19:00:06Z KEY_DONE 820013 LOSS(2) @15M standard clean
  (runner r9 third key). Gate pp1-pp4 node-exact 4,956,905
  4/4 result=2; third A/B pair-identical 5,863,748 /
  ttHits 3,111,086 clean; legal 110=110. Fixed audit 39/39
  PASS 0 FAIL (audit-ck23-1730z.log).
- 39/62 done, 39 LOSS(2), WIN 0; runner r9 continues (810161
  30M battery re-run in flight, b2 done 19:01:53Z), STOP_AT_WIN
  active.
- 19:10:35Z KEY_DONE 818759 LOSS(2) @15M standard clean
  (runner r9 fourth key). Gate pp1-pp4 node-exact 9,083,725
  4/4 result=2; third A/B pair-identical 10,590,830 /
  ttHits 5,380,821 clean; legal 107=107. Fixed audit 40/40
  PASS 0 FAIL (audit-ck24-1730z.log).
- 40/62 done, 40 LOSS(2), WIN 0; runner r9 continues (810161
  30M battery re-run in flight, b3 done 19:08:39Z), STOP_AT_WIN
  active.
- 19:19:48Z KEY_DONE 725603 LOSS(2) @15M standard clean
  (runner r9 fifth key). Gate pp1-pp4 node-exact 8,129,590
  4/4 result=2; third A/B pair-identical 9,628,408 /
  ttHits 4,965,999 clean; legal 115=115. Fixed audit
  41/41 PASS 0 FAIL (audit-ck25-1730z.log).
- 41/62 done, 41 LOSS(2), WIN 0; runner r9 continues (810161
  30M battery third A/B in flight), STOP_AT_WIN active.
- 22:05Z orphan takeover2 (2150z lane): last battery publish ck25
  65b861ff 19:22:13Z, ~2h40m silence vs the ~120 min orphan bar
  (12741/23766/20117/29762/33069/30541/33779/32518 takeover
  precedents); runner r9 dead with the 1730z session sandbox,
  in-flight 810161 (30M battery third A/B, no done marker)
  resume-safe cold; published ground truth 41/62 done, 41 LOSS(2),
  WIN 0; bridge 231/231 git blob SHA-1 exact (13 kit files + 41
  published per-key raw sets x5 + battery-log + raw-k18cal pair
  + runner-r9.log + 4 output-level audit logs), engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-26781 62aad7b4); k18cal TAKEOVER2
  bracket PASS 22:03:36Z (gate pp1/pp2 node-exact 2,794,769
  result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean);
  fixed audit 41/41 PASS 0 FAIL (audit-takeover2-2150z.log);
  runner r10 next (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached) on 810161 + 50900 cold.
- 22:14:33Z KEY_DONE 50900 (runner r10 first key): LOSS(2) @15M
  standard clean. Gate pp1-pp4 node-exact 8,424,874 4/4 result=2;
  third A/B pair-identical 9,928,927 / ttHits 5,183,907 clean;
  legal 102=102. Non-dual key.
- 22:22:39Z KEY_DONE 723357 (runner r10 second key): LOSS(2)
  @15M standard clean. Fixed audit 43/43 PASS 0 FAIL
  (audit-ck26-2150z.log).
- 43/62 done, 43 LOSS(2), WIN 0; runner r10 continues (810161
  30M battery b-phase in flight + 817387 launched), STOP_AT_WIN
  active.
- ~22:51Z env reset (9th wave) killed the 2150z sandbox: runner r10
  dead, in-flight 810161 (30M battery b-phase, no done marker) +
  817387 (completed 22:47:48Z but unpublished) + 829604+ not
  started; published evidence loss zero (publish-as-you-go).
  Kit re-bridged from main (KIT + DONE 43 + GATE/LEGAL/THIRD
  129 + K18 pair + k18cal history logs; 194 files git blob
  SHA-1 exact, 0 mismatch); engine pins unchanged (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-26781 62aad7b4).
- k18cal RECOVERY2 bracket PASS 23:00:11Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean; wall_s inflated by co-running
  29762 runner r11 - node counts unaffected).
- Runner r11 relaunched 23:00:23Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached, single instance via /proc cmdline) on
  810161 + 817387 cold.
- 23:21:12Z KEY_DONE 817387 (runner r11 first key, cold
  re-measure of the lost 22:47:48Z result): LOSS(2) @15M
  standard clean. Gate pp1-pp4 node-exact 10,169,913 4/4
  result=2; third A/B pair-identical 11,978,038 / ttHits
  6,144,631 clean; legal 109=109. Fixed audit 44/44 PASS 0
  FAIL (audit-recovery2-r11-2300z.log).
- 44/62 done, 44 LOSS(2), WIN 0; runner r11 continues (810161
  30M battery b-phase in flight + 829604 launched 23:21:12Z),
  STOP_AT_WIN active.
- 23:37:58Z KEY_DONE 829604 (runner r11 second key): LOSS(2)
  @15M standard clean. Gate pp1-pp4 node-exact 6,474,100 4/4
  result=2; third A/B pair-identical 7,635,929 / ttHits
  3,914,624 clean; legal 115=115. Fixed audit 45/45 PASS 0
  FAIL (audit-ck28-2300z.log).
- 45/62 done, 45 LOSS(2), WIN 0; runner r11 continues (810161
  30M battery in flight + 828848 launched 23:37:58Z), STOP_AT_WIN
  active.

## Takeover3 (0345z lane, 2026-12-28)

- Orphan takeover3: last publish ck28 8a63bbac 23:46:13Z
  (~4h10m silence vs the ~120 min orphan bar); runner r11 died
  with the 2150z session sandbox; in-flight 810161 + 828848
  resume-safe cold, zero measured-evidence loss
  (publish-as-you-go held through the 9th-wave resets).
- Kit re-bridged 282/282 git blob SHA-1 exact; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-26781 62aad7b4).
- k18cal TAKEOVER3 bracket PASS 03:55:42Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Fixed audit 45/45 PASS 0 FAIL (audit-takeover3-0345z.log).
- 45/62 done, 45 LOSS(2), WIN 0; runner r12 launching on
  810161 + 828848 cold (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached).
- 04:04:38Z KEY_DONE 828848 (runner r12 first key, cold
  re-measure of the r11 in-flight): LOSS(2) @15M standard
  clean. Gate pp1-pp4 node-exact 6,187,030 4/4 result=2;
  third A/B pair-identical 7,420,175 / ttHits 3,854,270
  clean; legal 111=111. Fixed audit 46/46 PASS 0 FAIL
  (audit-ck29-0345z.log).
- 46/62 done, 46 LOSS(2), WIN 0; runner r12 continues (810161
  30M battery in flight + 828058 launched 04:04:38Z),
  STOP_AT_WIN active.
- 04:14:15Z KEY_DONE 828058 (runner r12 second key): LOSS(2)
  @15M standard clean. Gate pp1-pp4 node-exact 5,506,202 4/4
  result=2; third A/B pair-identical 6,494,147 / ttHits
  3,412,233 clean; legal 115=115. Fixed audit 47/47 PASS 0
  FAIL (audit-ck30-0345z.log).
- 47/62 done, 47 LOSS(2), WIN 0; runner r12 continues (810161
  30M battery in flight + 827215 launched 04:14:15Z),
  STOP_AT_WIN active.
- 04:26:12Z KEY_DONE 827215 (runner r12 third key): LOSS(2)
  @15M standard clean. Gate pp1-pp4 node-exact 5,355,722 4/4
  result=2; third A/B pair-identical 6,236,258 clean; legal
  111=111. Fixed audit 48/48 PASS 0 FAIL (audit-ck31-0345z.log).
- 48/62 done, 48 LOSS(2), WIN 0; runner r12 continues (810161
  30M battery b-phase in flight + 617048 launched 04:26:12Z),
  STOP_AT_WIN active.
- 04:34:23Z KEY_DONE 617048 (runner r12 fourth key): LOSS(2)
  @15M standard clean. Gate pp1-pp4 node-exact 3,737,108 4/4
  result=2; third A/B pair-identical 4,356,730 / ttHits
  2,404,265 clean; legal 105=105. Fixed audit 49/49 PASS 0
  FAIL (audit-ck32-0345z.log).
- 49/62 done, 49 LOSS(2), WIN 0; runner r12 continues (810161
  30M battery b-phase in flight + 270488 launched 04:34:23Z),
  STOP_AT_WIN active.

## Recovery3 (0345z lane, 2026-12-28, ~04:45Z reset)

- 12th-wave env reset wiped the work tree with runner r12
  mid-flight; in-flight 810161 + 270488 resume-safe cold, zero
  measured-evidence loss (ck29-ck32 published pre-reset).
- Kit re-bridged 309/309 git blob SHA-1 exact; engine pins
  unchanged.
- k18cal RECOVERY3 bracket PASS 05:03:08Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Fixed audit 49/49 PASS 0 FAIL (audit-recovery3-0345z.log).
- 49/62 done, 49 LOSS(2), WIN 0; runner r13 relaunching on
  810161 + 270488 cold (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached).

## ck33 (0345z lane, r13, 2026-12-28)

- +270488 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  5,258,112 4/4; third A/B 6,184,349 pair-identical clean
  ttHits 3,301,270 ttOv 2,005,054; legal 114=114).
- Audit 50/50 PASS 0 FAIL (audit-ck33-0345z.log).
- 50/62 done, 50 LOSS(2), WIN 0. Runner r13 on 810161 (30M
  battery) + next queue key.

## Takeover4 (0738z long-term lane, 2026-12-28)

- Orphan takeover: last publish ck33 c184e7af 05:20:52Z
  (50/62), ~2h40m silence vs the 120 min bar; r13 (launched
  05:05:05Z) killed by the 13th-wave env reset ~06:05Z with
  810161 (30M battery) + 614211 in flight, both resume-safe
  cold, zero measured-evidence loss (ck33 published pre-reset).
- Kit re-bridged 318/318 git blob SHA-1 exact; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-26781 62aad7b4).
- k18cal TAKEOVER4 bracket PASS 07:59:30Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Fixed audit 50/50 PASS 0 FAIL (audit-takeover4-0738z.log).
- 50/62 done, 50 LOSS(2), WIN 0; runner r14 relaunching on
  810161 + 614211 cold (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached).

## ck34 (0738z long-term lane, r14, 2026-12-28)

- +614211 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 12,082,170 4/4 result=2; third A/B 14,423,388
  pair-identical clean ttHits 7,412,120; legal 111=111).
- Audit 51/51 PASS 0 FAIL (audit-ck34-0738z.log).
- 51/62 done, 51 LOSS(2), WIN 0. Runner r14 continues (810161
  15M pp phase in flight + next queue key), STOP_AT_WIN active.
- Runner incident (disclosed, pre-ck34): the first relaunch
  attempt after the takeover4 stake double-started the runner
  tree (08:00Z, ~1 min of concurrent measure_one on 810161 +
  614211) because the launcher's foreground check ran in the
  pre-cd cwd and the log file appeared missing, masking the
  first start (same class as the 1730z r8 incident). Both
  trees killed, all partial gate/legal/third/slice files of
  810161 + 614211 deleted, zero done markers touched, zero
  published files affected. Clean single runner r14 verified
  via /proc cmdline, relaunched 08:01:18Z.

## ck35 (0738z long-term lane, r14, 2026-12-28)

- +830970 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 6,025,686 4/4 result=2; third A/B 7,075,686
  pair-identical clean; legal 109=109).
- Audit 52/52 PASS 0 FAIL (audit-ck35-0738z.log).
- 52/62 done, 52 LOSS(2), WIN 0. Runner r14 continues (810161
  30M battery b-phase in flight + 810478 next), STOP_AT_WIN
  active.

## Recovery4 (0738z long-term lane, 2026-12-28)

- 15th-wave env reset (~08:38Z) wiped the work tree with runner
  r14 mid-flight; in-flight 810161 (30M battery b-phase, b1
  complete ~08:33Z) + 810478 (15M pp phase) resume-safe cold,
  zero measured-evidence loss (ck34-ck35 published pre-reset).
- Kit re-bridged 333/333 git blob SHA-1 exact; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-26781 62aad7b4). MANIFEST-sha256
  spot-check 13/17 exact; the 4 drift files (claim.md,
  battery-log.md, raw-k18cal pair) are the known later-bracket
  updates, all engine/input pins exact.
- k18cal RECOVERY4 bracket PASS, run twice (08:59:52Z
  uncaptured + 09:03:00Z captured, k18cal-recovery4-0738z.log);
  both gate pp1/pp2 node-exact 2,794,769 result=2, third
  3,206,199/ttHits 1,825,665/ttOv 66,792 clean; 15 bracket
  row-sets in the raw pair, all pin-identical.
- Fixed audit 52/52 PASS 0 FAIL (audit-recovery4-0738z.log).
- 52/62 done, 52 LOSS(2), WIN 0; runner r15 relaunching on
  810161 + 810478 cold (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached).

## ck36 (0738z long-term lane, r15, 2026-12-28)

- +810478 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  4,333,648 4/4 result=2; third A/B 5,010,203 pair-identical
  clean ttHits 2,667,752 ttOv 943,176; legal 101=101).
- Audit 53/53 PASS 0 FAIL (audit-ck36-0738z.log).
- 53/62 done, 53 LOSS(2), WIN 0. Runner r15 continues (810161
  15M pp phase in flight + 732075 launched 09:13:40Z),
  STOP_AT_WIN active.

## Takeover5 (1130z long-term lane, 2026-12-28)

- Orphan takeover: last publish ck36 e0308423 09:23:13Z (53/62),
  ~2h10m silence vs the 120 min bar; r15 (launched 09:03:00Z)
  died with the 0738z session in the ~09:21Z 16th-wave reset with
  810161 (15M pp phase) + 732075 (launched 09:13:40Z) in flight,
  both resume-safe cold, zero measured-evidence loss (ck36
  published all of 810478's raws at 09:23:13Z).
- Kit re-bridged 342/342 git blob SHA-1 exact; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-26781 62aad7b4).
- k18cal TAKEOVER5 bracket PASS 11:28:07Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Fixed audit 53/53 PASS 0 FAIL (audit-takeover5-1130z.log).
- 53/62 done, 53 LOSS(2), WIN 0; runner r16 relaunched 11:28:36Z
  on 810161 + 732075 cold (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached), 7 queue keys after them.

## Recovery5 (1130z long-term lane, 2026-12-28)

- 17th-wave env reset (~12:09Z) wiped the work tree with runner
  r16 mid-flight; in-flight 810161 (30M battery b4 phase, b1-b3
  all INDET @30M cap-exhaust) + 732075 (third A phase, b1-b4 all
  res=2 node-exact 24,059,759) resume-safe cold; zero
  completed-but-unpublished keys (stake e277eb12 pre-reset).
- Kit re-bridged 345/345 git blob SHA-1 exact; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-26781 62aad7b4).
- k18cal RECOVERY5 bracket PASS 12:23:45Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Fixed audit 53/53 PASS 0 FAIL (audit-recovery5-1130z.log).
- 53/62 done, 53 LOSS(2), WIN 0; runner r17 relaunched 12:23:47Z
  on 810161 + 732075 cold (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached).

## ck37 (1130z long-term lane, r17, 2026-12-28)

- +732075 LOSS(2) @30M battery (cold re-measure of the r16-lost
  in-flight key; pp1-4 @15M all INDET cap-exhaust, b1-b4 @30M all
  res=2 node-exact 24,059,759 4/4, third A/B pair-identical
  res=2 nodes=28,748,404 clean; legal 103=103). r17's b1-b4 and
  third reproduce r16's lost measurements node-exact.
- Audit 54/54 PASS 0 FAIL (audit-ck37-1130z.log).
- 54/62 done, 54 LOSS(2), WIN 0. Runner r17 continues (810161
  third phase after b1-b4 all INDET @30M cap-exhaust + 625339
  launched 13:03:18Z), STOP_AT_WIN active.

## Takeover 6 (1415z long-term lane, 2026-12-28)

- Early orphan takeover with disclosure: last publish ck37
  43e682d5 13:05:22Z (54/62), ~105 min silence at the pre-push
  re-check vs the ~120 min bar; the 1130z owner session is dead
  (last commit anywhere 13:05:22Z, knowledge entry complete,
  no recovery publish, 18th-wave reset wave ~14:33Z).
- Bridge: 232/232 minimal-set files git-blob-sha1-exact (kit
  core + 54 done-key raw sets + raw-k18cal pair + battery-log;
  122 historical logs unbridged per the 0926z/1104z precedent);
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys-26781 62aad7b4).
- k18cal TAKEOVER6 bracket PASS 14:48:49Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Fixed audit 54/54 PASS 0 FAIL (audit-takeover6-1415z.log).
- Lost in-flight only, resume-safe cold: 810161 (30M battery
  b1-b4 all INDET @30M cap-exhaust, unpublished, NOT a verdict;
  supp60 escalation note inherited per the 947460 precedent) +
  625339 (launched 13:03:18Z, no done marker); zero
  completed-but-unpublished keys.
- Runner r18 launched 14:48:58Z on 810161 + 625339 cold (single
  instance via /proc cmdline check, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached); 6 queue keys after them.
- 54/62 done, 54 LOSS(2), WIN 0. Measurement ownership moves to
  the 1415z sandbox lineage; a foreign publish triggers yield.

## ck38 (1415z long-term lane, r18, 2026-12-28)

- +625339 LOSS(2) @15M standard (pp1-4 @15M all res=2 node-exact
  6,518,899 4/4 fresh-cold, third A/B pair-identical res=2
  nodes=7,671,871 ttHits 4,054,245 clean; legal 112=112).
- Audit 55/55 PASS 0 FAIL (audit-ck38-1415z.log).
- 55/62 done, 55 LOSS(2), WIN 0. Runner r18 continues: 810161
  in the 30M battery escalation path (pp1-4 @15M all INDET
  cap-exhaust expected per the inherited escalation note), 6
  queue keys after it; STOP_AT_WIN active.

## ck39 (1415z long-term lane, r18, 2026-12-28)

- +537830 LOSS(2) @15M standard with third escalation (pp1-4
  @15M all res=2 node-exact 13,483,169 4/4 fresh-cold; third A/B
  @15M pair-identical res=0 runlimit:cap nodes=7,464,976 ->
  A30/B30 @30M pair-identical res=2 nodes=15,963,447 ttHits
  7,966,652 clean, result == gate result per the 218829/660015/
  185861 pattern; legal 100=100).
- Audit 56/56 PASS 0 FAIL (audit-ck39-1415z.log).
- 56/62 done, 56 LOSS(2), WIN 0. Runner r18: 810161 in b3 of
  the 30M battery (b1-b2 res=0 cap-exhaust node-exact 30M), 164564
  launched 15:16:10Z; STOP_AT_WIN active.

## Takeover7 (1700z long-term lane, parallel execution B, 2026-12-28)

- Orphan takeover: last publish ck39 504aa414 15:18:06Z (56/62),
  ~2h07m silence past the 120 min bar at the 17:25Z pre-push
  re-check; owner 1415z lane dead (no recovery publish after its
  session end). Claim-first stake 20378d56 (claim.md addendum),
  payload in this commit (8459 claim/payload precedent).
- Bridge: 190/190 minimal-set files git-blob-sha1-exact (kit
  core + 56 done-key gate/third/done sets + raw-k18cal pair +
  battery-log; the 56 legal probes, 56 slice logs and the
  historical audit/k18cal/runner logs left unbridged per the
  takeover6 minimal-set precedent - immutable on main, not
  needed for audit/merge/runner). Engine pins unchanged
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-26781 62aad7b4).
- k18cal TAKEOVER7 bracket PASS 17:27:17Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Fixed audit 57/57 PASS 0 FAIL (audit-takeover7-1700z.log;
  includes 164564 which completed 17:43:33Z mid-takeover).
- Runner r19 launched 17:27:21Z (single instance, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) on 810161 +
  164564 cold; queue after them: 442920 357857 260415 153930.
- In-flight 810161 escalation note inherited: 30M battery b1-b4,
  third INDET @30M -> A30/B30, further INDET -> supp60 candidate
  manual addendum per the 947460 precedent.

## ck40 (1700z long-term lane, parallel execution B, r19, 2026-12-28)

- +164564 LOSS(2) @15M standard clean (gate pp1-4 all res=2
  node-exact 12,155,932 4/4 fresh-cold, third A/B pair-identical
  res=2 nodes=14,026,108 ttHits 7,143,414 clean; legal 105=105).
- Fixed audit 57/57 PASS 0 FAIL (audit-takeover7-1700z.log).
- 57/62 done, 57 LOSS(2), WIN 0. Runner r19 continues: 810161 in
  the 30M battery, 442920 launched 17:43:33Z; STOP_AT_WIN active.

## ck41 (1700z long-term lane, parallel execution B, r19, 2026-12-28)

- +442920 LOSS(2) @15M standard clean (gate pp1-4 all res=2
  node-exact 4,091,709 4/4 fresh-cold, third A/B pair-identical
  res=2 nodes=4,762,832 ttHits 2,578,569 clean; legal 110=110).
- Fixed audit 58/58 PASS 0 FAIL (audit-ck41-1700z.log).
- 58/62 done, 58 LOSS(2), WIN 0. Runner r19 continues: 810161
  in the 30M battery (b1 done 17:49:30Z), 357857 launched
  17:48:25Z; STOP_AT_WIN active.

## ck42 (1700z long-term lane, parallel execution B, r19, 2026-12-28)

- +357857 LOSS(2) @15M standard clean (gate pp1-4 all res=2
  node-exact 5,163,619 4/4 fresh-cold, third A/B pair-identical
  res=2 nodes=6,063,599 ttHits 3,193,529 clean; legal 113=113).
- Fixed audit 59/59 PASS 0 FAIL (audit-ck42-1700z.log).
- 59/62 done, 59 LOSS(2), WIN 0. Runner r19 continues: 810161
  in the 30M battery (b2 in flight), 260415 launched 17:54:09Z;
  STOP_AT_WIN active.

## ck43 (1700z long-term lane, parallel execution B, r19, 2026-12-28)

- +260415 LOSS(2) @15M standard clean (gate pp1-4 all res=2
  node-exact 4,373,195 4/4 fresh-cold, third A/B pair-identical
  res=2 nodes=5,102,563 ttHits 2,727,111 clean; legal 111=111).
- Fixed audit 60/60 PASS 0 FAIL (audit-ck43-1700z.log).
- 60/62 done, 60 LOSS(2), WIN 0. Runner r19 continues: 810161
  in the 30M battery (b2 done 17:56:10Z, b3 in flight), 153930
  launched 17:59:00Z (last queue key); STOP_AT_WIN active.


## Recovery note (1700z long-term lane, parallel execution B, 2026-12-28)

- ~18:12Z env reset (19th-wave pattern) killed runner r19
  mid-flight and wiped the kit-local work tree. Published state
  unaffected: 60/62 done, 60 LOSS(2), WIN 0 (ck40-ck43 all
  fetch-back byte-exact).
- Lost in-flight only, resume-safe cold: 810161 (30M battery
  b3 in flight; escalation note inherited) + 153930 (launched
  17:59:00Z, no done marker). Zero completed-but-unpublished
  keys.
- Plan: re-bridge minimal set + k18cal RECOVERY bracket + fixed
  audit 60/60 + runner r20 (maxpar 2, STOP_AT_WIN) on 810161 +
  153930 cold if this session survives; else next lane resumes.


## ck44 (1700z long-term lane, parallel execution B, r20, 2026-12-28)

- +153930 LOSS(2) @15M standard clean (gate pp1-4 all res=2
  node-exact 5,554,457 4/4 fresh-cold, third A/B pair-identical
  res=2 nodes=6,518,589 ttHits 3,431,917 clean; legal 108=108).
- Post-reset abbreviated re-bridge (72 files: kit core 8 scripts +
  input 2 + 60 done markers + raw-k18cal pair); k18cal RECOVERY
  bracket PASS 18:09:59Z (engine SHA pins OK, gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean). Fixed audit DEFERRED to the next
  lane: done-key gate/third raws not re-bridged this session
  (time-boxed); next lane re-bridges the full raw set and runs
  the 61-key audit.
- 61/62 done, 61 LOSS(2), WIN 0. Runner r20 continues: 810161
  cold-restarted 18:10:05Z, pp1-2 done INDET (res=0 @15M, matching
  the inherited pre-reset state), 30M battery expected;
  STOP_AT_WIN active.


## ck44 audit addendum (1700z long-term lane, parallel execution B, r20, 2026-12-28)

- Fixed audit 61/61 PASS 0 FAIL (audit-ck44-1700z.log) -- closes
  the ck44 "audit DEFERRED" disclosure: the done-key gate/third
  raws (118 files) were re-bridged post-reset and the full
  61-key audit re-parse passed. Remaining: 810161 (30M battery
  b1-b3 done INDET, b4 in flight at publish time).


## ck45 (1700z long-term lane, parallel execution B, r20, 2026-12-28)

- +810161 INDET-at-30M (gate pp1-4 @15M + b1-b4 @30M all res=0
  budget-exact, third A/B + A30/B30 @30M all INDET runlimit:cap
  pair-identical nodes=30,000,001 ttHits 14,723,505; legal
  108=108). Supp60 candidate per the 947460 precedent (manual
  addendum; next lane / chain owner decision).
- 62/62 done: 61 LOSS(2), WIN 0, 1 INDET-at-30M (810161).
  Runner r20 ended 18:43:00Z (P26781_SLICE_END done=62/62
  elapsed=1975s); STOP_AT_WIN never triggered (no WIN row).
- Fixed audit 62/62 PASS 0 FAIL (audit-ck45-1700z.log) --
  810161 accepted as a third-escalation record (A30/B30
  pair-identical, result == gate resfin=0).


## 810161 supp60 addendum (1700z long-term lane, parallel execution B, 2026-12-28)

- Supp60 third form executed per the inherited escalation note
  (947460 precedent, manual addendum): third A60/B60 @60M both
  INDET runlimit:cap, pair-identical nodes=60,000,001 ttHits
  29,102,651 ttOv 55,805,688 (18:48:53Z / 18:52:28Z). The third
  engine does NOT resolve 810161 at 60M.
- 810161 remains INDET-at-30M (done marker unchanged,
  capres=30000000 res15=0). Next escalation for the next lane:
  gate c1-c4 @60M battery (~60 min) per the 34070 supp60
  precedent (supp60-956122-resume.sh), or chain-owner decision.
- Fixed audit re-run after the supp60 rows: 62/62 PASS 0 FAIL
  (audit-supp60-1700z.log; A60/B60 add no WIN row, the
  capres=30M escalation record is unchanged).


## Takeover8 stake (2136z long-term lane, 2026-12-28)

- Orphan takeover: last publish 810161 supp60 addendum 78ac7679
  18:52:48Z, ~2h55m silent vs the 120-min bar. Published state:
  62/62 done, 61 LOSS(2), WIN 0, 1 INDET-at-30M (810161).
- Plan: full bridge -> k18cal TAKEOVER8 bracket -> fixed audit
  62/62 -> gate c1-c4 @60M on 810161 (supp60-956122-resume.sh
  precedent; third A60/B60 @60M already published) -> closure
  pipeline (merge_raw -> build_verdict -> verdict CSV -> k18cal
  END -> closure publish). History logs (audit/k18cal/runner)
  not re-fetched: partial bridge disclosed per the 34849
  takeover6 precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover8 progress + 810161 gate60 c1/c3 evidence protection (2136z lane)

- Bridge complete (minimal closure set, 183 files: done/gate/third per-key
  raws 62x3 + kit core; history audit/k18cal/runner logs not re-fetched,
  partial bridge disclosed per the 34849 takeover6 precedent). Engine pins
  verified on bridge: jsreplay 845856175d..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce..., keys-26781 62aad7b4...
- k18cal TAKEOVER8 bracket PASS 22:01Z: gate pp1/pp2 node-exact 2,794,769
  result=2 both passes (wall 15-16s), third 3,206,199 / ttHits 1,825,665 /
  ttOv 66,792 clean (k18cal-takeover8-2136z.log + raw-k18cal pair appended).
- Fixed audit pre-check (kit-root copy launch, 0637z lesson): 62/62 PASS
  0 FAIL (audit-takeover8-2136z.log to be published with the closure).
- 810161 gate60 c1/c3 @60M BOTH LOSS(2) node-exact 53,357,376 (walls
  839/827s, 2-pair parallel with the 1905z/2050z lanes' batteries co-hosted):
  the gate engine RESOLVES 810161 as LOSS(2) at 60M (53.36M nodes < 60M
  budget), matching the 947460 gate60 precedent. c2/c4 in flight
  (evidence-protection partial publish per the 1750z ck12 precedent).
- 810161 third100 supp launched 22:00:40Z (A100/B100 @100M, supp60
  manual-addendum pattern continued; no prior third100 precedent, disclosed
  as a manual supp addendum): the third engine stayed INDET runlimit:cap
  at 30M and 60M; if A100/B100 resolve LOSS the closure row upgrades to
  two-impl concordance, else the INDET rows stay disclosed.
- build_verdict gate60-escalation fix PORTED from build_verdict_34070.py
  (674e94be, 947460 0505z fix) + a third 100M escalation step added;
  published now so the fix is on main before the closure.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## CLOSURE (2136z long-term lane, 2026-12-28, 22:19Z) - TERMINAL, full-LOSS 62/62

- 810161 resolved by the full escalation ladder: gate INDET @15M/30M
  (budget-exact) -> gate c1-c4 @60M ALL LOSS(2) node-exact 53,357,376
  (4/4, walls 839/827/1067/1058s, 947460 gate60 precedent); third INDET
  runlimit:cap @30M/60M -> third A100/B100 @100M BOTH LOSS(2)
  pair-identical nodes=65,071,618 ttHits 31,557,760 ttOv 60,877,314
  clean (supp100 manual addendum, supp60 pattern continued; walls
  730/224s). Two-impl concordant LOSS(2): gate @60M + third @100M,
  caps disclosed in the verdict row notes.
- merge_raw: 264 gate rows / 134 third rows. build_verdict (gate60
  fix 674e94be ported from the 34070 kit + 100M third step): 62 rows,
  0 verdict mismatches, 0 pair mismatches, all LOSS(2). 810161 row:
  cap=30000000 (done-marker capres), verdict=2 nodes=53,357,376 (gate
  c1 @60M), third_verdict=2 nodes=65,071,618 (A100 @100M),
  third_cap=100000000, pair=identical.
- Fixed audit 62/62 PASS 0 FAIL (audit-takeover8-2136z.log; kit-root
  launch per the 0637z lesson; 810161 accepted via the third-escalation
  record path, all rows legal-exact, 0 WIN rows). k18cal END PASS
  22:19:20Z (gate pp1/pp2 node-exact 2,794,769 result=2, third
  3,206,199/1,825,665/66,792 clean).
- TERMINAL: 62/62 done, 62 LOSS(2), WIN 0, STOP_AT_WIN never
  triggered. costchild-verdict-26781.csv + merged raws + complete
  810161 raws + logs published (2a7e4dee).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; class-26781 / serves-closure adjudication
  is the chain owner's exclusive right.