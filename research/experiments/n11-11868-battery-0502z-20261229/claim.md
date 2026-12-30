claim (0500z lane, 0502z stake): class-11868 battery - u63-band
viable_rank 217 = 11868@63 from-scratch battery (fifth u63-band
battery).

- Queue state at stake: rank 217 = 11868@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63
  unknown, groups_served 3; per-class summary row
  217,11868,63,63,unknown,unknown,0,3). Rank 215 = 9486 is one
  of the 7 citation-closable new classes
  (9486/16211/16865/20114/23768/33006/33879, 1515z xcheck + 1530z
  third-party confirmation) and is NOT staked, left for
  chain-owner citation adjudication; 11868 is not
  citation-closable (it is absent from citation-closable-u63.csv
  and 0 of the 133-key WIN universe serves 11868 - the 1515z
  complete cross-reference found 8 key-class hits covering 7
  classes, none of them 11868).
- Fleet at 05:03Z 2026-12-29 (pre-push re-check at main d250b586,
  04:57:20Z): 34848 in flight by the 0314z lane (ck43 97d2fb7b
  04:54:37Z, 30/62, 338123 cold launched + 962184 third
  escalation in flight), 34070 in flight by the 0314z lane (ck19
  7b4f6759 04:49:23Z; 956122 supp60 COMPLETE 21adad52 01:47:17Z
  LOSS(2) @60M 4/4 concordant), 9399 in flight by the 0205z lane
  (ck8 f6438f41 04:03:08Z), 10897 in flight by the 0158z lane
  (ck9 dd91b5ee 03:56:23Z), 34849 in flight by the 0158z lane
  (ck34 c3f554b5 03:34:01Z), 6526 in flight by the 0205z lane
  (wave recovery resume db3bd402 03:15:22Z). Closed / not
  touched: 26781 (closure + third-party xcheck 9cdfc34a
  02:20:32Z), 29762, 33069, 32518, 33779, 8459, 6126, 9496,
  14767, 10502, 13170, 14204, 10583, 12741, 14788, 14497, 14846.
  Pre-push re-check: commit search "11868" since 2026-12-28 20:00Z
  = 0 battery hits; no 11868 claim, experiment directory or
  battery commit exists. 11868 is the lowest-rank unclaimed
  u63-band class (rank 216 = 10897 owned within the bar; rank 215
  citation-closable skip).
- Keys: 63 keys extracted from the published u63 children CSV
  (research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-
  20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv,
  git blob 607a2b14, 906,468 bytes CRLF; fetched via the contents
  API, 16,029 data rows re-verified, exactly 63 rows serve 11868,
  matching unknown_r6 63; published priority order 116..14691).
  keys-11868.txt sha256
  37b97ab188640d44b371e85cab99299dbc338d18d61c7ea5dfb61cecd380d
  db3, legal mean 109.921 (min 96 max 115), 0 dup s5_index, 0
  dup key, 0 winchild (is_1500z_winchild_key=0 on all 63 rows;
  independently cross-checked against the 133-key WIN universe
  via the 1515z citation xcheck - 0 intersection).
