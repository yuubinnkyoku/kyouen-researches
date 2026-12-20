# n11 class-25487 + class-26776 battery (2010z, 2026-12-18): the SECOND
# 2-class dual-service key pair of the r6 u56 worklist -- COMPLETE
# (2026-12-20T10:40Z, 1030z takeover session; 57/111 keys measured,
# STOP_AT_WIN: class 26776 EXCLUDED via measured WIN child 831029;
# class 25487 all-56 LOSS(2) two-impl -> free-closure candidate,
# adoption-pending, adjudication chain-owner only)
(long-lane; incremental publication per the 1745z lesson -- raw files
accumulate, this README is refreshed at each snapshot push)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The rows below are measured engine facts
  (two independent implementations, node-exact). The CLASS-level statements
  are PROJECTIONS conditional on the chain owner adopting these measurements
  as a verdict source. WIN/LOSS adjudication is chain-owner only.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of classes 25487 and
26776 (viable_rank 19/20 under ifadopted_r6/r6w, both unknown_now 56,
groups_served 3 each) -- the second 2-class dual-service pair of the r6
fail-closed queue, after 5343/13342/5473/16957/15601 (all excluded via
measured WIN children, 1730z-1910z kits). Targets published by
`n11-next-bracket-r6-worklist-1700z-20261218`
(next-bracket-children-r6-u56.csv, sha256
a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38,
CRLF): 56 keys each (priorities 2..1071 / 2..1070), 111 DISTINCT keys,
exactly 1 shared -- the dual-service key 1161928703862767616:65536
(s5_index 800305, legal 80, worklist priority 2), measured FIRST per the
worklist's "measure these first" instruction. Claim pushed before the
battery (`research/claims/2026-12-18-2010z-25487-26776-battery-claim.md`,
commit 058badd0, claim-before-battery).

Session lineage: 2010z claimed and banked 33/111 (snapshot 3, commit
91ae5940) -> 0030z resumed, banked 16 more (49 done, stalled ~9h
unclosed, claim CLOSED superseded) -> **1030z takeover (claim commit
cc7b0edf) completed the battery**: audit-first re-parse of the
published raw (200 gate replay rows / 49 distinct keys / 0 WIN / all
result=2 / node-exact / third A/B pair-identical / legal 49/49 / k18cal
pins byte-exact), then +8 keys in one detached slice: phase 1 class
25487 completed (800302, 800094, 800294, 485388, 405719, 314934,
214526 -- all LOSS(2) two-impl, 56/56, 0 WIN), phase 2 class 26776
halted at its FIRST key 831029 = **WIN(1) two-impl** (STOP_AT_WIN).

Protocol unchanged from the 1730z/1745z/1910z kits:

- gate: `jsreplay.js` (sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df),
  4 fresh-cold passes @15M node budget, node-exact on replay fields
  (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes);
- third: `third_impl.js` (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998), A/B
  pair at the resolving cap, node-identical on fields 1-8,10- (wallS
  excluded);
- k18cal bracket: gate pin `88,0,15000000,2,2794769` (2 passes,
  node-exact) and third pin
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) --
  reproduced byte-exactly at START, at the 1030z resume
  (raw-k18cal-resume-1030z.txt), and at END.

## Outcome (battery COMPLETE, 57/111 measured, STOP_AT_WIN)

All keys resolve WITHIN the 15M cap (no 30M battery needed); gate 4/4
fresh-cold node-exact on every measured key; third A/B pair-identical
on fields 1-8,10- (57/57, machine-checked); legal probe matches the
worklist legal on every key (fail-closed, 0 mismatches); 0 gate==third
verdict mismatches. Consolidated verdict CSV:
`output/costchild-verdict-25487-26776.csv` (57 rows, builder
`scripts/build_verdict.py`, deterministic from the raw transcripts).

**Class-level projection (adoption-pending, adjudication chain-owner
only)**:

- **class 26776: EXCLUDED under ifadopted_r6** -- its first worklist
  child 831029 (key 1152922604118475776:549755813896, legal 94)
  measured **WIN(1)** two-impl: gate 4/4 fresh-cold node-exact
  6,363,805 nodes @15M; third A/B pair-identical WIN(1) 7,487,661 /
  3,973,418 nodes (ttOverwrites=3,294,558). Same pattern as
  5343/13342/5473/16957/15601.
- **class 25487: free-closure candidate under ifadopted_r6** -- all 56
  children measured LOSS(2) two-impl, 0 WIN (dual key 800305 LOSS
  closes the 1-measurement double-exclusion path).
- 11x11 empty board UNKNOWN (unchanged).

## Engine / host disclosure

- No C/C++ compiler in this sandbox: the PRIMARY gate engine is the
  published node-exact replica `jsreplay.js` of the cpp exact-replay path
  (pinned host bin sha256 36542394eb3f7ab0 unavailable here), k18-calibrated
  against the same pins as every prior battery (pins byte-exact at
  START / resume / END).
- Resume-safe per-key done markers + append-only raw transcripts; the
  1030z slice ran detached (setsid nohup) with resume-safe re-entry.
- Verdicts NOT consumed; all rows adoption-pending scratch; 11x11 UNKNOWN.
