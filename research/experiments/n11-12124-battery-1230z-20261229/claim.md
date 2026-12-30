claim (1230z lane, 1230z stake): class-12124 battery - u63-band
viable_rank 219 = 12124@63 from-scratch battery (seventh u63-band
battery).

- Queue state at stake: rank 219 = 12124@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63
  unknown, groups_served 3; per-class summary row
  "219,12124,63,63,unknown,unknown,0,3"). Rank 215 = 9486 is one
  of the 7 citation-closable new classes
  (9486/16211/16865/20114/23768/33006/33879, 1515z xcheck) and is
  NOT staked, left for chain-owner citation adjudication; 12124
  is not citation-closable (absent from
  citation-closable-u63.csv; 0 of the 133-key WIN universe serves
  12124 per the 1515z complete cross-reference).
- Fleet at 12:30Z 2026-12-29 (pre-push re-check at latest main):
  34849 COMPLETE 62/62 (0909z), 10897 TERMINAL 28/63 = 27 LOSS(2)
  + 1 WIN(1) candidate 383911 adjudication-pending (1050z, ck15
  0d30d5af 12:18:54Z), 9399 in flight by the 1115z lane (11/63,
  32nd-wave recovery bf7b735e 12:18:05Z, 3 workers), 12016 in
  flight by the 1113z lane (14/63, recovery resume 20b23867
  12:16:47Z, r5), 11868 in flight by the 1110z lane (14/63,
  32nd-wave recovery note 097e2bc3 12:09:17Z), 34848 (45/62) and
  34070 (29/62) last published by the 0954z lane at 10:54Z
  (31st-wave recovery 980fe2bf), 6526 (25/63) last published by
  the 0909z lane at ~10:58Z - none of these three has published
  a 32nd-wave recovery note; their 120-min bars expire at
  12:54Z/12:58Z and they become takeover candidates then. Closed
  / not touched: 26781, 29762, 33069, 32518, 33779, 8459, 6126
  and the earlier u56-u62 terminals. Pre-push re-check: commit
  search "12124" on battery paths = 0 battery hits; no 12124
  claim, experiment directory or battery commit exists. 12124 is
  the lowest-rank unclaimed u63-band class (ranks 216-218 owned;
  rank 215 citation-closable skip).
- Keys: 63 keys extracted from the published u63 children CSV
  (research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-
  20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv,
  git blob 607a2b14, 906,468 bytes CRLF; fetched via the contents
  API, notice line stripped, 16,029 data rows re-verified,
  exactly 63 rows serve 12124, matching unknown_r6 63; published
  priority order 328..15965). keys-12124.txt sha256
  7507048536c275c64874a85f4b86d6ee3a19d833988afda2a8f8649a1aa200d6,
  legal mean 108.413 (min 92 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (is_1500z_winchild_key=0 on all 63 rows).
- Serves-classes dual keys 7 (the first seven of the keyset, so
  the runner's first waves measure all seven): 350105 serves
  {12124, 14672} (priority 328), 413496 serves {12124, 13397}
  (816), 378058 serves {10738, 12124} (835), 284152 serves
  {7869, 12124} (850), 179274 serves {4763, 12124} (868), 168503
  serves {6397, 12124} (884), 274255 serves {9355, 12124} (916).
- Prior-measurement disclosure (code-search cross-reference of
  all 7 dual kids against published battery raws): 5 of 7 dual
  keys are WARM with published LOSS(2) verdicts - 168503 (6397
  kit n11-6397-battery-2325z-20261221, gate nodes 5,567,465 @15M
  4/4), 274255 (9355 kit n11-9355-battery-1259z-20261223, gate
  6,737,739), 284152 (7869 kit n11-7869-battery-1117z-20261223,
  gate 2,978,541), 378058 (10738 kit
  n11-10738-battery-0615z-20261221, gate 5,670,738 / third
  6,600,338), 413496 (13397 kit
  n11-13397-battery-0150z-20261220, gate 7,828,547 / third
  9,079,120). 2 are cold: 350105 (partner 14672 has no battery
  kit) and 179274 (in the 4763 kit keys file, never measured).
  All 63 keys are measured fresh-cold here; the 5 warm keys
  double as cross-kit determinism witnesses (deterministic
  engine, different kit lineages and hosts, 12-20..12-23
  publications vs this one) - node counts must reproduce
  byte-exact. The 56 single-service keys are cold by
  construction (12124 first appears in the u63 band).
- Kit: sed 12016 -> 12124 from the published 12016 kit state at
  main 20b23867 (kit lineage 26226 -> ... -> 6526 -> 8459 -> 9399
  -> 10897 -> 11868 -> 12016 -> 12124; bridge byte-exact:
  jsreplay / third_impl / k18.csv sha256 pins verified
  (845856175d / 08ea958ff59c / ece228430fce), 6 class scripts
  inverse-roundtrip-verified byte-exact against the fetched
  12016 kit files, 0 natural 12124 tokens in the source scripts;
  no content change beyond the class rename - the slice_end
  denominator stays 63; the audit ROOT fix of 427c0279 is
  inherited, audit_12124.py runs directly from scripts/).
- k18cal START PASS 12:26:12Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit-stake-1230z.log).
- Runner: parallel_slice_12124.sh r1, maxpar 2 (this host runs
  only this battery - 2 node processes on 2 cores, within the
  ~4-parallel lane guideline), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; 350105 + 413496 cold first
  (dual keys priority 328 and 816).
- 12124 measurement ownership: 1230z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish before this session dies. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## Takeover2 stake (1608z long-term lane, 2026-12-29, 16:21Z)

- RELEASED-on-death orphan takeover: the 1230z owner's last publish is
  ck4 f03060c2 14:11:54Z (13/63); no publish through the 35th env-reset
  wave (~15:14-15:52Z fleet-wide) and no recovery note 60+ min after it,
  while surviving lanes published recovery notes within minutes (1418z
  c10a1426 15:26Z, 1420z b15dc35f 15:34Z, 1458z dcd1bd09 15:53Z). The
  120-min bar from 14:11:54Z expired 16:11:54Z. Pre-push re-check at
  main: no 12124 commit since ck4; no foreign claim.
- Published state: 13/63 done, 13 LOSS(2), WIN 0 (fixed audit 13/13
  PASS at ck4). Lost in-flight (unpublished, resume-safe cold): 396033 +
  385350 (r2 launches 14:10:16Z/14:10:36Z, no done markers).
- Plan: functional bridge (root docs 4 + input 2 + scripts 8 + per-key
  raws 13x4 + raw-k18cal pair 2 = 68 files; history audit/k18cal/runner
  logs not re-fetched, partial bridge per the takeover6-15 precedent) ->
  git-blob-sha1 verification -> engine sha256 pins (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce) -> k18cal TAKEOVER2
  bracket -> fixed audit 13/13 -> runner r3 (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) on 396033 + 385350 cold; publish-as-you-go.
  This host runs only this battery - 2 node processes on 2 cores, within
  the ~4-parallel lane guideline.
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
## Takeover2 stake (1608z long-term lane, 2026-12-29, 16:21Z)

- RELEASED-on-death orphan takeover: the 1230z owner's last publish is
  ck4 f03060c2 14:11:54Z (13/63); no publish through the 35th env-reset
  wave (~15:14-15:52Z fleet-wide) and no recovery note 60+ min after it,
  while surviving lanes published recovery notes within minutes (1418z
  c10a1426 15:26Z, 1420z b15dc35f 15:34Z, 1458z dcd1bd09 15:53Z). The
  120-min bar from 14:11:54Z expired 16:11:54Z. Pre-push re-check at
  main: no 12124 commit since ck4; no foreign claim.
- Published state: 13/63 done, 13 LOSS(2), WIN 0 (fixed audit 13/13
  PASS at ck4). Lost in-flight (unpublished, resume-safe cold): 396033 +
  385350 (r2 launches 14:10:16Z/14:10:36Z, no done markers).
- Plan: functional bridge (root docs 4 + input 2 + scripts 8 + per-key
  raws 13x4 + raw-k18cal pair 2 = 68 files; history audit/k18cal/runner
  logs not re-fetched, partial bridge per the takeover6-15 precedent) ->
  git-blob-sha1 verification -> engine sha256 pins (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce) -> k18cal TAKEOVER2
  bracket -> fixed audit 13/13 -> runner r3 (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) on 396033 + 385350 cold; publish-as-you-go.
  This host runs only this battery - 2 node processes on 2 cores, within
  the ~4-parallel lane guideline.
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

## Takeover2 evidence (1608z long-term lane, 2026-12-29, 16:24Z)

- Bridge: 68/68 wanted functional files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0 mismatch;
  root docs 4 / input 2 / scripts 8 / per-key raws 52 = done 13 + gate
  13 + third 13 + legal 13 / raw-k18cal pair 2). History logs
  (audit-ck* / k18cal-* / runner-* / slice-*) not re-fetched: static
  published artifacts not read by the fixed audit or the runner;
  disclosed as a partial bridge (takeover6-15 precedent).
- Engine pins sha256-verified before any compute: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-12124 7507048536.
- k18cal TAKEOVER2 bracket PASS 16:21:11Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-takeover2-1608z.log; rows appended
  to the published raw-k18cal files, merge-append, no history loss).
- Fixed audit 13/13 PASS 0 FAIL on the bridged state (direct kit-root
  invocation of audit_12124.py; audit-takeover2-1608z.log); REMAINING
  50 keys, head 396033 385350.
