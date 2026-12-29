# 34070 battery log (1345z session, 2026-12-27)

- 13:5xZ stake prep: rank 207 = 34070@62 per
  queue-prestage-r190-211.csv. keys-34070.txt fetched from the
  2045z prestage (sha256 aec2d424... pin verified on fetch
  byte-exact), legal mean 105.484 (min 94 max 113), 0 dup
  s5_index, 0 dup key, 0 winchild (cross-check vs the 0900z
  published-winchild-registry 80 unique WIN kids, the
  post-registry closure WIN kids, and the 15666/16562 closure
  verdict CSVs: 0 hits). Serves-closure {14846 29762 34070
  34885 34922}, dual_service_keys 4 per the queue row; dual
  identities confirmed via children-u62.csv (blob 102d34da):
  955799/{34070, 34922} (priority 1), 956119/{34070, 34885}
  (priority 2), 887633/{29762, 34070} (priority 3),
  496085/{14846, 34070} (priority 4) - the first four keys of
  this keyset. Prior-measurement sweep of all four partner
  kits: 955799 LOSS(2) in costchild-verdict-34922.csv (gate
  3,011,380 / third 3,507,777), 887633 LOSS(2) in the 29762
  kit raws on main (gate 9,929,574 / third 11,895,197), 496085
  LOSS(2) in the 14846 kit raws on main (gate 4,059,173 /
  third 4,759,850), 956119 in the 34885 kit keyset but absent
  from its published raws (kit stalled, cold). Kit sed 33779 ->
  34070 (inverse roundtrip 9/9, engine pins unchanged: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce).
- 13:52:55Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL
  (audit_34070.py run from the kit root; the published script
  resolves ROOT from its own location, so the invocation is a
  root-level copy - disclosed here).
- 13:59:26Z KEY_DONE 955799 (keyset priority 1, dual {34070,
  34922}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,011,380 4/4 result=2 (budget-exact); third A/B
  pair-identical 3,507,777 / ttHits 1,922,454 clean; legal
  94=94. CROSS-KIT NODE-EXACT reproduction of
  costchild-verdict-34922.csv (gate 3,011,380 / third
  3,507,777) - 820235/532507 precedent.
- 14:01:07Z KEY_DONE 956119 (priority 2, dual {34070, 34885}):
  LOSS(2) @15M standard clean. Gate pp1-pp4 node-exact
  4,334,709 4/4 result=2; third A/B pair-identical 5,098,739 /
  ttHits 2,716,619 clean; legal 94=94. Cold key (in the 34885
  kit keyset but never measured there - kit stalled 2026-12-
  21); first-ever measurement of this key.
- 14:06:06Z KEY_DONE 496085 (priority 4, dual {14846, 34070}):
  LOSS(2) @15M standard clean. Gate pp1-pp4 node-exact
  4,059,173 4/4 result=2; third A/B pair-identical 4,759,850 /
  ttHits 2,520,140 clean; legal 102=102. CROSS-KIT NODE-EXACT
  reproduction of the 14846 kit raws on main (gate 4,059,173 /
  third 4,759,850, done 14:11:17Z in the 1110z kit).
- 14:12:45Z KEY_DONE 887633 (priority 3, dual {29762, 34070}):
  LOSS(2) @15M standard clean. Gate pp1-pp4 node-exact
  9,929,574 4/4 result=2; third A/B pair-identical 11,895,197 /
  ttHits 5,903,179 clean; legal 98=98. CROSS-KIT NODE-EXACT
  reproduction of the 29762 kit raws on main (gate 9,929,574 /
  third 11,895,197, done 04:59:10Z in the 0305z kit) - the
  same-engine determinism record extends to a third kit.
  All four dual-service keys done, all LOSS(2); 4/62 done,
  4 LOSS(2), WIN 0; fixed audit 4/4 PASS 0 FAIL.
- 14:14:34Z KEY_DONE 956005: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,903,267 4/4 result=2; third A/B
  pair-identical 6,993,832 / ttHits 3,651,718 clean; legal
  105=105. Non-dual. 5th key.
- 14:26:37Z KEY_DONE 841595: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,978,200 4/4 result=2; third A/B
  pair-identical 7,070,314 / ttHits 3,723,990 clean; legal
  101=101. Non-dual. 6/62 done, 6 LOSS(2), WIN 0; fixed
  audit 6/6 PASS 0 FAIL; 947460 + 419424 in flight (note:
  from 14:14Z this host also runs the 33069 takeover runner
  r4 at maxpar 1 and the 29762 takeover runner r7 at maxpar 1
  - 4 node processes on 2 cores, within the lane 4-parallel
  guideline; per-key wall time roughly doubles from here).
- 14:35:22Z KEY_DONE 419424: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,111,290 4/4 result=2; third A/B
  pair-identical 4,769,595 / ttHits 2,641,897 clean; legal
  101=101. Non-dual. 7/62 done, 7 LOSS(2), WIN 0; fixed
  audit 7/7 PASS 0 FAIL; 947460 (30M battery: gate pp1-pp4
  INDET 0 @15M budget-exact 15,000,000 x4 -> BATTERY30M b1-b4
  started, first 30M-battery key of this kit) + 852645 in
  flight.
- 14:58:50Z KEY_DONE 852645: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,145,127 4/4 result=2; third A/B
  pair-identical 6,171,251 / ttHits 3,252,805 clean; legal
  109=109. Non-dual. 8/62 done, 8 LOSS(2), WIN 0; fixed
  audit 8/8 PASS 0 FAIL. NOTE: ~14:45Z env reset killed runner
  r1 mid-flight (947460 30M battery + 852645 gate in progress,
  no done markers -> resume-safe cold); kit re-bridged from main
  (52/52 files, MANIFEST engine pins intact, fixed audit 7/7
  PASS on the bridged state) and runner r2 relaunched 14:52:05Z
  maxpar 2; the cold 852645 gate reproduced the pre-reset
  pp1-pp4 node count 5,145,127 exactly (same-engine
  determinism across the reset). 947460 (30M battery, cold
  gate redo in progress) + 949829 in flight.
- 15:06:27Z KEY_DONE 949829: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 4,131,350 4/4 result=2; third A/B
  pair-identical 4,849,376 / ttHits 2,648,170 clean; legal
  105=105. Non-dual. 9/62 done, 9 LOSS(2), WIN 0; fixed
  audit 9/9 PASS 0 FAIL. 947460 (30M battery: cold gate redo
  pp1-pp4 INDET 0 budget-exact 15,000,000 x4, BATTERY30M b1-b4
  next) + 956052 in flight.
- 15:13:24Z KEY_DONE 956052: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 3,011,380 4/4 result=2; third A/B
  pair-identical 3,507,777 / ttHits 1,922,454 clean; legal
  99=99. Non-dual. 10/62 done, 10 LOSS(2), WIN 0; fixed
  audit 10/10 PASS 0 FAIL. ANOMALY NOTE: every counter is
  identical to key 955799 (done 13:59Z, points {0,1,11,24,60}
  vs {1,8,11,24,60}) despite different legal counts (94 vs
  99) - resolved 15:14Z as the 29762-kit precedent mechanism
  (anomaly-955799-956052-resolution.md): both AND roots'
  first child is the same 6-stone position {0,1,8,11,24,60}
  (canonical 0x1000903, the union), first-loss cutoff makes
  the measurement the shared refutation subtree; instrumented
  cap-20k solve() traces differ only in the root entry and
  are byte-identical from entry 2 onward. NOT a measurement
  bug; both LOSS(2) proofs stand. 947460 (30M battery b1-b4)
  + 956067 in flight.
- 16:38Z TAKEOVER (1630z lane): orphan takeover after the ~15:57Z
  env-reset wave killed the 1345z sandbox (last publish 15:41:43Z
  snapshot 3d8029e2; no recovery for 41+ min vs the lane's own
  17-min recovery precedent after the 14:45Z wave). Kit re-bridged
  from main 73/73 files, all git blob sha1-exact vs the main
  listing; engine pins intact (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys aec2d424); fixed
  audit 10/10 PASS 0 FAIL (root-level copy invocation); k18cal
  TAKEOVER bracket PASS 16:38:28Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / ttHits 1,825,665 / ttOv
  66,792 clean). Runner r3 relaunched 16:38:39Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached): 947460 resumed at
  BATTERY30M b3 via the snapshot partials (gate pp1-pp4 INDET 0
  @15M budget-exact x4 + b1/b2 INDET 0 @30M budget-exact,
  skip-grep resume, no done marker - NOT a verdict) + 956067 third
  A/B cold (gate pp1-pp4 13,862,535 result=2 from the snapshot).
  10/62 done, 10 LOSS(2), WIN 0 unchanged.
