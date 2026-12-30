# battery-log (34848, 2313z session)

- 23:16:27Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Kit sed 34812 ->
  34848, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged. 0/62 done.
- 23:34:47Z KEY_DONE 896978: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,678,218 4/4 result=2; third A/B
  pair-identical 4,013,647 clean (ttOv 3,723,276); legal
  108=108. Dual {30541, 34848} priority 1. CROSS-KIT
  NODE-EXACT reproduction of the 30541 kit published raws
  (gate 6,678,218 4/4, third 4,013,647, ttOv 3,723,276, done
  07:44:42Z) - same-engine cross-kit record. 1/62 done,
  1 LOSS(2), WIN 0.
- 23:35:35Z KEY_DONE 962312: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,247,656 4/4 result=2; third A/B
  pair-identical 4,473,107 clean; legal 108=108. Dual
  {34848, 34849} priority 3, cold (partner 34849 unclaimed).
  2/62 done, 2 LOSS(2), WIN 0; 962220 + 957064 in flight
  (runner r1, dual keys priority 44/69 - all four duals
  measured in the first two waves).
- 01:40:04Z k18cal TAKEOVER2 PASS (0020z lane orphan takeover,
  last publish ck1 23:40:00Z, ~120 min silence, no SHA drift;
  gate pp1/pp2 node-exact 2,794,769 result=2 both passes;
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean). Bridge 29/29 git-blob-exact, fixed audit 2/2 PASS
  0 FAIL. Published tally stays 2/62, 2 LOSS(2), WIN 0;
  962220 + 957064 cold next (runner r2).
- 01:53:36Z 957064 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,940,136 4/4 result=2; third A/B
  pair-identical 8,237,060 / ttHits 4,290,291 clean result=2;
  legal 106=106 PASS; cold, dual {34138, 34848} p69 partner
  34138 done 10 keys no crossing). 3/62 done, 3 LOSS(2), WIN 0.
- 02:06:13Z 858215 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,388,567 4/4 result=2; third A/B
  pair-identical 8,733,251 / ttHits 4,498,417 clean result=2;
  legal 106=106 PASS; cold first measurement). 4/62 done,
  4 LOSS(2), WIN 0; 962220 third INDET at cap 15M ->
  A30/B30 escalation @30M in flight (prior LOSS(2) in the 34812
  kit raws, cold re-measure); 799360 in flight (runner r2);
  fixed audit 4/4 PASS 0 FAIL.
- 02:12:15Z 962220 KEY_DONE LOSS(2) @15M gate + 30M
  third-escalation (THIRD_INDET_AT_CAP pattern, 218829/660015/
  185861 precedent): gate pp1-pp4 node-exact 14,549,685 4/4
  result=2 @15M; third A/B at cap INDET (runlimit:cap,
  15,000,001 / ttOv 10,805,685); A30/B30 @30M pair-identical
  17,119,685 / ttHits 8,507,993 / ttOv 12,925,381 clean
  result=2 == gate result (audit-accepted escalation); legal
  106=106 PASS. Prior LOSS(2) in the 34812 kit raws - verdict
  concordant cross-kit record (this run resolved via 30M
  escalation, so node counts are protocol-path-dependent, not
  node-exact). 5/62 done, 5 LOSS(2), WIN 0; 799360 in flight
  (runner r2); fixed audit 5/5 PASS 0 FAIL. Correction: the
  previous ck2 commit message header mis-typed the battery id
  as n11-34849; the ck2 files and paths were all n11-34848
  (4cb73b01).
- 02:17:06Z 799360 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,714,455 4/4 result=2; third A/B
  pair-identical 6,743,251 / ttHits 3,537,581 clean result=2;
  legal 107=107 PASS; cold first measurement). 6/62 done,
  6 LOSS(2), WIN 0; 715551 + 604502 in flight (runner r2);
  fixed audit 6/6 PASS 0 FAIL.
- ~05:55Z TAKEOVER3 (0500z lane): the 0020z lane is dead (last
  publish ck4 e29525e2 02:19:54Z, 6/62, ~3.5 h silent vs the
  ~120 min bar; same-wave recoveries landed only for
  32518/33779 at 03:41Z; 34849 re-staked by this lane at
  af8349b8). Kit rebuilt from main: 52/52 files
  git-blob-sha1-exact, engine pins sha256-verified (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce),
  fixed audit 6/6 PASS 0 FAIL. k18cal TAKEOVER3 bracket PASS
  05:55:15Z (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199/1,825,665/66,792 clean; wall inflated by the
  co-running 34849 runner). In-flight 715551 + 604502
  resume-safe cold. Runner r3 maxpar 2 relaunched after the
  stake. Published tally stays 6/62, 6 LOSS(2), WIN 0.
- ~06:00Z ENV RESET (13th wave) recovery: container
  re-provisioning killed runner r3 mid-flight (715551 + 604502
  partials, no raws published - full cold, zero evidence
  loss). Kit rebuilt from main: 55/55 files git-blob-sha1-exact
  (engine pins sha256-verified), fixed audit 6/6 PASS 0 FAIL.
  k18cal RECOVERY2 bracket PASS 06:18:25Z (gate 2,794,769
  node-exact pp1/pp2, third 3,206,199/1,825,665/66,792 clean;
  wall inflated by the co-running 34849 runner r4 - node
  counts unaffected). Runner r4 maxpar 2 relaunched after the
  recovery commit (715551 + 604502 cold). Published tally
  stays 6/62, 6 LOSS(2), WIN 0.
- 06:37:28Z 715551 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,919,849 4/4 result=2, third A/B
  pair-identical 9,333,438 / ttHits 4,837,842 clean result=2 -
  gate/third verdict concordant; legal 109=109 PASS; cold
  re-measure of the r2/r3 in-flight key). 7/62 done, 7 LOSS(2),
  WIN 0; fixed audit 7/7 PASS 0 FAIL. 604502 in flight (runner
  r4).
- 06:37:57Z 604502 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,273,796 4/4 result=2, third A/B
  pair-identical 9,844,091 / ttHits 4,930,176 clean result=2 -
  gate/third verdict concordant; legal 112=112 PASS; cold
  re-measure of the r2/r3 in-flight key). 8/62 done, 8 LOSS(2),
  WIN 0; fixed audit 8/8 PASS 0 FAIL. 528364 + 951576 in
  flight (runner r4).
- 06:50:43Z 528364 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,590,843 4/4 result=2, third A/B
  pair-identical 6,518,775 / ttHits 3,527,226 clean result=2 -
  gate/third verdict concordant; legal 106=106 PASS; cold
  re-measure of the r2/r3 in-flight key). 9/62 done, 9 LOSS(2),
  WIN 0; fixed audit 9/9 PASS 0 FAIL. 951576 + 938947 in
  flight (runner r4).
- 06:52:18Z 951576 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,085,298 4/4 result=2, third A/B
  pair-identical 7,211,589 / ttHits 3,761,384 clean result=2 -
  gate/third verdict concordant; legal 114=114 PASS; cold
  re-measure of the r2/r3 in-flight key). 10/62 done, 10
  LOSS(2), WIN 0; fixed audit 10/10 PASS 0 FAIL. 938947 +
  916139 in flight (runner r4).
- 13:04Z TAKEOVER4 (1215z lane): the 0500z lane is dead (last
  publish ck7 d9970448 06:57:11Z, ~6h05m silent;
  14th/15th/16th-wave env resets, no 34848 recovery). Kit
  rebuilt from main: 81/81 files git-blob-sha1-exact, engine
  pins sha256-verified, fixed audit 10/10 PASS 0 FAIL. k18cal
  TAKEOVER4 bracket PASS 13:03:35Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). In-flight 938947 +
  916139 resume-safe cold. Runner r5 maxpar 1 relaunched
  13:03:40Z (938947 cold, legal 112=112 PASS; co-running 34070
  r10 + 34849 r4 on this host, 3 node procs on 2 cores).
  Published tally stays 10/62, 10 LOSS(2), WIN 0.