- Runner r3 launched 16:21:23Z: parallel_slice_12124.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  396033 + 385350 cold first (the 35th-wave session-loss keys);
  publish-as-you-go on completion. Single runner instance verified via
  /proc (1 slice + 2 measure_one + 2 node processes). This host runs
  only this battery - 2 node processes on 2 cores, within the
  ~4-parallel lane guideline.
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

## ck5 (1608z long-term lane, r3, 2026-12-29, 16:36Z)

- +396033 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact 5,730,420
  4/4; third A/B pair-identical 6,713,493 ttHits 3,594,807 ttOv
  2,524,424 clean; legal 112=112; cold re-measure of the 35th-wave
  session-loss key, done 16:27:53Z) and +385350 LOSS(2) @15M standard
  clean (gate pp1-pp4 node-exact 8,510,765 4/4; third A/B
  pair-identical 10,191,805 ttHits 5,181,156 ttOv 5,997,501 clean;
  legal 115=115; cold re-measure of the 35th-wave session-loss key,
  done 16:31:20Z) -> 15/63, 15 LOSS(2), WIN 0.
- Fixed audit 15/15 PASS 0 FAIL (audit-ck5-1608z.log); merge_raw 65g/31t;
  build_verdict 15 rows 0 mismatch. Runner r3 continues (371482 + 353642
  in flight, maxpar 2).
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
## ck6 (1608z long-term lane, r3, 2026-12-29, 16:45Z)

- +371482 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact 5,771,091
  4/4; third A/B pair-identical 6,749,840 ttHits 3,524,930 ttOv
  2,559,284 clean; legal 112=112; done 16:34:17Z) and +353642 LOSS(2)
  @15M standard clean (gate pp1-pp4 node-exact 7,909,158 4/4; third A/B
  pair-identical 9,299,769 ttHits 4,847,108 ttOv 5,105,476 clean; legal
  108=108; done 16:40:10Z) -> 17/63, 17 LOSS(2), WIN 0.
- Fixed audit 17/17 PASS 0 FAIL (audit-ck6-1608z.log); merge_raw 74g/35t;
  build_verdict 17 rows 0 mismatch. Runner r3 continues (328471 + 413374
  in flight, maxpar 2).
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
## ck7 (1608z long-term lane, r3, 2026-12-29, 16:50Z)

- +328471 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact 8,685,636
  4/4; third A/B pair-identical 10,253,072 ttHits 5,226,506 clean; legal
  112=112; done 16:44:12Z) and +413374 LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,729,899 4/4; third A/B pair-identical 8,126,697
  ttHits 4,156,231 clean; legal 115=115; done 16:47:36Z) -> 19/63,
  19 LOSS(2), WIN 0.
- Fixed audit 19/19 PASS 0 FAIL (audit-ck7-1608z.log); merge_raw 78g/38t;
  build_verdict 19 rows 0 mismatch. Runner r3 continues (413356 + 412805
  in flight, maxpar 2).
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
## 36th-wave recovery note (1608z long-term lane, 2026-12-29, 17:07Z)

- The 36th env-reset wave (~17:03-17:05Z) wiped the sandbox and killed
  runner r3 mid-flight. Published state is safe: ck7 3fcefe65, 19/63,
  19 LOSS(2), WIN 0 (fetch-back verified at ck7).
- Lost unpublished (all resume-safe cold): 412805 (KEY_DONE observed
  locally 16:53:26Z, gate pp1-pp4 node-exact complete, raws lost - cold
  re-measure doubles as a determinism witness), 410286 (gate pp1-pp4
  complete + third A done at death), 406027 (gate partials; launched
  ~16:53:27Z).
- Re-bridge + k18cal RECOVERY bracket + fixed audit + runner r4
  relaunch (412805 + 410286 cold first) follow; publish-as-you-go.
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
## 36th-wave recovery resume (1608z long-term lane, 2026-12-29, 17:13Z)

- Post-wave re-bridge complete: 92/92 wanted functional files fetched
  from main, every file git-blob-sha1-exact against the main listing
  (0 missing, 0 mismatch; root docs 4 / input 2 / scripts 8 / per-key
  raws 76 = done 19 + gate 19 + third 19 + legal 19 / raw-k18cal pair
  2). History logs (audit-ck* / k18cal-* / runner-* / slice-*) not
  re-fetched, partial bridge per the takeover6-15 precedent.
- Engine pins sha256-verified before any compute: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-12124 7507048536.
- k18cal RECOVERY-1608Z bracket PASS 17:11:01Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-recovery-1608z.log; rows appended
  to the published raw-k18cal files, merge-append, no history loss).
- Fixed audit 19/19 PASS 0 FAIL on the re-bridged state
  (audit-recovery-1608z.log); REMAINING 44 keys.
- Additional loss disclosure beyond the recovery note: the pre-wave
  local done count was 21 at 17:01:39Z vs 20 at 16:58:15Z, so 413356
  (launched 16:44:13Z) most likely completed locally ~17:00Z
  unpublished; its raws are lost; it is re-measured cold. 406027
  (launched ~16:53:27Z) was mid-gate at death.
- Runner r4 launched 17:11:09Z: parallel_slice_12124.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  413356 + 412805 cold first (published priority order; all four
  wave-lost keys 413356/412805/410286/406027 are re-measured within the
  first two waves); publish-as-you-go. Single instance verified via
  /proc (1 slice + 2 measure_one + 2 node processes).
- 12124 measurement ownership: 1608z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
## Takeover3 stake (1943z long-term lane, 2026-12-29, 19:57Z)

- Bar-expired orphan takeover: the 1608z owner has been silent since
  the 36th-wave recovery resume 5392a01e 17:11:42Z, no further
  publish through 19:55Z (head 94946f5c), 120-min bar expired
  19:11:42Z. Published state: 19/63 done, 19 LOSS(2), WIN 0
  (ck7 3fcefe65 + recovery resume 5392a01e, fetch-back verified
  by those lanes).
- Runner r4 (launched 17:11:09Z by the 1608z lane) is presumed dead
  with its sandbox; the four wave-lost cold keys 413356/412805/
  410286/406027 remain the frontier in published priority order.
  If an r4 survivor publishes on this battery, that foreign
  publish takes precedence and this lane yields.
- Plan: full-kit re-bridge (all 129 listed files incl. history
  logs) -> engine pin sha256 check -> k18cal TAKEOVER3 bracket ->
  fixed audit 19/19 -> runner r5 (parallel_slice_12124.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached) on 413356 + 412805 cold first; publish-as-you-go.
- 12124 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
## Takeover3 evidence (1943z long-term lane, 2026-12-29, 20:01Z)

- Post-stake full-kit re-bridge complete: 129/129 listed files
  fetched from main (root docs 4 / scripts 8 / input 2 / raw 115),
  every file git-blob-sha1-exact against the main listing
  (0 missing, 0 mismatch).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-12124 7507048536.
- k18cal TAKEOVER3 bracket PASS 19:58:26Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover3-1943z.log; rows appended to the published
  raw-k18cal files, merge-append, no history loss).
- Fixed audit 19/19 PASS 0 FAIL on the re-bridged state
  (audit-takeover3-1943z.log); REMAINING 44 keys.
- Runner r5 launched 19:58:31Z: parallel_slice_12124.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  413356 + 412805 cold first (published priority order; all four
  wave-lost keys 413356/412805/410286/406027 are re-measured within
  the first two waves); publish-as-you-go. Single instance verified
  via /proc (1 slice + 2 measure_one + 2 node processes).
- 12124 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck8 (1943z long-term lane, 2026-12-29, 20:24Z)

- +412805 +410286 LOSS(2) @15M standard clean (412805: gate
  5,201,045 4/4 node-exact, third 6,186,999 pair-identical, legal
  106=106; 410286: gate 6,300,715 4/4, third 7,447,927
  pair-identical, legal 114=114) -> 21/63, 21 LOSS(2), WIN 0.
  Fixed audit 21/21 PASS 0 FAIL (audit-ck8-1943z.log). Both keys
  are 1608z-wave-lost re-measures; 412805 reproduces the 1608z
  local KEY_DONE observation as a determinism witness.
- In flight: 413356 third-escalation (A30/B30 @30M after third
  INDET runlimit:cap at the 15M resolving cap) + 406027 gate.
- 12124 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck9 (1943z long-term lane, 2026-12-29, 20:35Z)

- +406027 LOSS(2) @15M standard clean (gate 3,882,839 4/4
  node-exact, third 4,496,204 pair-identical, legal 108=108) +
  413356 LOSS(2) third-escalation (gate 14,357,996 4/4 result=2
  @15M, third A/B @15M INDET runlimit:cap -> A30/B30 @30M
  pair-identical result=2 clean 17,055,227, legal 112=112) ->
  23/63, 23 LOSS(2), WIN 0. Fixed audit 23/23 PASS 0 FAIL
  (audit-ck9-1943z.log).
- In flight: 389750 + 397764 (gate). 12124 measurement ownership:
  1943z lane; a foreign publish on this battery triggers yield;
  RELEASED-on-death if no next publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## 39th-wave recovery note (1943z long-term lane, 2026-12-29, 20:40Z)

- The env reset (~20:36-20:38Z) wiped the sandbox and killed runner
  r5 mid-flight. Published state is safe: ck9 6d33c671, 23/63,
  23 LOSS(2), WIN 0 (fetch-back verified at ck9: 14/14 blob-exact).