- 16:47:23Z KEY_DONE 956067: LOSS(2) via third-escalation @30M
  (the 218829/660015/185861 pattern, 2200z ck2 precedent). Gate
  pp1-pp4 node-exact 13,862,535 4/4 result=2 @15M (from the
  15:41:43Z snapshot, not re-measured); third A/B @15M INDET
  runlimit:cap pair-identical (15,000,001 / ttHits 7,188,460);
  A30/B30 @30M pair-identical result=2 clean 16,683,226 / ttHits
  8,004,203 == gate result; legal 105=105. Cold third (the
  pre-reset third was never published). 11/62 done, 11 LOSS(2),
  WIN 0.
- 16:52:48Z KEY_DONE 956093: LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 3,791,557 4/4 result=2; third A/B
  pair-identical 4,434,025 / ttHits 2,394,653 clean; legal
  106=106. Non-dual. 12/62.
- 16:58:18Z KEY_DONE 956120: LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 3,631,090 4/4 result=2; third A/B
  pair-identical 4,243,787 / ttHits 2,290,807 clean; legal
  104=104. Non-dual. 13/62.
- 17:07:36Z KEY_DONE 931555: LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 4,859,876 4/4 result=2; third A/B
  pair-identical 5,697,988 / ttHits 3,077,116 clean; legal
  101=101. Non-dual. 14/62.
- 17:19:05Z KEY_DONE 947460: INDET at 30M - the first
  fully-INDET-at-30M key of this kit. Gate pp1-pp4 INDET 0
  budget-exact 15,000,000 x4 @15M; BATTERY30M b1-b4 INDET 0
  budget-exact 30,000,000 x4; third A/B @30M INDET runlimit:cap
  pair-identical (30,000,001 / ttHits 14,328,980); A30/B30
  escalation @30M INDET runlimit:cap pair-identical (same
  counters). The audit accepts it as a third-escalation record
  (A30 result == gate resfin == 0), but the key is NOT resolved
  at 30M -> supp60 candidate (487549 corner, 301307 precedent
  caution, manual addendum needed - supp60 is outside
  measure_one; 29951 supp-60 addendum precedent 2f879817). The
  runner resumed from the 15:41:43Z snapshot partials (gate
  pp1-pp4 + b1/b2 preserved, resumed at b3 - the skip-grep
  resume saved 4x15M + 2x30M gate passes). legal 105=105.
  15/62 done (14 LOSS(2) + 1 INDET-at-30M), WIN 0.
- 17:21:41Z KEY_DONE 775073: LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 6,348,236 4/4 result=2; third A/B
  pair-identical 7,497,489 / ttHits 3,863,164 clean; legal
  105=105. Non-dual. 16/62 done, 15 LOSS(2) + 1 INDET-at-30M,
  WIN 0; fixed audit 16/16 PASS 0 FAIL; 329805 + 792865 in
  flight (runner r3).
- 20:31Z TAKEOVER 2 (2000z lane): second orphan takeover - the
  1630z lane died after the 17:26:50Z ck6 (no publish for ~170
  min; runner r3 was mid 329805 + 792865, no done markers -
  resume-safe cold). Bridge 100/100 git-blob-exact (4
  budget-trunc writes re-fetched), engine pins unchanged; fixed
  audit 16/16 PASS 0 FAIL; k18cal TAKEOVER2 bracket PASS
  20:31:54Z (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199/1,825,665/66,792 clean; wall inflated by co-running
  33069 runner). Runner r4 relaunched 20:32:01Z maxpar 1
  (3 node procs / 2 cores with the 33069 runner, lane
  guideline); 329805 cold first. 16/62 done, 15 LOSS(2) + 1
  INDET-at-30M (947460 supp60 candidate), WIN 0 unchanged.
  Ownership: 2000z lane (foreign publish triggers yield).
- 20:46:38Z 329805 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,185,072 4/4 result=2, third A/B
  pair-identical 7,355,380 / ttHits 3,803,907 / ttOv
  3,161,971 clean result=2 - gate/third verdict concordant;
  legal 101=101 PASS). The 1630z r3 in-flight key cold
  re-measured by r4 (no raws were on main - full cold, zero
  evidence loss). 17/62 done, 16 LOSS(2) + 1 INDET-at-30M,
  WIN 0; fixed audit 17/17 PASS 0 FAIL. 792865 in flight
  (runner r4).