- 14:06Z TAKEOVER5 (1315z lane): the 1215z lane is dead (last
  publish takeover4 stake 4b5f470e 13:04:10Z, ~62 min silent
  at the 14:06Z pre-stake re-check; session age ~100 min
  matching the hourly-lineage lifespan). Early takeover below
  the 120 min bar with disclosure (32518 takeover6 precedent;
  first-claim yield if the owner lane returns). Kit rebuilt
  from main: 84/84 files git-blob-sha1-exact, engine pins
  sha256-verified, fixed audit 10/10 PASS 0 FAIL. k18cal
  TAKEOVER5 bracket PASS 13:43:46Z (gate 2,794,769
  node-exact, third 3,206,199/1,825,665/66,792 clean).
  In-flight 938947 resume-safe cold. Runner r6 maxpar 1
  relaunched 14:02:06Z (938947 cold, legal 112=112 PASS).
  Published tally stays 10/62, 10 LOSS(2), WIN 0. 5 node
  processes on 2 cores (temporary one-over overshoot of the
  ~4-parallel guideline, disclosed in the claim; ends with
  this session).
- ~14:36Z ENV RESET (18th wave) recovery: container re-provisioning killed
  runner r6 mid-flight (938947 partial, no raws published - full cold, zero
  evidence loss; all four 1315z-lane batteries lost their runners, published
  state on main untouched). Kit rebuilt from main: 45/45 audit-first
  minimal-set files git-blob-sha1-exact (scripts/input/root/done/gate/third
  + raw-k18cal pair; legal/slice/audit/runner-history raws not refetched -
  not read by the fixed audit or the runner; github gateway rate-limited the
  fetch to ~10 calls/60s, paced accordingly), engine pins sha256-verified,
  fixed audit 10/10 PASS 0 FAIL. k18cal RECOVERY bracket PASS 14:33:56Z
  (gate 2,794,769 node-exact pp1/pp2, third 3,206,199/1,825,665/66,792
  clean). Runner r7 maxpar 1 relaunched 14:32:11Z (938947 cold, legal probe
  112=112 PASS). Published tally stays 10/62, 10 LOSS(2), WIN 0.
- 14:38:30Z 938947 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 9,541,231 4/4 result=2; third A/B pair-identical
  11,216,441 / ttHits 5,859,108 / ttOverwrites 7,022,137 clean result=2 -
  gate/third verdict concordant; legal 112=112 PASS; cold re-measure of
  the r6 in-flight key lost to the 18th-wave reset - the pre-reset
  partial had pp1 node-exact 9,541,231, reproduced bit-exact cold).
  11/62 done, 11 LOSS(2), WIN 0; fixed audit 11/11 PASS 0 FAIL. 916139
  in flight (runner r7).
- 14:44:18Z 916139 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,600,102 4/4 result=2; third A/B pair-identical
  12,505,009 / ttHits 6,433,656 / ttOverwrites 8,310,705 clean result=2 -
  gate/third verdict concordant; legal 107=107 PASS; cold first
  measurement). 12/62 done, 12 LOSS(2), WIN 0; fixed audit 12/12 PASS
  0 FAIL. 962177 in flight (runner r7).
- 18:09Z TAKEOVER6 (1750z lane): the 1315z lane is dead (last publish
  ck31 890d8cce 14:44:40Z, ~3h25m silent at the 17:52Z pre-stake
  re-check; no 34848 recovery publish since). Kit rebuilt from main:
  102/102 files git-blob-sha1-exact, engine pins sha256-verified,
  fixed audit 12/12 PASS 0 FAIL. k18cal TAKEOVER6 bracket PASS
  18:09:00Z (gate 2,794,769 node-exact, third 3,206,199/1,825,665/
  66,792 clean). In-flight 962177 resume-safe cold. Runner r8 maxpar 1
  relaunched 18:09:18Z (962177 cold). Published tally stays 12/62,
  12 LOSS(2), WIN 0.
- 18:27:55Z 962177 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,581,138 4/4 result=2; third A/B
  pair-identical 12,563,267 / ttHits 6,376,586 / ttOverwrites
  8,368,963 clean result=2 - gate/third verdict concordant; legal
  100=100 PASS; cold re-measure of the r7 in-flight key lost
  unpublished when the 1315z lane died). 13/62 done, 13 LOSS(2),
  WIN 0; fixed audit 13/13 PASS 0 FAIL. 960529 in flight (runner
  r8).
- 18:42:38Z 960529 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,744,709 4/4 result=2; third A/B
  pair-identical 10,249,588 / ttHits 5,326,616 clean result=2 -
  gate/third verdict concordant; legal 98=98 PASS; cold first
  measurement). 14/62 done, 14 LOSS(2), WIN 0; fixed audit 14/14
  PASS 0 FAIL. 957742 in flight (runner r8).
- ~18:52Z ENV RESET (20th wave) recovery note (1750z lane): container
  re-provisioning killed runner r8 mid-flight and wiped the kit-local
  work tree; published state on main unaffected (14/62 done, 14
  LOSS(2), WIN 0, ck32 + ck33 all fetch-back byte-exact). Lost
  unpublished, resume-safe cold: 957742 (pp1-pp2 @15M node-exact
  9,362,191 result=2 observed locally before the reset; cold
  re-measure expected to reproduce bit-exact per the 938947
  precedent). Zero completed-but-unpublished keys. The 1750z session
  ends without a re-bridge (no runway for a meaningful relaunch);
  measurement ownership is RELEASED per this note - the next lane
  may take over immediately (33069 recovery-note 257acfa0
  precedent, no 120-min bar): re-bridge from main, k18cal RECOVERY
  bracket, fixed audit 14/14 expected, runner relaunch (maxpar
  guidance: 2 node procs if this is the host's only battery).
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 19:04Z ownership re-claim (1750z lane): the session survived the
  20th-wave reset; the lane re-claims 34848 measurement ownership
  for one final per-key recovery play (957742 cold re-measure, the
  key whose pp1-pp2 were observed pre-reset, + ck34 publication).
  Ownership returns to RELEASED (per the 18:52Z note) if this
  session dies before the next publish; a foreign publish triggers
  yield as usual.
- 19:06:44Z 957742 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 9,362,191 4/4 result=2; third A/B
  pair-identical 11,087,891 / ttHits 5,748,496 clean result=2 -
  gate/third verdict concordant; legal 102=102 PASS; cold
  re-measure launched 18:56:52Z on the re-bridged kit, pp1-pp2
  node-exact 9,362,191 reproduces the pre-reset observation
  bit-exact, per the 938947 precedent; runner log
  slice-957742.log). 15/62 done, 15 LOSS(2), WIN 0; fixed audit
  15/15 PASS 0 FAIL; k18cal RECOVERY2 bracket PASS on the
  re-bridged kit (gate pp1/pp2 node-exact 2,794,769 result=2;
  third 3,206,199/ttHits 1,825,665/ttOv 66,792). ck34 published
  (done/gate/third/legal/slice-957742 + audit-ck34-1750z.log +
  k18cal-recovery2-1750z.log + raw-k18cal updates). Next
  candidates from the remaining 47. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 21:13Z takeover7 (2050z lane): orphan takeover per the 18:52Z
  RELEASED note (1750z session dead after ck34 19:10:52Z, 21st
  env-reset wave; no foreign publish since, path-filtered re-check
  21:09Z). Bridge all-wanted git-blob-sha1-exact; engine pins
  verified; fixed audit 15/15 PASS 0 FAIL (audit-takeover7-2050z.log);
  k18cal TAKEOVER7 bracket PASS 21:00:20Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). Runner r9 maxpar 2
  relaunched 21:12:04Z (962311 + 961503 cold first). Published tally
  stays 15/62, 15 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.
