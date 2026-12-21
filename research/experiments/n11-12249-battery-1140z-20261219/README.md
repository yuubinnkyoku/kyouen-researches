# n11 class-12249 battery (1140z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 12249 - viable_rank 38 under
ifadopted_r6/r6w, from the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`) - COMPLETE at the 2215z
resume session (STOP_FIRST_WIN halt on WIN child 168462) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "12249 excluded_now" (below) is a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 12249: viable_rank 38 in the u57 worklist, unknown_now 57. Keys:
the 57 class-12249 rows of `next-bracket-children-r6-u57.csv` (priorities
338..2773), all serves_count 1 (class-exclusive; no dual-service key, no
overlap with any in-flight battery key set - machine-checked at staging
by the 0530z worklist session). Mean legal 95.9 (min 88, max 105).

Claim pushed before the battery:
`research/claims/2026-12-19-1140z-12249-battery-claim.md`.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after (and at every resume); pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  Brackets in this kit: START (1140z), postreset-2010z, resume-1910z,
  resume-2215z (pre-reset), resume-2215z-2 (post-env-reset), END
  (raw-k18cal-end-2215z.txt, manual at halt - the known stop-exit gap).
  All PASS, both pins byte-exact.
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on all fields except wallS; third INDET at the gate's
  resolving cap -> A30/B30 escalation @30M (mechanized; 361221 used it).
- STOP_AT_WIN=1 only. Engines: jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c... (driver fail-closed sha pins).

## Status (COMPLETE at checkpoint 20: 55/57 keys measured, STOP_FIRST_WIN
halt on WIN child 168462)

- **WIN child: 168462** (`3458764513824735232:16777217`, legal 94):
  gate 4/4 fresh-cold node-exact WIN(1) @7,228,855 @15M; third A/B
  pair-identical WIN(1) @8,485,829 / third-nodes 4,519,629, clean,
  ttOverwrites=4,291,568; independent re-verification rv1/rvA/rvB
  (raw-168462-reverify-2215z.txt) node-exact PASS. Halt at 55/57
  (00:02:00Z); 2 keys unmeasured per STOP_AT_WIN: 274210, 54735.
- The other 54 measured keys: all LOSS(2) two-impl (gate 4/4 node-exact
  at the resolving cap + third A/B pair-identical). Heaviest: 389889
  LOSS(2) @17,121,773 @30M (4/4 INDET @15M), 343034 LOSS(2) @15,137,123
  @30M (4/4 INDET @15M, third A/B @18,037,497), 394033 LOSS(2)
  @10,242,336 @15M, 411964 LOSS(2) @10,273,449 @15M.
- Verdict CSV (`output/costchild-verdict-12249.csv`): 55 rows, 0
  gate==third verdict mismatches, 0 pair mismatches (build_verdict.py
  integrity gate; 1 note: 361221 third-INDET-at-gate-cap escalated
  30M).
- Session lineage: 1140z claim + first checkpoints -> 1910z resume
  (15 checkpoints, last 3c0eb7f5) -> 2215z resume (claim
  2026-12-19-2215z-12249-resume-claim.md, checkpoints ck18 18eae3ea /
  ck19 2a919809 / ck20 dac6ca12 + this closure).
- Env-reset incident (disclosed): a host environment reset (Koyeb)
  destroyed the local workspace mid-slice after ck17. Unpublished loss:
  3 completed keys (414296, 413656, 411964) + 408799 (pp1-2 only).
  All four were re-measured fresh-cold post-reset and are node-exact
  against the pre-reset measurements (414296 @3,566,816; 413656
  @1,946,254; 411964 @10,273,449; 408799 @7,656,540) - an unplanned
  cold replication. The pre-reset raw rows are NOT in this transcript
  (lost unpublished); the published rows are the post-reset
  measurements.
- Kit gap note (disclosed): the 1140z/1910z sessions published only 15
  of the per-key input/gate-*.csv files. All 55 measured keys' gate
  CSVs are now present, regenerated deterministically (driver printf
  format) and byte-identical (git blob sha) to the 15 previously
  published. legal-*.txt for the 40 pre-ck18 keys were re-fetched from
  main for this MANIFEST; the legal probe is deterministic except
  wallS.

## Projection (adoption-pending)

Under ifadopted_r6 (if these measurements are adopted), class 12249
takes the excluded_now projection (WIN cost child 168462). 11x11
empty board: UNKNOWN (unchanged).