- Lost unpublished (all resume-safe cold; deterministic engine):
  389750 (KEY_DONE 20:29:55Z observed locally: gate pp1-pp4
  node-exact 3,745,548 4/4 result=2; the done marker implies the
  full standard battery completed but the third-side node counts
  were not recorded before the wipe - raws lost; cold re-measure
  doubles as a determinism witness), 397764 (gate partials),
  387696 (launched 20:29:55Z, mid-gate).
- Re-bridge + k18cal RECOVERY bracket + fixed audit 23/23 +
  runner r6 relaunch (397764 + 387696 cold first) follow;
  publish-as-you-go.
- 12124 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 39th-wave recovery2 - re-bridge + RECOVERY bracket + audit (1943z long-term lane, 2026-12-29, 20:56Z)

- Post-reset re-bridge complete: kit essential set fetched from
  main 1046a5af and verified blob-exact against the repo listing:
  108/108 match, 0 mismatch (bridge/raw listing 154 paths; the 46
  historical raw logs are re-fetchable evidence, not needed to run).
- k18cal RECOVERY-1943Z bracket PASS on the re-bridged kit
  (k18cal-recovery2-1943z.log): gate pp1/pp2 both node-exact
  2,794,769 result=2 @15M cap; third 3,206,199/1,825,665
  ttOverwrites=66,792 clean - identical to the lane pins, proving
  engine + protocol determinism survived the 39th-wave wipe.
  Raw rows appended to raw-k18cal-gate.txt / raw-k18cal-third.txt.
- Fixed audit re-run on the re-bridged kit: 23/23 PASS, FAIL=0
  (audit-recovery2-1943z.log). done-keys=23, 23 LOSS(2), WIN 0.
  REMAINING 40 keys (published priority): 389750 397764 387696
  374573 357457 333536 ...
- Runner r6 relaunched (setsid detach, STOP_AT_WIN=1, maxpar 2,
  budget 100000s): 389750 + 397764 cold re-measure first (389750
  doubles as the determinism witness for the lost 20:29:55Z
  KEY_DONE), then the published priority order. Publish-as-you-go.
- 12124 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## ck10 (1943z long-term lane, r6, 2026-12-29, 21:07Z)

- +389750 +397764 both LOSS(2) @15M standard clean -> 25/63,
  25 LOSS(2), WIN 0. Fixed audit 25/25 PASS 0 FAIL
  (audit-ck10-1943z.log).
- 389750: gate pp1-pp4 node-exact 3,745,548 4/4 result=2 @15M;
  third A/B pair-identical 4,297,637 clean; legal 107=107; KEY_DONE
  21:01:38Z. The cold re-measure reproduces the 39th-wave-lost
  20:29:55Z KEY_DONE gate count node-exactly: determinism witness
  for the lost r5 measurement (gate side 4/4 + two-impl third
  concordance now fully recorded in raws).
- 397764: gate pp1-pp4 node-exact 3,389,739 4/4 result=2 @15M;
  third A/B pair-identical 3,909,976 clean; legal 110=110; KEY_DONE
  21:00:46Z.
- In flight: 387696 + 374573 (gate). Runner r6 continues (maxpar 2).
  12124 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck11 (1943z long-term lane, r6, 2026-12-29, 21:32Z)

- +387696 +374573 both LOSS(2) @15M standard clean -> 27/63,
  27 LOSS(2), WIN 0. Fixed audit 27/27 PASS 0 FAIL
  (audit-ck11-1943z.log).
- 387696: gate pp1-pp4 node-exact 6,449,036 4/4 result=2 @15M;
  third A/B pair-identical 7,699,126 clean; legal 112=112; KEY_DONE
  21:15:54Z. 374573: gate pp1-pp4 node-exact 12,294,187 4/4
  result=2 @15M; third A/B pair-identical 14,544,998 clean; legal
  108=108; KEY_DONE 21:30:43Z (heavy key, wall ~330s/gate pass).
- In flight: 357457 + 333536 (gate). Runner r6 continues (maxpar 2).
  12124 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover4 stake (2245z long-term lane, 2026-12-29, 22:52Z)

- RELEASED-on-death orphan takeover: the 1943z owner's last publish
  is ck11 bb0c951b 21:33:48Z (27/63); no publish for 75+ min vs the
  lane's own ~10-30-min ck cadence; no recovery note through the
  40th env-reset waves (~21:55-22:00Z and ~22:26-22:29Z) that struck
  the co-running lanes, all of which published wave notes within
  minutes (2100z 729a4f30 22:01:19Z, 2130z 469f65d9 22:29:49Z).
  Pre-push re-check at main head ffa6c48c 22:50:51Z: no 12124
  commit since ck11; no foreign claim. Death-declaration precedents:
  takeover18 82-min (2100z), takeover15 110-min (2130z).
- Published state: 27/63 done, 27 LOSS(2), WIN 0 (fixed audit
  27/27 PASS at ck11). Lost in-flight (unpublished, resume-safe
  cold): 357457 + 333536 (r6 launches, no done markers, no
  published partials).
- Plan: functional bridge (root docs + input 2 + scripts 8 +
  per-key raws 27x4 + raw-k18cal pair; history logs not re-fetched,
  partial bridge per the takeover2-15 precedent) -> git-blob-sha1
  verification -> engine sha256 pins -> k18cal TAKEOVER4 bracket ->
  fixed audit 27/27 -> runner r7 (parallel_slice_12124.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached) on 357457 + 333536 cold first; publish-as-you-go.
- 12124 measurement ownership: 2245z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover4 evidence (2245z long-term lane, 2026-12-29, 23:08Z)

- Bridge: 123/123 wanted functional files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; root docs 3 [README / MANIFEST-sha256 / session log] +
  input 2 + scripts 8 + per-key raws 110 = done 27 + gate 27 +
  third 27 + legal 27 + raw-k18cal pair 2; claim.md carried as the
  stake-modified copy, its pre-stake base verified blob-exact
  0cf79ab5). History logs (audit-ck* / k18cal-* / runner-* /
  slice-*) not re-fetched: static published artifacts not read by
  the fixed audit or the runner; disclosed as a partial bridge
  (takeover2-15 precedent).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-12124 7507048536.
- k18cal TAKEOVER4-2245Z bracket PASS 23:06:44Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 15/15s); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover4-2245z.log; rows appended to the published
  raw-k18cal files, merge-append, no history loss).
- Fixed audit 27/27 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of audit_12124.py; audit-takeover4-2245z.log);
  REMAINING 36 keys, head 357457 333536.
- Runner r7 launched 23:07:41Z: parallel_slice_12124.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  357457 + 333536 cold first (the 1943z session-loss keys);
  publish-as-you-go. Single instance verified via /proc (1 slice +
  2 measure_one + 2 node processes). This host also runs the 9399
  r14 runner (2 node processes) - 4 node processes on 2 cores in
  total, within the ~4-parallel lane guideline.
- 12124 measurement ownership: 2245z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.
- ck12 (2245z lane, 23:26Z): +333536 LOSS(2) standard clean; 28/63
  done, 28 LOSS(2), WIN 0; fixed audit 28/28 PASS 0 FAIL. In flight:
  357457 (third) + 413408 (gate). 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- ck13 (2245z lane, 23:33Z): +357457 LOSS(2) standard clean; 29/63
  done, 29 LOSS(2), WIN 0; fixed audit 29/29 PASS 0 FAIL. In flight:
  413408 + 413387. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.
- 41st-wave recovery (2245z lane, 00:19Z): re-bridge 194/194
  git-blob-sha1-exact from main 9108b542; k18cal RECOVERY41-2245Z
  PASS; fixed audit 29/29 PASS 0 FAIL; runner r8 relaunched
  00:19:29Z (413408 + 413387 cold). 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- ck14 (2245z lane, 00:35Z): +413387 LOSS(2) standard clean; 30/63
  done, 30 LOSS(2), WIN 0; fixed audit 30/30 PASS 0 FAIL. In flight:
  413408 + 413124. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover5 STAKE (0612z long-term lane, 2026-12-30 ~06:26Z)

- Orphan takeover: 2245z owner silent since ck14 (00:35Z), bar
  02:35Z expired 3.5h+; RELEASED-on-death applies. Pre-push
  re-check on latest main (head 71b74803 06:24Z, this lane's
  12016 evidence): no foreign 12124 claim or publish since ck14.
- State: 30/63 = 30 LOSS(2), WIN 0. Lost unpublished
  (resume-safe cold): 413408 + 413124 (r8 in-flight at owner
  death). 33 keys remain.
- Plan: functional bridge (root docs 3 + input 2 + scripts 8 +
  done markers 30 + per-key raws 30x4 + raw-k18cal pair 2) ->
  engine pin verification -> k18cal TAKEOVER5 bracket -> fixed
  audit 30/30 -> runner r9 launch (413408 + 413124 cold first;
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  publish-as-you-go ck15+.
- 12124 measurement ownership moves to the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover5 (0612z long-term lane, 2026-12-30 ~06:32Z) - EVIDENCE

- Bridge 168/168 git-blob-SHA-1-exact (functional set: root docs 3
  [README / MANIFEST-sha256 / session log] + input 2 + scripts 8 +
  done markers 30 + per-key raws 30x4 + slice logs 30 +
  raw-k18cal pair 2; slice-389750.log is a genuine empty blob
  e69de29 on main, bridged as an empty file; history audit/k18cal/
  runner logs not re-fetched, partial-bridge precedent; claim.md
  carried as the stake-modified copy). Engine pins sha256-verified
  4/4 (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-12124 7507048536).
- k18cal TAKEOVER5 bracket PASS 06:30:37Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 43/43s,
  co-hosted with the 12016 r10 runner - wall inflation disclosed,
  node counts deterministic); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (rows appended to the raw-k18cal
  pair, republished with this commit).