- Serves-classes dual keys 5 (the first five of the keyset, so
  the runner's first wave measures all five): 185851 serves
  {4933, 11868} (priority 116), 349606 serves {11868, 14425}
  (121), 409792 serves {11868, 13547} (516), 383887 serves
  {10897, 11868} (518), 168046 serves {6126, 11868} (624).
  Partner 14425 (u63-new, no kit); 4933 (62-unknown rank 141,
  kit 2350z-20261222, closed), 13547 (61-unknown rank 111, kit
  1050z-20261222), 6126 (kit 0057z-20261223, STOP_AT_WIN
  terminal 36/62 WIN child 218867), 10897 (rank 216, kit
  1910z-20261228, in flight by the 0158z lane).
- Prior-measurement disclosure (code search on all 5 dual key
  strings across research/experiments + direct raw checks of the
  partner kits): 2 dual keys have published prior measurements -
  185851 LOSS(2) @15M in the 4933 kit
  (n11-4933-battery-2350z-20261222: gate pp1-pp4 node-exact
  8,981,706 result=2 4/4, third A/B pair-identical 10,685,562
  clean, legal 104=104, done 07:18:10Z 2026-12-23) and 383887
  LOSS(2) @15M in the 10897 kit
  (n11-10897-battery-1910z-20261228: gate pp1-pp4 node-exact
  9,223,315 result=2 4/4, third A/B pair-identical 10,981,986
  clean, legal 106=106, done 19:34:36Z 2026-12-28). The cold
  re-measures here create same-engine cross-kit reproducibility
  records. 349606/409792/168046 are cold (0 raw hits; 14425 has
  no kit; 13547 kit has no 409792 file; 6126 kit has no 168046
  file - 6126 was STOP_AT_WIN terminal so its unmeasured keys
  stay cold). The 58 single-service keys are cold by
  construction (11868 first appears in the u63 band).
- Kit: sed 10897 -> 11868 from the published 10897 kit state at
  main d250b586 (kit lineage 26226 -> ... -> 34839 -> 6526 ->
  8459 -> 9399 -> 10897 -> 11868; bridge byte-exact: jsreplay /
  third_impl / k18.csv sha256 pins verified against the 10897
  MANIFEST, 6 class scripts inverse-roundtrip-verified
  byte-exact against the published 10897 MANIFEST sha256 pins, 0
  natural 11868 tokens in the source scripts; no content change
  beyond the class rename - the slice_end denominator stays 63;
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 05:02:47Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit_11868.py has the known ROOT-resolution
  quirk - run from the kit root copy, 0637z lesson;
  audit-stake-0502z.log).
- Runner: parallel_slice_11868.sh r1, maxpar 2 (this host runs
  only this battery - 2 node processes on 2 cores, within the
  ~4-parallel lane guideline), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; 185851 + 349606 cold first
  (dual keys priority 116 and 121).
- 11868 measurement ownership: 0500z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## Takeover5 (1110z long-term lane, 2026-12-29 ~11:16Z) - STAKE
- Orphan takeover: last owner publish ck9 (5e5e00bf) 06:58:02Z
  (12/63 = 11 LOSS(2) + 1 INDET-at-30M 409792), 120-min bar
  expired 08:58Z; the 0500z sandbox died with 409611 + 409717 in
  flight (unpublished, resume-safe cold). Pre-push re-check at
  main HEAD (80e55544, 11:08:03Z): 0 commits touching this kit
  since ck9 except the 0954z audit ROOT fix 427c0279 (10:38Z);
  no foreign claim.
- Fleet at stake: 10897 = 1050z (23/63, r9), 6526 = 0909z
  (23/63), 34848 = 0954z (45/62), 34070 = 0954z (29/62, WIN(1)
  candidates 885619/562666 in re-measure), 34849 COMPLETE
  62/62; 12016 (6/63) and 9399 (9/63) bar-exceeded orphans, not
  claimed by this lane.
- Bridge + k18cal TAKEOVER5 bracket + fixed audit + runner r3
  relaunch follow in the next commit on this kit (409611 +
  409717 cold first, then the unmeasured keys in published
  priority order; maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 11868 measurement ownership: 1110z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover5 (1110z long-term lane, 2026-12-29 ~11:24Z) - RESULTS
- Bridge functional 91/91 git-blob-SHA-1-exact (partial bridge:
  history audit/slice logs of earlier sessions re-fetched here
  in full - docs 5 + battery log 1 + input 2 + scripts 8 +
  per-key raw 75; the listing was re-extracted programmatically
  after a 12-entry transcription-typo false alarm in the
  hand-built manifest - the fresh listing confirms all 91
  byte-exact, claim.md at stake blob f3d03a53). Engine pins
  sha256-verified locally: jsreplay 845856175d / third_impl
  08ea958ff59c / keys-11868 37b97ab188; k18.csv regenerated by
  the bracket.
- k18cal TAKEOVER5 bracket PASS 11:23:10Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean. Rows appended
  to the raw-k18cal files (k18cal-takeover5-1110z.log).
- Fixed audit 12/12 PASS 0 FAIL (audit-takeover5-1110z.log,
  direct kit-root invocation of the ROOT-fixed audit_11868.py,
  427c0279 lineage).
- Runner r3 relaunch 11:23:20Z: parallel_slice_11868.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached; 409611 + 409717 cold first (the 30th-wave loss
  keys), then the 49 other unmeasured keys in published priority
  order. 12/63 done = 11 LOSS(2) + 1 INDET-at-30M (409792),
  WIN 0.
- 11868 measurement ownership: 1110z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover6 (1420z long-term lane, 2026-12-29 ~14:45Z) - STAKE

- Orphan takeover: last owner publish is the 32nd-wave
  recovery resume dc1c8b6b 12:37:19Z (re-bridge 106/106,
  runner r4 relaunch 12:36:52Z); the 120-min bar expired
  14:37Z with no further publish (last ck is ck14 bc68dd2f
  11:44:33Z, +409717 LOSS(2) via 30M third-escalation). The
  33rd (~13:16Z) and 34th (~13:5xZ, per the 1307z lane's
  14:03Z recovery notes) env-reset waves killed the 1110z
  sandbox with runner r4 mid-flight; no recovery note
  followed either wave. Pre-push re-check at main HEAD
  (40dc43d7, 14:37:11Z): 0 commits touching this kit since
  dc1c8b6b; no foreign claim.
- Fleet at stake: 34070 = 1307z (takeover15 3f5c60b6, runner
  r23 on the 885619/562666 WIN-candidate re-measures), 6526
  = 1307z (ck21 27/63, r11), 34848 = 1230z (ck54 549aeb98,
  r19), 12124 = 1230z (ck4 f03060c2 13/63, r2), 34849
  closure third-party xcheck published 40dc43d7 (1418z
  lane); 12016 (1113z, ck15 15/63, 105+ min silent) and
  9399 (1115z, ck11 11/63, 130+ min silent) are
  bar-exceeded orphan candidates, not claimed by this lane.
- Bridge functional 109/109 kit files git-blob-SHA-1-exact
  (root docs 5 + input 2 + scripts 8 + battery log 1 +
  per-key raw 93), fetched fresh from main after the 34th
  wave. Engine pins sha256-verified by the bracket before
  any measurement: jsreplay 845856175d / third_impl
  08ea958ff59c; keys-11868 prestage pin 37b97ab188.
- k18cal TAKEOVER6 bracket PASS 14:41:31Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall_s 14/14);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (wall_s 10.16). Rows appended to raw-k18cal-gate.txt
  / raw-k18cal-third.txt (k18cal-takeover6-1420z.log).
- Fixed audit 14/14 PASS 0 FAIL on the bridged state
  (audit-takeover6-1420z.log, kit-root invocation): 13
  LOSS(2) + 1 INDET-at-30M (409792, supp60 pending), WIN 0.
- Runner r5 relaunch 14:42:02Z: parallel_slice_11868.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, done-marker skip,
  setsid detached; 292044 + 409239 cold first (published
  priority order; both 30M-battery keys, r4's unpublished
  b1/b2 observations are re-derived from scratch -
  deterministic engine, resume-safe cold). In parallel:
  supp60-409792-resume.sh launched 14:42:02Z (c1-c4 @60M
  gate + A60/B60 @60M third, skip-grep idempotent, 956122
  precedent; 3 node processes on 2 cores, within the ~4
  parallel lane guideline).
- 11868 measurement ownership: 1420z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover6 recovery (1420z lane, 2026-12-29 ~15:36Z) - 35th wave

- The 35th env-reset wave hit ~15:19Z, killing runner r5 and
  the supp60 worker mid-flight (same wave pattern as the
  33rd/34th). Unpublished in-flight losses (all resume-safe
  cold, no done markers, deterministic engine re-derives
  them per the 938947 cold-reproduction precedent):
  292044 b1 @30M result=2 nodes 21,860,981 (observed
  15:12:56Z); 409239 b2 @30M result=2 nodes 16,837,824
  node-exact with its b1 (observed 15:18:21Z); supp60 409792
  c1 @60M result=2 nodes 43,490,951 (done 14:58:51Z, the
  done line is on main in the published supp60 log; the c1
  row itself was not yet pushed) and c2 (done 15:13:49Z,
  row content unread before the wave). Published state
  safe: pp1-pp4 INDET budget-exact 4/4 for both 292044 and
  409239 are on main (2c69ea79).
- Re-bridge 119/119 kit files git-blob-SHA-1-exact from main
  (109 pre-wave + 8 partials + battery-log update + this
  claim). Engine pins verified by the bracket.
- k18cal RECOVERY3 bracket PASS 15:34:08Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall_s 15/15);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (wall_s 10.72).
- Fixed audit 14/14 PASS 0 FAIL (audit-recovery3-1420z.log).
- Runner r6 relaunched 15:35Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid; single process tree verified via /proc
  scan - the 14:41Z duplicate-launch lesson applied):
  292044 + 409239 resume at b1 (skip-grep found the
  published pp1-pp4). supp60 relaunched in parallel
  (c1-c4 @60M + A60/B60 from scratch - the lost c1/c2 rows
  are re-derived; c1 expected result=2 nodes 43,490,951
  same-host determinism). 3 node processes on 2 cores,
  within the lane guideline.