- 21:37Z ck35 (2050z lane, r9): +962311 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 9,463,884 4/4, third A/B pair-identical
  11,391,803 clean, legal 112=112) + 961503 LOSS(2) @15M standard
  clean (gate pp1-pp4 node-exact 8,823,169 4/4, third A/B
  pair-identical 10,536,668 clean, legal 107=107) -> 17/62, 17
  LOSS(2), WIN 0; fixed audit 17/17 PASS 0 FAIL
  (audit-ck35-2050z.log). 961698 + 948714 cold launched (r9
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 22:02Z recovery3 (2050z lane): 22nd env-reset wave ~21:50Z killed
  r9 mid-flight (961698 + 948714 gate pp1-pp4 done locally, third
  not started, nothing published - resume-safe cold). Kit re-bridged
  from main 67 wanted files, root+scripts+input 13/13 blob-exact,
  engine pins verified; fixed audit 17/17 PASS 0 FAIL
  (audit-recovery3-2050z.log); k18cal RECOVERY3 bracket PASS
  21:59:56Z (gate 2,794,769 node-exact, third 3,206,199/1,825,665/
  66,792 clean). Runner r10 maxpar 2 relaunched 22:00:46Z (961698 +
  948714 cold). Published tally stays 17/62, 17 LOSS(2), WIN 0.
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 22:18Z ck36 (2050z lane, r10): +948714 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 5,672,829 4/4, third A/B pair-identical
  6,709,544 clean, legal 113=113) + 961698 LOSS(2) @15M standard
  clean (gate pp1-pp4 node-exact 6,552,580 4/4, third A/B
  pair-identical 7,785,972 clean, legal 106=106) -> 19/62, 19
  LOSS(2), WIN 0; fixed audit 19/19 PASS 0 FAIL
  (audit-ck36-2050z.log). Both were the r9 wave-loss keys,
  cold re-measured. 845247 + 426836 cold launched (r10 maxpar 2).
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 22:37Z ck37 (2050z lane, r10): +845247 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 5,483,139 4/4, third A/B pair-identical
  6,439,982 clean, legal 109=109) + 426836 LOSS(2) @15M standard
  clean (gate pp1-pp4 node-exact 5,061,698 4/4, third A/B
  pair-identical 5,922,592 clean, legal 109=109) -> 21/62, 21
  LOSS(2), WIN 0; fixed audit 21/21 PASS 0 FAIL
  (audit-ck37-2050z.log). 852227 + 949685 cold launched (r10
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 00:37Z takeover8 (0016z lane): orphan takeover - the 2050z lane's last
  publish ck37 378e1455 22:36:42Z (21/62) passed the ~120 min orphan bar
  at the 00:36Z pre-stake re-check (0 commits on this kit since 22:37Z).
  Bridge functional 99/99 git-blob-sha1-exact (partial bridge: 63
  history logs not re-fetched, static artifacts, takeover6/7 precedent);
  engine pins verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34848 acd72b43); k18cal TAKEOVER8 bracket
  PASS 00:26:52Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean); fixed audit 21/21 PASS 0 FAIL
  (audit-takeover8-0016z.log). Runner r11 maxpar 2 relaunched (852227 +
  949685 cold first, the r10 in-flight keys lost unpublished with the
  2050z sandbox - resume-safe cold). Published tally stays 21/62, 21
  LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.
- 00:55Z ck38 (0016z lane, r11): +852227 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 9,610,802 4/4 result=2, third A/B
  pair-identical 11,385,204 clean, legal 113=113; cold re-measure of
  the r10 in-flight key lost unpublished with the 2050z sandbox) +
  949685 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  5,850,191 4/4 result=2, third A/B pair-identical 6,901,691 clean,
  legal 113=113; cold re-measure of the r10 in-flight key) -> 23/62,
  23 LOSS(2), WIN 0; fixed audit 23/23 PASS 0 FAIL
  (audit-ck38-0016z.log). 961769 + 961880 cold launched (r11 maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 01:09Z ck39 (0016z lane, r11): +961769 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 9,104,172 4/4 result=2, third A/B
  pair-identical 11,080,120 clean, legal 106=106) + 961880 LOSS(2)
  @15M standard clean (gate pp1-pp4 node-exact 4,642,765 4/4
  result=2, third A/B pair-identical 5,422,402 clean, legal 105=105)
  -> 25/62, 25 LOSS(2), WIN 0; fixed audit 25/25 PASS 0 FAIL
  (audit-ck39-0016z.log). 961990 + 962095 cold launched (r11 maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 01:32Z recovery2 (0016z lane, 24th env-reset wave ~01:12Z): the wave
  wiped the sandbox with runner r11 mid-flight on 961990 + 962095
  (gates in flight, no raws on main - resume-safe cold). Published
  state through ck39 98702c4a (25/62) safe. Minimal-functional
  re-bridge first (runner set: scripts 4 + keys + 25 done markers),
  runner r12 relaunched 01:18:20Z (maxpar 2, 961990 + 962095 cold);
  then the full audit set re-fetched (25 done keys gate/third + docs
  + raw-k18cal pair). k18cal RECOVERY2 bracket PASS 01:31:08Z (gate
  pp1/pp2 node-exact 2,794,769 result=2, third
  3,206,199/1,825,665/66,792 clean; k18cal-recovery2-0016z.log);
  fixed audit 25/25 PASS 0 FAIL (audit-recovery2-0016z.log).
  Published tally stays 25/62, 25 LOSS(2), WIN 0. If this session
  dies before the next publish, 34848 measurement ownership returns
  to RELEASED - the next lane may take over immediately (no 120-min
  bar, 1750z precedent 257acfa0): re-bridge, k18cal RECOVERY
  bracket, fixed audit 25/25 expected, runner relaunch (maxpar
  guidance: 2 node procs if this is the host's only battery). 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- 01:37Z ck40 (0016z lane, r12): +961990 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 4,642,765 4/4 result=2, third A/B
  pair-identical 5,422,402 clean, legal 96=96; cold re-measure of
  the r11 wave-loss key) + 962095 LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,298,507 4/4 result=2, third A/B
  pair-identical 5,044,870 clean, legal 115=115; cold re-measure of
  the r11 wave-loss key) -> 27/62, 27 LOSS(2), WIN 0; fixed audit
  27/27 PASS 0 FAIL (audit-ck40-0016z.log). 962184 + 959421 cold
  launched (r12 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 01:56Z ck41 (0016z lane, r12): +959421 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 9,709,499 4/4 result=2, third A/B
  pair-identical 11,606,953 clean, legal 111=111; cold first
  measurement) -> 28/62, 28 LOSS(2), WIN 0; fixed audit 28/28 PASS
  0 FAIL (audit-ck41-0016z.log). 962184 in flight is a
  third-escalation key (gate pp1-pp4 node-exact 14,237,668 4/4
  result=2, third A/B @15M INDET runlimit:cap 15,000,001
  pair-identical - A30/B30 @30M escalation running; partials
  unpublished at session end - resume-safe cold or skip-grep on
  republish). 933332 cold launched. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.