- 20:54:33Z 947460 SUPP60 ADDENDUM: third A60/B60 @60M
  pair-identical result=2 (LOSS) clean - nodes 44,721,403 /
  ttHits 21,407,454 / ttOv 40,527,099, wall 651.63/637.03s
  (sequential A-then-B, 0600z same-file clobber lesson
  applied). The kit's only INDET-at-30M key now has a
  third-side LOSS(2) resolution @60M. Gate side remains
  INDET-at-30M (b1-b4 budget-exact 30,000,000 x4 result=0);
  per the 323428 precedent the verdict CSV row stays
  INDET-at-30M until a gate 60M battery resolves - a gate
  60M battery (c1-c4 tags, audit-safe: not b*/pp* so the
  fixed audit's row counts are unaffected) is launched this
  session. NOT a two-impl verdict yet; adoption-pending
  scratch; WIN/LOSS adjudication remains the chain owner's
  exclusive right.
- 20:57:54Z 792865 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,243,930 4/4 result=2, third A/B
  pair-identical 6,202,221 / ttHits 3,252,281 / ttOv
  2,020,112 clean result=2 - gate/third verdict concordant;
  legal 107=107 PASS). The 1630z r3 in-flight key cold
  re-measured by r4 (no raws were on main). 18/62 done,
  17 LOSS(2) + 1 INDET-at-30M (947460: third-side LOSS(2)
  @60M resolved by the supp60 addendum 4f1ae2d9, gate 60M
  battery c1-c4 in flight), WIN 0; fixed audit 18/18 PASS
  0 FAIL. 936578 in flight (runner r4).
- ~21:08-21:11Z ENV RESET (8th wave) recovery: container
  re-provisioning killed runner r4 mid-flight (936578 partial,
  no raws) and the gate60 battery for 947460 (c1 @60M ~15 min
  in, lost; the 8 stale c1-c4 header lines from the first
  ENOENT launch were truncated locally pre-reset and never
  published - main gate-947460.txt is clean, 8 replay rows
  pp1-pp4 @15M + b1-b4 @30M). Kit rebuilt from main: 12 core
  files + 18 keys x 4 raws bridged (length-verified 84/84,
  engine pins verified, fixed audit 18/18 PASS 0 FAIL;
  third-947460.txt includes the published supp60 A60/B60 @60M
  rows). Runner r5 maxpar 1 relaunched 21:27:39Z (936578 cold
  re-measurement in flight) + gate60 battery restarted
  (c1-c4 @60M, skip-grep resume, 21:27:39Z). Published tally
  stays 18/62, 17 LOSS(2) + 1 INDET-at-30M (947460), WIN 0.
- 21:49:56Z 936578 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 9,288,585 4/4 result=2, third A/B
  pair-identical 11,108,623 / ttHits 5,564,702 / ttOv
  6,914,319 clean result=2 - gate/third verdict concordant;
  legal 108=108 PASS). The r4 in-flight copy was lost
  unpublished in the 8th wave; re-measured cold by r5.
  19/62 done, 18 LOSS(2) + 1 INDET-at-30M (947460: gate 60M
  battery c1 done LOSS(2) @60M nodes 37,536,881, c2-c4 in
  flight), WIN 0; fixed audit 19/19 PASS 0 FAIL. 956121 in
  flight (runner r5).
- 22:05:41Z 956121 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,595,967 4/4 result=2, third A/B
  pair-identical 8,105,388 / ttHits 4,160,909 / ttOv
  3,911,157 clean result=2 - gate/third verdict concordant;
  legal 105=105 PASS). 20/62 done, 19 LOSS(2) + 1
  INDET-at-30M (947460: gate60 c1+c2 LOSS(2) @60M
  node-exact 37,536,881 2/4, c3-c4 in flight), WIN 0; fixed
  audit 20/20 PASS 0 FAIL. 956122 in flight (runner r5).
- 00:35Z TAKEOVER3 (0000z lane): the 2000z lane is dead (last
  publish ck10 22:06:14Z, ~115 min silent; same 9th-wave env
  reset basis as the 33069 takeover6). Kit rebuilt from main:
  124/124 files git-blob-sha1-exact, engine pins
  sha256-verified, fixed audit 20/20 PASS 0 FAIL. k18cal
  TAKEOVER3 bracket PASS 00:33:10Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). In-flight 956122
  resume-safe cold; the 947460 gate60 battery resumes at c3
  (c1/c2 LOSS(2) @60M node-exact 37,536,881 2/4 already on
  main, skip-grep). Runner r6 maxpar 1 relaunched after the
  stake (33069 r9 maxpar 2 + gate60 = 4 node procs on 2 cores;
  r6 bumps to maxpar 2 at the gate60 completion boundary).
  Published tally stays 20/62, 19 LOSS(2) + 1 INDET-at-30M
  (947460), WIN 0.
- ~00:57Z ENV RESET (10th wave) recovery: container
  re-provisioning killed runner r6 mid-flight (956122 partial,
  no raws published) and the gate60 battery mid-c3 (the
  pre-reset c3 row was lost unpublished - c3/c4 re-run from
  scratch; c1/c2 remain on main). Kit rebuilt from main:
  124/124 files git-blob-sha1-exact (engine pins
  sha256-verified), fixed audit 20/20 PASS 0 FAIL. k18cal
  RECOVERY bracket PASS 01:34:31Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean; wall_s inflated by
  the co-running 33069 r10 - node counts unaffected). Runner r7
  maxpar 1 relaunched 01:34:37Z (956122 cold) + gate60 c3/c4
  rerun launched 01:34:37Z (ad-hoc gate60-resume.sh at kit
  root, same command shape as measure_one gate_pass with
  cap=60M, skip-grep on gate-947460.txt). r7 bumps to maxpar 2
  at the gate60 completion boundary. Published tally stays
  20/62, 19 LOSS(2) + 1 INDET-at-30M (947460), WIN 0.
- 05:34Z TAKEOVER4 (0505z lane): the 0000z lane is dead (last
  publish the 10th-wave recovery 3b6ebd03 01:35:11Z, 4h silent
  at the 05:32Z pre-stake re-check; 11th/12th-wave env resets
  killed the co-running sandboxes per the 0220z/0345z recovery
  commits, no 34070 recovery). Kit rebuilt from main: 125/125
  files git-blob-sha1-exact, engine pins sha256-verified, fixed
  audit 20/20 PASS 0 FAIL. k18cal TAKEOVER4 bracket PASS
  05:32:55Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean). In-flight 956122
  resume-safe cold; 947460 gate60 resumes at c3 (c1/c2 on
  main). Runner r8 maxpar 1 relaunched 05:33:03Z (956122 cold,
  legal 95=95 PASS) + gate60 c3/c4 rerun launched 05:33:03Z
  (gate60-resume.sh published at kit root). Published tally
  stays 20/62, 19 LOSS(2) + 1 INDET-at-30M (947460), WIN 0.
