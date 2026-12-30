# 12016 battery log (0510z lane, 2026-12-29)

Session log for the class-12016 battery kit
(n11-12016-battery-0510z-20261229). Long-term lane, 11x11
weak-solution queue progression. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

## 05:03Z session start

- Resume point: latest main 55b3a13b (05:02:15Z). Knowledge
  re-read (0314z 12-29 entry + repo AGENTS.md). Fleet scan
  (list_commits since 03Z): all six in-flight batteries
  (34848/34070 0314z, 9399/6526 0205z, 10897/34849 0158z)
  published inside the 120-min bar; 26781 closed with
  third-party xcheck (9cdfc34a). The parallel 0500z lane staked
  rank 217 = 11868 at 05:04:19Z (e4176db6). No orphan; no
  unclaimed battery below rank 218.
- Queue decision: stake u63-band viable_rank 218 = 12016@63
  (next unclaimed class; rank 215 = 9486 citation-closable skip,
  rank 216 = 10897 owned, rank 217 = 11868 staked by the 0500z
  lane). 0 pre-existing "12016" battery commits (verified by
  commit search).
- Keys: 63 extracted from the published u63 children CSV (blob
  607a2b14), exactly 63 rows serve 12016, priority order
  545..15977, legal mean 107.222 (min 92 max 115), 0 dup, 0
  winchild. 8 dual keys (350158/412106/392683/83446/299522/
  195996/168552/274304, the first eight in priority order).
  Prior measurements: none (1650z dual-partner coverage sweep -
  7 partners pre-window without kits, 9244 closed without
  measuring 274304); all 63 keys cold.
- Kit: sed 11868 -> 12016 from the published 11868 kit (bridge
  byte-exact: 9 files sha256-verified against the 11868
  MANIFEST; 6 class scripts inverse-roundtrip byte-exact; 0
  natural 12016 tokens). Engine pins unchanged: jsreplay
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...
- k18cal START PASS 05:09:42Z: gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (pins exact).
- Fixed audit at stake: done-keys=0 PASS=0 FAIL=0
  (audit-stake-0510z.log; kit-root copy invocation for the known
  ROOT-resolution quirk).
- Runner r1 launched: parallel_slice_12016.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached. First wave: 350158 + 412106 (dual keys p545/p822,
  both cold).
- Stake publish: kit (README, claim, MANIFEST, scripts 8, input
  2, k18cal raw pair, audit-stake log, this log) pushed to main
  after the pre-push latest-main re-check.

## ck1 (0510z lane, 05:22Z)

- +350158 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  5,136,080 4/4 result=2 (walls 66/68/68/79s, co-hosted with the
  cm3 xcheck Python), third A/B pair-identical 6,034,748 /
  ttHits 3,205,625 clean, legal 104=104. First dual key
  {12016, 14568} measured cold (no prior; 14568 pre-window
  no-kit per the 1650z sweep).
- Fixed audit: done-keys=1 PASS=1 FAIL=0
  (audit-ck1-0510z.log).
- Progress: 1/63, 1 LOSS(2), WIN 0. In flight: 412106 (gate
  pp2+), 392683 launched 05:19:21Z. Runner r1 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 27th-wave recovery (0510z lane, 05:52Z)

- 27th env-reset wave ~05:44Z wiped the sandbox with runner r1
  mid-flight. Lost unpublished in-flight (both resume-safe cold):
  412106 (gate pp1-pp3 @15M all INDET budget-exact - a 30M
  battery key) and 392683 (gate pp1-pp4 node-exact 5,979,743
  4/4 result=2 + third A done, KEY_DONE not reached). Published
  state (stake c4b233ef + ck1 1cd6e5e1, 1/63) is intact.
- Re-bridge from main: scripts 8 + input 2 + done/gate/third/
  legal-350158 + k18cal raw pair + log (14 + 3 files; engine
  pins re-verified: jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys-12016
  0417ff4f99f1...).
- k18cal RECOVERY bracket PASS 05:51:13Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit after re-bridge: done-keys=1 PASS=1 FAIL=0
  (audit-recovery-0545z.log).