- 11868 measurement ownership stays with the 1420z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover7 (1719z long-term lane, 2026-12-29 ~17:36Z) - STAKE

- RELEASED-on-death orphan takeover: the 1420z owner has been
  silent since the 35th-wave recovery resume b15dc35f
  15:34:48Z (14/63 published), past the 120-min bar at
  17:34:48Z, with no recovery note after the 37th env-reset
  wave (~17:05-17:10Z, which killed r6 and the supp60 worker
  mid-flight); pre-push re-check of main shows no foreign
  claim on this battery.
- Inherited published state: 14/63 done = 13 LOSS(2) + 1
  INDET-at-30M (409792, supp60 pending), WIN 0
  (audit-recovery3 14/14 PASS).
- In-flight at owner death (unpublished, resume-safe cold,
  deterministic engine re-derives): 292044 + 409239 (30M
  battery, r6 resumed them at b1 after the 35th wave; the
  15:19Z-wave b1/b2 observations were 292044 b1 result=2
  nodes 21,860,981 and 409239 b2 result=2 nodes 16,837,824)
  and supp60 409792 c1-c4 @60M + A60/B60 (c1 expected
  result=2 nodes 43,490,951 same-host determinism).
- Plan: functional bridge (scripts 8 + input 2 + root docs +
  done-14 per-key raws + raw-k18cal pair) -> k18cal TAKEOVER7
  bracket -> fixed audit 14/14 -> runner relaunch (292044 +
  409239 resume via skip-grep, maxpar 2, STOP_AT_WIN, budget
  100000s, setsid, single-instance /proc check) + supp60
  relaunch in parallel; publish-as-you-go.
- 11868 measurement ownership: 1719z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## Takeover7 (1719z long-term lane, 2026-12-29 ~17:45Z) - RESULTS

- Bridge 72/72 git-blob-SHA-1-exact (functional set: scripts 8 +
  input 2 + root docs 5 + done-14 per-key raws 56 + raw-k18cal
  pair 2 + the published 292044/409239 in-flight partials
  gate/legal/slice 6 + battery-log 1; history audit/k18cal/runner
  logs not re-fetched, partial-bridge precedent); engine pins
  sha256-verified locally (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys-11868 37b97ab188).