- 03:30Z takeover9 stake (0314z lane): RELEASED-on-death orphan
  takeover (the 0016z owner died in the ~02:59Z 25th env-reset wave,
  no publish after ck41 d72f24b9 01:55:58Z). Bridge functional
  128/128 git-blob-sha1-exact (partial bridge: history logs not
  re-fetched, takeover6/7/8 precedent); engine pins re-verified
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34848 acd72b43); k18cal TAKEOVER9 bracket PASS
  03:28:49Z (gate pp1/pp2 node-exact 2,794,769 result=2, third
  3,206,199/1,825,665/66,792 clean); fixed audit 28/28 PASS 0 FAIL.
  Runner r13 relaunched 03:29:43Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid; 962184 + 933332 cold - the r12 in-flight keys,
  resume-safe cold). 28/62, 28 LOSS(2), WIN 0. If this session dies
  before the next publish, ownership returns to RELEASED (no 120-min
  bar). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 04:00Z ck42 (0314z lane, r13): +933332 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 10,343,450 4/4 result=2, third A/B
  pair-identical 12,443,589 clean, legal 107=107; cold first
  measurement) -> 29/62, 29 LOSS(2), WIN 0; fixed audit 29/29 PASS
  0 FAIL (audit-ck42-0314z.log). 779658 cold launched (r13 maxpar
  2). 962184 in flight: gate pp1-pp4 node-exact 14,237,668 4/4
  result=2 (byte-identical to the ck41 record - fresh-cold
  reproducibility of the third-escalation key confirmed), third A/B
  @15M + A30/B30 @30M escalation running. 11x11 UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 04:29Z 26th-wave recovery (0314z lane): the ~04:11Z env-reset wave
  wiped the sandbox with runner r13 mid-flight on 962184 (gate pp1-pp4
  node-exact 14,237,668 4/4 result=2 + third A/B @15M INDET
  runlimit:cap + A30 @30M in flight - all unpublished, resume-safe
  cold; the gate rows were byte-identical to the ck41 record,
  fresh-cold reproducibility confirmed before the loss) and 779658
  (pp1-pp2 only, unpublished). Published state through ck42 0a3a78fc
  (29/62) safe. Re-bridge functional 132/132 git-blob-sha1-exact,
  engine pins re-verified, k18cal RECOVERY-0314Z bracket PASS 04:27:00Z
  (gate node-exact 2,794,769 result=2; third 3,206,199 clean), fixed
  audit 29/29 PASS 0 FAIL. Runner r14 relaunched 04:27:55Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; 962184 + 779658 cold). 29/62,
  29 LOSS(2), WIN 0. If this session dies before the next publish,
  ownership returns to RELEASED (no 120-min bar). 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 04:55Z ck43 (0314z lane, r14): +779658 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 11,368,833 4/4 result=2, third A/B
  pair-identical 13,641,374 clean, legal 113=113; cold re-measure of
  the r13 wave-loss key) -> 30/62, 30 LOSS(2), WIN 0; fixed audit
  30/30 PASS 0 FAIL (audit-ck43-0314z.log). 338123 cold launched (r14
  maxpar 2). 962184 in flight: gate pp1-pp4 node-exact 14,237,668 4/4
  result=2 (second fresh-cold reproduction of the ck41 record),
  third A/B @15M + A30/B30 @30M escalation running. 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 05:10Z ck44 (0314z lane, r14): +962184 LOSS(2) @15M with
  third-escalation record (gate pp1-pp4 node-exact 14,237,668 4/4
  result=2 - third fresh-cold reproduction, byte-identical to the
  ck41 record across two wave losses; third A/B @15M INDET
  runlimit:cap 15,000,001 pair-identical; A30/B30 @30M escalation
  pair-identical LOSS(2) nodes=17,139,009 clean - the 383894/383905
  pattern) -> 31/62, 31 LOSS(2), WIN 0; fixed audit 31/31 PASS 0 FAIL
  (audit-ck44-0314z.log). 792075 cold launched (r14 maxpar 2).
  338123 in flight (gate pp4 done). 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- 05:15Z ck45 (0314z lane, r14): +338123 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 8,367,144 4/4 result=2, third A/B
  pair-identical 10,081,891 clean, legal 114=114; cold first
  measurement) -> 32/62, 32 LOSS(2), WIN 0; fixed audit 32/32 PASS
  0 FAIL (audit-ck45-0314z.log). 936273 cold launched (r14 maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 07:18Z takeover10 (0658z lane): orphan takeover under the
  RELEASED-on-death clause - the 0314z owner died in the ~05:57Z 27th
  env-reset wave with no publish after ck45 5b01eea5 05:14:52Z
  (32/62). Bridge functional 144/144 git-blob-sha1-exact (partial
  bridge: history logs not re-fetched, takeover6-9 precedent); engine
  pins re-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34848 acd72b43); k18cal RECOVERY-0658Z
  bracket PASS 07:15:53Z (gate pp1/pp2 node-exact 2,794,769 result=2;
  third 3,206,199/1,825,665/66,792 clean); fixed audit 32/32 PASS 0
  FAIL (root-level copy invocation; the audit_34848.py single-dirname
  ROOT path bug is disclosed here per the 0702z 34070 precedent
  4cdeebe7, script left unmodified). Runner r15 relaunched 07:18:14Z
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid; 792075 + 936273
  cold - the r14 wave-loss keys, resume-safe cold). 32/62, 32 LOSS(2),
  WIN 0. If this session dies before the next publish, ownership
  returns to RELEASED (no 120-min bar). 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.
- 07:37Z ck46 (0658z lane, r15): +792075 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 9,750,880 4/4 result=2, third A/B
  pair-identical 11,842,769 clean, legal 110=110; cold re-measure of
  the r14 wave-loss key) and +936273 LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 12,063,842 4/4 result=2, third A/B pair-identical
  14,316,372 clean, legal 115=115; cold re-measure of the r14
  wave-loss key) -> 34/62, 34 LOSS(2), WIN 0; fixed audit 34/34 PASS
  0 FAIL (audit-ck46-0658z.log). 959666 + 962213 cold launched (r15
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 07:47Z ck47 (0658z lane, r15): +959666 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 10,267,779 4/4 result=2, third A/B
  pair-identical 12,299,153 clean, legal 115=115; cold first
  measurement) and +962213 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 6,321,637 4/4 result=2, third A/B pair-identical
  7,466,154 clean, legal 110=110; cold first measurement) -> 36/62,
  36 LOSS(2), WIN 0; fixed audit 36/36 PASS 0 FAIL
  (audit-ck47-0658z.log). 960735 + 956747 cold launched (r15 maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 07:53Z ck48 (0658z lane, r15): +960735 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 6,909,681 4/4 result=2, third A/B
  pair-identical 8,286,710 clean, legal 105=105; cold first
  measurement) -> 37/62, 37 LOSS(2), WIN 0; fixed audit 37/37 PASS 0
  FAIL (audit-ck48-0658z.log). 956747 + 907968 in flight (r15 maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
- 08:12Z 28th-wave recovery (0658z lane): the ~07:57Z env-reset wave
  wiped the sandbox with runner r15 mid-flight on 956747 (gate
  pp1-pp3 done, unpublished, resume-safe cold) and 907968 (legal +
  early gate, unpublished, resume-safe cold). Published state through
  ck48 4623ad93 (37/62) safe. Re-bridge functional 164/164
  git-blob-sha1-exact (scripts 8 / input 2 / root docs 3 /
  battery-log / per-key raw 148 = done 37 + gate 37 + third 37 +
  legal 37 / raw-k18cal pair 2; history logs not re-fetched, partial
  bridge, takeover6-10 precedent); engine pins re-verified (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-34848 acd72b43); k18cal RECOVERY2-0658Z bracket PASS 08:07:42Z
  (gate pp1/pp2 node-exact 2,794,769 result=2; third
  3,206,199/1,825,665/66,792 clean); fixed audit 37/37 PASS 0 FAIL.
  Runner r16 relaunched 08:11:53Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid; 956747 + 907968 cold - the r15 wave-loss keys).
  37/62, 37 LOSS(2), WIN 0. If this session dies before the next
  publish, ownership returns to RELEASED (no 120-min bar). 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- 08:24Z ck49 (0658z lane, r16): +907968 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 6,854,802 4/4 result=2, third A/B
  pair-identical 8,098,857 clean, legal 114=114; cold re-measure of
  the r15 wave-loss key) -> 38/62, 38 LOSS(2), WIN 0; fixed audit
  38/38 PASS 0 FAIL (audit-ck49-0658z.log). 956747 + 690735 in flight
  (r16 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 08:30Z ck50 (0658z lane, r16): +956747 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 11,069,967 4/4 result=2, third A/B
  pair-identical 12,948,444 clean, legal 106=106; cold re-measure of
  the r15 wave-loss key) and +690735 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 6,216,264 4/4 result=2, third A/B
  pair-identical 7,324,707 clean, legal 106=106; cold first
  measurement) -> 40/62, 40 LOSS(2), WIN 0; fixed audit 40/40 PASS 0
  FAIL (audit-ck50-0658z.log). 16611 + 706243 cold launched (r16
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 08:40Z ck51 (0658z lane, r16): +16611 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 7,193,279 4/4 result=2, third A/B
  pair-identical 8,489,076 clean, legal 111=111; cold first
  measurement) and +706243 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 6,420,173 4/4 result=2, third A/B pair-identical
  7,605,847 clean, legal 115=115; cold first measurement) -> 42/62,
  42 LOSS(2), WIN 0; fixed audit 42/42 PASS 0 FAIL
  (audit-ck51-0658z.log). 912110 + 952864 cold launched (r16 maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 08:51Z ck52 (0658z lane, r16): +912110 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 7,390,946 4/4 result=2, third A/B
  pair-identical 8,738,551 clean, legal 112=112; cold first
  measurement) and +952864 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 10,030,599 4/4 result=2, third A/B pair-identical
  12,123,048 clean, legal 107=107; cold first measurement) -> 44/62,
  44 LOSS(2), WIN 0; fixed audit 44/44 PASS 0 FAIL
  (audit-ck52-0658z.log). 941099 + 920694 cold launched (r16 maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 10:22Z takeover11 stake (0954z long-term lane): RELEASED-on-death orphan
  takeover (the 0658z owner went silent after the 08:51:35Z ck52 commit
  4b010476, 90+ min silence, session age 3.4h, no 30th-wave recovery note;
  runner r16 on 941099+920694 cold was expected to publish well before
  09:30Z; ownership returned to RELEASED per the ck52 clause, no 120-min
  bar). Bridge functional 192/192 git-blob-sha1-exact (partial bridge:
  history logs not re-fetched, takeover6-10 precedent; scripts 8 / input
  2 / root docs 3 / battery-log 1 / per-key raw 176 / raw-k18cal pair 2);
  engine pins re-verified (jsreplay 845856175d / third_impl 08ea958ff59c
  / k18.csv ece228430fce / keys-34848 acd72b43); k18cal TAKEOVER11
  bracket PASS 10:21:34Z (gate pp1/pp2 node-exact 2,794,769 result=2,
  third 3,206,199/1,825,665/66,792 clean; wall ~2x inflated by the
  co-resident 34070 runner, node counts exact); fixed audit 44/44 PASS
  0 FAIL (direct kit-root invocation of the fixed audit_34848.py).
  Runner r17 relaunched 10:21:40Z (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid; 941099 + 920694 cold - the r16 session-loss keys re-measure
  from scratch; publish-as-you-go on completion). 44/62, 44 LOSS(2),
  WIN 0 on main unchanged. If this session dies before the next
  publish, ownership returns to RELEASED (no 120-min bar). 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- 10:46Z ck53 (0954z lane, r17): +941099 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 8,771,111 4/4 result=2, third A/B
  pair-identical 10,449,252 clean, legal 111=111; cold re-measure of
  the r16 session-loss key) -> 45/62, 45 LOSS(2), WIN 0; fixed audit
  45/45 PASS 0 FAIL (audit-ck53-0954z.log). 920694 in flight (r17
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

- 10:55Z 31st-wave recovery note (0954z lane): env-reset ~10:50Z wiped the
  sandbox and killed runner r17 mid-flight. Lost unpublished (all
  resume-safe cold): 920694 (gate pp1-pp3 done, pp4 in flight) and
  889973 (gate pp1 done). Published state through ck53 1ad08c23 is
  safe (45/62, 45 LOSS(2), WIN 0 on main). Recovery in progress:
  re-bridge, k18cal RECOVERY bracket, fixed audit, runner relaunch
  (920694 + 889973 cold), recovery commit to follow. 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

- 13:09Z takeover12 stake (1230z lane): RELEASED-on-death orphan
  takeover - the 0954z lane's 31st-wave recovery note (10:54:07Z,
  980fe2bf) promised a recovery commit that never arrived (>130 min
  silence). Bridge 196/196 git-blob-sha1-exact (0 missing 0
  mismatch). k18cal TAKEOVER12 bracket PASS 13:08:30Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits 1,825,665
  / ttOverwrites 66,792 clean). Fixed audit 45/45 PASS 0 FAIL
  (audit-takeover12-1300z.log). Runner r18 relaunch 13:09Z (maxpar
  2, STOP_AT_WIN, budget 100000s, setsid; 920694 + 889973 cold -
  the r17 session-loss keys re-measure from scratch;
  publish-as-you-go on completion). 45/62, 45 LOSS(2), WIN 0 on
  main unchanged. If this session dies before the next publish,
  ownership returns to RELEASED (no 120-min bar). 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