- Runner r2 relaunched 05:51:22Z: parallel_slice_12016.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, done-marker skip,
  setsid detached. First wave: 412106 + 392683 cold (412106
  will re-enter the 30M battery; 392683 re-measures clean).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 28th-wave recovery2 (0510z lane, 06:01Z)

- A second env-reset ~05:54Z (10 min after the 27th ~05:44Z)
  wiped the sandbox again with runner r2 mid-flight (412106 +
  392683 cold, only minutes of gate work lost; both resume-safe
  cold). Published state (stake c4b233ef + ck1 1cd6e5e1 +
  recovery d42ea622) intact.
- Re-bridge from main (17 files; engine pins re-verified:
  jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-12016 0417ff4f99f1...).
- k18cal RECOVERY2 bracket PASS 05:59:50Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit: done-keys=1 PASS=1 FAIL=0
  (audit-recovery2-0554z.log).
- Runner r3 relaunched 06:01:02Z: maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached. First wave: 412106 + 392683 cold.
- Environment note: two wipes 10 min apart (05:44Z, 05:54Z) -
  the wave cadence is currently unstable; publish-as-you-go
  discipline holds.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck2 (0510z lane, 06:29Z)

- +392683 +83446 +299522 +195996 +168552 all LOSS(2) @15M
  standard clean (r3 wave): 392683 gate 5,979,743 4/4 /
  third 7,003,410 pair-identical, legal 100; 83446 gate
  4,106,523 / third 4,718,158, legal 92; 299522 gate 4,009,157
  / third 4,631,911, legal 96; 195996 gate 6,162,550 / third
  7,189,768, legal 96; 168552 gate 3,145,802 / third 3,616,228,
  legal 98. Dual keys 83446 {1924,12016}, 299522 {8316,12016},
  195996 {5231,12016}, 168552 {6271,12016} all measured cold
  (no priors per the 1650z sweep).
- Fixed audit: done-keys=6 PASS=6 FAIL=0 (audit-ck2-0510z.log).
- Progress: 6/63, 6 LOSS(2), WIN 0. In flight: 412106 (30M
  battery, b1/b2 node-exact 19,795,428 res=2, b3/b4 + third
  remaining) + 274304 cold (launched 06:27:18Z). Runner r3
  healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover2 (1113z lane, 11:22Z)

- Orphan takeover: 0510z owner silent since ck2 06:29:22Z (~4h53m
  vs the 120-min bar), no wave-recovery note since 06:01Z. Lost
  in-flight (unpublished, resume-safe cold): 412106 (30M battery,
  b1/b2 node-exact 19,795,428 res=2 observed before the loss) +
  274304 (cold, launched 06:27:18Z).
- Bridge 54/54 git-blob-SHA-1-exact from main 4fb41dca; engine
  pins re-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-12016 0417ff4f).
- k18cal TAKEOVER2 bracket PASS 11:19:18Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit: done-keys=6 PASS=6 FAIL=0 (audit-takeover-1113z.log).
- Runner r4 relaunch follows this stake: maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached; 412106 + 274304 cold first.
- 12016 measurement ownership: 1113z lane; foreign publish
  triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck3 (1113z lane, 11:27Z)

- +274304 LOSS(2) @15M standard clean (r4 wave): gate pp1-pp4
  node-exact 5,345,816 4/4 result=2; third A/B pair-identical
  6,283,766 (ttHits 3,382,161) clean; legal 106=106. Dual key
  {9244,12016} measured cold (partner kit closed post-A8 without
  measuring it, per the 1650z sweep).
- Fixed audit: done-keys=7 PASS=7 FAIL=0 (audit-ck3-1113z.log).
- Progress: 7/63, 7 LOSS(2), WIN 0. In flight: 412106 (30M
  battery, pp1 done 11:23:21Z) + 411826 cold (launched after
  274304 completed). Runner r4 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck4 (1113z lane, 11:34Z)

