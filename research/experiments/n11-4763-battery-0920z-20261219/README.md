# n11 class-4763 battery (0920z+2330z, 2026-12-19): COMPLETE — halted
# at the first WIN child (stop-at-first-WIN protocol): 33/57 unknown cost
# children measured, 32 LOSS(2) two-impl + WIN child 179264 two-impl ->
# class 4763 excluded_now candidate under measurement adoption
# (adoption-pending; verdicts NOT consumed)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. Nothing here is a class-level closure yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 4763 (viable_rank
34 under ifadopted_r6/r6w, unknown_now 57, groups_served 3; u57 band,
published by n11-next-bracket-r6-u57-worklist-0530z-20261219). Claim pushed
before the battery (0920z, commit 8f4c6c8e; checkpoints 02e37115 at 8/57 and
9540eea7 at 18/57, all LOSS(2) two-impl) and resumed at 2330z
(`research/claims/2026-12-19-2330z-4763-resume-claim.md`, commit b9e36bd0)
after the 0920z session stalled mid-key (167027 in flight, no published
rows, no done marker).

Targets: the 57 worklist rows of the u57 worklist
(next-bracket-children-r6-u57.csv) where serves_classes contains 4763.
All 57 keys are serves_count 1 (class-exclusive; no dual-service keys);
priorities 1601..2785.

## Session history and disclosures

- 0920z: claim 8f4c6c8e, k18cal START bracket byte-exact pins, 18/57
  banked all LOSS(2) two-impl @15M (checkpoints 02e37115, 9540eea7), then
  stalled mid-key (167027 gate passes in flight, never published).
- 2330z (this closure): audit-first re-parse of the published raw BEFORE
  the resume claim (288 gate replay rows / 18 distinct keys, 0 WIN, third
  A/B pair-identical LOSS(2) each, k18cal START pins byte-exact, verdict
  CSV 18 rows reproduced byte-exact by the builder). Kit staged verbatim
  from main (every staged file git-blob-SHA verified byte-exact; engines
  at the lane pins jsreplay.js 845856175d3c793a... / third_impl.js
  08ea958ff59c3234..., fail-closed sha checks in the driver). Resume
  k18cal bracket run BEFORE any measurement (raw-k18cal-resume-2330z.txt):
  gate pin `88,0,15000000,2,2794769` 2 passes node-exact, third pin
  `third,k18cal,5,88,88,2,3206199,1825665` node-exact (ttOverwrites=66792).
- 167027 (the 0920z mid-key) was re-measured from scratch per the claim
  (its in-flight rows were never published); resolved LOSS(2) two-impl
  @1,601,389 / third @1,813,368.
- Checkpoints: ad7ee745 (7 keys, 25/57, fetch-back 25/25 blob-exact),
  2c7840b8 (4 keys, 29/57, fetch-back 15/15 blob-exact), this closure.

## Results (verdict CSV, 33 rows, 0 mismatches)

`output/costchild-verdict-4763.csv` (md5 0aa0865bae4877298e615b4c2b5348d7;
deterministic, two runs byte-identical; gate 4/4 fresh-cold node-exact each;
third A/B pair-identical each):

- 32 LOSS(2) two-impl rows: 18 from the 0920z leg (117572, 123238, 128728,
  134175, 139360, 146565, 150958, 155200, 159244, 163336, 179251, 179252,
  179256, 179266, 179267, 179268, 179278, 179281) + 14 from the 2330z leg
  (65975, 167027, 168779, 172503, 179114, 179249, 179250, 179257, 179258,
  179259, 179260, 179261, 179262, 179263), all resolved at the 15M cap
  (key/legal/nodes in the CSV).
- **179264 `1153765930107404288:0` legal 94 — WIN(1) two-impl**: gate
  pp1-pp4 @15M all INDET (runlimit:cap) -> 30M battery b1-b4 all WIN
  fresh-cold node-exact @15,059,406; third A/B @30M pair-identical WIN
  @17,906,680 (ttOverwrites=13,712,376) -> STOP_FIRST_WIN halt at 33/57
  (00:30:22Z).

All legal probes matched the worklist legal (fail-closed, 0 mismatches).

## STOP_AT_WIN halt handling

The driver's stop-at-first-WIN exit bypasses its k18cal END block
(2315z/2330z/2140z lesson), so the END bracket was run manually at halt
(raw-k18cal-end-2330z.txt): gate pin `88,0,15000000,2,2794769` 2 passes
node-exact, third pin `third,k18cal,5,88,88,2,3206199,1825665` node-exact
(ttOverwrites=66792).

The WIN child was independently re-verified fresh-cold. rv rows are
appended to the main raw transcripts with distinct tags (`rv1` gate row in
raw-gate-passes.txt; `rvA`/`rvB` third rows in raw-third.txt): gate rv1
WIN @15,059,406 node-exact vs b1-b4; third rvA/rvB WIN @17,906,680
pair-identical node-exact vs A/B (wallS excluded). The builder ignores
non-pp/b and non-A/B tags mechanically (re-verified: 33 rows, 0 mismatches
with the rv rows present).

**Disclosure (rvA/rvB wrong-lo incident):** the first independent
re-verification attempt for the third pair was launched with the wrong
key_lo (179261's `1153519639502782464` instead of 179264's
`1153765930107404288`). The engine fail-closed on it (GATE_FAIL, "legal
count mismatch: derived=97 declared=94") — no verdict was produced. The
two invalid GATE_FAIL rows were removed from raw-third.txt BEFORE
publication (they were never banked or published) and the pair was re-run
with the correct lo, producing the rvA/rvB rows above. The fail-closed
legal gate caught the error exactly as designed.

## Bank status (adoption-pending, final)

4763: **33/57 measured, 32 LOSS(2) two-impl + 1 WIN child (179264)
two-impl -> excluded_now candidate under measurement adoption**. The
remaining 24 keys are unmeasured (stop-at-first-WIN halt; they are
serves_count 1 class-exclusive per the u57 worklist, so no other class's
battery is affected). WIN/LOSS adjudication is chain-owner only; verdicts
are NOT consumed.

## Resume (if a later session continues past the WIN)

The driver `scripts/measure_4763.sh` is resume-safe (per-key done markers;
per-pass skip grep). Run with STOP_AT_WIN=0 to continue past 179264; the
next unmeasured key in worklist priority order is 179265
(`1225542049168621568:0`, legal 96, per input/keys-4763.txt). Engine sha
pins are fail-closed in the driver; verify MANIFEST-sha256 before resuming.
