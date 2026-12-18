# n11 class-15601 battery (1910z, 2026-12-18): the next UNCLAIMED r6 fail-closed
# queue item 15601@54 has FOUR WIN cost children -- keys 526790
# (1153202979583558656:264, legal 89), 526862 (:272, legal 91), 526945
# (:288, legal 92) and 527440 (:320, legal 88) are each WIN(1) by the full
# two-implementation protocol (plus two LOSS children 514188/518297) -- so
# under measurement adoption class 15601 is excluded_now and the r6
# fail-closed queue head moves past 15601
# (5473/16957 batteries in flight with the parallel 1855z/1905z sessions;
# 6547 in flight with 1915z; after those, the 56-band)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The rows below are measured engine facts
  (two independent implementations, node-exact). The CLASS-level statement
  ("15601 excluded_now") is a PROJECTION conditional on the chain owner
  adopting these measurements as a verdict source. WIN/LOSS adjudication is
  chain-owner only.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 15601 (viable_rank 5
under ifadopted_r6/r6w, unknown_now 54, groups_served 4) -- the next unclaimed
item of the r6 fail-closed queue after 5343 (excluded via the 1730z WIN child
199719), 13342 (excluded via the 1745z WIN children 460210/460213/460202),
5473 (claimed by the parallel 1855z session, 0516280c) and 16957 (claimed by
the parallel 1905z session, 11f7780e; its kit's 2nd key 507434 is already
WIN, cd027a82). Targets published by
`n11-next-bracket-r6-worklist-1700z-20261218`
(next-bracket-children-r6-u56.csv, sha256
a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38,
CRLF): exactly 54 serving keys, ALL serves_count 1, worklist priorities
496..1196, mean legal 92.4. Claim pushed before the battery
(`research/claims/2026-12-18-1910z-15601-battery-claim.md`, commit 0dff3e89,
claim-before-battery; one push race with the parallel cd027a82 disclosed
there). Kit commit 1 (f07f4b83, 19:40Z) published docs+scripts+inputs+raw
covering keys 514188/526790/526862.

Protocol unchanged from the 1730z 5343 / 1745z 13342 kits:

- gate: `jsreplay.js` (sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df),
  4 fresh-cold passes @15M node budget, node-exact on replay fields
  (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes);
- third: `third_impl.js` (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998), A/B
  pair at the resolving cap, node-identical on fields 1-8,10- (wallS
  excluded);
- k18cal bracket: gate pin `88,0,15000000,2,2794769` (2 passes each,
  node-exact) and third pin
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) -- ALL
  reproduced byte-exactly. Four k18cal runs are in the raw files: START
  (19:11Z, pre-reset), one at the stop-at-first-WIN halt (19:20Z,
  pre-reset; both in kit commit 1), one at 20:34Z post-reset, and the
  final END bracket (20:37Z post-reset, after the last key 518297
  completed at 20:36:38Z). All four reproduce both pins byte-exactly.

## The results (output/costchild-verdict-15601.csv)

Class 15601 (each key serves only 15601; 6 keys measured, then halted):

- **key 526790 = 1153202979583558656:264, legal 89: WIN(1)** -- gate 4/4
  fresh-cold node-exact @8,527,300 nodes @15M; third A/B pair-identical WIN
  @10,008,791 / 5,406,232 (clean, ttOverwrites=5,814,487). Worklist
  priority 497; measured 2nd. **First WIN child -> battery halted per
  stop-at-first-WIN** (claimed policy; disclosed in commit 1).
- **key 526862 = 1153202979583558656:272, legal 91: WIN(1)** -- 15M 4/4
  INDET -> 30M battery 4/4 node-exact WIN @22,303,664; third A/B
  pair-identical WIN @26,851,352 / 14,196,341 @30M (clean,
  ttOverwrites=22,657,048). Priority 498; deliberate continuation
  (STOP_AT_WIN=0) for a redundancy WIN child. Raw in kit commit 1.