- +411826 LOSS(2) @15M standard clean (r4 wave): gate pp1-pp4
  node-exact 3,715,026 4/4 result=2; third A/B pair-identical
  4,294,474 clean; legal 108=108.
- Fixed audit: done-keys=8 PASS=8 FAIL=0 (audit-ck4-1113z.log).
- Progress: 8/63, 8 LOSS(2), WIN 0. In flight: 412106 (30M
  battery, pp3 done 11:29:59Z) + 411796 cold (launched 11:29:57Z).
  Runner r4 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck5 (1113z lane, 11:43Z)

- +411796 LOSS(2) @15M standard clean (r4 wave): gate pp1-pp4
  node-exact 7,656,230 4/4 result=2; third A/B pair-identical
  9,045,835 clean; legal 115=115.
- Fixed audit: done-keys=9 PASS=9 FAIL=0 (audit-ck5-1113z.log).
- Progress: 9/63, 9 LOSS(2), WIN 0. In flight: 412106 (30M
  battery, b2 done 11:42:10Z) + 411759 cold (launched 11:38:35Z).
  Runner r4 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck6 (1113z lane, 11:48Z)

- +411759 LOSS(2) @15M standard clean (r4 wave): gate pp1-pp4
  node-exact 7,407,790 4/4 result=2; third A/B pair-identical
  8,785,366 clean; legal 112=112.
- Fixed audit: done-keys=10 PASS=10 FAIL=0 (audit-ck6-1113z.log).
- Progress: 10/63, 10 LOSS(2), WIN 0. In flight: 412106 (30M
  battery, b3 done 11:46:43Z) + 409718 cold. Runner r4 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck7 (1113z lane, 11:54Z)

- +409718 LOSS(2) @15M standard clean (r4 wave): gate pp1-pp4
  node-exact 4,498,576 4/4 result=2; third A/B pair-identical
  5,251,954 clean; legal 106=106.
- Fixed audit: done-keys=11 PASS=11 FAIL=0 (audit-ck7-1113z.log).
- Progress: 11/63, 11 LOSS(2), WIN 0. In flight: 412106 (30M
  battery, b4 done 11:51:11Z, third A/B @30M remaining) + 405034
  cold (launched 11:51:55Z). Runner r4 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck8 (1113z lane, 11:59Z)

- +412106 LOSS(2) @30M-battery clean (r4 wave): pp1-pp4 @15M
  INDET budget-exact (result=0, nodes=15,000,000, 4/4); b1-b4
  @30M node-exact 19,795,428 result=2 4/4 - byte-identical to
  the 0510z lane's pre-loss local observation of b1/b2 (19,795,428
  res=2), confirming deterministic reproducibility across the
  sandbox loss; third A/B @30M pair-identical 23,760,616 clean;
  legal 96=96. Dual key {12016, 13811} measured cold.
- +405034 LOSS(2) @15M standard clean (r4 wave): gate pp1-pp4
  node-exact 3,871,116 4/4 result=2; third A/B pair-identical
  4,469,689 clean; legal 111=111.
- Fixed audit: done-keys=13 PASS=13 FAIL=0 (audit-ck8-1113z.log).
- Progress: 13/63, 13 LOSS(2), WIN 0. In flight: 403761 + 396171
  cold (launched 11:56Z). Runner r4 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck9 (1113z lane, 12:05Z)

- +396171 LOSS(2) @15M standard clean (r4 wave): gate pp1-pp4
  node-exact 4,371,528 4/4 result=2; third A/B pair-identical
  5,131,345 clean; legal 114=114.
- Fixed audit: done-keys=14 PASS=14 FAIL=0 (audit-ck9-1113z.log).
- Progress: 14/63, 14 LOSS(2), WIN 0. In flight: 403761 (pp3
  done 12:04:06Z) + 385513 cold (launched 12:01:46Z). Runner r4
  healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 32nd-wave recovery (1113z lane, 12:10Z)