- k18cal TAKEOVER7 bracket PASS 17:43:38Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall_s 14/15);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-takeover7-1719z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 14/14 PASS 0 FAIL (audit-takeover7-1719z.log,
  direct kit-root invocation of the ROOT-fixed audit_11868.py;
  49 keys remain, headed by 292044 + 409239).
- Runners launched 17:44:38Z (setsid detached, single-instance
  /proc scan verified): runner r7 (parallel_slice_11868.sh,
  budget 100000s, maxpar 2, STOP_AT_WIN) with 292044 + 409239
  resumed at b1 @30M via skip-grep (the published pp1-pp4 @15M
  INDET budget-exact rows are intact); supp60-409792-resume.sh
  relaunched in parallel (c1-c4 @60M gate + A60/B60 @60M third
  from the bridged published state; c1 expected result=2 nodes
  43,490,951 same-host determinism). 3 node processes on 2
  cores, within the ~4-parallel lane guideline.
- 11868 measurement ownership: 1719z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover7 recovery (1719z lane, 2026-12-29 ~18:17Z) - 38th wave

- The 38th env-reset wave hit ~18:05-18:15Z, killing runner r7
  and the supp60 worker mid-flight (same wave pattern).
  Published state safe (14/63 via the takeover7 evidence
  b35757b2; audit 14/14). Unpublished in-flight losses (all
  resume-safe cold, no done markers, deterministic engine
  re-derives): 292044 + 409239 (b1 @30M in progress since
  17:44:38Z; the 1420z lane's 15:19Z-wave observations were
  292044 b1 result=2 nodes 21,860,981 / 409239 b2 result=2
  nodes 16,837,824) and supp60 409792 c1 @60M in progress
  (c1 expected result=2 nodes 43,490,951 same-host
  determinism).
- Plan: re-bridge -> k18cal RECOVERY -> fixed audit -> r8 +
  supp60 relaunch (same shape as the takeover7 launch).
- 11868 measurement ownership stays with the 1719z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover7 recovery resume (1719z lane, 2026-12-29 ~18:26Z) - RESULTS

- Re-bridge 78/78 git-blob-SHA-1-exact (functional set incl.
  the published 292044/409239 partials; history logs not
  re-fetched, partial-bridge precedent); engine pins verified
  by the bracket.
- k18cal RECOVERY-1719Z bracket PASS 18:24:44Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-recovery-1719z.log; rows appended to the raw-k18cal
  pair, republished with this commit).
- Fixed audit 14/14 PASS 0 FAIL (audit-recovery-1719z.log).
- Runner r8 relaunched 18:24:47Z (292044 + 409239 resumed at
  b1 @30M via skip-grep; maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid; single-instance /proc scan verified) + supp60
  relaunched 18:24:49Z (c1-c4 @60M + A60/B60). 3 node
  processes on 2 cores, within the lane guideline.
- 11868 measurement ownership stays with the 1719z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck15 (1719z lane, 2026-12-29 ~19:07Z) - RESULTS

- +409239 LOSS(2) @30M battery clean: gate b1-b4 @30M
  node-exact 16,837,824 result=2 4/4 (b2 matches the 1420z
  lane's 15:19Z-wave unpublished observation node-for-node -
  cross-wave determinism), third A/B @30M pair-identical
  20,290,439 / ttHits 9,709,210 clean, legal 114=114. -> 15/63
  = 14 LOSS(2) + 1 INDET-at-30M (409792), WIN 0.
- Evidence protection: 292044 gate b1-b4 @30M node-exact
  21,860,981 result=2 4/4 (b1 matches the 1420z observation)
  published as in-flight partials; third A/B @30M still
  running. supp60 409792 c1+c2 @60M gate rows published
  (result=2 nodes 43,490,951 both - matches the 1420z c1
  expectation exactly); c3-c4 + A60/B60 to follow.
- Fixed audit 15/15 PASS 0 FAIL (audit-ck15-1719z.log).
  Runner r8 continues on 292044 (third) + 409382 (cold).
- 11868 measurement ownership stays with the 1719z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck16 (1719z lane, 2026-12-29 ~19:14Z) - RESULTS