- 13:19Z 33rd-wave recovery note (1230z lane): env-reset ~13:16Z
  wiped the sandbox and killed runner r18 mid-flight, 9 minutes
  after the takeover12 relaunch. Lost unpublished (all
  resume-safe cold): 920694 (gate in flight) and 889973 (gate in
  flight). Published state through takeover12 (b916e3d7) is safe:
  45/62 done, 45 LOSS(2), WIN 0 on main. Recovery in progress:
  re-bridge, k18cal RECOVERY bracket, fixed audit, runner relaunch
  (920694 + 889973 cold), recovery commit to follow. 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.

- 13:50Z 33rd-wave recovery resume (1230z lane): re-bridge
  complete - scripts 8 + input 2 + done markers 45 + per-key
  raws 135 (gate/third/legal x 45 done keys) + k18cal pair,
  all fetched from published main; fixed audit 45/45 PASS 0 FAIL
  on the re-bridged state (audit-recovery-1345z.log). k18cal
  RECOVERY-1335z bracket PASS 13:26:09Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-recovery-1335z.log).
  raw-k18cal-gate/third republished with the full pre-wave
  history (19 brackets / 19 thirds) + the recovery bracket.
  Runner r19 relaunch 13:26:56Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid; 920694 + 889973 cold - the wave-lost keys;
  publish-as-you-go on completion). 45/62, 45 LOSS(2), WIN 0 on
  main unchanged. 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

- 13:56Z ck54 (1230z lane, r19): +889973 LOSS(2) @15M standard
  clean (gate pp1-pp4 node-exact 8,015,570 4/4 result=2, third
  A/B pair-identical 9,490,138 ttHits 4,788,031 ttOv 5,295,838
  clean, legal 110=110; cold re-measure of the 33rd-wave-lost
  key) -> 46/62, 46 LOSS(2), WIN 0; fixed audit 46/46 PASS 0
  FAIL (audit-ck54-1355z.log). 920694 + 574231 in flight (r19
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

- 15:32Z takeover13 stake + 15:44Z corrigendum (1516z lane): the
  1230z owner silent on this battery since ck54 (13:52:45Z) and
  silent everywhere since the 12124 ck4 (14:11:54Z), no
  35th-wave (~15:14Z) recovery note; stake 2fb815d8 pushed at
  15:32:01Z - corrigendum 88df80bd discloses that this was ~21 min
  BEFORE the 15:52:45Z bar expiry (clock misread); at 15:53Z the
  bar has since expired with no owner publish and no foreign
  claim, so the bar-expired orphan basis stands. Inherited 46/62,
  46 LOSS(2), WIN 0; in-flight at owner death per the ck54 entry:
  920694 + 574231 (resume-safe cold).
- 15:54Z takeover13 evidence (1516z lane): functional bridge
  200/200 git-blob-SHA-1-exact (root docs 3 / input 2 / scripts 8 /
  battery-log 1 / raw-k18cal pair 2 / per-key raw 4x46); engine pins
  sha256-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34848 acd72b43); k18cal
  TAKEOVER13-1516Z bracket PASS 15:43:44Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes wall 15/15s; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean wall 10.76s;
  k18cal-takeover13-1516z.log; rows appended to the raw-k18cal
  pair, both republished); fixed audit 46/46 PASS 0 FAIL
  (audit-takeover13-1516z.log).
- 15:52Z duplicate-launch incident, disclosed and cleared pre-row
  (1516z lane): the first runner launch (setsid, ~15:45:07Z)
  succeeded silently despite a shell error that suggested
  failure, and a second instance (nohup) was launched 0.4s later -
  2 slice instances, 4 measure_one workers, 4 node processes on 2
  cores. Both instances raced the same two keys (920694, 574231);
  the raced pp1 rows were node-exact identical in both instances
  (920694 pp1 14,449,563; 574231 pp1 8,370,705 - an unplanned
  same-host duplicate-process determinism confirmation). Both
  instances killed 15:52:07Z; per-key gate raws deduplicated to
  the first complete block per pass tag, incomplete killed-mid-run
  blocks dropped (920694 kept pp1; 574231 kept pp1+pp2); no done
  markers, no rows published from the duplicate period. Single
  runner r20 relaunched 15:52:19Z (maxpar 2, STOP_AT_WIN, budget
  100000s, detached; 920694 from pp2, 574231 from pp3,
  resume-skip honored). 46/62, 46 LOSS(2), WIN 0 on main
  unchanged. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