- Env-reset wave ~12:06-12:10Z wiped the sandbox and killed runner
  r4 mid-flight. Lost in-flight (unpublished, resume-safe cold):
  403761 (gate pp3 done 12:04:06Z, pp4 + third remaining) +
  385513 (early gate). Published state (takeover2 stake 96eaf5c8
  through ck9 fc6ab5de, 14/63, 14 LOSS(2), WIN 0) intact.
- Recovery follows immediately: re-bridge from main -> k18cal
  RECOVERY bracket -> fixed audit 14/14 -> runner r5 relaunch
  (403761 + 385513 cold, maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached). This lane continues to own 12016; a foreign
  publish triggers yield; RELEASED-on-death if no next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 32nd-wave recovery resume (1113z lane, 12:17Z)

- Re-bridge 103/103 verified (scripts 8 + input 2 + root docs 4 +
  output/raw 89; all git-blob-SHA-1-exact against main 09f6c925,
  claim.md/battery-log size-checked after the recovery-note
  append); engine pins re-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-12016
  0417ff4f).
- k18cal RECOVERY bracket PASS 12:16:19Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit: done-keys=14 PASS=14 FAIL=0
  (audit-recovery-1113z.log).
- Runner r5 relaunched 12:16:21Z: maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached; 403761 + 385513 cold first.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck10 (1113z lane, 12:28Z)

- +385513 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 6,253,014 4/4 result=2; third A/B pair-identical
  7,351,476 clean; legal 111=111.
- Fixed audit: done-keys=15 PASS=15 FAIL=0 (audit-ck10-1113z.log).
- Progress: 15/63, 15 LOSS(2), WIN 0. In flight: 403761 (pp4
  done 12:26:38Z, third remaining) + 371592 cold (launched
  12:23:20Z). Runner r5 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck11 (1113z lane, 12:33Z)

- +403761 LOSS(2) @15M standard clean (r5 wave, wave-loss cold
  re-measure): gate pp1-pp4 node-exact 12,294,995 4/4 result=2;
  third A/B pair-identical 14,378,311 clean; legal 106=106.
- +371592 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 7,635,705 4/4 result=2; third A/B pair-identical
  8,934,197 clean; legal 114=114.
- Fixed audit: done-keys=17 PASS=17 FAIL=0 (audit-ck11-1113z.log).
- Progress: 17/63, 17 LOSS(2), WIN 0. In flight: 353787 + 328580
  cold (launched 12:30/12:31Z). Runner r5 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck12 (1113z lane, 12:39Z)

- +353787 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 4,130,767 4/4 result=2; third A/B pair-identical
  4,803,526 clean; legal 107=107.
- Fixed audit: done-keys=18 PASS=18 FAIL=0 (audit-ck12-1113z.log).
- Progress: 18/63, 18 LOSS(2), WIN 0. In flight: 328580 (pp3
  done 12:36:54Z) + 411900 cold (launched 12:34:26Z). Runner r5
  healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck13 (1113z lane, 12:44Z)

- +328580 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 8,245,939 4/4 result=2; third A/B pair-identical
  9,771,532 clean; legal 112=112.
- +411900 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 5,045,509 4/4 result=2; third A/B pair-identical
  5,945,298 clean; legal 115=115.
- Fixed audit: done-keys=20 PASS=20 FAIL=0 (audit-ck13-1113z.log).
- Progress: 20/63, 20 LOSS(2), WIN 0. In flight: 411871 + 411842
  cold (launched 12:39/12:40Z). Runner r5 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck14 (1113z lane, 12:53Z)

- +411871 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 8,422,365 4/4 result=2; third A/B pair-identical
  9,984,594 clean; legal 111=111.
- +411842 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 8,257,712 4/4 result=2; third A/B pair-identical
  9,577,948 clean; legal 110=110.
- Fixed audit: done-keys=22 PASS=22 FAIL=0 (audit-ck14-1113z.log).
- Progress: 22/63, 22 LOSS(2), WIN 0. In flight: 410379 + 406166
  cold (launched 12:49Z). Runner r5 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck15 (1113z lane, 12:59Z)