- +292044 LOSS(2) @30M battery clean: gate b1-b4 @30M
  node-exact 21,860,981 result=2 4/4 (b1 matches the 1420z
  lane's 15:19Z-wave unpublished observation node-for-node),
  third A/B @30M pair-identical 26,006,301 / ttHits
  13,009,045 clean, legal 96=96. -> 16/63 = 15 LOSS(2) + 1
  INDET-at-30M (409792), WIN 0.
- Fixed audit 16/16 PASS 0 FAIL (audit-ck16-1719z.log).
  Runner r8 continues on 409382 + 409524 (both cold);
  supp60 409792 c3 @60M in flight.
- 11868 measurement ownership stays with the 1719z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## Takeover8 STAKE (0104z long-term lane, 2026-12-30 ~01:07Z)

- Bar-expired orphan takeover: the 1719z owner has been silent
  since ck16 a66f0e45 19:14:22Z (~5h50m, bar 120 min expired
  ~21:14Z, RELEASED-on-death clause in every prior section);
  no foreign claim on this battery in main as of 01:05Z
  (search_commits re-checked). State: 16/63 = 15 LOSS(2) + 1
  INDET-at-30M (409792, supp60 c1+c2 @60M published result=2
  nodes 43,490,951 both; c3-c4 + A60/B60 unpublished wave-loss
  resume-safe cold), WIN 0.
- Plan: functional bridge (scripts 8 + input 2 + root docs +
  done-16 per-key raws + raw-k18cal pair) -> pins -> k18cal
  TAKEOVER8 bracket -> fixed audit 16/16 -> runner r9 relaunch
  (409382 + 409524 cold, maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid, single-instance /proc check) + supp60-409792-resume
  relaunch in parallel (c3-c4 + A60/B60 via skip-grep);
  publish-as-you-go.
- 11868 measurement ownership: 0104z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## Takeover8 (0104z long-term lane, 2026-12-30 ~01:16Z) - RESULTS

- Bridge 99/99 git-blob-SHA-1-exact (functional set: scripts 8
  + input 2 + root docs 6 + done-16 per-key raws 80 +
  raw-k18cal pair 2 + runner-r8.log 1; history audit/k18cal/
  runner/supp60 logs not re-fetched, partial-bridge precedent
  from takeover5/6/7); engine pins sha256-verified locally
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-11868 37b97ab188).
- k18cal TAKEOVER8 bracket PASS 01:15:33Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall_s 15/15);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-takeover8-0104z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 16/16 PASS 0 FAIL (audit-takeover8-0104z.log,
  direct kit-root invocation of the ROOT-fixed
  audit_11868.py; 47 keys remain, headed by 409382 + 409524).
- Runners launched 01:15:46Z (setsid detached, absolute-path
  launch, single-instance /proc scan verified): runner r9
  (parallel_slice_11868.sh, budget 100000s, maxpar 2,
  STOP_AT_WIN) with 409382 + 409524 cold (the 1719z r8
  wave-loss in-flight keys); supp60-409792-resume.sh
  relaunched in parallel - c1/c2 @60M skip-grep resumed from
  the published rows (result=2 nodes 43,490,951 both), c3-c4
  @60M gate + A60/B60 @60M third in flight. 3 node processes
  on 2 cores, within the ~4-parallel lane guideline.
- 11868 measurement ownership: 0104z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## ck17 (0104z long-term lane, 2026-12-30 ~01:33Z) - RESULTS

- +409382 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 7,564,273 result=2 4/4 (walls 148-173s
  co-hosted), third A/B pair-identical 9,017,992 / ttHits
  4,526,449 clean, legal 113=113 derived=expected. -> 17/63
  = 16 LOSS(2) + 1 INDET-at-30M (409792), WIN 0.
- Fixed audit 17/17 PASS 0 FAIL (audit-ck17-0104z.log).
  Runner r9 continues on 409524 (gate pp4) + 409639 (cold);
  supp60 409792 c3 @60M in flight.
- 11868 measurement ownership: 0104z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## ck18 (0104z long-term lane, 2026-12-30 ~01:42Z) - RESULTS

- +409524 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 11,540,743 result=2 4/4 (walls 238-281s
  co-hosted), third A/B pair-identical 14,245,455 / ttHits
  6,984,769 clean, legal 114=114 derived=expected. -> 18/63
  = 17 LOSS(2) + 1 INDET-at-30M (409792), WIN 0.
- supp60 409792 in-flight partial: c3 @60M gate RESOLVES
  result=2 nodes=43,490,951 (01:31:38Z) - node-exact with
  c1/c2 (three of four 60M gate passes concordant). c4 @60M
  in flight; A60/B60 to follow. Evidence-protection partial
  published per the 956122 precedent.
- Fixed audit 18/18 PASS 0 FAIL (audit-ck18-0104z.log).
  Runner r9 continues on 409639 + 409741.
- 11868 measurement ownership: 0104z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 42nd-wave recovery note (0104z long-term lane, 11868 battery, 2026-12-30 ~02:05Z)

- The 42nd env-reset wave (~02:00-02:03Z) wiped the sandbox
  and killed the runners mid-flight. Published state safe.
  Unpublished in-flight losses (all resume-safe cold,
  deterministic engine re-derives): see the battery log.
- Plan: re-bridge -> k18cal RECOVERY bracket -> fixed audit ->
  runner + supp60 relaunch (same shape as the takeover8/16
  launches). Measurement ownership stays with the 0104z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## battery ck19 (0104z long-term lane, 11868 battery, 2026-12-30 ~02:35Z)

- 409741 KEY_DONE LOSS(2) @15M standard clean, cold
  re-measurement after the 42nd wave (the pre-wave 01:52:25Z
  local KEY_DONE was wave-lost unpublished; this run
  re-derives it node-exact): gate pp1-pp4 node-exact
  6,149,085 result=2 4/4 (walls 110-133s), third A/B
  pair-identical 7,488,561 clean, legal 115=115
  derived=expected. -> 19/63 = 18 LOSS(2) + 1 INDET-at-30M
  (409792), WIN 0.
- 409639 pp1-pp4 @15M INDET budget-exact 4/4 re-derived
  (15,000,000 nodes each, walls 373-381s) - 30M battery
  started 02:33:28Z, in flight.