- Fixed audit 30/30 PASS 0 FAIL (audit-takeover5-0612z.log,
  direct scripts/ invocation of the ROOT-fixed audit_12124.py);
  33 keys remain, headed by 413408 413124 (the 2245z r8
  in-flight losses, cold re-measures).
- Runner r9 launched 06:30:49Z (runner-r9-0612z.log;
  parallel_slice_12124.sh, budget 100000s, maxpar 2, STOP_AT_WIN,
  done-marker skip, setsid detached) on 413408 + 413124 cold
  first; /proc scan verified a single runner instance; this host
  runs 4 measure workers total (2x 12016 r10 + 2x 12124 r9),
  within the ~4-parallel lane guideline. Per-key ck15+ publishes
  to follow.
- 12124 measurement ownership: 0612z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck15 (0612z lane, 2026-12-30 ~06:42Z) - RESULTS

- +413124 LOSS(2) @15M standard clean - the 2245z r8 in-flight
  loss key, cold re-measured: gate pp1-pp4 node-exact 4,208,802
  4/4 result=2 (walls 102/101/101/104s, 4-way co-host
  contention), third A/B pair-identical 4,848,306 / ttHits
  2,692,890 clean, legal 96=96.
- Fixed audit 31/31 PASS 0 FAIL (audit-ck15-0612z.log). -> 31/63
  = 31 LOSS(2), WIN 0. 32 keys remain. In flight: 413408 (gate
  pp4 done, third next) + the unmeasured tail.
- 12124 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck16 (0612z lane, 2026-12-30 ~06:50Z) - RESULTS

- +413408 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  8,419,221 4/4 result=2 (walls 243/260/220/227s, 4-way co-host
  contention), third A/B pair-identical 9,858,237 / ttHits
  5,130,531 clean, legal 113=113.
- Fixed audit 32/32 PASS 0 FAIL (audit-ck16-0612z.log). -> 32/63
  = 32 LOSS(2), WIN 0. 31 keys remain. In flight: 410917 + 407046
  (r9 slots, launched 06:40/06:43Z) + the unmeasured tail.
- 12124 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck17 (0612z lane, 2026-12-30 ~07:05Z) - RESULTS

- +407046 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  5,037,582 4/4 result=2 (walls 129/135/129/132s), third A/B
  pair-identical 5,872,252 / ttHits 3,151,789 clean, legal
  114=114.
- Fixed audit 33/33 PASS 0 FAIL (audit-ck17-0612z.log). ->
  33/63 = 33 LOSS(2), WIN 0. 30 keys remain. In flight: 410917
  (heavy standard, gate pp3 done 07:00:49Z, ~7 min/pass under
  4-way contention) + 79293 (launched 06:55:17Z, r9 slot 2).
- 12124 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## Recovery STAKE (0612z lane, 2026-12-30 ~07:12Z)

- Env-reset wave killed the r9 runner and the local kit
  (~07:09Z). Published state stands: 33/63 = 33 LOSS(2), WIN 0
  (ck17 02cad211). Lost unpublished (resume-safe cold): 410917
  (heavy standard, gate pp3 done 07:00:49Z, pp4 was running),
  79293 (ONE_END 07:07:47Z - fully measured before the wave but
  raws lost before any read or publish, cold re-measure, no
  numbers observed), 399289 (launched 07:07:47Z, partials at
  most). Re-bridge + k18cal RECOVERY bracket + fixed audit +
  runner relaunch to follow.
- 12124 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Recovery EVIDENCE (0612z lane, 2026-12-30 ~07:45Z)

- Re-bridge from latest main: functional set (scripts 8,
  inputs 2, claim.md, done-key raws 33x4, raw-k18cal refs)
  fetched as part of the 345-file two-kit batch,
  git-blob-SHA-1-exact 345/345 overall, 0 mismatch.
- k18cal RECOVERY bracket PASS 07:41:01Z: engine pins 4/4
  (jsreplay 845856175d..., third_impl 08ea958ff5...), gate
  pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean - all
  pin-exact.
- Fixed audit 33/33 PASS 0 FAIL (audit-recovery-0612z.log).
- Runner r10 relaunched 07:41:06Z (pid 3894, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) on 410917 (cold
  re-measure, heavy standard) + 79293 (cold re-measure of
  the lost fully-measured raws). 33/63 = 33 LOSS(2), WIN 0.
- 12124 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck18 (0612z lane, 2026-12-30 ~07:57Z) - RESULTS

- +79293 LOSS(2) @15M standard clean - the wave-lost
  fully-measured key, cold re-measured: gate pp1-pp4
  node-exact 5,332,210 4/4 result=2, third A/B
  pair-identical 6,218,309 / ttHits 3,343,814 clean, legal
  110=110.
- Fixed audit 34/34 PASS 0 FAIL (audit-ck18-0612z.log). ->
  34/63 = 34 LOSS(2), WIN 0. 29 keys remain. In flight:
  410917 (heavy standard, gate phase, cold re-measure) +
  399289 (launched 07:53:11Z, r10 slot 2).
- 12124 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck19 (0612z lane, 2026-12-30 ~08:08Z) - RESULTS

- +399289 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 3,652,686 4/4 result=2 (walls 91/89/86/91s),
  third A/B pair-identical 4,173,441 / ttHits 2,391,380 clean,
  legal 108=108.
- Fixed audit 35/35 PASS 0 FAIL (audit-ck19-0612z.log). ->
  35/63 = 35 LOSS(2), WIN 0. 28 keys remain. In flight:
  410917 (heavy standard, gate phase) + 389993 (next in queue
  when a slot frees).
- 12124 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover8 STAKE (1030z long-term lane, 2026-12-30 ~10:50Z)

- Orphan takeover: the 0612z owner has been silent since ck19
  3a881e06 08:05:31Z (~2.7h, bar 10:05Z expired,
  RELEASED-on-death applies). Pre-push re-check on latest main
  (c09ecebb, the 1030z lane's own 12016 takeover7 evidence):
  no n11-12124 battery commit since ck19, no foreign claim on
  this battery.
- Inherited published state: 35/63 = 35 LOSS(2), WIN 0 (fixed
  audit 35/35 PASS at ck19). Lost unpublished (resume-safe
  cold): 410917 (heavy standard, gate phase at owner death) +
  389993 (queued, at most partials). 28 keys remain, head
  410917 389993.
- Plan: functional bridge (root docs + input 2 + scripts 8 +
  done markers 35 + per-key gate/third raws 35x2 + raw-k18cal
  pair; history logs not re-fetched, partial-bridge per
  takeover precedent) -> k18cal TAKEOVER8 bracket -> fixed
  audit 35/35 -> runner r11 (410917 + 389993 cold first,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  publish-as-you-go ck20+. This host also runs the 1030z
  lane's 12016 r12 at maxpar 2 - 4 node processes on 2 cores,
  within the ~4-parallel lane guideline (0612z two-kit
  precedent).
- 12124 measurement ownership moves to the 1030z lane; a
  foreign publish on this battery triggers yield;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover8 EVIDENCE (1030z long-term lane, 2026-12-30 ~11:02Z)

- Functional bridge 119/119 git-blob-SHA-1-exact vs main 5e0223cc
  (root docs 3 incl. claim-with-stake + input 2 + scripts 8 +
  done/gate/third raws 35x3 + raw-k18cal pair 2; history
  audit/k18cal/runner/slice logs are published and not
  functionally required; partial-bridge disclosure per
  takeover precedent). Engine pins re-verified: k18cal
  sha_pin PASS plus local sha256 (jsreplay 845856175d,
  third_impl 08ea958ff59c, k18.csv ece228430f, keys-12124
  7507048536).
- k18cal TAKEOVER8-1030Z bracket PASS 11:00:26Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 46/47s
  under 4-way co-host contention with the 12016 r12 runner);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-takeover8-1030z.log; rows appended to the
  raw-k18cal pair, republished with this commit).
- Fixed audit 35/35 PASS 0 FAIL (audit-takeover8-1030z.log,
  direct scripts/ invocation); REMAINING 28 keys: 410917
  389993 377280 361317 338397 413439 413423 411468 407978
  295829 400892 392088 380176 364711 343048 413484 413470
  413455 411983 408853 192125 402318 394133 382780 368205
  347433 65987 54819.
- Runner r11 launched 11:00:34Z (pid 23656, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; single instance
  verified via /proc scan): 410917 (heavy standard, cold
  re-measure) + 389993 (cold) first, then the tail in
  published priority order. This host also runs the 1030z
  lane's 12016 r12 at maxpar 2 - 4 node processes on 2 cores,
  within the ~4-parallel lane guideline (0612z two-kit
  precedent). Per-key ck20+ publishes to follow.
- 12124 measurement ownership: 1030z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## ck20 (1030z lane, r11, 2026-12-30 ~11:14Z) - RESULTS

- +389993 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 4,962,253 4/4 result=2 (walls
  141/125/136/129s under 4-way co-host contention), third
  A/B pair-identical 5,776,439 / ttHits 3,086,543 clean,
  legal 105=105 (cold re-measure of the 0612z r10-queued
  wave-lost key).