- **key 526945 = 1153202979583558656:288, legal 92: WIN(1)** -- 15M 4/4
  INDET -> 30M battery 4/4 node-exact WIN @25,194,165; third A/B
  pair-identical WIN @29,969,112 / 15,883,262 @30M (clean,
  ttOverwrites=25,774,808). Priority 499. **Measured once pre-reset
  (transcripts lost to the mid-session environment reset, values recorded
  in the session log) and RE-MEASURED from scratch post-reset: every
  field reproduced node-exactly** (15M 4x INDET @15,000,000; 30M 4x WIN
  @25,194,165; third pair @29,969,112 / 15,883,262,
  ttOverwrites=25,774,808). The published raw is the post-reset
  measurement.
- **key 527440 = 1153202979583558656:320, legal 88: WIN(1)** -- gate 4/4
  node-exact @3,002,370 @15M; third A/B pair-identical WIN @3,451,242 /
  1,914,342 (clean, ttOverwrites=111,116). Priority 500; measured
  post-reset (the STOP_AT_WIN=0 continuation driver completed it before
  the session halted the battery -- disclosed as measured; no
  pre-reset/post-reset pair exists for this key).
- key 514188 = 1153202979583558656:260, legal 92: LOSS(2) -- gate 4/4
  node-exact @4,441,071; third A/B pair-identical @5,171,500 (clean,
  ttOverwrites=1,066,505). Priority 496; measured 1st. Raw in kit
  commit 1.
- key 518297 = 1153202979583558656:8448, legal 100: LOSS(2) -- gate 4/4
  node-exact @5,879,228 @15M; third A/B pair-identical @6,930,470 /
  3,653,178 (clean, ttOverwrites=2,739,994). Priority 501; measured
  post-reset (the continuation driver's gate battery ran in the
  20:32-20:36Z window, third pair completed at 20:36:38Z; the battery
  was then halted before key 527452).

**Class-level projection (adoption-pending)**: class 15601 has WIN cost
children (four, independently two-impl confirmed; three of them with
full published raw) -> excluded_now under measurement adoption. The
remaining 48 worklist keys stay unknown in every published source; they
have no frontier value while 15601 is excluded. Battery halted
deliberately after 6 keys (4 WIN + 2 LOSS).

## WIN-structure observation (observation only, no claim)

All six measured keys share lo=1153202979583558656 (worklist priorities
496-509 all do): hi=260 LOSS, hi=264/272/288/320 WIN, hi=8448 LOSS.
Resolution cost is non-monotone in hi: 264 resolved WIN @15M (8.5M
nodes), 272 INDET @15M -> WIN @30M (22.3M), 288 INDET @15M -> WIN @30M
(25.2M), 320 WIN @15M cheap (3.0M), 260/8448 LOSS @15M (4.4M/5.9M).
Echoes and extends the 13342 observation (WIN children sharing lo, hi
family structure); recorded as-is, no claim.

## Mid-session environment reset (disclosed, evidence preserved)

The sandbox reset AFTER kit commit 1 (f07f4b83, 19:40Z) but BEFORE the
final publication: the local raw of the pre-reset 526945 measurement (the
only key measured between commit 1 and the reset, 19:44-20:02Z) and of the
pre-reset k18cal END run (20:04Z) were lost. Recovery (1745z precedent):

- Kit re-staged from GitHub commit f07f4b83 (engine sha re-pinned:
  jsreplay 8458..., third 08ea9... both exact).
- 526945 re-measured from scratch post-reset; all fields reproduced
  node-exactly (values above) -- a genuine fresh-cold cross-check across
  an environment rebuild, now the PUBLISHED raw for that key.
- k18cal END re-run post-reset, pins reproduced byte-exactly.
- No other pre-reset raw was lost (commit 1 covers 514188/526790/526862
  and both pre-reset k18cal runs).

## Engine / host disclosure

- No C/C++ compiler in this sandbox: the PRIMARY gate engine is the
  published node-exact replica `jsreplay.js` of the cpp exact-replay path
  (pinned host bin sha256 36542394eb3f7ab0 unavailable here), k18-calibrated
  against the same pins as every prior battery.
- Resume-safe foreground slices (host kills background processes; 1300z
  lesson); per-key done markers + append-only raw transcripts. Several
  slices were killed by the 300s shell cap mid-key; all resumed cleanly
  with per-pass skip (no double-appended pass lines; grep-verified).
- Verdicts NOT consumed; all rows adoption-pending scratch; 11x11 UNKNOWN.