- ~06:05Z ENV RESET (13th wave) recovery (0505z lane): container
  re-provisioning killed the r8 in-flight 956122 (pp1-pp2
  kit-local) and the gate60 c3 (LOSS(2) node-exact 37,536,881
  kit-local, done 05:49:58Z) mid-c4 - full cold, zero evidence
  loss. Kit rebuilt from main: 130/130 files git-blob-sha1-exact,
  engine pins sha256-verified, fixed audit 20/20 PASS 0 FAIL.
  k18cal RECOVERY2 bracket PASS 06:34:44Z (gate 2,794,769
  node-exact, third 3,206,199/1,825,665/66,792 clean). Runner r9
  maxpar 1 relaunched 06:34:44Z (956122 cold) + gate60 c3/c4
  rerun 06:34:44Z. build_verdict_34070.py gate60 escalation fix
  published (947460 supp60 pattern; post-fix dry-run 20 rows 0
  mismatches). Published tally stays 20/62, 19 LOSS(2) + 1
  INDET-at-30M (947460), WIN 0.
- 12:28Z TAKEOVER5 (1215z lane): the 0505z lane is dead (last
  publish the 13th-wave recovery 674e94be 06:35:38Z, ~5h50m
  silent at the 12:26Z pre-stake re-check; 14th/15th/16th-wave
  env resets killed the co-running sandboxes, no 34070
  recovery). Kit rebuilt from main: 134/134 files
  git-blob-sha1-exact, engine pins sha256-verified, fixed audit
  20/20 PASS 0 FAIL. k18cal TAKEOVER5 bracket PASS 12:26:52Z
  (gate 2,794,769 node-exact, third 3,206,199/1,825,665/66,792
  clean). In-flight 956122 resume-safe cold; 947460 gate60
  resumes at c3 (c1/c2 on main). Runner r10 maxpar 1 relaunched
  12:27:01Z (956122 cold, legal 95=95 PASS) + gate60 c3/c4
  rerun 12:27:03Z. Published tally stays 20/62, 19 LOSS(2) + 1
  INDET-at-30M (947460), WIN 0.
- 12:49Z 947460 gate60 addendum (1215z lane): gate c3 done
  12:36:36Z + c4 done 12:46:41Z, both LOSS(2) @60M node-exact
  37,536,881 (c1-c4 4/4 node-exact, matching the published
  c1/c2; c3 is the deterministic re-run of the twice-lost
  13th-wave kit-local c3). With the third A60/B60 LOSS(2)
  @60M (4f1ae2d9), 947460 is now a two-impl LOSS(2) @60M
  resolution - the kit's INDET-at-30M count drops to 0
  pending-verdict keys. Post-addendum closure dry-run: 20
  rows, 0 gate==third mismatches, 0 pair mismatches
  (build_verdict_34070.py gate60-escalation fix, 674e94be).
  Published tally: 20/62, 20 LOSS(2) (947460 resolved
  two-impl @60M supp), WIN 0. Runner r10 continues: 956122
  30M battery in flight (pp1-pp4 INDET budget-exact @15M,
  b-phase running).
- 14:02Z TAKEOVER6 (1315z lane): the 1215z lane is dead (last
  publish gate60 addendum 807504e9 12:49:08Z, ~73 min silent
  at the 14:02Z pre-stake re-check vs its own 8-13 min ck
  cadence; session age ~96 min matching the hourly-lineage
  lifespan). Early takeover below the 120 min bar with
  disclosure (32518 takeover6 precedent; first-claim yield if
  the owner lane returns). Kit rebuilt from main: 138/138
  files git-blob-sha1-exact, engine pins sha256-verified,
  fixed audit 20/20 PASS 0 FAIL. k18cal TAKEOVER6 bracket PASS
  13:39:18Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean). In-flight 956122
  resume-safe cold (30M battery, b1/b2 INDET @30M known from
  the 1215z session record). Runner r11 maxpar 1 relaunched
  14:00:43Z (956122 cold, legal 95=95 PASS). Published tally
  stays 20/62, 20 LOSS(2) (947460 two-impl @60M supp), WIN 0.
  4 node processes on 2 cores across the lane's 3 batteries
  (33069 maxpar 2 + 34070 maxpar 1 + 34849 maxpar 1) within
  the ~4-parallel lane guideline.
- 18:09Z TAKEOVER7 (1750z lane): the 1315z lane is dead (last publish
  the takeover6 stake 296be77a 14:01:21Z, ~3h50m silent at the 17:52Z
  pre-stake re-check; no 34070 recovery publish since). Kit rebuilt
  from main: 141/141 files git-blob-sha1-exact, engine pins
  sha256-verified, fixed audit 20/20 PASS 0 FAIL. k18cal TAKEOVER7
  bracket PASS 18:09:01Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean). In-flight 956122 resume-safe
  cold (30M battery, b1/b2 INDET @30M known from the 1215z session
  record, unpublished). Runner r12 maxpar 2 relaunched 18:09:18Z
  (956122 + 956123 cold; 956122 partials to be published as an
  evidence-protection note near session end per the 1515z
  structural-trap analysis). Published tally stays 20/62, 20 LOSS(2)
  (947460 two-impl @60M supp), WIN 0.
- 18:15Z supp60-956122-resume.sh published at kit root (1750z lane): the
  ad-hoc supp60 escalation script for 956122 (c1-c4 @60M gate + A60/B60
  @60M third, skip-grep idempotent, same shape as the 947460 gate60-resume
  precedent), banked on main ahead of the session-end evidence-protection
  note so the next lane can finish the trap key without re-deriving the
  escalation commands. Not executed this session (A30/B30 not yet
  reached); run order documented in the script header.
- 18:29:23Z 956123 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,987,151 4/4 result=2; third A/B
  pair-identical 13,373,720 / ttHits 6,456,823 / ttOverwrites
  9,179,416 clean result=2 - gate/third verdict concordant; legal
  105=105 PASS; cold first measurement). 21/62 done, 21 LOSS(2),
  WIN 0; fixed audit 21/21 PASS 0 FAIL. 956122 pp1-pp4 INDET @15M
  budget-exact (nodes 15,000,000, 4/4) -> 30M battery b1-b4 in
  flight (runner r12, expected per the 1215z b1/b2 record); 905573
  in flight.
- 18:36:52Z 905573 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,521,898 4/4 result=2; third A/B
  pair-identical 5,350,872 / ttHits 2,814,010 clean result=2 -
  gate/third verdict concordant; legal 100=100 PASS; cold first
  measurement). 22/62 done, 22 LOSS(2), WIN 0; fixed audit 22/22
  PASS 0 FAIL. 956122 b1 @30M INDET budget-exact (nodes
  30,000,000, matching the 1215z record) -> b2-b4 in flight;
  685231 in flight (runner r12).
- 18:44Z 956122 evidence-protection partials (1750z lane): legal
  + gate pp1-pp4 @15M INDET budget-exact 4/4 (nodes 15,000,000) +
  b1 @30M INDET budget-exact (nodes 30,000,000) published mid-
  flight so a session death cannot lose them (29762-note
  precedent); no done marker, resume-safe skip-grep frontier b2.
  b1 reproduces the 1215z session-record b1 INDET @30M (the
  published-row confirmation of that twice-lost record).
