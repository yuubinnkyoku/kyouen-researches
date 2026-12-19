# n11 class-7948 battery (0215z+2200z+2250z, 2026-12-19): COMPLETE — halted
# at the first WIN child (stop-at-first-WIN protocol): 26/56 unknown cost
# children measured, 25 LOSS(2) two-impl + WIN child 182218 two-impl -> class
# 7948 excluded_now candidate under measurement adoption (adoption-pending;
# verdicts NOT consumed)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. Nothing here is a class-level closure yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 7948 (viable_rank
15 under ifadopted_r6/r6w, unknown_now 56, groups_served 3). Claim pushed
before the battery (0150z, 0fc7dd71-lineage; kit
n11-7948-battery-0215z-20261219 published output/raw only) and resumed at
2200z (`research/claims/2026-12-19-2200z-7948-resume-claim.md`, commit
23d64291) after the 0150z session stalled mid-key (11/56 banked all LOSS(2),
265765 gate pp1-pp3 banked, no done marker).

Targets: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 7948. All 56 keys are serves_count 1 (no
dual-service keys); machine cross-checked at staging against the published
key files of every in-flight battery: overlap 0. Worklist priorities
338..1200.

## Session history and disclosures

- 0150z/0215z: 11/56 banked, all LOSS(2) two-impl @15M (verdict rows for
  these 11 keys are in the CSV; the 0215z kit published only output/raw —
  no scripts/input/README/verdict CSV).
- 2200z: resume claim 23d64291 (audit-first re-parse of the published raw;
  kit reconstruction disclosed in the claim). That session measured 265765
  (complete, LOSS, third @2,644,868), 269496 and 274595 (complete), and
  278016 (gate pp1-pp2) — **all four lost unpublished in a sandbox
  environment reset (~2242Z, Koyeb remote failure) and recorded as LOST**,
  not as results.
- 2250z (this closure): post-reset restage from the published kit (all 28
  published output/raw files git-blob-SHA verified byte-exact; engine pins
  re-verified: jsreplay.js 845856175d3c793a..., third_impl.js
  08ea958ff59c3234...). Kit reconstruction published with checkpoint 1
  (commit 4ce3f6e0): keys-7948.txt machine-extracted from the pinned u56
  worklist CSV (CRLF-restored, sha256 verified), measure_7948.sh derived
  from the published measure_17061.sh with the third escalation
  MECHANIZED in-driver (cap 15M -> A30/B30 @30M, cap 30M -> A60/B60 @60M,
  per the 2140z 531376 lesson; escalated tags match
  build_verdict_7948.py's 30M/60M tiers), build_verdict_7948.py from the
  published 17061 builder (60M tier included). Resume k18cal bracket run
  BEFORE any measurement (raw-k18cal-resume-2250z.txt): gate pin
  `88,0,15000000,2,2794769` 2 passes node-exact, third pin
  `third,k18cal,5,88,88,2,3206199,1825665` node-exact (ttOverwrites=66792).
- **Cross-reset node-exact reproduction (7th lane observation):** the lost
  2200z 265765 measurement was re-derived fresh-cold and the third resolved
  at exactly the lost session's node count (LOSS @2,644,868, A/B
  pair-identical), as were 269496/274595; 278016 was re-measured from
  scratch (its lost pp1-pp2 were never published).
- Checkpoints: 4ce3f6e0 (3 recovered keys + kit reconstruction, 14/56),
  6a94c7cb (6 keys, 20/56), this closure (26/56 + STOP_FIRST_WIN).

## Results (verdict CSV, 26 rows, 0 mismatches)

`output/costchild-verdict-7948.csv` (md5 a97ecdb2c80f8784489aa0a7206ed7d6;
deterministic, two runs byte-identical; gate 4/4 fresh-cold node-exact each;
third A/B pair-identical each; all 26 keys resolved at the 15M cap — no 30M
battery and no third escalation was needed in this battery):

- 25 LOSS(2) two-impl rows: 226406, 231752, 236955, 241938, 246811,
  250635, 253610, 257768, 261823, 265765, 269496, 274595, 278016, 283993,
  287041, 287042, 287043, 287056, 287057, 287058, 287059, 287060, 287061,
  287063, 287067 (key/legal/nodes in the CSV).
- **182218 `1153484729773719552:0` legal 78 — WIN(1) two-impl**: gate 4/4
  fresh-cold node-exact WIN @4,330,436 @15M; third A/B pair-identical WIN
  @5,041,818 (ttOverwrites=957,216) -> STOP_FIRST_WIN halt at 26/56
  (23:22:41Z).

All legal probes matched the worklist legal (fail-closed, 0 mismatches).

## STOP_AT_WIN halt handling

The driver's stop-at-first-WIN exit bypasses its k18cal END block
(2315z/2330z/2140z lesson), so the END bracket was run manually at halt
(raw-k18cal-end-2330z.txt): gate pin `88,0,15000000,2,2794769` 2 passes
node-exact, third pin `third,k18cal,5,88,88,2,3206199,1825665` node-exact
(ttOverwrites=66792).

The WIN child was independently re-verified fresh-cold. Disclosed deviation
from the 17061 kit's separate raw-reverify file: the rv rows are appended
to the main raw transcripts with distinct tags (`rv1` gate row in
raw-gate-passes.txt; `rvA`/`rvB` third rows in raw-third.txt) — gate rv1
WIN @4,330,436 node-exact vs pp1-pp4; third rvA/rvB WIN @5,041,818
pair-identical node-exact vs A/B (wallS excluded). The builder ignores
non-pp/b and non-A/B tags mechanically; verdict extraction is unaffected
(re-verified: 26 rows, 0 mismatches with the rv rows present).

## Bank status (adoption-pending, final)

7948: **26/56 measured, 25 LOSS(2) two-impl + 1 WIN child (182218)
two-impl -> excluded_now candidate under measurement adoption**. The
remaining 30 keys are unmeasured (stop-at-first-WIN halt; they are
serves_count 1 class-exclusive per the u56 worklist, so no other class's
battery is affected). WIN/LOSS adjudication is chain-owner only; verdicts
are NOT consumed.

## Resume (if a later session continues past the WIN)

The driver `scripts/measure_7948.sh` is resume-safe (per-key done markers;
per-pass skip grep). Run with STOP_AT_WIN=0 to continue past 182218; the
next unmeasured key in worklist priority order is 287062
(1188950576839262208:0, legal 95, per input/keys-7948.txt). Engine sha pins are fail-closed in the driver;
verify MANIFEST-sha256 before resuming.