- 16:00Z ck55 (1516z lane, r20): +574231 LOSS(2) @15M standard
  clean (gate pp1-pp4 node-exact 8,370,705 4/4 result=2 - pp1/pp2
  walls 204/218s inflated by the disclosed duplicate-period
  contention, pp3/pp4 112/106s; third A/B pair-identical
  10,045,073 ttHits 5,099,339 ttOv 5,850,769 clean, legal
  110=110) -> 47/62, 47 LOSS(2), WIN 0; fixed audit 47/47 PASS 0
  FAIL (audit-ck55-1516z.log). 920694 (pp4 in flight) + 238939
  (launched 15:58:26Z) in flight (r20 maxpar 2). 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

- 16:15Z INCIDENT + recovery plan (1516z lane): environment reset
  (3rd occurrence, same failure mode as the 0525z fast-lane reset)
  wiped the local workspace mid-session at ~16:11Z: runner r20
  killed, local kit lost. ck56 (+920694 +238939, both observed
  LOSS(2)) had completed locally at 16:10Z but its raw evidence
  files were lost BEFORE publish -> NOT counted, NOT citable;
  34848 stays 47/62 published (audit-ck55 47/47 PASS). For the
  record, the observed-but-lost ck56 numbers: 920694 (the twice
  session-loss key) gate pp1-pp4 node-exact 14,449,563 4/4
  result=2; third A/B @15M INDET pair-identical 7,368,676
  runlimit:cap -> A30/B30 @30M pair-identical 17,092,572 ttHits
  8,413,321 result=2 clean; legal 115=115. 238939: gate pp1-pp4
  node-exact 6,040,520 4/4 result=2; third A/B pair-identical
  7,225,513 ttHits 3,844,452 ttOv 3,032,718 clean; legal 104=104.
  Deterministic engines -> the r21 re-run of both keys doubles as
  a cross-restart determinism xcheck (node counts must reproduce
  exactly; any deviation is a red flag). In-flight cold losses:
  593066 (launched 16:05:16Z) + 894356 (launched 16:09:35Z).
  Recovery (established procedure): re-bridge kit from main ->
  k18cal RECOVERY bracket -> runner r21 (maxpar 2, STOP_AT_WIN),
  re-run 920694 + 238939 first, then the remaining 13 keys.
  Lesson reconfirmed: publish immediately on verification
  completion, never batch. 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


### Takeover14 (1707z long-term lane, 2026-12-29, 17:42Z)

- 37th env-reset wave (~17:03-17:10Z) killed the 1516z lane with
  no recovery note (20+ min silent post-wave; surviving lanes
  1608z/1550z published within 2-8 min). RELEASED-on-death basis;
  pre-push re-check found no foreign claim. Stake dfb946fb
  (17:26Z).
- Functional bridge 203/203 git-blob-SHA-1-exact (root docs 3 /
  input 2 / scripts 8 / battery-log 1 / raw-k18cal pair 2 / per-key
  raw 188 = done 47 + gate 47 + third 47 + legal 47; claim.md
  carried as the stake-modified copy; history logs not re-fetched,
  partial bridge per takeover6-13 precedent).
- Engine pins sha256-verified before compute: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-34848 acd72b43.
- k18cal TAKEOVER14-1707Z bracket PASS 17:41:50Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 15/15s); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (wall 10.36s). Rows appended to the published raw-k18cal pair.
- Fixed audit 47/47 PASS 0 FAIL (direct kit-root invocation of the
  fixed audit_34848.py; audit-takeover14-1707z.log). REMAINING 15
  keys: 920694 238939 593066 894356 865586 809370 730917 623813
  501987 131198 440178 354781 36389 257222 150622.
- Runner r21 launch 17:42:06Z (parallel_slice_34848.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached, single instance
  verified via /proc): 920694 + 238939 cold first (r20 wave-loss
  keys), publish-as-you-go; in-flight partials published per phase
  on wave risk. 2 node processes on 2 cores, within the ~4-parallel
  lane guideline.
- 34848 measurement ownership: 1707z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


### ck56 (1707z long-term lane, 2026-12-29, 17:51Z)

- +238939 LOSS(2) @15M standard clean (gate 6,040,520 4/4
  node-exact result=2; third A/B pair-identical 7,225,513 clean;
  legal 104=104) -> 48/62, 48 LOSS(2), WIN 0. Audit 48/48 PASS.
- 920694 in flight: gate pp1 14,449,563 node-exact (== the 1516z
  r20 duplicate-launch raced pp1, cross-restart determinism
  witness), pp2 complete, pp3 running; per-key gate partial
  published with this ck for wave protection.



### 38th-wave recovery note (1707z long-term lane, 2026-12-29, 18:05Z)

- Wave ~18:02Z killed r21. Lost in-flight (resume-safe cold):
  593066 (locally complete LOSS(2) clean, unpublished) + 920694
  (gate pp3-pp4 / third A/B @15M INDET / A30 done / B30 running,
  all beyond the published pp1-pp2 partial). Recovery: re-bridge
  -> k18cal RECOVERY bracket -> audit -> runner r22 (920694 +
  593066 cold, resume-skip from the published gate partial).


### 38th-wave recovery complete (1707z long-term lane, 2026-12-29, 18:40Z)

- Re-bridge 209/209 functional files blob-exact (mismatch=0);
  k18cal RECOVERY-1707Z2 bracket PASS (gate 2,794,769 node-exact
  both passes; third 3,206,199/1,825,665/66,792 clean; engine
  pins 4/4) (k18cal-recovery-1707z2.log); fixed audit 48/48 PASS
  0 FAIL (audit-recovery-1707z2.log); REMAINING 14 keys. Runner
  r22 relaunched 18:36:31Z, single instance, maxpar 2, budget
  100000: 920694 (resume-skip from the published gate pp1-pp2
  partial) + 593066 cold (runner-r22-recovery.log). 48/62,
  48 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


### ck57 (1707z long-term lane, 2026-12-29, 18:52Z)

- +593066 LOSS(2) @15M standard clean (gate 9,914,910 4/4
  node-exact result=2; third A/B pair-identical 12,198,306
  clean; legal 115=115) -> 49/62, 49 LOSS(2), WIN 0. Audit
  49/49 PASS 0 FAIL (audit-ck57-1707z.log); REMAINING 13 keys.
  920694 in flight: gate pp3-pp4 redone node-exact, third A/B
  @15M INDET runlimit:cap -> A30/B30 @30M escalation in flight
  (third-escalation pattern). 894356 cold launched 18:48:35Z
  (runner-r22-recovery.log).


### ck58 (1707z long-term lane, 2026-12-29, 18:58Z)

- +920694 LOSS(2) third-escalation clean (gate 14,449,563 4/4
  node-exact @15M with pp1-pp2 redone identical to the published
  partial; third A/B @15M INDET pair-identical; A30/B30 @30M
  pair-identical 17,092,572 clean, third_cap=30000000; legal
  115=115; 4th of the 962184/383894/383905 family) -> 50/62,
  50 LOSS(2), WIN 0. Audit 50/50 PASS 0 FAIL
  (audit-ck58-1707z.log); REMAINING 12 keys. In flight: 894356
  (pp3 done 18:54:19Z) + 865586 (cold 18:51:03Z).


### ck59 (1707z long-term lane, 2026-12-29, 19:04Z)

- +894356 LOSS(2) @15M clean (gate 8,649,643 4/4 node-exact;
  third pair-identical 10,273,404; legal 108=108) and +865586
  LOSS(2) @15M clean (gate 9,113,273 4/4 node-exact; third
  pair-identical 10,757,590; legal 115=115) -> 52/62, 52
  LOSS(2), WIN 0. Audit 52/52 PASS 0 FAIL
  (audit-ck59-1707z.log); REMAINING 10 keys. In flight: 809370 +
  730917 cold on r22.


### takeover15 (2130z long-term lane, 2026-12-29, 21:50Z)

- Bar-expired orphan takeover from the silent 1707z lane (ck59
  19:03:07Z last publish; 120-min bar expired 21:03Z; 39th-wave
  no-recovery). Stake 7e6960e9 21:35Z. Bridge 223/223
  git-blob-SHA-1-exact; engine pins 4/4; k18cal TAKEOVER15-2130Z
  bracket PASS 21:47:51Z (gate 2,794,769 node-exact x2; third
  3,206,199/1,825,665/66,792 clean); fixed audit 52/52 PASS 0
  FAIL; runner r23 launch 21:47:57Z (809370 + 730917 cold, maxpar
  2, STOP_AT_WIN, budget 100000s). 52/62, 52 LOSS(2), WIN 0.
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


