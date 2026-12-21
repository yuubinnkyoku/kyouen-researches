# n11 5160 lane third-party inflight preverify ~0255Z 2026-12-09 (read-only live snapshot, not the lane owner)

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all
times. No verdict is consumed by this experiment; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Read-only live-snapshot pre-verification of the 167th class-5160
lane (probe worklist rows 1396-1450, 55 rows) by a third-party
session (the ~02:10Z long-term-lane session that reclaimed
14161/14168/14170/8583, claim 526dd133). The lane is owned and
ACTIVELY DRIVEN by the parallel ~02:06Z session (r1424 third pair in
flight during the snapshot). This kit writes nothing into the lane
directory; all reads are from the knowledge mount.

## Parser

**NEW FROM-SCRATCH PARSER.** No owner-published preverify parser
existed for this lane (the 34197/15601 parsers in kit 67b9dcf6 /
58ac2379 lineage cover different lanes). `scripts/preverify_5160.py`
was written from scratch for this kit: field conventions were
re-derived from the raw transcripts of this lane and cross-checked
against the published 34197/15601 conventions (identical shapes:
`replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi`
gate lines, `third,row,stones,legal,legal2,result,nodes,tt,wall_s,...`
third lines, `result nodes cap [indef|pair-identical]` done markers).

Checks in the parser (V0-V4, first from-scratch 5160 parser):

- **V0 pins**: sha256 of host_bin (36542394eb...), third_impl.js
  (08ea958ff...), probe-worklist.csv (202992f543...), k18.input.csv
  (40a6aa78...) against the fleet-wide pins. **4/4 OK.**
- **V1 input-vs-worklist**: all 55 `rNNN.input.csv` first lines
  re-derived from the pinned worklist (columns 3/4/5), string-exact.
  **55/55 exact.**
- **V2 dup-key scan** (string keys, the 154th-session awk-numeric
  pitfall avoided): intra-segment 0, cross vs rows 1..1395 = **0**
  (re-derives the lane README's prep-time finding).
- **V3 k18cal**: gate pp1/pp2 replay fields [88,0,15000000,2,2794769]
  equal; third line result=2 nodes=3206199 status=clean. **OK**
  (fleet-standard k18 calibration values).
- **V4 INFLIGHT-THIRD classification**: rows whose gate re-derivation
  passes 4/4 but whose third files are not yet written are classified
  INFLIGHT-THIRD (live lane race, disclosed, not a substantive FAIL).
  First use in a preverify kit; the 15601 kit's r2815 FAIL would have
  been this class.

## Snapshot

- Snapshot window ~02:49-02:51Z: rows 1396-1423 measured (28 rows),
  r1424 INFLIGHT-THIRD (gate 4/4 WIN(1) @15,504,428 @30M verified at
  snapshot; third pair not yet written), r1425-r1450 pending.
- 2 runs, byte-identical outputs, exit 0 both (`report-run1.txt` /
  `report-run2.txt`, cmp clean).
- `manifest-5160-0255z.txt`: sha256 of all 436 files in the lane
  output dir at ~02:50Z (live dir; r1424 partials included as
  snapshot; no read errors).

## Result (headline)

- **rows total=55 PASS=28 FAIL=0 PENDING=26 INFLIGHT-THIRD=1.
  PREVERIFY_BAD=0.**
- **PASS verdicts: 19 WIN / 9 LOSS / 0 INDET.**
- Two-impl agreement: 28/28 (all PASS rows are gate 4/4 node-exact +
  third A/B node-identical; no gate-only rows, no full-INDET rows in
  this snapshot).
- Notable rows: r1423 = two-impl WIN(1) with third escalation (gate
  WIN(1) @12,724,415 @15M, third INDET @15M -> third pair WIN(1)
  @15,074,979 @30M clean, escalation precondition verified);
  r1424 = INFLIGHT-THIRD (gate WIN(1) @15,504,428 @30M after 15M
  INDET escalation, 15M precondition verified; third pending, owner
  lane active).
- Lane history note (from the lane log, disclosed): the lane was
  orphaned between ~23:00Z Dec-8 and 02:00:53Z Dec-9 (r1423 gate
  completed 22:50:58Z, third completed 02:10:12Z after the owner
  session's 02:00:53Z reclaim with SKIP chains). No state damage:
  all 28 completed rows re-derive cleanly.

## Epistemic footer

Standard 11x11 empty board remains UNKNOWN. This kit is a read-only
third-party snapshot verification of scratch lane rows; it does not
adjudicate, consume, or publish any verdict. All rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout; conventional disclosure).
The user's computer is unreachable (scheduled-task execution).