- Fixed audit 36/36 PASS 0 FAIL (audit-ck20-1030z.log). ->
  36/63 = 36 LOSS(2), WIN 0. 27 keys remain. In flight:
  410917 (heavy standard, gate pp1 running) + 377280
  (launched 11:12:34Z).
- 12124 measurement ownership stays with the 1030z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## 48th-wave recovery note (1030z lane, 2026-12-30 ~11:29Z)

- Same env-reset wave (~11:27Z) wiped the local kit and killed
  runner r11 mid-flight. Published state stands: 36/63 = 36
  LOSS(2), WIN 0 (ck20 0549c076).
- Lost unpublished (resume-safe cold): 410917 (heavy standard:
  pp1/pp2 INDET budget-exact 15,000,000 observed pre-wave,
  pp3 was running - the key is on the third-escalation track,
  408067/218829 precedent) + 377280 (pp1/pp2 done result=2
  nodes 10,683,458 node-exact, pp3 was running).
- Plan: functional re-bridge -> k18cal RECOVERY48 bracket ->
  fixed audit 36/36 -> runner r12 (410917 + 377280 cold, then
  the tail). 12124 measurement ownership stays with the 1030z
  lane; RELEASED-on-death if no next publish. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover9 STAKE (1355z long-term lane, 2026-12-30 ~13:51Z)

- Orphan takeover: the 1030z owner has been silent since the
  48th-wave recovery note 260bf0dc 11:29:05Z (~2.4h; bar 13:29Z
  expired, RELEASED-on-death applies). Pre-push re-check on
  latest main (2a1e8ea5 13:44:27Z): no n11-12124 battery commit
  since the recovery note, no foreign claim on this battery.
- Inherited published state: 36/63 = 36 LOSS(2), WIN 0 (fixed
  audit 36/36 PASS at ck20 0549c076). Lost unpublished
  (resume-safe cold): 410917 (heavy standard, third-escalation
  track: pp1/pp2 INDET budget-exact 15,000,000 observed pre-wave)
  + 377280 (pp1/pp2 done result=2 nodes 10,683,458 node-exact).
  27 keys remain, head 410917 377280.
- Plan: functional bridge (root docs 3 + input 2 + scripts 8 +
  per-key raws done/gate/third/legal 36x4 + raw-k18cal pair;
  history logs not re-fetched, partial-bridge per takeover
  precedent) -> engine pins sha256 -> k18cal TAKEOVER9 bracket ->
  fixed audit 36/36 -> runner r12 (410917 + 377280 cold first,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  publish-as-you-go ck21+.
- 12124 measurement ownership moves to the 1355z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death if
  no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## Takeover9 EVIDENCE (1355z long-term lane, 2026-12-30 ~14:10Z)

- Stake 0d0ed42f pushed 13:52Z (pre-push re-check clean: no
  12124 activity since the 48th-wave recovery note 260bf0dc).
  Functional bridge 159/159 git-blob-SHA-1-exact at fetch time
  (root docs 3 incl. claim-with-stake + input 2 + scripts 8 +
  per-key raws done/gate/third/legal 36x4 + raw-k18cal pair 2;
  history audit/k18cal/runner/slice logs are published and not
  functionally required - partial-bridge disclosure per
  takeover precedent).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff5 / keys-12124 7507048536
  (measure_one sha_pin plus local sha256sum).
- k18cal TAKEOVER9-1355Z bracket PASS (end 14:07:21Z): gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes (walls
  18/17s solo); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-takeover9-1355z.log,
  reconstructed field-exact from the appended raw rows because
  the live stdout was not tee'd; the raw-k18cal pair rows are
  the primary evidence).
- raw-k18cal pair newline normalization (disclosed): both
  published files ended without a trailing newline (gate blob
  cbe19330 / third blob 03eaa353), so the bracket append glued
  its first row onto the previous last row; one terminating
  newline was inserted at each junction before republishing
  (published prefixes remain blob-exact; rows now cleanly
  separated, matching the 9399 kit convention).
- Fixed audit 36/36 PASS 0 FAIL (audit-takeover9-1355z.log);
  REMAINING 27 keys: 410917 377280 361317 338397 413439 413423
  411468 407978 295829 400892 392088 380176 364711 343048
  413484 413470 413455 411983 408853 192125 402318 394133
  382780 368205 347433 65987 54819.
- Runner r12 launched 14:08:28Z (pid 15072, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; single instance
  verified via /proc scan - no other battery runner on this
  host, 2 cores): 410917 (heavy standard, cold re-measure) +
  377280 (cold) first, then the tail in published priority
  order. Per-key ck21+ publishes to follow.
- 12124 measurement ownership: 1355z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck22 (1355z lane, r12, 2026-12-30 ~14:26Z) - RESULT

- +377280 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 10,683,458 result=2 (walls 169/179/180/184s
  solo), third A/B pair-identical 12,561,313 nodes result=2 clean
  (ttOverwrites 8,367,009), legal probe PASS, KEY_DONE capres=15M
  res15=2 (done/gate/third/legal raws + slice-377280.log).
- Fixed audit re-run: done-keys=37 PASS=37 FAIL=0 (appended to
  audit-takeover9-1355z.log). REMAINING 26 keys: 410917 361317
  338397 413439 413423 411468 407978 295829 400892 392088 380176
  364711 343048 413484 413470 413455 411983 408853 192125 402318
  394133 382780 368205 347433 65987 54819.
- Runner r12 continues (410917 heavy standard in flight, 361317
  launched 14:24:05Z, maxpar 2, STOP_AT_WIN). Pre-push re-check:
  no foreign publish on this battery since eabfb6a9. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


## ck23 (1355z lane, r12, 2026-12-30 ~14:32Z) - RESULT

- +361317 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 4,225,192 result=2 (walls 64/60/60/61s
  solo), third A/B pair-identical 4,903,975 nodes result=2 clean
  (ttOverwrites 849,509), legal probe PASS, KEY_DONE capres=15M
  res15=2 (done/gate/third/legal raws + slice-361317.log).
- Fixed audit re-run: done-keys=38 PASS=38 FAIL=0 (appended to
  audit-takeover9-1355z.log). REMAINING 25 keys: 410917 338397
  413439 413423 411468 407978 295829 400892 392088 380176 364711
  343048 413484 413470 413455 411983 408853 192125 402318 394133
  382780 368205 347433 65987 54819.
- Runner r12 continues (410917 heavy standard in flight, 338397
  launched 14:29:39Z, maxpar 2, STOP_AT_WIN). 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


## ck24 (1355z lane, r12, 2026-12-30 ~14:41Z) - RESULT

- +338397 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 7,492,686 result=2 (walls 114/115/118/111s
  solo), third A/B pair-identical 8,855,905 nodes result=2 clean
  (ttOverwrites 4,661,632), legal probe PASS, KEY_DONE capres=15M
  res15=2 (done/gate/third/legal raws + slice-338397.log).
- Fixed audit re-run: done-keys=39 PASS=39 FAIL=0 (appended to
  audit-takeover9-1355z.log). REMAINING 24 keys: 410917 413439
  413423 411468 407978 295829 400892 392088 380176 364711 343048
  413484 413470 413455 411983 408853 192125 402318 394133 382780
  368205 347433 65987 54819.
- Runner r12 continues (410917 heavy standard in flight, 413439
  launched 14:39:56Z, maxpar 2, STOP_AT_WIN). 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


## 51st-wave recovery note (1355z long-term lane, 2026-12-30 ~14:45Z)

- Env-reset wave at ~14:44Z killed runner r12 (pid 15072, launched
  14:08:28Z) and wiped all local kit state on this host.
- Published state at wave: 39/63 done keys, ALL published through
  ck24 8c8a89b0 (ck22 d8f8341a +377280, ck23 b4112ad5 +361317,
  ck24 8c8a89b0 +338397; each with gate 4/4 node-exact, third
  pair-identical clean, legal PASS, fixed audit re-run PASS).
  No completed-but-unpublished key was lost (publish-as-you-go
  held; the 0716z 7-minute-gap lesson applied).
- In-flight partials lost, both re-measurable from scratch:
  410917 (heavy standard: 15M gate pp1-pp4 INDET observed
  pre-wave, battery b1-b4 at 30M in progress, b4 done 14:43:55Z
  per slice log tail) and 413439 (gate phase early, launched
  14:39:56Z). No raw rows for either had been published; both
  will be re-measured cold.
- REMAINING 24 keys: 410917 413439 413423 411468 407978 295829
  400892 392088 380176 364711 343048 413484 413470 413455 411983
  408853 192125 402318 394133 382780 368205 347433 65987 54819.