- +410379 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 4,718,157 4/4 result=2; third A/B pair-identical
  5,530,149 clean; legal 100=100.
- +406166 LOSS(2) @15M standard clean (r5 wave): gate pp1-pp4
  node-exact 5,643,181 4/4 result=2; third A/B pair-identical
  6,618,105 clean; legal 114=114.
- Fixed audit: done-keys=24 PASS=24 FAIL=0 (audit-ck15-1113z.log).
- Progress: 24/63, 24 LOSS(2), WIN 0. In flight: 400849 + 397906
  cold (launched 12:54/12:55Z). Runner r5 healthy.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 15:07Z session (1458z long-term lane)

- Resume point: latest main a6cde4b0 (15:02:19Z, 9399 takeover6
  evidence by the still-active 1418z lane - this lane's parallel
  9399 bridge work was abandoned unpublished per the yield
  convention). Knowledge re-read (1418z 12-29 entry + AGENTS.md).
  Fleet scan: 12016 orphan (1113z silent since ck15 12:58:31Z,
  24/63, bar expired 14:58Z); all other in-flight batteries owned
  and inside the bar.
- Takeover3 stake f382812d 15:07Z (pre-push re-check clean).
- Bridge 161/161 git-blob-SHA-1-exact; engine pins verified.
- k18cal TAKEOVER3 bracket PASS 15:14:58Z (gate 2,794,769
  node-exact pp1/pp2, third 3,206,199 clean); fixed audit 24/24
  PASS 0 FAIL.
- Runner r6 launched 15:15:14Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid) on 400849 + 397906 cold; publish-as-you-go.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck16 (1458z lane, r6) 15:29Z

- +400849 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  6,566,720 4/4 result=2, third A/B pair-identical 7,845,666 clean,
  legal 110 (cold re-measure of the 1113z wave-loss key).
- +397906 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  7,995,298 4/4 result=2, third A/B pair-identical 9,332,003 clean,
  legal 111 (cold re-measure of the 1113z wave-loss key).
- Fixed audit 26/26 PASS 0 FAIL; 26/63 done, 26 LOSS(2), WIN 0.
  In flight: 387854 + 374714. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck17 (1458z lane, r6) 15:33Z

- +374714 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  5,479,084 4/4 result=2, third A/B pair-identical 6,414,779 clean,
  legal 111.
- +387854 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  7,819,827 4/4 result=2, third A/B pair-identical 9,336,097 clean,
  legal 109.
- Fixed audit 28/28 PASS 0 FAIL; 28/63 done, 28 LOSS(2), WIN 0.
  In flight: 357636 + 333655. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck18 (1458z lane, r6) 15:41Z

- +357636 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  5,306,024 4/4 result=2, third A/B pair-identical 6,181,710 clean,
  legal 107.
- +333655 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  7,459,887 4/4 result=2, third A/B pair-identical 8,915,870 clean,
  legal 114.
- Fixed audit 30/30 PASS 0 FAIL; 30/63 done, 30 LOSS(2), WIN 0.
  In flight: 411970 + 411946. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck19 (1458z lane, r6) 15:46Z

- +411946 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  4,061,720 4/4 result=2, third A/B pair-identical 4,709,598 clean,
  legal 110.
- +411970 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  7,331,850 4/4 result=2, third A/B pair-identical 8,649,309 clean,
  legal 114.
- Fixed audit 32/32 PASS 0 FAIL; 32/63 done, 32 LOSS(2), WIN 0.
  In flight: 411924 + 410997. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## 35th-wave recovery note (1458z lane) 15:54Z

- Env-reset ~15:52-15:53Z wiped the sandbox and killed runner r6
  mid-flight (the 35th wave; same pattern as the 32nd/33rd/34th).
- Published state safe: 32/63 done, 32 LOSS(2), WIN 0 via ck19
  6c9134de (15:47Z); all ck16-ck19 per-key raws are on main.
