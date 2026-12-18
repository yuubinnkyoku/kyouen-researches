# n11 class-15601 battery (1910z, 2026-12-18): the next UNCLAIMED r6 fail-closed
# queue item 15601@54 has TWO WIN cost children -- keys 526790
# (1153202979583558656:264, legal 89) and 526862 (1153202979583558656:272,
# legal 91) are each WIN(1) by the full two-implementation protocol -- so under
# measurement adoption class 15601 is excluded_now and the r6 fail-closed queue
# head moves past 15601 (5473/16957 batteries are in flight with the parallel
# 1855z/1905z sessions; after those, the 56-band)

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
claim-before-battery; one push race with cd027a82 disclosed there).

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
  reproduced byte-exactly (raw-k18cal-gate.txt / raw-k18cal-third.txt).
  Disclosure: three k18cal runs are in the raw files -- START (19:11Z),
  one run at the stop-at-first-WIN halt (19:20Z, before the deliberate
  continuation), and END. The halt-time run is an extra calibration point,
  not a bracket violation of the measured rows.

## The results (output/costchild-verdict-15601.csv)

Class 15601 (each key serves only 15601):

- **key 526790 = 1153202979583558656:264, legal 89: WIN(1)** -- gate 4/4
  fresh-cold node-exact @8,527,300 nodes @15M; third A/B pair-identical WIN
  @10,008,791 / 5,406,232 (clean, ttOverwrites=5,814,487). Worklist priority
  497; measured 2nd in priority order. **First WIN child -> battery halted
  per stop-at-first-WIN** (claimed policy).
- **key 526862 = 1153202979583558656:272, legal 91: WIN(1)** -- 15M 4/4
  INDET (nodes hit the 15,000,000 cap in all 4 passes) -> 30M battery 4/4
  node-exact WIN @22,303,664; third A/B pair-identical WIN @26,851,352 /
  14,196,341 @30M (clean, ttOverwrites=22,657,048). Worklist priority 498;
  measured as the deliberate continuation (STOP_AT_WIN=0) for a redundancy
  WIN child.
- key 514188 = 1153202979583558656:260, legal 92: LOSS(2) -- gate 4/4
  node-exact @4,441,071; third A/B pair-identical @5,171,500 (clean,
  ttOverwrites=1,066,505). Worklist priority 496; measured 1st.

**Class-level projection (adoption-pending)**: class 15601 has WIN cost
children (two, independently two-impl confirmed) -> excluded_now under
measurement adoption. The remaining 51 worklist keys stay unknown in every
published source; they have no frontier value while 15601 is excluded.

## WIN-structure observation (observation only, no claim)

All three measured keys share lo=1153202979583558656 (worklist priorities
496-509 all do): hi=260 LOSS vs hi=264/272 WIN; 264 resolved WIN @15M
(8.5M nodes), 272 was INDET @15M and resolved WIN @30M (22.3M nodes).
Echoes the 13342 observation (WIN children sharing lo, hi in 2^k+2 family:
264 = 2^8+8 is not in that family -- recorded as-is, no claim).

## Engine / host disclosure

- No C/C++ compiler in this sandbox: the PRIMARY gate engine is the
  published node-exact replica `jsreplay.js` of the cpp exact-replay path
  (pinned host bin sha256 36542394eb3f7ab0 unavailable here), k18-calibrated
  against the same pins as every prior battery.
- Resume-safe foreground slices (host kills background processes; 1300z
  lesson); per-key done markers + append-only raw transcripts. One slice
  was killed by the 300s shell cap mid-key twice (526790 pp3, 526862 b4
  window); both resumed cleanly with per-pass skip (no double-appended
  pass lines; grep-verified before publication).
- Verdicts NOT consumed; all rows adoption-pending scratch; 11x11 UNKNOWN.