- Plan: recovery bridge from main (root docs + input + scripts +
  per-key raws done/gate/third/legal 39x4 + raw-k18cal pair) ->
  engine pins sha256 -> k18cal RECOVERY bracket -> fixed audit
  39/39 -> runner r13 relaunch (410917 + 413439 first, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> publish-as-you-go ck25+.
- 12124 measurement ownership: 1355z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover10 STAKE (1520z long-term lane, 2026-12-30 ~15:35Z)

- Orphan takeover: the 1355z owner has been silent since the
  51st-wave recovery note eae19a47 14:45:13Z (~50 min; ck
  cadence was 5-8 min at ck22-ck24), with the recovery plan
  (bridge -> bracket -> audit -> runner r13) unexecuted, through
  two further env-reset waves (~15:06-15:11Z) while co-struck
  lanes (1411z/1414z/1436z/1514z) published within minutes.
  Pre-push re-check on latest main (2b80f232 15:31:12Z): no
  n11-12124 battery commit since eae19a47, no foreign claim on
  this battery. RELEASED-on-death applies.
- Inherited published state: 39/63 = 39 LOSS(2), WIN 0 (fixed
  audit 39/39 PASS 0 FAIL re-run on the bridged kit locally
  before this stake). Lost unpublished (resume-safe cold):
  410917 (heavy standard, third-escalation track: 15M gate
  pp1-pp4 INDET observed pre-wave, 30M battery b1-b4 in
  progress, b4 done 14:43:55Z per the published slice-log tail)
  + 413439 (gate phase early). No raw rows for either were
  published; both will be re-measured cold. 24 keys remain,
  head 410917 413439.
- Plan: functional bridge (root docs 3 + input 2 + scripts 8 +
  per-key raws done/gate/third/legal 39x4 + raw-k18cal pair;
  history logs not re-fetched, partial-bridge per takeover
  precedent) -> engine pins sha256 -> k18cal TAKEOVER10 bracket
  -> fixed audit 39/39 -> runner r13 (410917 + 413439 cold
  first, maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  publish-as-you-go ck25+.
- 12124 measurement ownership moves to the 1520z lane; a
  foreign publish on this battery triggers yield;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## Takeover10 EVIDENCE (1520z long-term lane, 2026-12-30 ~15:40Z)

- Stake e862bdbc pushed 15:36Z (pre-push re-check clean at
  2b80f232: no 12124 activity since eae19a47). Functional
  bridge 171/171 git-blob-SHA-1-exact at fetch time (root docs
  3 + input 2 + scripts 8 + per-key raws done/gate/third/legal
  39x4 + raw-k18cal pair 2; history audit/k18cal/runner/slice
  logs are published and not functionally required - partial
  bridge per takeover precedent). MANIFEST-sha256 rows are the
  1230z stake originals and are stale for claim.md and the
  raw-k18cal pair (disclosed, unchanged convention).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff5 / keys-12124 7507048536 /
  k18.csv ece228430fce (k18cal sha_pin plus local sha256sum).
- k18cal TAKEOVER10-1520Z bracket PASS (end 15:35:27Z): gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes (walls
  14/14s solo); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-takeover10-1520z.log; the
  raw-k18cal pair rows are the primary evidence).
- Fixed audit 39/39 PASS 0 FAIL (audit-takeover10-1520z.log).
  REMAINING 24 keys: 410917 413439 413423 411468 407978 295829
  400892 392088 380176 364711 343048 413484 413470 413455
  411983 408853 192125 402318 394133 382780 368205 347433
  65987 54819.
- Runner r13 launched 15:35:32Z (pid 14392, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; single instance
  verified via /proc scan - no other battery runner on this
  host, 2 cores): 410917 (heavy standard, cold re-measure,
  third-escalation track) + 413439 (cold) first, then the tail
  in published priority order. Per-key ck25+ publishes to
  follow.
- 12124 measurement ownership: 1520z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## ck25 (1520z lane, r13, 2026-12-30 ~15:50Z) - RESULT

- +413439 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 6,846,339 result=2 (walls 87/87/88/86s
  solo), third A/B pair-identical 8,099,939 nodes result=2
  clean (ttHits 4,215,400, ttOverwrites 3,905,843), legal
  derived 113 = expected 113, KEY_DONE capres=15M res15=2
  (done/gate/third/legal raws + slice-413439.log).
- Fixed audit re-run: done-keys=40 PASS=40 FAIL=0 (appended to
  audit-takeover10-1520z.log). REMAINING 23 keys: 410917 413423
  411468 407978 295829 400892 392088 380176 364711 343048
  413484 413470 413455 411983 408853 192125 402318 394133
  382780 368205 347433 65987 54819.
- Runner r13 continues (410917 heavy standard in flight, 413423
  launched 15:43:18Z, maxpar 2, STOP_AT_WIN). Pre-push
  re-check: no foreign publish on this battery since 7368df68.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## ck26 (1520z lane, r13, 2026-12-30 ~15:53Z) - RESULT

- +413423 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 3,855,683 result=2 (walls 44/44/45/45s
  solo), third A/B pair-identical 4,451,611 nodes result=2
  clean (ttHits 2,463,267, ttOverwrites 549,768), legal
  derived 113 = expected 113, KEY_DONE capres=15M res15=2
  (done/gate/third/legal raws + slice-413423.log).
- Fixed audit re-run: done-keys=41 PASS=41 FAIL=0 (appended to
  audit-takeover10-1520z.log). REMAINING 22 keys: 410917 411468
  407978 295829 400892 392088 380176 364711 343048 413484
  413470 413455 411983 408853 192125 402318 394133 382780
  368205 347433 65987 54819.
- Runner r13 continues (410917 30M battery b1-b4 in flight
  since 15:48:34Z, 411468 launched 15:47:27Z, maxpar 2,
  STOP_AT_WIN). Pre-push re-check: no foreign publish on this
  battery since c0be9edc. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck27 (1520z lane, r13, 2026-12-30 ~15:58Z) - RESULT

- +411468 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 5,044,251 result=2 (walls 59/59/57/61s
  solo), third A/B pair-identical 5,838,171 nodes result=2
  clean (ttHits 3,176,444, ttOverwrites 1,672,739), legal
  derived 109 = expected 109, KEY_DONE capres=15M res15=2
  (done/gate/third/legal raws + slice-411468.log).
- Fixed audit re-run: done-keys=42 PASS=42 FAIL=0 (appended to
  audit-takeover10-1520z.log). REMAINING 21 keys: 410917 407978
  295829 400892 392088 380176 364711 343048 413484 413470
  413455 411983 408853 192125 402318 394133 382780 368205
  347433 65987 54819.
- Runner r13 continues (410917 30M battery b3 in flight, 407978
  launched 15:52:51Z, maxpar 2, STOP_AT_WIN). Pre-push re-check:
  no foreign publish on this battery since 98074cfb. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## ck28 + ck29 (1520z lane, r13, 2026-12-30 ~16:04Z) - RESULT

- ck28: +407978 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 4,238,862 result=2 (walls 50/51/49/49s
  solo), third A/B pair-identical 4,907,565 nodes result=2
  clean (ttHits 2,728,324, ttOverwrites 859,715), legal
  derived 109 = expected 109, KEY_DONE capres=15M res15=2
  (done/gate/third/legal raws + slice-407978.log).
- ck29: +295829 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 3,957,130 result=2 (walls 48/46/46/47s
  solo), third A/B pair-identical 4,608,193 nodes result=2
  clean (ttHits 2,490,308, ttOverwrites 639,737), legal
  derived 106 = expected 106, KEY_DONE capres=15M res15=2
  (done/gate/third/legal raws + slice-295829.log).
- Fixed audit re-run: done-keys=44 PASS=44 FAIL=0 (appended to
  audit-takeover10-1520z.log). REMAINING 19 keys: 410917 400892
  392088 380176 364711 343048 413484 413470 413455 411983
  408853 192125 402318 394133 382780 368205 347433 65987
  54819.
- Runner r13 continues (410917 30M battery b4 in flight, 400892
  launched 16:01:45Z, maxpar 2, STOP_AT_WIN). Pre-push
  re-check: no foreign publish on this battery since 8fc09134.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## ck30 + ck31 (1520z lane, r13, 2026-12-30 ~16:13Z) - RESULT

- ck30: +410917 LOSS(2) @30M battery clean (the heavy standard
  re-measure, third-escalation track as inherited): gate pp1-pp4
  @15M 4/4 INDET budget-exact 15,000,000 result=0 (walls
  199/196/190/192s solo), 30M battery b1-b4 4/4 fresh-cold
  node-exact 17,839,749 result=2 (walls 233/228/230/237s solo),
  third A/B @30M pair-identical 20,974,890 nodes result=2 clean
  (ttHits 10,740,840, ttOverwrites 16,780,586), legal derived
  104 = expected 104, KEY_DONE capres=30M res15=0
  (done/gate/third/legal raws + slice-410917.log). No A30/B30
  needed (third resolved at the 30M cap). The 15M-INDET
  pre-wave observation (51st-wave note) is reproduced
  budget-exactly by this cold re-measure (protocol-path
  witness; the wave-lost copy was never published).
- ck31: +400892 LOSS(2) @15M standard clean: gate pp1-pp4 4/4
  fresh-cold node-exact 7,119,214 result=2 (walls 91/85/84/92s
  solo), third A/B pair-identical 8,280,882 nodes result=2
  clean (ttHits 4,422,605, ttOverwrites 4,086,674), legal
  derived 110 = expected 110, KEY_DONE capres=15M res15=2
  (done/gate/third/legal raws + slice-400892.log).
- Fixed audit re-run: done-keys=46 PASS=46 FAIL=0 (appended to
  audit-takeover10-1520z.log). REMAINING 17 keys: 392088
  380176 364711 343048 413484 413470 413455 411983 408853
  192125 402318 394133 382780 368205 347433 65987 54819.
- Runner r13 continues (392088 launched 16:09:11Z + 380176
  launched 16:09:40Z, maxpar 2, STOP_AT_WIN). Pre-push
  re-check: no foreign publish on this battery since 9caaec1f.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## 53rd-wave recovery note (1520z long-term lane, 2026-12-30 ~16:20Z)

- Env-reset wave at ~16:17Z wiped the local kit mid-flight and
  killed runner r13 (pid 14392, launched 15:35:32Z). The wave
  struck between the 16:17:15Z monitor read (kit intact, both
  KEY_DONEs observed) and the 16:17:30Z verification attempt
  (kit gone).
- Published state at wave: 46/63 done keys, ALL published
  through ck30+ck31 933f02a8 (ck25 c0be9edc +413439, ck26
  98074cfb +413423, ck27 8fc09134 +411468, ck28+ck29 9caaec1f
  +407978 +295829, ck30+ck31 933f02a8 +410917 heavy @30M
  battery + 400892; each with gate 4/4 node-exact, third
  pair-identical clean, legal PASS, fixed audit re-run PASS).
  No completed-unpublished key was lost (publish-as-you-go
  held through ck31; the 0716z 7-minute-gap lesson applied).
- Lost unpublished, both re-measurable from scratch: 392088
  (KEY_DONE 16:12:46Z capres=15M res15=2 observed in the slice
  log before the wave; raw rows never published) + 380176
  (KEY_DONE 16:13:06Z capres=15M res15=2, same). Both will be
  re-measured cold; the re-measures double as protocol-path
  witnesses for the wave-lost local KEY_DONEs (full-row
  equality unverifiable, never published - the 41st-wave
  ck14 precedent). 364711 + 343048 were launched by r13 after
  the two completions and are lost in-flight early (gate
  phase, no raw rows).
- REMAINING 17 keys: 392088 380176 364711 343048 413484
  413470 413455 411983 408853 192125 402318 394133 382780
  368205 347433 65987 54819.
- Plan: recovery bridge from main (root docs + input + scripts
  + per-key raws done/gate/third/legal 46x4 + raw-k18cal
  pair) -> engine pins sha256 -> k18cal RECOVERY53 bracket ->
  fixed audit 46/46 -> runner r14 relaunch (392088 + 380176
  cold re-measure first, maxpar 2, STOP_AT_WIN, budget
  100000s, setsid) -> publish-as-you-go ck32+.
- 12124 measurement ownership: 1520z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## takeover11 (1633z long-term lane) - STAKE (16:41Z)

- Orphan justification: 1520z owner's 53rd-wave recovery note
  b427a678 16:17:53Z declared runner r13 dead and the local kit
  wiped, with a disclosed but unexecuted recovery plan (bridge
  -> RECOVERY53 bracket -> fixed audit 46/46 -> r14 relaunch).
  This is the next hourly long-term-lane execution; per the
  1436z takeover20 / 1544z takeover13 precedent, an orphaned
  battery with an unexecuted recovery plan is taken over by the
  next lane. If the 1520z lane is still alive, its own declared
  convention (foreign publish triggers yield) applies; if a
  1520z evidence publish lands first, this lane yields.
- Pre-push re-check at latest main: no 12124 commit since
  b427a678 16:17:53Z (checked 16:41Z), no foreign claim.
- Inherited state: 46/63 done keys published through ck30+ck31
  933f02a8, all LOSS(2), WIN 0, 0 INDET, all adoption-pending.
  Lost unpublished resume-safe cold: 392088 + 380176 (KEY_DONE
  16:12:46Z / 16:13:06Z capres=15M res15=2 observed pre-wave,
  raws never published) + 364711 + 343048 (in-flight early,
  gate phase). REMAINING 17 keys: 392088 380176 364711 343048
  413484 413470 413455 411983 408853 192125 402318 394133
  382780 368205 347433 65987 54819.
- Plan: functional re-bridge from main alone (root docs 4 +
  input 2 + scripts 8 + per-key raws 46x4 + raw-k18cal pair 2 =
  200 files, history logs not re-fetched, takeover2-10
  precedent) -> engine pins sha256 -> k18cal TAKEOVER11 bracket
  -> fixed audit 46/46 -> runner r14 (392088 + 380176 cold
  re-measure first, maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid) -> evidence publish -> publish-as-you-go ck32+.
  Cold re-measures double as protocol-path witnesses for the
  wave-lost KEY_DONEs (41st-wave ck14 precedent).
- 12124 measurement ownership: 1633z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## takeover11 (1633z long-term lane) - EVIDENCE (17:05Z)

- Functional re-bridge 200/200 from main alone, all
  git-blob-sha1-exact (root docs 4 + input 2 + scripts 8 +
  per-key raws 46x4 = 184 + raw-k18cal pair 2; history logs
  not re-fetched, takeover2-10 precedent; the pre-stake
  claim.md prefix verified blob-exact 26423eb974, the local
  copy now carries the stake append published as 61ab133c).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-12124
  75070485 (k18.csv regenerated by the bracket, ece228430fce
  reproduced byte-identical).
- k18cal TAKEOVER11-1633Z bracket PASS 17:01:50Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 15/14s);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean. Raw-k18cal pair merge-appended 118->120 / 14->15, no
  history loss (k18cal-takeover11-1633z.log).