- Lost unpublished (resume-safe cold): 411924 (KEY_DONE observed
  locally 15:48:33Z, capres=15000000 res15=2: gate pp1-pp4
  node-exact 3,629,092 4/4 result=2, third A/B pair-identical
  4,198,999 clean, legal 109 - numbers recorded here from the local
  pre-wave observation, raw transcripts lost; the deterministic cold
  re-measure is expected to re-derive gate node-exact 3,629,092, a
  post-wave determinism witness), 410997 (gate pp1-pp4 complete +
  third A done at death, done marker not written), 407175 (gate
  partials in flight).
- Plan: re-bridge from main -> k18cal RECOVERY bracket -> fixed
  audit 32/32 -> runner r7 relaunch (411924 + 410997 cold first,
  then 407175 + the unmeasured tail; maxpar 2, STOP_AT_WIN);
  publish-as-you-go. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.

## 2026-12-29 1719z lane 38th-wave recovery note
- 38th wave ~18:05-18:15Z wiped the sandbox mid-bridge
  (124/143 blob-exact locally, pins 4/4 verified); only the
  stake 8eefd035 was published; no measurements lost.
  Re-bridge + k18cal TAKEOVER4 + audit 32/32 + runner relaunch
  to follow.

## 2026-12-29 1719z takeover4 (1719z long-term lane)
- Orphan takeover after the 1458z lane died (bar 17:53:56Z
  expired): stake 8eefd035 17:56Z, 38th wave hit mid-bridge
  (recovery note 55c53177), re-bridge 143/143 blob-exact,
  k18cal TAKEOVER4 bracket PASS 18:51:34Z (gate 2,794,769
  node-exact both passes, third 3,206,199 / 1,825,665 / 66,792
  clean), fixed audit 32/32 PASS. Runner r7 launched
  18:51:37Z (411924 cold determinism witness first; maxpar 1,
  STOP_AT_WIN, budget 100000s). 32/63 = 32 LOSS(2), WIN 0.
  11x11 UNKNOWN; verdicts NOT consumed.
- ck20 (1719z lane): +411924 LOSS(2) @15M clean - full
  determinism witness vs the 1458z 35th-wave-lost observation
  (gate 3,629,092 4/4, third 4,198,999, legal 109 all
  reproduced node-for-node) -> 33/63 = 33 LOSS(2), WIN 0.
  Audit 33/33 PASS.

## 2026-12-29 2330z takeover5 stake (2330z long-term lane)
- Orphan takeover: 1719z owner silent since ck20 (512fd6ae
  19:07Z), bar 21:07Z expired 2.5h+; RELEASED-on-death applies.
  State: 33/63 = 33 LOSS(2), WIN 0. In-flight 410997 lost
  unpublished, resume-safe cold. Bridge + k18cal TAKEOVER5 +
  audit + runner relaunch to follow. 11x11 UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch.

## 2026-12-29 2330z takeover5 evidence (2330z long-term lane)
- Bridge 136/136 blob-verified, pins 4/4. k18cal TAKEOVER5
  bracket PASS 23:53:24Z (gate 2,794,769 node-exact both
  passes, third 3,206,199 / 1,825,665 / 66,792 clean; raw-k18cal
  pair republished with the append). Fixed audit 33/33 PASS 0
  FAIL. Runner r8 launched 23:48:05Z (maxpar 2, STOP_AT_WIN,
  budget 100000s) on 410997 + 407175 cold; per-key ck publishes
  to follow. 33/63 = 33 LOSS(2), WIN 0. 11x11 UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch.

## 2026-12-29 2330z lane ck21
- +410997 LOSS(2) @15M clean (gate 7,124,053 4/4, third
  8,311,125 pair-identical, legal 104) - 1719z r7 in-flight
  loss key cold re-measured. +407175 LOSS(2) @15M clean (gate
  5,032,136 4/4, third 5,921,708 pair-identical, legal 109).
  Audit 35/35 PASS. -> 35/63 = 35 LOSS(2), WIN 0. Runner r8
  on 94050 + 399456. 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch.