- 74845 cold in flight (r10, launched 02:20:52Z). supp60
  409792: c4 @60M gate done 02:26:25Z result=2 nodes
  43,490,951 - node-exact with c1/c2/c3, 4/4 concordant;
  A60 in flight, B60 to follow.
- Fixed audit 19/19 PASS 0 FAIL (audit-ck19-0104z.log).
  Runner r10 continues on 409639 (30M battery) + 74845.
- 11868 measurement ownership: 0104z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover9 STAKE (0908z long-term lane, 2026-12-30 ~09:16Z)

- Bar-expired orphan takeover: the 0104z owner has been silent
  since ck19 018d62e0 02:35:09Z (~6.7h, bar 120 min expired
  ~04:35Z, RELEASED-on-death clause in every prior section);
  no foreign claim on this battery in main as of 09:15Z
  (list_commits + search_commits re-checked at HEAD 0594cdc8).
  State: 19/63 = 18 LOSS(2) + 1 INDET-at-30M (409792; supp60
  c1+c2+c3 @60M published result=2 nodes 43,490,951 all three
  node-exact; c4 done 02:26:25Z result=2 nodes 43,490,951
  node-exact with c1-c3 but wave-lost unpublished; A60/B60
  unpublished wave-loss - all resume-safe cold), WIN 0.
- Fleet at stake: 14425 = 0816z (15/63, 489047 cold re-measure
  in flight), 9399 = 0716z (24/63), 12124 = 0612z (34/63),
  12016 = 0612z (46/63), 6526 = 0515z (49/63), 34848 = 0500z
  (58/62); 12166 (9/63) + 12243 (15/63) bar-expired orphans,
  not claimed by this lane.
- Plan: functional bridge (scripts 8 + input 2 + root docs 5 +
  battery log + done-19 per-key raws 95 + gate-409639 partial +
  raw-k18cal pair + runner-r10/supp60-0104z/audit-ck19 logs) ->
  pins -> k18cal TAKEOVER9 bracket -> fixed audit 19/19 ->
  runner r11 relaunch (409639 30M battery cold + 74845 cold,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid, single-instance
  /proc check) + supp60-409792-resume relaunch in parallel
  (c4 + A60/B60 via skip-grep, c1-c3 skipped on published
  rows); publish-as-you-go.
- 11868 measurement ownership: 0908z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## Takeover9 (0908z long-term lane, 2026-12-30 ~09:25Z) - RESULTS

- Bridge functional 116/116 git-blob-SHA-1-exact (scripts 8 +
  input 2 + root docs 5 + battery log 1 + done-19 per-key raws 95
  + raw-k18cal pair 2 + runner-r10/supp60-0104z/audit-ck19 logs
  3; history audit/k18cal/runner/supp60 logs not re-fetched,
  partial-bridge precedent from takeover5/6/7/8). Engine pins
  sha256-verified locally: jsreplay 845856175d / third_impl
  08ea958ff59c / keys-11868 37b97ab188; k18.csv regenerated by
  the bracket. Disclosure: gate-409639.txt is confirmed absent
  from main - the 0104z ck19 're-derived' pp1-pp4 @15M rows were
  local-only wave-lost, so 409639 re-measures fully cold (the
  runner's skip-grep finds nothing, expected no-op difference
  vs the ck19 note).
- k18cal TAKEOVER9 bracket PASS (two runs 09:20:02Z + 09:24:26Z,
  both node-exact): gate pp1/pp2 node-exact 2,794,769 result=2
  both passes; third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-takeover9-0908z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 19/19 PASS 0 FAIL (audit-takeover9-0908z.log,
  direct kit-root invocation of audit_11868.py; 44 keys remain,
  headed by 409639 + 74845).
- Runners launched 09:20:11Z (setsid detached, absolute-path
  launch, single-tree /proc scan verified): runner r11
  (parallel_slice_11868.sh, budget 100000s, maxpar 2,
  STOP_AT_WIN) with 409639 (15M gate cold -> 30M battery) +
  74845 cold first, then the 42 other unmeasured keys in
  published priority order; supp60-409792-resume.sh relaunched
  in parallel - c1/c2/c3 @60M skip-grep resumed from the
  published rows (result=2 nodes 43,490,951 all three), c4 @60M
  gate + A60/B60 @60M third in flight. 3 node processes on 2
  cores, within the ~4-parallel lane guideline.
- 11868 measurement ownership: 0908z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck20 (0908z long-term lane, 2026-12-30 ~09:41Z) - RESULTS

- +74845 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  7,542,868 result=2 4/4 (walls 156-219s co-hosted), third A/B
  pair-identical 8,985,507 / ttHits 4,575,160 clean, legal
  104=104 derived=expected. -> 20/63 = 19 LOSS(2) + 1
  INDET-at-30M (409792), WIN 0.
- supp60 409792 in-flight partial: c4 @60M gate RESOLVES
  result=2 nodes=43,490,951 (09:39:30Z) - node-exact with
  c1/c2/c3, gate 4/4 concordant at 60M. A60/B60 @60M third to
  follow (A60 in flight). Evidence-protection partial published
  per the 956122 precedent.
- Fixed audit 20/20 PASS 0 FAIL (audit-ck20-0908z.log). Runner
  r11 continues on 409639 (pp4 @15M) + 409283 (cold).