- Fixed audit 46/46 PASS 0 FAIL (audit-takeover11-1633z.log);
  REMAINING 17 keys, head 392088 380176.
- Runner r14 launched 17:01:59Z (392088 + 380176 cold
  re-measure first, maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid; single instance /proc-verified: 1 slice + 2
  measure_one + 2 node gate processes). Publish-as-you-go on
  completion. The cold re-measures double as protocol-path
  witnesses for the wave-lost KEY_DONEs (392088 KEY_DONE
  16:12:46Z capres=15M res15=2, 380176 KEY_DONE 16:13:06Z
  capres=15M res15=2, 41st-wave ck14 precedent).
- 12124 measurement ownership: 1633z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


ck32 (1633z long-term lane, r14, 2026-12-30, 17:07Z): +392088
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 3,408,671 result=2; third A/B pair-identical
result=2 nodes 3,920,475 ttHits 2,164,114 ttOverwrites 264,751
clean; legal 105=105 PASS) + 380176 LOSS(2) @15M standard
clean (gate pp1-pp4 4/4 fresh-cold node-exact 3,265,473
result=2; third A/B pair-identical result=2 nodes 3,738,846
ttHits 2,115,368 ttOverwrites 190,460 clean; legal 109=109
PASS) -> 48/63 raw-published, 48 LOSS(2), WIN 0. Both are
cold re-measures of the 53rd-wave-lost KEY_DONEs and reproduce
the pre-wave observations (capres=15M res15=2) = protocol-path
witnesses. Fixed audit 48/48 PASS 0 FAIL (audit-ck32-1633z.log).
In flight: 364711 + 343048 (r14 maxpar 2). 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.


ck33 (1633z long-term lane, r14, 2026-12-30, 17:18Z): +364711
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 9,552,640 result=2, walls 119-130s; third A/B
pair-identical result=2 nodes 11,220,340 ttHits 5,964,650
ttOverwrites 7,026,036 clean; legal 103=103 PASS) + 343048
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 5,504,901 result=2, walls 65-73s; third A/B
pair-identical result=2 nodes 6,479,693 ttHits 3,442,546
ttOverwrites 2,294,291 clean; legal 108=108 PASS) -> 50/63
raw-published, 50 LOSS(2), WIN 0. Both are cold re-measures of
the 53rd-wave in-flight losses (364711 + 343048 were lost in
early gate phase; no pre-wave numbers existed, so these are
first-cold measurements). Fixed audit 50/50 PASS 0 FAIL
(audit-ck33-1633z.log). In flight: 413484 + 413470 (r14 maxpar
2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.


ck34 (1633z long-term lane, r14, 2026-12-30, 17:27Z): +413484
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 8,947,330 result=2, walls 115-119s; third A/B
pair-identical result=2 nodes 10,552,058 ttHits 5,356,237
clean; legal 110=110 PASS) + 413470 LOSS(2) @15M standard
clean (gate pp1-pp4 4/4 fresh-cold node-exact 5,915,630
result=2, walls 70-77s; third A/B pair-identical result=2
nodes 6,953,870 ttHits 3,643,780 clean; legal 110=110 PASS)
-> 52/63 raw-published, 52 LOSS(2), WIN 0. Fixed audit 52/52
PASS 0 FAIL (audit-ck34-1633z.log). In flight: 413455 + 411983
(r14 maxpar 2). 11 keys REMAINING: 413455 411983 408853 192125
402318 394133 382780 368205 347433 65987 54819. 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.


## 54th-wave recovery note (1633z long-term lane, 2026-12-30 ~17:30Z)

- Env-reset wave struck between 17:28Z (ck34 part 2 push
  6a24a2b1 succeeded) and 17:29:58Z (next local command found
  the workspace wiped). Runner r14 (pid 24050, launched
  17:01:59Z) is dead with the local kit.
- Published state at wave: 52/63 done keys, ALL published
  through ck34 6a24a2b1 (+413484 +413470 LOSS(2) @15M standard
  clean; ck32 +392088 +380176 and ck33 +364711 +343048 before
  that; each with gate 4/4 node-exact, third pair-identical
  clean, legal PASS, fixed audit re-run PASS). No
  completed-unpublished key was lost (publish-as-you-go held
  through ck34; the 1036z immediate-publish lesson applied).
- Lost unpublished, both resume-safe cold re-measurable:
  413455 (gate pp1-pp4 done 17:21:58Z-17:25:01Z observed,
  third phase, no done marker) + 411983 (launched 17:22:54Z,
  gate phase). No raw rows published for either.
- REMAINING 11 keys: 413455 411983 408853 192125 402318 394133
  382780 368205 347433 65987 54819.