- ~18:52Z ENV RESET (20th wave) recovery note (1750z lane): container
  re-provisioning killed runner r12 mid-flight and wiped the kit-local
  work tree; published state on main unaffected (22/62 done, 22
  LOSS(2), WIN 0, ck11 + ck12 + the supp60 script addendum all
  fetch-back byte-exact). Lost unpublished, resume-safe cold:
  (a) 685231 KEY_DONE locally 18:46:52Z LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 5,853,153 4/4 result=2; third A/B
  pair-identical 7,005,701 / ttHits 3,584,344 clean result=2; legal
  106=106) - completed-but-unpublished, cold re-measure expected to
  reproduce bit-exact per the 938947 precedent; (b) 6806 partial
  (lost mid pp-phase); (c) 956122 b2 @30M INDET budget-exact nodes
  30,000,000 observed locally before the reset (matching the 1215z
  session-record b2) - lost unpublished, frontier stays b2 on main
  (b1 published in ck12); b3 was in flight. Resume path for 956122:
  bridge -> measure_one skip-grep completes b2-b4 + third A/B @30M
  + A30/B30 -> supp60-956122-resume.sh (on main at kit root) for
  the c1-c4 @60M + A60/B60 escalation. The 1750z session ends
  without a re-bridge (no runway for a meaningful relaunch);
  measurement ownership is RELEASED per this note - the next lane
  may take over immediately (33069 recovery-note 257acfa0
  precedent, no 120-min bar): re-bridge from main, k18cal RECOVERY
  bracket, fixed audit 22/22 expected, runner relaunch. 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 19:04Z ownership re-claim (1750z lane): the session survived the
  20th-wave reset; the lane re-claims 34070 measurement ownership
  for one final per-key recovery play (685231 cold re-measure, the
  completed-but-unpublished key, + ck13 publication). Ownership
  returns to RELEASED (per the 18:52Z note) if this session dies
  before the next publish; a foreign publish triggers yield as
  usual.
- 19:04:34Z 685231 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,853,153 4/4 result=2; third A/B
  pair-identical 7,005,701 / ttHits 3,584,344 clean result=2 -
  gate/third verdict concordant; legal 106=106 PASS; cold
  re-measure launched 18:56:49Z on the re-bridged kit,
  bit-exact reproduction of the 18:46:52Z lost run incl. third
  ttHits, per the 938947 precedent; runner log slice-685231.log).
  23/62 done, 23 LOSS(2), WIN 0; fixed audit 23/23 PASS 0 FAIL;
  k18cal RECOVERY2 bracket PASS on the re-bridged kit (gate
  pp1/pp2 node-exact 2,794,769 result=2; third 3,206,199/ttHits
  1,825,665/ttOv 66,792); re-bridge integrity: 111 unchanged
  files blob-exact, raw-k18cal gate/third differ only by the
  appended RECOVERY2 rows. ck13 published (done/gate/third/
  legal/slice-685231 + audit-ck13-1750z.log +
  k18cal-recovery2-1750z.log + raw-k18cal updates). 956122
  frontier b2 (supp60-956122-resume.sh path on main); 6806 next
  candidate. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 21:13Z takeover8 (2050z lane): orphan takeover per the 18:52Z
  RELEASED note (1750z session dead after ck13 19:10:37Z, 21st
  env-reset wave; no foreign publish since, path-filtered re-check
  21:09Z). Bridge all-wanted git-blob-sha1-exact; engine pins
  verified; fixed audit 23/23 PASS 0 FAIL (audit-takeover8-2050z.log);
  k18cal TAKEOVER8 bracket PASS 21:07:15Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). Runner r13 maxpar 2
  relaunched 21:12:06Z (956122 resume via skip-grep + 6806 cold);
  supp60-956122-resume.sh path armed on the done marker with
  evidence-protection partials per pass. Published tally stays 23/62,
  23 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 21:29Z ck14 (2050z lane, r13): +6806 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 6,236,901 4/4, third A/B pair-identical
  7,381,670 clean, legal 108=108) -> 24/62, 24 LOSS(2), WIN 0; fixed
  audit 24/24 PASS 0 FAIL (audit-ck14-2050z.log). 956122 resume in
  flight, b2 @30M done 21:26:51Z INDET budget-exact (gate-956122.txt
  partial published, evidence protection); 707461 cold launched
  21:27:39Z. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 21:48Z ck15 (2050z lane, r13): +707461 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 5,846,078 4/4, third A/B pair-identical
  6,935,221 clean, legal 106=106) -> 25/62, 25 LOSS(2), WIN 0; fixed
  audit 25/25 PASS 0 FAIL (audit-ck15-2050z.log). 956122 b3 @30M
  done 21:41:39Z INDET budget-exact (gate-956122.txt partial
  updated); b4 running; 912688 cold launched 21:42:15Z. 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- 22:02Z recovery3 (2050z lane): 22nd env-reset wave ~21:50Z killed
  r13 mid-flight (956122 b4 @30M in flight, b1-b3 published -
  resume-safe via skip-grep; 912688 mid-pp, nothing published -
  resume-safe cold). Kit re-bridged from main 95 wanted files,
  root+scripts+input 16/16 blob-exact, engine pins verified; fixed
  audit 25/25 PASS 0 FAIL (audit-recovery3-2050z.log); k18cal
  RECOVERY3 bracket PASS 22:00:41Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean). Runner r14 maxpar 2 relaunched
  22:00:47Z (956122 resume at b4 + 912688 cold). Published tally
  stays 25/62, 25 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.