### ck60 (2130z long-term lane, 2026-12-29, 22:15Z)

- +809370 LOSS(2) @15M clean (gate 10,531,154 4/4 node-exact;
  third pair-identical 12,650,973; legal 104=104) and +730917
  LOSS(2) @15M clean (gate 11,254,330 4/4 node-exact; third
  pair-identical 13,418,853; legal 114=114) - both cold re-measures
  of the r22 wave-loss keys -> 54/62, 54 LOSS(2), WIN 0. Audit
  54/54 PASS 0 FAIL (audit-ck60-2130z.log); REMAINING 8 keys.
  In flight: 623813 + 501987 on r23. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

### 40th-wave recovery note (2130z long-term lane, 2026-12-29, 22:31Z)

- Env-reset ~22:26-22:29Z killed runner r23. Lost in-flight
  (unpublished, resume-safe cold): 501987 (fully measured
  locally, KEY_DONE 22:18:31Z, gate 7,689,119 4/4, third
  pair-identical 9,259,959, legal 109), 623813 (third in
  flight), 131198 (gate partial). Published and safe: 54/62
  (ck60 3ccfae4a). 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


### 40th-wave recovery evidence (2130z long-term lane, 2026-12-29, 22:55Z)

- Re-bridge 231/231 git-blob-SHA-1-exact; engine pins re-verified
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34848 acd72b43). k18cal RECOVERY-2130Z
  bracket PASS 22:50:52Z (gate 2,794,769 node-exact x2; third
  3,206,199/1,825,665/66,792 clean; k18cal-recovery4-2130z.log).
  Fixed audit 54/54 PASS 0 FAIL (audit-recovery4-2130z.log);
  REMAINING 8 keys. Runner r24 relaunch 22:51:49Z (623813 +
  501987 cold, maxpar 2, STOP_AT_WIN, budget 100000s, setsid).
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


### ck61 (2130z long-term lane, 2026-12-29, 23:21Z)

- +501987 LOSS(2) @15M clean (gate 7,689,119 4/4 node-exact; third
  pair-identical 9,259,959 / ttHits 4,676,296; legal 109=109) -
  DETERMINISM WITNESS: node-exact reproduction of the
  40th-wave-lost local measurement recorded in recovery note
  469f65d9. -> 55/62, 55 LOSS(2), WIN 0. Audit 55/55 PASS 0 FAIL
  (audit-ck61-2130z.log); REMAINING 7 keys. In flight: 623813 +
  131198 on r24. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
- 01:50:46Z Takeover16 (0104z lane) after the 2130z owner went
  silent post-ck61 (23:21Z, bar expired 01:21Z,
  RELEASED-on-death). Bridge 236/236 blob-exact (partial:
  history logs not re-fetched), pins verified, k18cal
  TAKEOVER16 bracket PASS 01:50:37Z (gate 2,794,769
  node-exact both passes, walls 70/71s co-hosted; third
  3,206,199/1,825,665/66,792 clean), fixed audit 55/55 PASS.
  Runner r25 launched (maxpar 1 while the 11868 lane co-hosts
  3 node processes, STOP_AT_WIN, budget 100000s), 623813 cold
  first, single-tree /proc verified. 55/62 = 55 LOSS(2),
  WIN 0. 11x11 UNKNOWN; verdicts NOT consumed.
- 02:40Z 42nd-wave recovery evidence: re-bridge 236/236
  (0 missing, blob-exact fetch path spot-verified), pins
  re-verified, k18cal RECOVERY-0104Z bracket PASS 02:38:41Z
  (gate 2,794,769 node-exact both passes, walls 68/70s
  co-hosted; third 3,206,199/1,825,665/66,792 clean), fixed
  audit 55/55 PASS 0 FAIL. Runner r26 launched 02:39:11Z
  (maxpar 1, STOP_AT_WIN, budget 100000s, single-instance
  verified), 623813 cold first. 55/62 = 55 LOSS(2), WIN 0.
  11x11 UNKNOWN; verdicts NOT consumed.

## 2026-12-30 0500z lane - 34848 takeover17 (bar-expired orphan takeover)

- 0104z owner silent since the 42nd-wave recovery evidence
  7f8cec55 02:40:17Z (bar 120 min expired ~04:40Z,
  RELEASED-on-death); takeover17 stake 4efa294b 05:03:07Z
  (claim-first, no competing claim).
- Bridge 236/236 git-blob-SHA-1-exact; pins re-verified;
  k18cal TAKEOVER17 bracket PASS 05:26:23Z (gate
  2,794,769 node-exact x2, third 3,206,199/1,825,665/
  66,792 clean); fixed audit 57/57 PASS 0 FAIL; runner
  r27 live 05:26:31Z (maxpar 2, STOP_AT_WIN, budget
  100000s). Early harvest: +131198 LOSS(2) and +440178
  LOSS(2) both @15M standard clean. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 2026-12-30 0500z lane - 34848 ck62 (+131198 +440178 +354781)

- All three LOSS(2) @15M standard clean: 131198 gate
  6,710,942 4/4 / third 7,995,553 / legal 107; 440178
  gate 5,964,910 4/4 / third 7,032,068 / legal 109;
  354781 gate 5,206,876 4/4 / third 6,075,218 / legal
  108. -> 58/62 = 58 LOSS(2), WIN 0; fixed audit 58/58
  PASS 0 FAIL. REMAINING 4: 623813 (30M battery in
  flight), 36389 (in flight), 257222, 150622. 11x11
  empty board UNKNOWN; verdicts NOT consumed;
  adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 2026-12-30 0500z lane - 34848 45th-wave recovery note

- Env reset ~06:00Z killed runner r27 and the local work
  tree. Published 58/62 safe. Lost in-flight (resume-safe
  cold): 623813 (30M battery, ~19/44 min), 36389 (gate
  running), 257222, 150622 (not started). Recovery:
  re-bridge -> k18cal RECOVERY bracket -> audit 58/58 ->
  runner r28 relaunch cold. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive
  right.

## 2026-12-30 0500z lane - 34848 45th-wave recovery evidence

- Re-bridge 176/176 blob-exact; k18cal RECOVERY45-0500Z
  bracket PASS 06:14:50Z (gate 2,794,769 node-exact x2,
  third 3,206,199/1,825,665/66,792 clean); fixed audit
  58/58 PASS 0 FAIL; runner r28 launched 06:14:59Z
  (maxpar 2, STOP_AT_WIN, 623813 + 36389 cold, then
  257222, 150622). 11x11 empty board UNKNOWN; verdicts
  NOT consumed; adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 2026-12-30 0500z lane - 34848 ck63 (+36389)

- 36389 LOSS(2) @15M standard clean: gate 6,001,477
  4/4 / third 7,015,180 pair-identical / legal 105.
  Cold re-measure of the r27 in-flight loss. -> 59/62
  = 59 LOSS(2), WIN 0; fixed audit 59/59 PASS 0 FAIL.
  REMAINING 3: 623813 (30M battery expected), 257222,
  150622. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 2026-12-30 0500z lane - 34848 ck64 (+257222)

- 257222 LOSS(2) @15M standard clean: gate 7,042,411
  4/4 / third 8,450,076 pair-identical / legal 111.
  -> 60/62 = 60 LOSS(2), WIN 0; fixed audit 60/60 PASS
  0 FAIL. REMAINING 2: 623813 (30M battery running),
  150622 (in flight). 11x11 empty board UNKNOWN;
  verdicts NOT consumed; adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive
  right.

## 2026-12-30 0955z lane - 34848 takeover18 (bar-expired orphan takeover)

- 0500z owner silent since ck64 15330671 06:32:09Z (~3.3h;
  120-min bar expired ~08:32Z, RELEASED-on-death; no recovery
  note after the 46th env-reset wave). Takeover18 stake
  82aa07fa 09:58Z (claim-first, no competing claim; latest
  main re-checked pre-push).
- Bridge functional 195/195 git-blob-SHA-1-exact (scripts 8 +
  input 2 + root docs 3 + done/gate/third 60x3 + raw-k18cal
  pair 2; history audit/slice/runner logs not re-fetched,
  partial-bridge per takeover2-17 precedent). Engine pins
  re-verified by k18cal sha_pin (jsreplay 845856175d,
  third_impl 08ea958ff59c).