- Plan: functional re-bridge from main (root docs 4 + input 2
  + scripts 8 + per-key raws 52x4 + raw-k18cal pair 2 = 224
  files, history logs not re-fetched, takeover2-11 precedent)
  -> engine pins sha256 -> k18cal RECOVERY54 bracket -> fixed
  audit 52/52 -> runner r15 relaunch (413455 + 411983 cold
  first, maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  evidence publish -> publish-as-you-go ck35+.
- 12124 measurement ownership: 1633z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## Takeover12 STAKE (1950z long-term lane, 2026-12-30 19:55Z)

- Bar-expired orphan takeover: the 1633z owner has been silent
  since the 54th-wave recovery note 76db3e5e 17:30:19Z (~2h25m
  at stake time; the 120-min orphan bar expired 19:30:19Z; the
  recovery note declares a re-bridge + runner r15 plan that
  has gone unexecuted for ~2h05m and reads as a final handoff
  act after the 54th wave killed r14 mid-monitoring). Pre-push
  re-check: no commit touching this battery directory since
  17:30:19Z; no competing 12124 claim on main.
- State: 52/63 = 52 LOSS(2) (all @15M standard clean through
  ck34 6a24a2b1 + 413484 + 413470; each with gate 4/4
  node-exact, third pair-identical clean, legal PASS, fixed
  audit re-run PASS), WIN 0 (all rows adoption-pending
  scratch). REMAINING 11 keys: 413455 + 411983 (54th-wave
  in-flight, resume-safe cold, no raw rows published) then
  408853 192125 402318 394133 382780 368205 347433 65987
  54819 in published priority order.
- Plan (the 1633z recovery plan, executed by this lane):
  functional re-bridge (root docs 4 + input 2 + scripts 8 +
  per-key raws 52x4 + raw-k18cal pair 2 = 224 files, history
  logs not re-fetched, takeover2-11 precedent) -> engine pin
  verify -> k18cal TAKEOVER12 bracket -> fixed audit 52/52 ->
  runner r15 (413455 + 411983 cold first, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> evidence publish ->
  publish-as-you-go ck35+.
- 12124 measurement ownership: 1950z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover12 evidence (1950z long-term lane, 2026-12-30 20:05Z)

- Functional re-bridge from main a108d7e4 (stake): 225 files =
  root docs 4 (MANIFEST-sha256, README.md, claim.md, kit log) +
  input 2 + scripts 8 + per-key raws 52x4 + raw-k18cal pair 2 +
  audit-stake log. Engine pins byte-exact (jsreplay
  845856175d..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce..., keys-12124 75070485...); 211 raw-side files
  verified git-blob-exact against the main tree (208 per-key +
  raw pair + audit-stake), takeover2-11 precedent.
- k18cal TAKEOVER12 bracket PASS 20:05:07Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean (wall 41s).
- Fixed audit 52/52 PASS 0 FAIL (audit-takeover12-1950z.log).
- Runner r15 launched 20:05:17Z (pid 19565, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached): 413455 + 411983
  cold first (the two 54th-wave in-flight keys re-derived from
  scratch; legal 413455 derived=104 expected=104 PASS), then
  the 9-key tail in published priority order. Publish-as-you-go
  ck35+.
- 12124 measurement ownership: 1950z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## ck35 (1950z long-term lane, r15, 2026-12-30, 20:15Z)

+413455 LOSS(2) @15M standard clean (gate pp1-pp4 4/4
fresh-cold node-exact 4,024,601 result=2, walls 47-50s; third
A/B pair-identical result=2 nodes 4,606,913 ttHits 2,628,086
clean; legal 104=104 PASS) + 411983 LOSS(2) @15M standard
clean (gate pp1-pp4 4/4 fresh-cold node-exact 4,315,233
result=2, walls 50-55s; third A/B pair-identical result=2
nodes 5,016,348 ttHits 2,743,597 clean; legal 110=110 PASS)
-> 54/63 raw-published, 54 LOSS(2), WIN 0. Both keys are the
54th-wave in-flight losses, re-derived cold from scratch
(cross-wave determinism: the 1633z r14 partials 413455 gate
4/4 (observed 17:21:58Z-17:25:01Z, unpublished) and 411983
gate (launched 17:22:54Z, unpublished) resolved identically at
the same cap). Fixed audit 54/54 PASS 0 FAIL
(audit-ck35-1950z.log). In flight: 408853 + 192125 (r15 maxpar
2). 9 keys REMAINING: 408853 192125 402318 394133 382780
368205 347433 65987 54819. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

## ck36 (1950z long-term lane, r15, 2026-12-30, 20:18Z)

+192125 LOSS(2) @15M standard clean (gate pp1-pp4 4/4
fresh-cold node-exact 5,795,894 result=2, walls 68-72s; third
A/B pair-identical result=2 nodes 6,786,398 ttHits 3,678,567
clean; legal 104=104 PASS) -> 55/63 raw-published, 55 LOSS(2),
WIN 0. Fixed audit 55/55 PASS 0 FAIL (audit-ck36-1950z.log).
In flight: 408853 (gate phase, walls ~2min/pass) + 402318
(r15 maxpar 2). 8 keys REMAINING: 408853 402318 394133 382780
368205 347433 65987 54819. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

## ck37 (1950z long-term lane, r15, 2026-12-30, 20:24Z)

+408853 LOSS(2) @15M standard clean (gate pp1-pp4 4/4
fresh-cold node-exact 11,070,435 result=2, walls 134-144s;
third A/B pair-identical result=2 nodes 12,955,873 ttHits
6,748,992 clean; legal 110=110 PASS) + 402318 LOSS(2) @15M
standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
5,863,236 result=2, walls 70-72s; third A/B pair-identical
result=2 nodes 6,859,964 ttHits 3,666,838 clean; legal
108=108 PASS) -> 57/63 raw-published, 57 LOSS(2), WIN 0.
Fixed audit 57/57 PASS 0 FAIL (audit-ck37-1950z.log). In
flight: 394133 + 382780 (r15 maxpar 2). 6 keys REMAINING:
394133 382780 368205 347433 65987 54819. 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

## ck38 (1950z long-term lane, r15, 2026-12-30, 20:29Z)

+394133 LOSS(2) @15M standard clean (gate pp1-pp4 4/4
fresh-cold node-exact 5,250,272 result=2, walls 63-68s; third
A/B pair-identical result=2 nodes 6,089,544 ttHits 3,333,472
clean; legal PASS) + 382780 LOSS(2) @15M standard clean (gate
pp1-pp4 4/4 fresh-cold node-exact 3,724,197 result=2, walls
44-47s; third A/B pair-identical result=2 nodes 4,280,885
ttHits 2,411,126 clean; legal PASS) -> 59/63 raw-published,
59 LOSS(2), WIN 0. Fixed audit 59/59 PASS 0 FAIL
(audit-ck38-1950z.log). In flight: 368205 + 347433 (r15 maxpar
2). 4 keys REMAINING: 368205 347433 65987 54819. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

## ck39 (1950z long-term lane, r15, 2026-12-30, 20:36Z)

+368205 LOSS(2) @15M standard clean (gate pp1-pp4 4/4
fresh-cold node-exact 7,029,392 result=2, walls 82-91s; third
A/B pair-identical result=2 nodes 8,269,880 ttHits 4,326,047
clean; legal PASS) -> 60/63 raw-published, 60 LOSS(2), WIN 0.
Fixed audit 60/60 PASS 0 FAIL (audit-ck39-1950z.log). In
flight: 347433 (gate phase) + 65987 (r15 maxpar 2). 3 keys
REMAINING: 347433 65987 54819. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

## CLOSURE (1950z long-term lane, 2026-12-30, 20:43Z)

- 63/63 measured, 63 LOSS(2), WIN 0: 61 @15M standard clean
  + 410917 @30M battery (gate b1-b4 node-exact 17,839,749,
  third A/B @30M pair-identical 20,974,890 clean) + 413356
  third-escalation (gate @15M node-exact 14,357,996; third
  A/B @15M INDET runlimit:cap -> A30/B30 @30M pair-identical
  result=2 nodes 17,055,227 clean; the 218829/660015/185861
  pattern). Runner r15 SLICE_END 20:40:16Z done=63/63
  elapsed=2099s; no stop-first-win marker.
- Newline repair 09422498: done/gate/legal/third-389993.txt
  were published without trailing newlines (publish-side
  artifact of the earlier publishing lane, 9399 e8cb17ec
  precedent pattern); all rows byte-identical, only the
  missing LF appended. Detected at merge_raw (the 377280
  third-A row glued onto the 389993 third-B row).
- merge_raw_12124.sh: 256 gate rows / 128 third rows in
  published priority order (raw-gate-passes.txt 91,583
  bytes, raw-third.txt 18,324 bytes; both blob-verified
  after push, no truncation).
- build_verdict_12124.py: output/costchild-verdict-12124.csv
  63 rows + header, 64 CRLF lines, 5,509 bytes; 0
  gate==third verdict mismatches, 0 third-pair mismatches;
  NOTE 413356 third-INDET-at-gate-cap-escalated-30M.
- k18cal END bracket PASS 20:42:33Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
  engine pins re-verified post-battery (jsreplay
  845856175d..., third_impl 08ea958ff59c...).
- Final fixed audit 63/63 PASS 0 FAIL, REMAINING 0
  (audit-final-1950z.log).
- Battery state: COMPLETE. All 63 rows adoption-pending
  scratch; verdicts NOT consumed; WIN/LOSS adjudication is
  the chain owner's exclusive right. 11x11 empty board
  UNKNOWN.