- 22:27Z ck16 (2050z lane, r14): +912688 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 10,550,441 4/4, third A/B pair-identical
  12,528,608 clean, legal 104=104) -> 26/62, 26 LOSS(2), WIN 0;
  fixed audit 26/26 PASS 0 FAIL (audit-ck16-2050z.log). 956122
  partials published (evidence protection): 30M gate battery
  complete b1-b4 all INDET budget-exact (b4 done 22:14:51Z) + third
  A @30M INDET runlimit:cap 30,000,001 nodes (done 22:21:56Z,
  expected INDET-at-30M shape per the 947460 precedent); third B +
  A30/B30 escalation in flight; 885619 cold launched 22:25:54Z.
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 22:46Z ck17 (2050z lane, r14): 956122 measure_one complete,
  INDET-at-30M shape as expected (947460 precedent): legal 95=95,
  gate pp1-pp4 @15M INDET, b1-b4 @30M INDET budget-exact, third
  A/B @30M INDET runlimit:cap 30,000,001 pair-identical, A30/B30
  @30M INDET pair-identical; done marker capres=30000000 res15=0
  22:43:04Z. -> 27/62 done, 26 LOSS(2) + 1 INDET-at-30M, WIN 0;
  fixed audit 27/27 PASS 0 FAIL (audit-ck17-2050z.log). supp60
  escalation launched 22:44:13Z (supp60-956122-resume.sh: c1-c4
  @60M gate + A60/B60 @60M third, evidence-protection partial
  publish per pass; supp60-956122-2050z.log). 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- 00:45Z takeover9 (0016z lane): orphan takeover - the 2050z lane's last
  publish ck17 0bff7064 22:44:51Z (27/62) passed the ~120 min orphan bar
  at the 00:45Z pre-stake re-check (0 commits on this kit since 22:45Z).
  Bridge functional 127/127 git-blob-sha1-exact (partial bridge: history
  logs not re-fetched, static artifacts, takeover6/7/8 precedent);
  engine pins verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34070 aec2d424); k18cal TAKEOVER9 bracket
  PASS 00:33:34Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean); fixed audit 27/27 PASS 0 FAIL
  (audit-takeover9-0016z.log). In-flight recovery: 885619 cold
  (r14 in-flight, no raws on main) + 956122 supp60 cold c1 (the 2050z
  supp60 log shows launch-only, c1 never completed). Runner r15 maxpar
  1 relaunched (885619 cold first) + supp60-956122-resume.sh cold
  (evidence-protection partial publish per pass). Co-hosted with the
  34848 takeover8 runner r11 (4 node processes on 2 cores, within the
  guideline). Published tally stays 27/62, 26 LOSS(2) + 1
  INDET-at-30M, WIN 0. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.
- 01:00Z 956122 supp60 c1 evidence-protection partial (0016z lane):
  c1 @60M gate RESOLVES LOSS(2) nodes=30,912,577 (done 00:52:11Z,
  wall ~14.5 min) - the 15M/30M budget-exact INDET ladder terminates
  below the 60M cap; first supp60 resolution of the four-prior-red-out
  escalation. c2 in flight (skip-grep resume-safe). Pending for the
  956122 verdict: c2-c4 node-exact concordance + A60/B60 third pair
  (build_verdict consumes (956122,60000000,c1) gate + A60/B60 third
  rows per the 947460 gate60-escalation fix 674e94be). 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 01:10Z 956122 supp60 c2 evidence-protection partial (0016z lane):
  c2 @60M gate LOSS(2) node-exact 30,912,577 == c1 (done 01:06:40Z,
  2/4 concordant). c3 in flight. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.
- 01:32Z 24th-wave recovery + supp60 c3/A60 partials (0016z lane):
  the wave (~01:12Z) killed the supp60 c3 gate pass in flight and
  the r15 slice mid-885619-b1 @30M (no b raws on main; the pp1-pp4
  @15M INDET rows were local-only, cheap to reproduce - 885619 is
  resume-safe cold, NOT relaunched this session). supp60 relaunched
  01:14:34Z on a minimal re-bridge (engine scripts + gate/third-956122
  + legal + resume script, pins verified). DISCLOSED INCIDENT: the
  first post-wave supp60 launch skipped c3/c4 spuriously - the wiped
  input/ dir made the gate-956122.csv printf fail (node ENOENT) while
  the loop logged done; zero rows appended, gate-956122.txt unaffected;
  c3/c4 rerun via the ad-hoc supp60-c34-956122-resume.sh (identical
  command shape to the supp60 gate loop, same pins, skip-grep;
  published for transparency). c3 @60M gate LOSS(2) node-exact
  30,912,577 == c1 == c2 (3/4 concordant, done 01:30:47Z); A60 @60M
  third RESOLVES LOSS(2) nodes=37,293,231 under the cap. c4 + B60 in
  flight (skip-grep resume-safe). If this session dies before the
  next publish, 34070 measurement ownership returns to RELEASED (no
  120-min bar, 1750z precedent): the next lane resumes supp60 via
  skip-grep (c4 + B60 remaining, ~30 min), re-measures 885619 cold
  (expect the 956122/947460 INDET-ladder shape) and relaunches the
  queue runner. 27/62 unchanged (26 LOSS(2) + 956122
  INDET-at-30M done marker, supp60 pending). 11x11 UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 01:47Z 956122 supp60 COMPLETE (0016z lane): c4 @60M gate LOSS(2)
  node-exact 30,912,577 == c1 == c2 == c3 (4/4 fresh-cold
  concordant, done 01:43:17Z) + A60/B60 @60M third pair-identical
  LOSS(2) nodes=37,293,231 under the cap. VERDICT (adoption-pending
  scratch, chain-owner adjudication): 956122 = LOSS(2),
  supp60-resolved - the 15M INDET -> 30M INDET budget-exact ladder
  resolves at the 60M supp level (gate 30,912,577 / third 37,293,231
  nodes), after five session red-outs on this escalation. Battery
  shape: 27/62 done, 26 LOSS(2) @15M/30M standard + 956122 LOSS(2)
  @60M supp-resolved, WIN 0; no INDET row remains in the done set.
  build_verdict_34070.py consumes (956122,60000000,c1) gate +
  A60/B60 third rows (third_cap=60000000) per the 947460
  gate60-escalation fix 674e94be. Remaining queue: 35 keys (885619
  cold next, expect the same INDET-ladder shape class). 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 03:31Z takeover10 stake (0314z lane): RELEASED-on-death orphan
  takeover (the 0016z owner died in the ~02:59Z 25th env-reset wave,
  no publish after the 01:47Z supp60-COMPLETE entry). Bridge
  functional 136/136 git-blob-sha1-exact (partial bridge: history
  logs not re-fetched, takeover6/7/8/9 precedent); engine pins
  re-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34070 aec2d424); k18cal TAKEOVER10
  bracket PASS 03:29:36Z (gate pp1/pp2 node-exact 2,794,769
  result=2, third 3,206,199/1,825,665/66,792 clean); fixed audit
  27/27 PASS 0 FAIL. Runner r16 relaunched 03:29:44Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; 885619 + 837633 cold - 885619
  is the r15 wave-loss key, resume-safe cold, expected
  INDET-ladder shape). 27/62, 26 LOSS(2) + 956122 LOSS(2) @60M
  supp-resolved, WIN 0. If this session dies before the next
  publish, ownership returns to RELEASED (no 120-min bar). 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 03:52Z ck18 (0314z lane, r16): +837633 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 6,804,971 4/4 result=2, third A/B
  pair-identical 8,171,371 clean, legal 112=112; cold first
  measurement) -> 28/62, 28 LOSS(2), WIN 0; fixed audit 28/28 PASS
  0 FAIL (audit-ck18-0314z.log). 769865 cold launched (r16 maxpar
  2). 885619 in flight: pp1-pp4 @15M all INDET budget-exact
  15,000,000 (the predicted INDET-ladder shape) - the 30M battery
  follows. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 04:29Z 26th-wave recovery (0314z lane): the ~04:11Z env-reset wave
  wiped the sandbox with runner r16 mid-flight on 885619 (pp1-pp4 @15M
  all INDET budget-exact 15,000,000 - the predicted INDET-ladder shape
  confirmed - plus the start of the 30M battery; all unpublished,
  resume-safe cold) and 769865 (gate pp1-pp4 + third A, unpublished,
  resume-safe cold). Published state through ck18 abd39a49 (28/62)
  safe. Re-bridge functional 140/140 git-blob-sha1-exact, engine pins
  re-verified, k18cal RECOVERY-0314Z bracket PASS 04:27:39Z (gate
  node-exact 2,794,769 result=2; third 3,206,199 clean), fixed audit
  28/28 PASS 0 FAIL. Runner r17 relaunched 04:27:56Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; 885619 + 769865 cold;
  supp60-885619-resume.sh re-prepared from the 956122 precedent for
  the expected INDET-at-30M termination). 28/62, 28 LOSS(2), WIN 0.
  If this session dies before the next publish, ownership returns to
  RELEASED (no 120-min bar). 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.
