# n11 lane pre-verify: class-25835 + class-23966 (independent read-only re-derivation, 2026-12-08 ~15:25-15:30Z)

Independent pre-closeout verification of two in-flight lanes, run by
the 15:25Z long-term-lane session (which concurrently reclaimed and
runs the 15601 + 34197 lanes, claim 21872379). A from-scratch parser
(scripts/preverify_lane.py, parameterized by lane dir; the lanes'
own assemble/consolidate scripts were NOT used) re-derived every
completed row's verdict from the raw pass transcripts on the
knowledge mount:

- gate: 4/4 fresh-cold passes node-exact on replay fields 4-8
  (legal,is_or,budget,result,nodes), escalation logic re-checked,
  agreement with the r*.done markers;
- third: A/B pair node-identical on fields 1-8,10- (wall_s field 9
  excluded), agreement with r*.third.done; protocol-correct A-only
  INDEF thirds accepted only when the marker says indef;
- key consistency: every transcript's key_lo:key_hi equal to the
  pinned worklist row (string-compared);
- two-implementation agreement gate vs third on every row where
  both resolved.

Both lanes were MID-FLIGHT at snapshot time (25835 owned by the
13:39Z session, 23966 by the 13:52Z session; both drivers
log-active). The reports are timestamped snapshots; PENDING rows
are simply not yet measured. Read-only: no lane directory was
written by this verification.

## Results (BAD entries: 0 on both lanes)

### class-25835 (rows 969-1021, 53 rows; snapshot 15:25Z, 43 gate-done)

- 32 WIN / 9 LOSS / 2 gate-indef-30m (r985, r1009) / 10 pending.
- All 41 gate-resolved rows: gate node-exact 4/4, keys consistent,
  third pair node-identical, gate vs third agreement (BAD=0).
- r989 is a gate-only WIN row: gate WIN(1) @30M (result=1,
  nodes=26,328,003, 4/4 node-exact) but third INDET at 30M
  (A-only, marker indef). The closeout needs an external third
  battery (60M/100M) for r989, or must carry it as gate-only with
  disclosure (r1538/r1560 precedent: third-60M batteries 841f37fe).
- r985 external 100M evidence re-verified from raws: gate 4/4
  node-exact result=1 @33,210,132 @100M (r985.100000000.pp1-4) +
  third pair node-identical result=1 @39,762,602 @100M
  (r985.thirdx.100000000.A/B; wall_s 457.39 vs 358.73 differs, all
  node fields identical), key 1152921504606983168:8 matches the
  worklist. This independently confirms the exploratory decision
  evidence recorded by the 13:39Z session.
- r1009 needs an external battery (gate-indef-30m + third
  INDET@30M, no 100M files in the lane dir), same shape as r985
  before its battery.

### class-23966 (rows 2111-2165, 55 rows; snapshot 15:30Z, 52 gate-done)

- 1 WIN (r2142) / 51 LOSS / 0 gate-indef / 3 pending.
- All 52 rows: BAD=0, keys consistent, third pairs node-identical.
- r2142 = r2054 dupkey anchor obligation SATISFIED node-exact:
  gate WIN(1) @8,197,596 @15M and third WIN(1) @9,723,098 @15M
  pair-identical, exactly reproducing the 226th kit's published
  r2054 values (the closeout-time obligation from the 13:52Z
  reclaim claim dd781ce7 is discharged at the raw level; the
  closeout owner should still cite it).

## Concurrent-lane note (15601 + 34197, this session's own lanes)

- 34197 r3005 resolved gate-indef-30m + third INDET@30M
  (protocol-correct A-only indef): same external-battery need as
  25835's r1009 at 34197 closeout.
- 15601 r2787 escalated 15M->30M at 15:25:27Z (outcome not yet
  known at this writing).

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping. check.py /
build.py not run (no repo checkout in sandbox; n11-lane convention).

## Files

- scripts/preverify_lane.py - the from-scratch parser (read-only;
  lane dir untouched; writes its report outside the lane dir)
- output/report-25835-1525z.txt - 25835 snapshot report (BAD=0)
- output/report-23966-1530z.txt - 23966 snapshot report (BAD=0)
- MANIFEST-sha256 - pins for the above