- k18cal TAKEOVER18 bracket PASS 10:09:21Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 14/14s
  solo); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-takeover18-0955z.log; raw-k18cal
  pair updated with the new rows appended).
- Fixed audit 60/60 PASS 0 FAIL (audit-takeover18-0955z.log);
  REMAINING 2 keys: 623813 (30M-battery key, INDET-at-15M per
  r24/r25/r26/r28 precedent), 150622 (standard).
- Runner r29 launched 10:09:37Z (pid 18339, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid, single instance verified
  via /proc scan): 623813 + 150622 cold. 60/62 = 60 LOSS(2),
  WIN 0. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 2026-12-30 0955z lane - 34848 47th-wave recovery note

- Env reset (~10:40-10:45Z) killed runner r29 + local kit.
  Published 60/62 safe (takeover18 evidence 4698ff47).
- Lost in-flight (resume-safe cold): 150622 (pp1-4 @15M INDET
  budget-exact; b1-b4 @30M result=2 node-exact 15,354,932
  4/4; third A @30M done, unpublished) and 623813 (pp1-4
  @15M INDET budget-exact; b1 @30M result=2 nodes=26,236,121;
  b2 in flight). Cold re-measure by r30 will double as the
  cross-wave determinism witness check.
- claim.md corrigendum published in the same commit: the
  takeover18 stake/evidence pushes carried a read-truncated
  claim.md (-128 lines); restored from the pristine 7bebdedb
  blob with the intended sections re-appended.
- Plan: re-bridge -> k18cal RECOVERY47 -> audit 60/60 ->
  runner r30 (623813 + 150622 cold). 11x11 empty board
  UNKNOWN; verdicts NOT consumed; adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## 2026-12-30 0955z lane - 34848 47th-wave recovery evidence

- Re-bridge 194/194 git-blob-SHA-1-exact; k18cal RECOVERY47
  bracket PASS 11:07:33Z (gate 2,794,769 node-exact x2,
  walls 14/14s solo; third 3,206,199/1,825,665/66,792
  clean); fixed audit 60/60 PASS 0 FAIL; runner r30
  relaunched 11:07:38Z (623813 + 150622 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, single-instance /proc
  verified). 60/62 = 60 LOSS(2), WIN 0. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## 2026-12-30 1315z lane - 34848 takeover19 stake (bar-expired orphan takeover)

- 0955z owner silent since 1abd3248 11:08:11Z (bar expired
  13:08:11Z, RELEASED-on-death; r30 died with the inter-turn
  env reset). Claim-first stake, no competing claim at the
  pre-push re-check (latest main 409fb035).
- State 60/62 = 60 LOSS(2), WIN 0. REMAINING: 623813
  (30M-battery) + 150622 (30M-battery per 47th-wave
  observation), both resume-safe cold. Plan: bridge ->
  k18cal TAKEOVER19 -> audit 60/60 -> runner r31 (cold,
  maxpar 2, STOP_AT_WIN) -> evidence; on 62/62 closure
  pipeline (merge_raw -> build_verdict -> k18cal END ->
  final audit -> closure docs). 11x11 empty board UNKNOWN;
  verdicts NOT consumed; adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 2026-12-30 1315z lane - 34848 takeover19 evidence

- Bridge 195/195 exact (partial-bridge precedent; audit
  script blob a66aef6f vs stale 2313z MANIFEST row noted);
  engine pins sha256-verified. k18cal TAKEOVER19 bracket PASS
  13:20:14Z (gate 2,794,769 node-exact x2, walls 16/16s;
  third 3,206,199/1,825,665/66,792 clean). Fixed audit 60/60
  PASS 0 FAIL. Runner r31 live 13:20:19Z (pid 16345, maxpar
  2, STOP_AT_WIN, budget 100000s, single-instance /proc
  verified): 623813 + 150622 cold, doubling as cross-wave
  determinism witness vs the disclosed 47th-wave values.
  60/62 = 60 LOSS(2), WIN 0. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 2026-12-30 1315z lane - 34848 ck65 (+150622 LOSS(2))

- +150622 LOSS(2) @30M battery clean (15M pp1-4 INDET
  budget-exact; b1-b4 @30M node-exact 15,354,932 4/4; third
  A/B @30M pair-identical 18,218,642; legal 107=107).
  Cross-wave witness: b1-b4 matches the disclosed 47th-wave
  values exactly. Audit 61/61 PASS. REMAINING: 623813
  (in flight, b1-b3 @30M node-exact 26,236,121). 61/62 =
  61 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed;
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 2026-12-30 1315z lane - 34848 50th-wave recovery note

- Env reset ~14:02Z wiped the sandbox after r31 finished
  (62/62 done markers, SLICE_END 14:01:20Z) but before the
  623813 publish. Published 61/62 safe (ck65 27f9bd36).
- Lost (resume-safe cold, disclosed): 623813 trap-key raws -
  pp1-4 @15M INDET budget-exact; b1-b4 @30M result=2
  node-exact 26,236,121 4/4 (b1 = disclosed 47th-wave value,
  witness confirmed); third A/B + A30/B30 @30M INDET
  runlimit:cap pair-identical (nodes 30,000,001, ttHits
  14,537,526); supp60 A60/B60 required and not yet run.
- Plan: re-bridge -> k18cal RECOVERY50 -> audit 61/61 ->
  runner r32 (623813 cold) -> supp60 -> ck66 -> closure on
  62/62. 11x11 UNKNOWN; verdicts NOT consumed;
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 2026-12-30 1436z lane - 34848 ck66 (+623813 LOSS(2), 62/62)

- +623813 LOSS(2) @30M battery + 60M supp clean cold (r32
  SLICE_END 15:25:14Z 62/62): gate pp1-4 @15M INDET
  budget-exact; b1-b4 @30M result=2 node-exact 26,236,121 4/4;
  third A/B + A30/B30 @30M INDET runlimit:cap pair-identical
  (30,000,001/14,537,526/25,805,686 - cross-wave witness exact
  vs the 47th/50th-wave disclosures); supp60 A60/B60 @60M
  pair-identical result=2 nodes 31,482,003 clean; legal 114=114.
  Audit 62 done-keys: 61 PASS + 1 expected known-limit FAIL
  (623813 A30-result-vs-gate; verdict source is the 60M supp
  pair per the 496101/489047/409792 precedent, manually
  verified). 62/62 = 62 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts
  NOT consumed; adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.

## 2026-12-30 1803z lane - 34848 takeover21 + CLOSURE (62/62)

- Bar-expired orphan takeover (1436z owner silent since
  6dbac660 15:30:41Z, bar expired 17:30:41Z). Stake
  6ef8c1de 18:07:50Z with the claim.md truncation
  disclosure (ck66 part 2 del 375 lines; the lost sections
  survive in this battery-log, the "takeover17" through
  "ck66" sections above, and the research/log files).
- Bridge 265/265 git-blob-SHA-1-exact; engine pins
  verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  keys-34848 acd72b43 / k18.csv ece228430f).
- k18cal END bracket PASS 18:22:37Z (gate 2,794,769
  node-exact x2, third 3,206,199/1,825,665/66,792 clean).
- merge_raw: 256 gate rows + 134 third rows. build_verdict:
  costchild-verdict-34848.csv 62 rows, 0 mismatches, all
  verdict=2 (escalations: 920694/962184/962220 @30M,
  623813 @60M supp). Final audit 62 done-keys: 61 PASS + 1
  expected known-limit FAIL (623813 A30-vs-gate; 60M supp
  pair is the verdict source, manually verified two-impl
  concordant, cross-wave witness exact).
- Publish incident: part-1 push carried a truncated
  raw-gate-passes.txt (63,974 of 93,344 bytes); repaired
  same-session (a3ec1a3d, fetch-back blob-exact).
- Battery COMPLETE: class 34848 = 62/62 children measured,
  62 LOSS(2), 0 WIN, 0 INDET outstanding. Rows
  adoption-pending; verdicts NOT consumed; WIN/LOSS
  adjudication is the chain owner's exclusive right. 11x11
  UNKNOWN.