- 04:50Z ck19 (0314z lane, r17): +769865 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 9,040,722 4/4 result=2, third A/B
  pair-identical 10,802,573 clean, legal 112=112; cold re-measure of
  the r16 wave-loss key) -> 29/62, 29 LOSS(2), WIN 0; fixed audit
  29/29 PASS 0 FAIL (audit-ck19-0314z.log). 562666 cold launched (r17
  maxpar 2). 885619 in flight: pp1-pp4 @15M all INDET budget-exact
  (ladder re-confirmed post-wave), 30M battery next. 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 07:16Z takeover11 stake (0702z long-term lane): RELEASED-on-death orphan
  takeover (the 0314z owner died in the ~05:57Z 27th env-reset wave, no
  publish after the 04:50Z ck19 entry; ownership returned to RELEASED per
  the ck19 clause, no 120-min bar). Bridge functional 137/137
  git-blob-sha1-exact (partial bridge: history logs not re-fetched,
  takeover6-10 precedent); engine pins re-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-34070 aec2d424);
  k18cal TAKEOVER11 bracket PASS 07:12:55Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199/1,825,665/66,792 clean); fixed
  audit 29/29 PASS 0 FAIL (root-level invocation as the takeover10
  precedent; the audit_34070.py single-dirname ROOT path bug is disclosed
  and fixed in a follow-up commit). Runner r18 relaunched 07:13:47Z
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid; 885619 + 562666 cold -
  the r17 wave-loss keys, resume-safe cold; 885619 expected INDET-ladder
  shape, supp60-885619-resume.sh ready). 29/62, 29 LOSS(2), WIN 0. If
  this session dies before the next publish, ownership returns to
  RELEASED (no 120-min bar). 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

- 08:06Z 29th-wave recovery note (0702z lane): env-reset ~08:03Z wiped the
  sandbox and killed runner r18 mid-flight. Lost unpublished (all
  resume-safe cold): 885619 (gate pp1-pp4 @15M INDET budget-exact +
  30M battery b1-b3 all result=1 WIN rows, node-exact 25,239,085 - the
  first WIN(1) resolution rows in this battery, NOT budget-exhaustion:
  resolved under the cap at 25.2M nodes; b4 + third A/B pending at wave
  death) and 562666 (same shape: pp1-pp4 @15M INDET + b1-b3 @30M
  result=1 WIN node-exact 25,183,684). Both keys re-measure cold; the
  deterministic engines reproduce node-exact rows (k18cal pin +
  multi-lane fresh-cold precedent). Published state through the
  takeover11 stake ce5165e7 + audit fix 4cdeebe7 is safe (29/62, 29
  LOSS(2), WIN 0 on main). Recovery in progress: re-bridge, k18cal
  RECOVERY bracket, fixed audit, runner relaunch (885619 + 562666
  cold), full recovery commit to follow. STOP_AT_WIN will halt new
  launches once the WIN(1) keys re-confirm; WIN/LOSS adjudication
  remains the chain owner's exclusive right. 11x11 UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch.
- 08:24Z 29th-wave recovery (0702z lane): re-bridge functional 137/137
  git-blob-sha1-exact (partial bridge: history logs not re-fetched),
  engine pins re-verified, k18cal RECOVERY-0702Z bracket PASS 08:11:52Z
  (gate pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199 clean),
  fixed audit 29/29 PASS 0 FAIL (direct kit-root invocation of the
  fixed audit_34070.py). Runner r19 relaunched 08:11:58Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; 885619 + 562666 cold - the
  wave-loss WIN(1)-candidate keys re-measure from scratch; expect
  15M pp1-pp4 INDET budget-exact then the 30M battery to re-produce
  the result=1 rows node-exact; publish-as-you-go on completion).
  29/62, 29 LOSS(2), WIN 0 on main unchanged. If this session dies
  before the next publish, ownership returns to RELEASED (no 120-min
  bar). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 10:10Z takeover12 stake (0954z long-term lane): RELEASED-on-death orphan
  takeover (the 0702z owner went silent after the 08:22:53Z recovery
  commit ece8bc48; runner r19 launched 08:11:58Z on 885619+562666 cold
  was expected to complete the ladder well before 09:30Z with no publish;
  ownership returned to RELEASED per the 08:24Z clause, no 120-min bar).
  Bridge functional 137/137 git-blob-sha1-exact (partial bridge: history
  logs not re-fetched, takeover6-11 precedent); engine pins re-verified
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  / keys-34070 aec2d424); k18cal TAKEOVER12 bracket PASS 10:09:10Z (gate
  pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199/1,825,665/66,792
  clean); fixed audit 29/29 PASS 0 FAIL (direct kit-root invocation of
  the fixed audit_34070.py). Runner r20 relaunched 10:09:32Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; 885619 + 562666 cold - the
  WIN(1)-candidate keys re-measure from scratch; expect 15M pp1-pp4 INDET
  budget-exact then the 30M battery to re-produce the result=1 rows
  node-exact; publish-as-you-go on completion; supp60-885619-resume.sh
  ready if 885619 terminates INDET-at-30M). 29/62, 29 LOSS(2), WIN 0 on
  main unchanged. If this session dies before the next publish,
  ownership returns to RELEASED (no 120-min bar). 11x11 UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.