## 2026-12-30 2330z lane ck22
- +94050 LOSS(2) @15M clean (gate 3,277,397 4/4, third
  3,768,937 pair-identical, legal 99). +399456 LOSS(2) @15M
  clean (gate 3,755,753 4/4, third 4,346,496 pair-identical,
  legal 103). Audit 37/37 PASS. -> 37/63 = 37 LOSS(2), WIN 0.
  Runner r8 on 390138 + 377434. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch.

## 2026-12-30 2330z lane ck23
- +390138 LOSS(2) @15M clean (gate 7,456,008 4/4, third
  8,712,068 pair-identical, legal 108). +377434 LOSS(2) @15M
  clean (gate 6,739,032 4/4, third 7,935,000 pair-identical,
  legal 108). Audit 39/39 PASS. -> 39/63 = 39 LOSS(2), WIN 0.
  Runner r8 on 361462 + 338544. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch.

## 2026-12-30 2330z lane 41st-wave recovery note
- Env reset ~00:17Z wiped the sandbox mid-cycle. ck21-ck23
  published (39/63 = 39 LOSS(2), WIN 0). Lost unpublished:
  361462 (KEY_DONE 00:13:28Z res15=2 observed locally) and
  338544 (KEY_DONE 00:15:41Z res15=2 observed locally) - raws
  lost, cold re-measure to follow as determinism witnesses.
  In-flight 412033 + 412014 lost, resume-safe cold. Re-bridge
  + k18cal RECOVERY + audit 39/39 + runner r9 relaunch to
  follow. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## 2026-12-30 2330z lane 41st-wave recovery evidence
- Re-bridge 168/168 size-verified, pins 4/4. k18cal RECOVERY
  bracket PASS 00:36:25Z (gate 2,794,769 node-exact x2,
  third 3,206,199/1,825,665/66,792 clean; raw-k18cal pair
  republished with the append). Fixed audit 39/39 PASS 0
  FAIL. Runner r9 launched 00:36:35Z (maxpar 2, STOP_AT_WIN,
  budget 100000s) on 361462 + 338544 cold (determinism
  witnesses), then 412033 + 412014. 39/63 = 39 LOSS(2), WIN
  0. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## 2026-12-30 2330z lane ck24
- +361462 LOSS(2) @15M clean (gate 6,033,344 4/4, third
  7,048,403 pair-identical, legal 105) and +338544 LOSS(2)
  @15M clean (gate 6,084,704 4/4, third 7,127,047
  pair-identical, legal 114) - both 41st-wave determinism
  witnesses, reproducing the wave-lost KEY_DONE observations
  at the result level. Audit 41/41 PASS. -> 41/63 = 41
  LOSS(2), WIN 0. Runner r9 on 412033 + 412014. 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch.

## 2026-12-30 2330z lane ck25
- +412033 LOSS(2) @15M clean (gate 7,654,013 4/4, third
  8,993,630 pair-identical, legal 112). +411994 LOSS(2) @15M
  clean (gate 5,411,595 4/4, third 6,299,666 pair-identical,
  legal 110). Audit 43/43 PASS. -> 43/63 = 43 LOSS(2), WIN 0.
  412014 INDET at 15M -> 30M battery in flight (first
  non-standard key since 412106); 411540 also in flight.
  11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## 2026-12-30 2330z lane ck26
- +411540 LOSS(2) @15M clean (gate 5,402,908 4/4, third
  6,288,851 pair-identical, legal 96). Audit 44/44 PASS. ->
  44/63 = 44 LOSS(2), WIN 0. 412014 30M battery + 408067 in
  flight. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## 2026-12-30 0612z takeover6 stake
- Orphan takeover after the 2330z lane died (bar 03:05:10Z
  expired 3h+): 44/63 = 44 LOSS(2), WIN 0. Lost unpublished
  (resume-safe cold): 412014 (30M battery mid-b2) + 408067.
  Bridge + k18cal TAKEOVER6 + audit 44/44 + runner r10
  relaunch to follow. 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 2026-12-30 0612z takeover6 evidence