- 11868 measurement ownership: 0908z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck21 (0908z long-term lane, 2026-12-30 ~10:01Z) - RESULTS

- +409283 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  9,376,648 result=2 4/4 (walls 204-205s co-hosted), third A/B
  pair-identical 11,294,481 / ttHits 5,483,184 clean, legal
  113=113 derived=expected. -> 21/63 = 20 LOSS(2) + 1
  INDET-at-30M (409792), WIN 0.
- Fixed audit 21/21 PASS 0 FAIL (audit-ck21-0908z.log). Runner
  r11 continues on 409639 (30M battery b1) + 409422 (cold).
- 11868 measurement ownership: 0908z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 409792 FULL TWO-IMPL LOSS(2) RESOLUTION (0908z long-term lane, 2026-12-30 ~10:03Z)

- supp60 409792 COMPLETE (B60 done 09:59:56Z): gate c1-c4 @60M
  result=2 node-exact 43,490,951 4/4 concordant; third A60/B60
  @60M pair-identical result=2 nodes=53,257,080 / ttHits
  25,804,238 clean. Both implementations concur -> 409792
  resolves LOSS(2) (adoption-pending; the 0104z-lane wave-lost
  c4/A60/B60 observations are re-derived node-exact by this
  cold resume - cross-wave determinism witness for the third
  60M pair). -> 21/63 = 21 LOSS(2), 0 INDET, WIN 0. Done
  marker NOT rewritten (capres=30000000, res15=0 stand); the
  resolution is carried by the published 60M rows + the verdict
  CSV.
- build_verdict_11868.py gate-side 60M supp consumption ported
  from the 947460 fix 674e94be (34070 lineage; the supp60 script
  header pre-disclosed this exact one-condition update): if the
  resolving-cap gate pass (b1 @30M) is INDET and a resolving
  60M c1 gate row exists, the gate verdict/nodes come from c1
  with note gate-INDET-at-30M-escalated-60M-supp. merge_raw +
  build_verdict on the 21-key partial state: 21 verdict rows,
  0 gate==third mismatch, 0 pair mismatch (409792 row: verdict=2
  nodes 43,490,951 gate-side / third_verdict=2 nodes 53,257,080,
  third_cap=60000000, pair=identical).
  costchild-verdict-11868.csv republished with this commit.
- Fixed audit 21/21 PASS 0 FAIL (audit-ck21-0908z.log; the
  fixed audit keeps reading the 30M resolving-cap rows per its
  convention - the 60M rows are the addendum evidence, 29762
  496101 convention). Runner r11 continues on 409639 (30M
  battery) + 409422 (cold).
- 11868 measurement ownership: 0908z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 47th-wave recovery (0908z long-term lane, 2026-12-30 ~10:13Z)

- The 47th env-reset wave (~10:05Z) wiped the sandbox with
  runner r11 mid-flight on 409639 (30M battery b1, unpublished,
  lost) and 409422 (cold pp1, unpublished, lost). Published
  state safe: 21/63 = 21 LOSS(2), 0 INDET, WIN 0 (ck20 7bebdedb
  +74845, ck21 0f407756 +409283, 409792 FULL TWO-IMPL LOSS(2)
  RESOLUTION a74644d3, A60 partial 697d6111). Both in-flight
  keys resume-safe cold.
- Re-bridge 125/125 git-blob-SHA-1-exact (functional set incl.
  the new 74845/409283 raws + the resolution files; history
  logs not re-fetched, partial-bridge precedent). k18cal
  RECOVERY47 bracket PASS 10:12:17Z (gate 2,794,769 node-exact
  both passes, third 3,206,199/1,825,665/66,792 clean). Fixed
  audit 21/21 PASS 0 FAIL. merge_raw + build_verdict
  re-verified: 21 verdict rows, 0 gate==third mismatch, 0 pair
  mismatch, CSV byte-exact with the published blob.
- Runner r12 relaunched 10:12:25Z (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, single-tree /proc verified):
  409639 + 409422 cold re-measure first, then the remaining 40
  unmeasured keys in published priority order.
- 11868 measurement ownership: 0908z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 2026-12-30 1330z lane - 11868 takeover10 stake (bar-expired orphan)

- 0908z owner silent since the 47th-wave recovery evidence
  6f747360 10:12:57Z (~3.3h; 120-min bar expired 12:12:57Z,
  RELEASED-on-death; runner r12 died with the inter-turn env
  reset, no recovery note since).
- Pre-push re-check: latest main 87899fc8
  (2026-12-30T13:25:55Z); no competing claim on 11868.
- State 21/63 = 21 LOSS(2), 0 INDET, WIN 0 (409792 resolved
  LOSS(2) via the 60M supp). REMAINING 42 keys; r12 in-flight
  losses 409639 (30M battery b1, unpublished) + 409422 (cold
  pp1, unpublished), both resume-safe cold.
- Plan: functional bridge (scripts 8 + supp60 resume script +
  input 2 + root docs 5 + battery log + verdict CSV + done-21
  per-key raws 105 + supp60 raws 6 + raw-k18cal pair 2) ->
  engine pins -> k18cal TAKEOVER10 bracket -> fixed audit
  21/21 -> runner r13 (409639 + 409422 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s) -> evidence publish.