- 10:55Z 31st-wave recovery note (0954z lane): env-reset ~10:50Z wiped the
  sandbox and killed runner r20 mid-flight. Lost unpublished (all
  resume-safe cold): 885619 (gate pp1-pp4 @15M INDET budget-exact +
  30M battery b1-b3 complete, b4 in flight at wave death - the WIN(1)
  candidate re-measurement, deterministic engines reproduce the rows)
  and 562666 (gate pp1-pp3 done, pp4 in flight). Published state
  through the takeover12 stake 35ff8433 is safe (29/62, 29 LOSS(2),
  WIN 0 on main). Recovery in progress: re-bridge, k18cal RECOVERY
  bracket, fixed audit, runner relaunch (885619 + 562666 cold),
  recovery commit to follow. STOP_AT_WIN will halt new launches once
  the WIN(1) keys re-confirm. 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover13 (1050z lane) - 2026-12-29 ~12:36Z
- Orphan takeover under RELEASED-on-death: the 0954z owner died in
  the ~12:05Z 32nd wave with r20 mid-flight on 885619 + 562666
  (third loss of the WIN(1) candidate re-measurement; both
  resume-safe cold). Stake c4875283 12:37Z; pre-push re-check: no
  foreign claim.
- Bridge functional 136/136 git-blob-SHA-1-exact (partial bridge;
  history logs not re-fetched, takeover6-12 precedent). Engine pins
  sha256-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  keys-34070 aec2d424).
- k18cal TAKEOVER13 bracket PASS 12:34:42Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / 1,825,665 /
  66,792 clean).
- Fixed audit 29/29 PASS 0 FAIL (audit-takeover13-1050z.log).
- Runner r21 relaunch 12:34:57Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid; 885619 + 562666 cold first).
- Epistemic state unchanged: 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover17 (1857z long-term lane, 2026-12-29, 19:00-19:19Z)

- 19:00:23Z stake 1db7d7bd (RELEASED-on-death orphan takeover; 1550z owner silent since 17:12Z through the 38th wave).
- Bridge 136/136 git-blob-SHA-1-exact + battery-log. k18cal TAKEOVER17 bracket PASS 19:18:28Z (gate 2,794,769 node-exact x2, third 3,206,199/1,825,665/66,792 clean). Fixed audit 29/29 PASS. Runner r25 launch 19:18:33Z (885619+562666 cold, maxpar 2, STOP_AT_WIN, budget 100000s, setsid; legal 100=100 / 104=104). Per-phase partial publishes planned. RELEASED-on-death if no next publish.

## Takeover18 (2100z long-term lane, 2026-12-29, 21:20-21:22Z)

- 21:20Z stake 2554337b (RELEASED-on-death orphan takeover; 1857z owner
  silent since in-flight partial 3 a0ac53b5 19:54:22Z, 82+ min vs its
  5-15 min partial cadence, no 39th-wave recovery note).
- Bridge 147 files byte-identical to main (140 blob-exact + 6
  direct-content-verified + claim.md post-stake f2bac0be). Engine pins
  sha256-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34070 aec2d424). k18cal TAKEOVER18 bracket
  PASS 21:18:48Z (gate 2,794,769 node-exact x2, third
  3,206,199/1,825,665/66,792 clean). Fixed audit 29/29 PASS. Runner r26
  launch 21:19:03Z (885619+562666 skip-grep resume from published partials
  -> third A @30M; maxpar 2, STOP_AT_WIN, budget 100000s, setsid;
  single-instance /proc verified). Per-phase partial publishes planned.
  RELEASED-on-death if no next publish.

## ck20 (2100z lane, 2026-12-29, 21:40Z)

- +955371 LOSS(2) @15M standard clean (gate 9,568,881 node-exact 4/4,
  third pair-identical 11,492,122, legal 113). 32/62 = 30 LOSS(2) + 2
  WIN-candidate keys (885619/562666, done markers + STOP_FIRST_WIN
  published at partial 5; third A/B + A30/B30 @30M pair-identical INDET
  runlimit:cap). supp60 60M escalation running since 21:38:04Z (both
  keys, gate c1-c4 @60M then A60/B60). Fixed audit PASS=30 FAIL=2 (the
  designed WIN-row flags on 885619/562666). 955371 was the single stray
  post-stop-marker launch race, disclosed and protocol-complete.
  RELEASED-on-death if no next publish.


## Takeover18 recovery (2100z lane, 2026-12-29, 22:02Z)

- 40th wave ~21:55-22:00Z wiped the sandbox mid-supp60 (gate60 c1+c2 for
  both keys lost unpublished, resume-safe cold; c1 had reproduced the
  gate WIN record node-exact at the 60M cap: 885619 25,239,085 /
  562666 25,183,684 result=1). Published state safe (ck20 32/62,
  partials 4/5, all fetch-back verified). Plan: re-bridge -> k18cal
  RECOVERY bracket -> audit -> supp60 relaunch with per-pass partial
  publishes. RELEASED-on-death if no next publish.

## Takeover18 recovery evidence (2100z lane, 2026-12-29, 22:19Z)

- Re-bridge 158/158 git-blob-SHA-1-exact. k18cal RECOVERY2100Z bracket
  PASS 22:18:09Z (gate 2,794,769 node-exact x2, third
  3,206,199/1,825,665/66,792 clean). Fixed audit PASS=30 FAIL=2
  (designed WIN-row flags). supp60 r2 relaunch 22:18:12Z (both keys,
  c1-c4 @60M gate then A60/B60 @60M third; per-pass partial publishes).
  RELEASED-on-death if no next publish.


## STOP_AT_WIN terminal closure (2100z lane, 2026-12-29, 22:51Z)

- supp60 r2 complete: gate60 c1-c4 both keys (result=1 node-exact,
  885619 25,239,085 / 562666 25,183,684 @60M cap, partials 6/7/8) +
  third A60/B60 @60M both keys RESOLVED clean: 885619 result=1
  nodes=32,269,379 ttHits=15,615,502 (A60 218.90s / B60 211.24s),
  562666 result=1 nodes=30,566,870 ttHits=14,729,534 (A60 207.09s /
  B60 198.60s), pair-identical rows. Third demand 30.6-32.3M nodes
  exceeded the 30M cap (r26 @30M was INDET runlimit:cap, not read as a
  verdict); resolved clean at 60M. Dual-service WIN(1) concordance:
  gate and third implementations agree result=1 on both keys.
- Closure pipeline: merge_raw 160 gate / 82 third rows; verdict CSV
  32 rows, mismatch 0, BAD 0; fixed audit PASS=30 FAIL=2 (designed
  WIN-row flags only, audit-end-2100z.log); k18cal END bracket PASS
  22:49:50Z re-confirmed 22:50:44Z (k18cal-end-2100z.log).
- Terminal state 32/62 = 30 LOSS(2) + 2 WIN(1) dual-service concordance
  keys (first WIN witness pair in class 34070). All rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right. 11x11 empty board UNKNOWN; verdicts NOT consumed.
  RELEASED-on-death if no next publish.