- Bridge 235/235 git-blob-SHA-1-exact (functional set; history
  logs not re-fetched, partial-bridge precedent); engine pins
  4/4. k18cal TAKEOVER6 bracket PASS 06:23:01Z (gate 2,794,769
  node-exact x2, third 3,206,199/1,825,665/66,792 clean; raw
  pair republished with the append). Fixed audit 44/44 PASS 0
  FAIL. Runner r10 launched 06:23:12Z (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) on 412014 + 408067 cold. 44/63 = 44
  LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 2026-12-30 0612z ck27 (+408067)
- +408067 LOSS(2): the 2330z-lost key, cold re-measured.
  Gate 12,935,370 node-exact 4/4 result=2; third A/B at 15M
  INDET runlimit:cap pair-identical (15,000,001 / 7,810,364);
  A30/B30 at 30M pair-identical 15,243,563 / 7,949,327 clean,
  result=2 == gate (third-escalation pattern, 2200z ck2
  precedent). Legal 104. Audit 45/45 PASS. -> 45/63 = 45
  LOSS(2), WIN 0. 412014 30M battery + 307761 in flight.
  11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## 2026-12-30 0612z recovery (env-reset wave ~07:09Z)
- Wave killed r10 + local kit. Recovery stake fdaa250c, then
  re-bridge 345-file functional set 345/345 blob-exact,
  k18cal RECOVERY bracket PASS 07:40:17Z (pins 4/4, gate
  2,794,769 node-exact x2, third 3,206,199/1,825,665/66,792
  clean), audit 45/45 PASS, runner r11 relaunch 07:41:05Z on
  412014 (30M battery cold) + 307761 (cold re-measure). 45/63
  = 45 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch.

## 2026-12-30 0612z ck28 (+307761)
- +307761 LOSS(2): wave-lost fully-measured key, cold
  re-measured. Gate 3,967,453 node-exact 4/4 result=2; third
  A/B pair-identical 4,573,639 / 2,536,105 clean (matches the
  pre-wave observation exactly); legal 109. Audit 46/46
  PASS. -> 46/63 = 46 LOSS(2), WIN 0. 412014 30M battery in
  flight. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## 2026-12-30 0612z ck29 (+401047)
- +401047 LOSS(2): gate 5,304,478 node-exact 4/4 result=2;
  third A/B pair-identical 6,190,030 / 3,455,378 clean; legal
  99. Audit 47/47 PASS. -> 47/63 = 47 LOSS(2), WIN 0. 412014
  30M battery in flight. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch.

## 2026-12-30 1030z takeover7 (orphan, bar-expired)
- 0612z owner silent since ck29 08:05:21Z (bar 10:05Z expired).
  Stake 37e6bfc5; bridge 156/156 blob-exact; k18cal TAKEOVER7
  bracket PASS 10:41:22Z (gate 2,794,769 node-exact x2, third
  3,206,199/1,825,665/66,792 clean); audit 47/47 PASS; runner
  r12 relaunch 10:41:35Z on 412014 (30M battery cold) + 392232
  (cold). 47/63 = 47 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch.

## 2026-12-30 1030z ck30 (+392232 +380313 +364845)
- All LOSS(2) @15M standard clean: 392232 gate 3,081,008
  node-exact 4/4, third pair-identical 3,519,648, legal 111
  (cold re-measure of the 0612z wave-lost key); 380313 gate
  2,853,998 4/4, third 3,258,762, legal 114; 364845 gate
  3,193,223 4/4, third 3,672,911, legal 107. Audit 50/50
  PASS. -> 50/63 = 50 LOSS(2), WIN 0. 412014 30M battery +
  343199 third phase in flight. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch.

## 2026-12-30 1030z ck31 (+343199)
- LOSS(2) @15M standard clean: gate 7,690,321 node-exact
  4/4, third A/B pair-identical 9,120,315 / 4,817,544,
  legal 114. Audit 51/51 PASS. -> 51/63 = 51 LOSS(2), WIN 0.
  412014 30M battery (b1 result=2 24,355,652, b2 running) +
  412087 in flight. 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch.
