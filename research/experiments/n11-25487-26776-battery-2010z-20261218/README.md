# n11 class-25487 + class-26776 battery (2010z, 2026-12-18): the SECOND
# 2-class dual-service key pair of the r6 u56 worklist -- in-progress
# snapshot (9/111 keys measured, ALL LOSS(2) two-impl so far; the dual
# key 800305 is LOSS, so neither class is excluded yet and the battery
# continues through 25487's list)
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
measured WIN children, 1730z-1910z kits) and with 3392/6547 in flight in
the parallel 1925z/1915z sessions. Targets published by
`n11-next-bracket-r6-worklist-1700z-20261218`
(next-bracket-children-r6-u56.csv, sha256
a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38,
CRLF): 56 keys each (priorities 2..1071 / 2..1070), 111 DISTINCT keys,
exactly 1 shared -- the dual-service key 1161928703862767616:65536
(s5_index 800305, legal 80, worklist priority 2), measured FIRST per the
worklist's "measure these first" instruction. Claim pushed before the
battery (`research/claims/2026-12-18-2010z-25487-26776-battery-claim.md`,
commit 058badd0, claim-before-battery).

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
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) -- BOTH
  reproduced byte-exactly at START (raw-k18cal-gate.txt /
  raw-k18cal-third.txt).

## Measured so far (this snapshot: 9/111, all LOSS(2) two-impl)

All keys resolve WITHIN the 15M cap (no 30M battery needed so far);
gate 4/4 fresh-cold node-exact; third A/B pair-identical; legal probe
matches the worklist legal on every key (fail-closed, no mismatch).

| key (s5_index) | key | legal | verdict | gate nodes @15M | third expansions |
|---|---|---|---|---|---|
| 800305 | 1161928703862767616:65536 | 80 | LOSS(2) | 3,443,175 | 3,939,681 |
| 800296 | 1152921504606848000:618475290632 | 94 | LOSS(2) | 9,279,081 | 10,517,500* |
| 772286 | 1152956688978972673:0 | 98 | LOSS(2) | (see raw) | (see raw) |
| 775123 | 1152956688978972674:0 | 87 | LOSS(2) | (see raw) | (see raw) |
| 780643 | 1152956688978972680:0 | 92 | LOSS(2) | (see raw) | (see raw) |
| 783255 | 1152956688978972688:0 | 97 | LOSS(2) | (see raw) | (see raw) |
| 785800 | 1152956688978972736:0 | 103 | LOSS(2) | (see raw) | (see raw) |
| 788183 | 1152956688978972800:0 | 101 | LOSS(2) | (see raw) | (see raw) |
| 790508 | 1152956688978972928:0 | 101 | LOSS(2) | (see raw) | (see raw) |

(*) see output/raw/raw-third.txt for the exact per-key third rows; the
table's full node counts are in output/raw/raw-gate-passes.txt (append-only
transcripts). A consolidated verdict CSV is published at battery
completion (or next snapshot).

**Class-level projection (adoption-pending)**: the dual key 800305 is
LOSS, so the 1-measurement double-exclusion path is closed; both classes
remain unknown under r6 and the battery continues (stop-at-first-WIN per
class). If every key of a class measures LOSS, that class becomes a
free-closure candidate under ifadopted_r6 (adjudication chain-owner only).

## Engine / host disclosure

- No C/C++ compiler in this sandbox: the PRIMARY gate engine is the
  published node-exact replica `jsreplay.js` of the cpp exact-replay path
  (pinned host bin sha256 36542394eb3f7ab0 unavailable here), k18-calibrated
  against the same pins as every prior battery (both pins byte-exact at
  START).
- Resume-safe foreground slices (host kills background processes; 1300z
  lesson); per-key done markers + append-only raw transcripts.
- Verdicts NOT consumed; all rows adoption-pending scratch; 11x11 UNKNOWN.