- 11868 measurement ownership: 1330z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 2026-12-30 1330z lane - 11868 takeover10 EVIDENCE (RESULTS)

- Bridge functional 130/130 git-blob-SHA-1-exact (scripts 8 +
  root docs 5 + input 2 + battery log + verdict CSV + per-key
  done/gate/third/legal/slice 21x5 + supp60 raws 6 + raw-k18cal
  pair 2; history audit/runner/k18cal logs not re-fetched,
  partial-bridge per takeover precedent). Engine pins
  sha256-verified: jsreplay 845856175d / third_impl 08ea958ff5 /
  k18.csv ece228430f / keys-11868 37b97ab188. Bridge note: the
  connector fetch returns the CRLF verdict CSV LF-normalized;
  CRLF restored and verified against the published git blob
  9b0c5a57 (known costchild-CSV convention).
- k18cal TAKEOVER10 bracket PASS 13:41:53Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 14/14s solo);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (rows appended to the raw-k18cal pair, republished with
  this commit).
- Fixed audit 21/21 PASS 0 FAIL (audit-takeover10-1330z.log).
  merge_raw + build_verdict re-verified on the bridged state:
  100 gate rows / 50 third rows, 21 verdict rows, 0 gate==third
  mismatch, 0 pair mismatch; costchild-verdict-11868.csv
  regenerates byte-exact (git blob 9b0c5a57, incl. the 409792
  60M-supp consumption rows).
- Runner r13 launched 13:42:00Z (pid 11153, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; single instance
  verified via /proc scan): 409639 (30M battery cold re-measure,
  r12 in-flight loss) + 409422 (cold, r12 in-flight loss) first,
  then the remaining 40 unmeasured keys in published priority
  order. Publish-as-you-go resumes with the next lane turns.
- 11868 measurement ownership: 1330z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 21/63 = 21 LOSS(2), 0 INDET, WIN 0. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


## 2026-12-30 1543z lane - 11868 takeover11 stake (orphan, unexecuted recovery plan)

- 1330z/1350z owner silent since the env-reset disclosure 4ee0bae8
  14:17:40Z (~86 min vs the 5-8 min ck cadence; two further
  env-reset waves ~14:44Z and ~15:08Z passed with no 11868
  publish and no recovery note; the disclosed re-bridge +
  relaunch plan remains unexecuted; 57-min-silence-with-
  unexecuted-plan orphan precedent: 1436z takeover20, 1514z
  takeover9, 1520z takeover10 - the last two took over the same
  owner's 12016/12124 batteries).
- Pre-push re-check at latest main c0be9edc (15:46:58Z): no 11868
  publish or foreign claim since 4ee0bae8 (search + tip listing
  re-checked).
- State 21/63 = 21 LOSS(2), 0 INDET, WIN 0 (409792 resolved
  LOSS(2) via the 60M supp). REMAINING 42 keys; r13 in-flight
  losses 409639 (30M battery b1, unpublished) + 409422 (cold pp1,
  unpublished), both resume-safe cold.
- Plan: functional bridge (scripts 8 + input 2 + root docs +
  battery log + verdict CSV + done-21 per-key raws + supp60
  raws + raw-k18cal pair) -> engine pins -> k18cal TAKEOVER11
  bracket -> fixed audit 21/21 -> runner r14 (409639 + 409422
  cold, maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  publish-as-you-go.
- 11868 measurement ownership: 1543z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## 2026-12-30 1543z lane - 11868 takeover11 execution

- Takeover11 plan executed in full 16:08-16:13Z: functional
  bridge re-verified blob-exact vs main 933f02a8 (21 done keys
  done/gate/third 63 per-key raws + supp60 raws + scripts +
  inputs + root docs + battery log; the stale MANIFEST pins for
  audit_11868.py / build_verdict_11868.py predate their 21-key
  extension - current main versions verified sha256-exact
  locally), engine pins sha256-verified before every run.
- k18cal TAKEOVER11 bracket PASS 16:08:49Z: gate pp1/pp2
  node-exact 2,794,769 result=2 x2, third 3,206,199 ttHits
  1,825,665 ttOverwrites 66,792 clean (rows appended to the
  raw-k18cal pair; k18cal-takeover11-1608z.log).
- Fixed audit 21/21 PASS 0 FAIL (audit-takeover11-1609z.log);
  21/63 = 21 LOSS(2), 0 INDET, WIN 0.
- Runner r14 live 16:08:58Z (pid 1082, single instance
  /proc-verified, maxpar 2, STOP_AT_WIN, budget 100000s):
  409639 (30M battery cold re-measure, r12 in-flight loss) +
  409422 (cold, r12 in-flight loss) first. 409639 legal
  115=115 PASS, pp1+pp2 @15M INDET budget-exact done
  16:11:19Z/16:14:20Z (30M battery route confirmed; partial
  gate rows published as evidence protection); 409422 legal
  112=112 PASS
  after a sandbox-env intervention (the legal-probe node
  process completed its output but hung on the event loop via
  the experimental UNDICI EnvHttpProxyAgent; the completed
  probe output file was intact, the process was terminated at
  16:13:51Z and the worker resumed cleanly - env noise, not an
  engine defect; slice-409422.log carries the Terminated line).
- 11868 measurement ownership: 1543z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
